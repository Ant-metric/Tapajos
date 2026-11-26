import email.utils
import gzip
import hashlib
import http.server
import mimetypes
import os
import shutil
import socketserver
import sys
import tempfile
import threading
import urllib.error
import urllib.parse
import urllib.request

PORT = int(os.environ.get("PORT", 5500))
ROOT = os.path.dirname(os.path.abspath(__file__))
# Fora do OneDrive para o cache não ser sincronizado.
CACHE = os.path.join(tempfile.gettempdir(), "tapajos_cache")
MIRROR = os.environ.get("MIRROR") == "1"
UPSTREAM = "https://cdn.promeat.chipsa.design"
REMOTE_HOSTS = (b"https://cdn.promeat.chipsa.design", b"https://promeat.chipsa.design")
TEXT_TYPES = ("text/", "application/javascript", "application/json", "image/svg")

mimetypes.add_type("application/javascript", ".transferir")
mimetypes.add_type("application/wasm", ".wasm")
os.makedirs(CACHE, exist_ok=True)

texts = {}
locks = {}
locks_guard = threading.Lock()


def cache_key(path):
    clean = path.split("?", 1)[0]
    return path if clean.startswith("/nextapi/") else clean


def local_file(clean):
    local = os.path.join(ROOT, urllib.request.url2pathname(clean.lstrip("/")))
    if os.path.isfile(local):
        return local
    # O Next pede os mesmos chunks por /_next/static/chunks/; usa a cópia local (editada) em vez da original.
    if clean.startswith("/_next/static/chunks/"):
        saved = os.path.join(ROOT, "TAPAJOS_files", os.path.basename(clean) + ".transferir")
        if os.path.isfile(saved):
            return saved
    return None


def locate(path):
    """Retorna (arquivo_no_disco, content_type, is_local), baixando do servidor original na primeira vez."""
    clean = path.split("?", 1)[0]
    local = local_file(clean)
    if local:
        return local, mimetypes.guess_type(local)[0] or "application/octet-stream", True

    key = hashlib.sha1(cache_key(path).encode()).hexdigest()
    cached = os.path.join(CACHE, key)
    with locks_guard:
        lock = locks.setdefault(key, threading.Lock())
    with lock:
        if not os.path.isfile(cached):
            req = urllib.request.Request(UPSTREAM + path, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp, open(cached + ".part", "wb") as f:
                shutil.copyfileobj(resp, f)
                with open(cached + ".type", "w") as t:
                    t.write(resp.headers.get("Content-Type", "application/octet-stream"))
            os.replace(cached + ".part", cached)
    if MIRROR:
        espelhar(path, cached)
    with open(cached + ".type") as t:
        return cached, t.read(), False


def espelhar(path, cached):
    """MIRROR=1: grava no projeto cada arquivo baixado do servidor original (para o site rodar sem ele)."""
    clean = urllib.parse.unquote(path.split("?", 1)[0])
    if clean.startswith("/nextapi/"):
        # Imagem otimizada: guarda o arquivo original apontado por ?src=
        src = urllib.parse.parse_qs(urllib.parse.urlsplit(path).query).get("src", [""])[0]
        if not src.startswith("/"):
            return
        clean = src
        cached = os.path.join(CACHE, "orig_" + hashlib.sha1(src.encode()).hexdigest())
        if not os.path.isfile(cached):
            try:
                req = urllib.request.Request(UPSTREAM + urllib.parse.quote(src), headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=60) as resp, open(cached, "wb") as f:
                    shutil.copyfileobj(resp, f)
            except Exception as e:
                print("falhou", src, e)
                return
    dest = os.path.join(ROOT, clean.lstrip("/").replace("/", os.sep))
    if os.path.isfile(dest) or not os.path.abspath(dest).startswith(ROOT):
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(cached, dest)
    print("espelhado", clean)


def load_text(file):
    """Aponta URLs remotas para o servidor local e guarda a versão gzip em memória."""
    mtime = os.path.getmtime(file)
    if texts.get(file, (None,))[0] != mtime:
        with open(file, "rb") as f:
            body = f.read()
        for host in REMOTE_HOSTS:
            body = body.replace(host, b"")
        texts[file] = (mtime, body, gzip.compress(body, 6))
    return texts[file][1:]


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        path = "/TAPAJOS.html" if self.path.split("?", 1)[0] == "/" else self.path
        try:
            file, ctype, is_local = locate(path)
        except urllib.error.HTTPError as e:
            return self.send_error(e.code)
        except Exception:
            return self.send_error(502)

        modified = email.utils.formatdate(os.path.getmtime(file), usegmt=True) if is_local else None
        if modified and self.headers.get("If-Modified-Since") == modified:
            self.send_response(304)
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Last-Modified", modified)
            self.send_header("Content-Length", "0")
            return self.end_headers()

        is_text = ctype.startswith(TEXT_TYPES)
        use_gzip = is_text and "gzip" in self.headers.get("Accept-Encoding", "")
        if is_text:
            body, zipped = load_text(file)
            data = zipped if use_gzip else body
            size = len(data)
        else:
            size = os.path.getsize(file)

        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(size))
        # Arquivos do projeto podem ser editados; os do servidor original nunca mudam.
        self.send_header("Cache-Control", "no-cache" if is_local else "public, max-age=31536000, immutable")
        if modified:
            self.send_header("Last-Modified", modified)
        self.send_header("Access-Control-Allow-Origin", "*")
        if use_gzip:
            self.send_header("Content-Encoding", "gzip")
        self.end_headers()

        if is_text:
            self.wfile.write(data)
        else:
            with open(file, "rb") as f:
                shutil.copyfileobj(f, self.wfile, 256 * 1024)

    def log_message(self, *args):
        pass


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    # No Windows, SO_REUSEADDR deixa dois servidores na mesma porta e o antigo continua respondendo.
    allow_reuse_address = os.name != "nt"

    def handle_error(self, request, client_address):
        # O navegador cancela requisições ao recarregar ou rolar a página.
        if not isinstance(sys.exc_info()[1], ConnectionError):
            super().handle_error(request, client_address)


def open_server():
    """Usa a porta pedida; se estiver ocupada (ex.: Live Server do VS Code na 5500), tenta as seguintes."""
    for porta in range(PORT, PORT + 20):
        try:
            return Server(("", porta), Handler), porta
        except OSError:
            print(f"Porta {porta} ocupada, tentando a próxima...")
    raise SystemExit("Nenhuma porta livre entre %d e %d." % (PORT, PORT + 19))


if __name__ == "__main__":
    httpd, porta = open_server()
    with httpd:
        print(f"Servindo em http://localhost:{porta}/  (Ctrl+C para parar)")
        httpd.serve_forever()
