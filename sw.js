/*
 * O site é um build do Next.js que pede tudo por caminhos absolutos ("/fonts/...", "/gltf/...",
 * "/_next/static/chunks/...", "/nextapi/optimize?src=..."). Num servidor estático como o Live Server,
 * aberto na pasta P0s, esses caminhos caem fora da pasta do projeto e dão 404, o que derruba o React
 * ("Application error: a client-side exception has occurred").
 *
 * Este Service Worker redireciona esses pedidos para os arquivos locais, onde quer que a pasta esteja.
 */
const BASE = new URL(self.registration.scope).pathname; // "/P0-TAPAJOS/" no Live Server, "/" no serve.py

const TIPOS = {
  js: "application/javascript",
  transferir: "application/javascript",
  mjs: "application/javascript",
  css: "text/css",
  json: "application/json",
  svg: "image/svg+xml",
  woff2: "font/woff2",
  glb: "model/gltf-binary",
  mp4: "video/mp4",
  wasm: "application/wasm",
};

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));

// Caminho do arquivo dentro do projeto (sem barra inicial) ou null para deixar passar.
function caminhoLocal(url) {
  let rel = url.pathname.startsWith(BASE) ? url.pathname.slice(BASE.length) : url.pathname.replace(/^\//, "");
  rel = decodeURIComponent(rel);

  // Ferramentas do próprio Live Server e raiz do site.
  if (!rel || rel.startsWith("___") || rel === "ws" || rel === "sw.js") return null;

  // Imagem otimizada do Next: usa o arquivo original apontado por ?src=
  if (rel === "nextapi/optimize") {
    const src = url.searchParams.get("src");
    return src ? src.replace(/^\//, "") : null;
  }

  // Chunks do webpack: prefere a cópia local já adaptada para português.
  const chunk = rel.match(/^_next\/static\/chunks\/([^/]+)\.js$/);
  if (chunk) return { tentar: `TAPAJOS_files/${chunk[1]}.js.transferir`, depois: rel };

  // Já está dentro da pasta do projeto: só os .transferir precisam de tipo correto.
  if (url.pathname.startsWith(BASE) && !rel.endsWith(".transferir")) return null;

  return rel;
}

async function buscar(e, alvo) {
  const req = e.request;
  const res = await fetch(new Request(BASE + alvo, { headers: req.headers, credentials: "same-origin" }));
  if (!res.ok && res.status !== 206) return null;
  const ext = alvo.split(".").pop().toLowerCase();
  const tipo = TIPOS[ext];
  if (!tipo || res.headers.get("content-type") === tipo) return res;
  const h = new Headers(res.headers);
  h.set("content-type", tipo);
  return new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== self.location.origin) return;

  const alvo = caminhoLocal(url);
  if (!alvo) return;

  e.respondWith(
    (async () => {
      try {
        const lista = typeof alvo === "string" ? [alvo] : [alvo.tentar, alvo.depois];
        for (const a of lista) {
          const r = await buscar(e, a);
          if (r) return r;
        }
      } catch (_) {
        /* cai no pedido original */
      }
      return fetch(req);
    })()
  );
});
