"""Adapta o template PRO meat para o Açougue Tapajós.

Sempre parte dos arquivos originais guardados em _original/, então pode ser
rodado de novo depois de editar os textos abaixo.  Rode:  python acougue_patch.py
"""
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(ROOT, "_original")
FILES = "TAPAJOS_files"

APP = f"{FILES}/_app-19928b70f532d5b6.js.transferir"
CUTS = f"{FILES}/914.4cdbe7cd4114a945.js.transferir"
HORECA = f"{FILES}/290.e79fcf76815f42a3.js.transferir"
FARMS = f"{FILES}/208.1676aa4d1b0d712e.js.transferir"
INDEX = f"{FILES}/index-471ac7a6bbd0ac1f.js.transferir"
MAIN = f"{FILES}/main-bd06111e68fd55b9.js.transferir"
HTML = "TAPAJOS.html"
SSR = "acougue/ssr_next.html"

MARCA = "Açougue Tapajós"
# Logotipo gigante do topo e do rodapé (no template: "PRO" + "meat").
PALAVRAS = ("tapa", "jós")
TELEFONE = "(93) 99999-9999"
TELEFONE_LINK = "+5593999999999"
EMAIL = "contato@acouguetapajos.com.br"

# Textos do site (substituem a versão em inglês do dicionário do template).
TEXTOS = {
    "ABOUT": "Sobre nós",
    "PRELOADER": "amor à primeira mordida",
    "HEADER_1": "sabor. procedência.<br />confiança.",
    "HEADER_2": "Carnes nobres cortadas na hora",
    "HEADER_3": "do jeito que você pede",
    "HEADER_4": "Fazer pedido",
    "FOOTER_1": "sabor. procedência. confiança.",
    "FOOTER_2": "Carnes nobres cortadas na hora",
    "FOOTER_3": "do jeito que você pede",
    "FOOTER_FORM_BUTTTON_1": "fazer pedido",
    "FOOTER_POLICY": "política de privacidade",
    "FORM_POPUP_1": "Quer encomendar um corte especial ou montar o seu churrasco? Deixe seu contato e a gente te chama no WhatsApp",
    "FORM_POPUP_2": "Vai ficar no ponto",
    "FORM_POPUP_NAME": "Nome",
    "FORM_POPUP_PHONE": "WhatsApp",
    "FORM_POPUP_AGREE": "Concordo com o uso dos meus",
    "FORM_POPUP_AGREE_LINK": "dados pessoais",
    "FORM_POPUP_BUTTON": "Chamar no WhatsApp",
    "PRODUCTION_SECTION_1": "A melhor seleção de cortes bovinos premium",
    "PRODUCTION_SECTION_2": "Cada peça é limpa e porcionada na hora, no ponto certo de gordura e na espessura que você pedir. Do bife do dia a dia à peça do churrasco de domingo.",
    "PRODUCTION_SECTION_3": "produtos",
    "PRODUCTION_SECTION_4": "Sabor de verdade",
    "PRODUCTION_SECTION_5": "cortes do boi",
    "COW": "clique no boi",
    "HORECA_SECTION_1": "perfeito para o seu churrasco",
    "HORECA_SECTION_2": "do açougueiro para a sua brasa",
    "HORECA_SECTION_3": "Perfeito para a sua brasa",
    "HORECA_SECTION_4": "Os melhores cortes </br> para o seu churrasco",
    "HORECA_SECTION_5": "A gente não só vende carne: escolhe, matura e porciona cada corte pensando em como ele vai chegar na grelha.",
    "HORECA_SECTION_6": "Há mais de 10 anos no balcão, unimos o cuidado do açougue de bairro com o padrão de uma casa de carnes premium. Por isso tem freguês que volta toda semana pela mesma picanha.",
    "HORECA_SECTION_7": "montar meu pedido",
    "HORECA_SECTION_8": "conhecemos cada<br />corte, peça <br />e ponto",
    "MISSION_SECTION_1": "Trabalhamos com os melhores produtores",
    "MISSION_SECTION_2": "Selecionamos fazendas parceiras com rastreabilidade, inspeção sanitária (SIF) e criação responsável.",
    "MISSION_SECTION_4": "Cuidamos de cada detalhe, da raça e da alimentação do gado até a cadeia de frio que traz a carne ao nosso balcão.",
    "MISSION_SECTION_5": "Por isso a carne que chega até você tem sabor intenso e marmoreio de verdade.",
    "MISSION_SECTION_6": "nossas fazendas",
    "MISSION_SECTION_7": "pasto verde. <br />gado tranquilo",
    "MISSION_SECTION_8": "com cuidado",
    "COW_SECTION_1": "Céu aberto, pasto verde e água limpa. Gado criado solto e sem estresse.",
    "COW_SECTION_2": "Acompanhamos a saúde e a alimentação dos animais de perto. O resultado é uma carne limpa, macia e suculenta.",
    "COW_SECTION_3": "Controle de qualidade em cada etapa, do frigorífico ao balcão.",
    "COW_SECTION_4": "cuidado com o freguês",
    "COW_SECTION_5": "Para que cada bife do Tapajós saia perfeito, unimos fazendas, frigoríficos com SIF e o nosso time de açougueiros numa cadeia só. Em cada etapa trabalha quem entende do assunto.",
    "COW_SECTION_6": "É esse controle que garante carne bovina selecionada, macia e no ponto. Você só precisa se preocupar com a brasa.",
    "COW_SECTION_7": "Unimos o melhor",
    "COW_SECTION_8": "O corte perfeito em cada prato",
    "COW_SECTION_9": "responsabilidade. procedência.",
    "VIDEO_SECTION_1": "Trabalhamos com os melhores produtores",
    "VIDEO_SECTION_2": "Conhecemos cada detalhe do trabalho com carne",
    "VIDEO_SECTION_3": "Já estivemos dos dois lados do balcão. Por isso entregamos a carne que a gente mesmo queria encontrar no açougue: bem cortada, bem limpa e com procedência.",
    "VIDEO_SECTION_4": "Experiência",
    "VIDEO_SECTION_5": "responsabilidade.<br />procedência.",
    "VIDEO_SECTION_6": "Açougueiros de verdade",
    "ESTATE_1": "capricho",
    "ESTATE_2": "Uma obra-prima na sua mesa",
    "TASTE_1": "Marmoreio e maciez no ponto",
    "TASTE_2": "Sabor marcante com corte caprichado",
    "TASTE_3": "Para quem entende de carne",
    "TASTE_4": "Não precisa se preocupar com a qualidade da carne, a gente já cuidou disso. É só acender a brasa.",
    "QUALITY_1": "Engorda acompanhada de perto, lote a lote",
    "QUALITY_2": "sabor. procedência. confiança.",
    "QUALITY_3": "Controlamos cada etapa, do pasto ao prato",
    "QUALITY_4": "Gado terminado com dieta de grãos por até 200 dias.",
    "QUALITY_5": "A dieta equilibrada garante nutrição completa ao animal e deixa a carne macia e bem marmorizada.",
    "QUALITY_6": "qualidade",
    "QUALITY_7": "perfeição",
    "QUALITY_9": "Dieta de ouro",
    "MAGAZINE_1": "Casa de carnes premium do bairro",
    "MAGAZINE_2": "A escolha de quem entende",
    "MAGAZINE_3": "saiba mais em sobre nós",
    "MAGAZINE_4": "Carne suculenta, macia e bem marmorizada",
    "MAGAZINE_5": "Casa de carnes premium do bairro",
    "MAGAZINE_6": "qualidade",
    "MAGAZINE_7": "em cada",
    "MAGAZINE_8": "corte",
    "MAGAZINE_9": "só carne de primeira",
    "MAGAZINE_10": "Família Tapajós",
    "MAGAZINE_11": "Fundadores, <br />Açougue Tapajós",
    "MAGAZINE_12": "aprovado",
    "EXPERTISE_1": "Do açougueiro para quem ama carne",
    "EXPERTISE_2": "Experiência. Técnica. Amor pelo ofício.",
    "EXPERTISE_3": "Anos de dedicação à arte de escolher e cortar carne",
    "EXPERTISE_4": "Nosso time une técnicas tradicionais de desossa e porcionamento com padrões modernos de higiene e maturação.",
    "EXPERTISE_5": "Mestres do balcão",
    "EXPERTISE_6": "experiência",
    "TRICK_SECTION_1": "Segredos dos melhores churrasqueiros para a carne perfeita",
    "TRICK_SECTION_2": "Faça você mesmo",
    "TRICK_SECTION_3": "receitas",
    "NOT_FOUND_1": "ops, deu erro",
    "NOT_FOUND_2": "Esta página ainda não está no ponto. Volte e escolha um corte gostoso para você.",
    "NOT_FOUND_3": "voltar",
    "COOKIE_1": "cookies",
    "COOKIE_2": "Usamos cookies para oferecer a melhor experiência. Ao usar o site, você concorda com a nossa ",
    "COOKIE_3": "Política de cookies.",
    "COOKIE_4": "Ok",
    "TURN_DEVICE_1": "dica",
    "TURN_DEVICE_2": "vire o celular <br />para ver melhor",
}

ARIA = {
    "Open form": "Abrir formulário de pedido",
    "Telephone": "Telefone",
    "Email": "E-mail",
}
ARIA_POLITICA = "política de privacidade"
POLITICA_URL = "/acougue/politica-de-privacidade.html"
CREDITO = "© 2026 Açougue Tapajós"
SELO = "/acougue/img/selo-terminado-a-grao.svg"
FAVICON = "/acougue/favicon.svg"

MENU = {"Catalog": "Catálogo", "horeca": "Churrasco", "About": "Sobre", "Contacts": "Contato"}

# Regiões do boi (cabeçalho do popup ao clicar no boi 3D).
REGIOES = {
    "rear-shank": "músculo",
    "thigh-flesh": "coxão",
    "rump": "alcatra",
    "thin-edge": "contrafilé e filé",
    "pashina": "fraldinha",
    "cut": "diafragma",
    "thick-edge": "ancho",
    "brisket": "peito",
    "neck": "dianteiro",
}

# id do produto: (nome, descrição, preço em R$/kg)
CORTES = {
    "0101": ("Miolo do acém", "Peça de 4 kg", 49.9),
    "0102": ("Bife de acém", "Bife de 300 g", 54.9),
    "0103": ("Raquete", "Peça de 2 kg", 59.9),
    "0104": ("Flat iron", "Bife de 300 g", 69.9),
    "0105": ("Miolo da paleta", "Peça de 2 kg", 46.9),
    "0106": ("Paleta", "Peça de 3,5 kg", 39.9),
    "0107": ("Costela do dianteiro", "Peça de 1,8 kg", 32.9),
    "0108": ("Vegas strip", "Peça de 1,8 kg", 64.9),
    "0109": ("Denver steak", "Bife de 350 g", 69.9),
    "0110": ("Peixinho", "Peça de 2,3 kg", 44.9),
    "0111": ("Petit tender", "Peça de 1,2 kg", 74.9),
    "0203": ("Bife ancho", "Bife de 300 g", 119.9),
    "0205": ("Short rib", "Peça de 1,5 kg", 59.9),
    "0206": ("Costela janela", "Peça de 2 kg", 42.9),
    "0207": ("Ancho inteiro", "Peça de 5,5 kg", 109.9),
    "0208": ("Tampa do ancho", "Peça de 1,2 kg", 89.9),
    "0301": ("Peito bovino (brisket)", "Peça de 6 kg", 36.9),
    "0302": ("Ponta de agulha", "Peça de 4 kg", 29.9),
    "0401": ("Contrafilé", "Peça de 4,5 kg", 69.9),
    "0402": ("Filé-mignon limpo", "Peça de 1,8 kg", 99.9),
    "0403": ("Bife de chorizo", "Bife de 300 g", 79.9),
    "0404": ("Medalhão de mignon", "Bife de 400 g", 109.9),
    "0501": ("Skirt steak", "Peça de 1 kg", 64.9),
    "0502": ("Bife do diafragma", "Peça de 800 g", 54.9),
    "0601": ("Miolo da alcatra", "Peça de 3 kg", 64.9),
    "0602": ("Picanha", "Peça de 1,2 kg", 99.9),
    "0603": ("Bife de picanha", "Bife de 300 g", 109.9),
    "0604": ("Maminha", "Peça de 1,5 kg", 59.9),
    "0701": ("Fraldinha", "Peça de 1,5 kg", 54.9),
    "0702": ("Bife do vazio (flank)", "Peça de 1,5 kg", 62.9),
    "0801": ("Lagarto", "Peça de 3 kg", 46.9),
    "0802": ("Coxão mole", "Peça de 5 kg", 49.9),
    "0803": ("Patinho", "Peça de 5 kg", 47.9),
    "0804": ("Coxão duro", "Peça de 3,4 kg", 42.9),
    "0901": ("Músculo", "Peça de 4 kg", 34.9),
}
BLEND = ("Blend para hambúrguer", "Moído na hora", 44.9)
BLEND_IDS = ("0112", "0303", "0405", "0503", "0605", "0703", "0805", "0902")

ALTS = {
    "A photograph of our farms": "Fazenda parceira do Açougue Tapajós",
    "Culinary masterpieces": "Cortes para churrasco",
    "A photograph of happy chef.": "Churrasqueiro preparando a carne",
    "Horeca Img": "Churrasco",
    "Grain-fed fattening": "Gado terminado a grão",
}


def js(s):
    return json.dumps(s)


def sub_once(text, old, new, label):
    if old not in text:
        raise SystemExit(f"[erro] não encontrei: {label}")
    return text.replace(old, new)


def load(rel):
    src = os.path.join(ORIG, rel)
    if not os.path.isfile(src):
        os.makedirs(os.path.dirname(src), exist_ok=True)
        shutil.copy2(os.path.join(ROOT, rel), src)
    with open(src, encoding="utf-8") as f:
        return f.read()


def save(rel, text):
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("ok", rel)


def patch_app():
    d = load(APP)
    missing = set(TEXTOS)

    def repl(m):
        key = m.group(1)
        if key not in TEXTOS:
            return m.group(0)
        missing.discard(key)
        return f'{key}:{{ru:(0,i.tp)({m.group(2)}),en:(0,i.tp)({js(TEXTOS[key])})}}'

    d = re.sub(r'([A-Z][A-Z0-9_]*):\{ru:\(0,i\.tp\)\(("(?:\\.|[^"\\])*")\),en:\(0,i\.tp\)\("(?:\\.|[^"\\])*"\)\}', repl, d)
    if missing:
        print("[aviso] chaves sem correspondência:", sorted(missing))

    for en, pt in MENU.items():
        d = re.sub(r'(title:\{ru:"[^"]*",en:)"' + re.escape(en) + '"', lambda m: m.group(1) + js(pt), d, count=1)

    a, b = js(PALAVRAS[0]), js(PALAVRAS[1])
    d = sub_once(d, '(H.Z,{allowed:c,watchView:!1,offset:.03,children:"pro"})', f"(H.Z,{{allowed:c,watchView:!1,offset:.03,children:{a}}})", "palavra pro (topo)")
    d = sub_once(d, '(H.Z,{offset:.03,allowed:c,children:"meat"})', f"(H.Z,{{offset:.03,allowed:c,children:{b}}})", "palavra meat (topo)")
    d = sub_once(d, '"footer-pro-word",children:(0,p.jsx)(H.Z,{children:"pro"})', f'"footer-pro-word",children:(0,p.jsx)(H.Z,{{children:{a}}})', "palavra pro (rodapé)")
    d = sub_once(d, '"footer-meat-word",children:(0,p.jsx)(H.Z,{children:"meat"})', f'"footer-meat-word",children:(0,p.jsx)(H.Z,{{children:{b}}})', "palavra meat (rodapé)")
    d = sub_once(d, 'href:"tel:+995568921544"', f'href:"tel:{TELEFONE_LINK}"', "telefone")
    d = sub_once(d, 'children:"+995 568 921 544"', f"children:{js(TELEFONE)}", "telefone visível")
    d = sub_once(d, 'href:"mailto:info@promeat.store"', f'href:"mailto:{EMAIL}"', "email")
    d = sub_once(d, 'children:"Info@promeat.store"', f"children:{js(EMAIL)}", "email visível")

    # QUALITY_8 usa crase no dicionário e escapa da regex acima.
    d = sub_once(d, r"en:`on\xa0the\xa0farms`", 'en:"na\\u00a0fazenda"', "QUALITY_8")
    # Rótulos de acessibilidade em inglês.
    for en, pt in ARIA.items():
        d = sub_once(d, f'"aria-label":"{en}"', f'"aria-label":{js(pt)}', f"aria-label {en}")
    d = sub_once(d, '"ru"===e?"политика конфиденциальности":"privacy policy"', js(ARIA_POLITICA), "aria política")
    # Política de privacidade própria (o PDF original é de outra marca e está em inglês).
    d, n = re.subn(r'"ru"===(\w+)\?"/upload/privacy\.pdf":"/upload/privacy_en\.pdf"', js(POLITICA_URL), d)
    if n != 2:
        raise SystemExit(f"[erro] links de política: {n} ocorrências (esperado 2)")
    # <head> montado pelo React: favicons, imagem de compartilhamento e canonical da marca original.
    d = sub_once(d, '(0,p.jsx)("meta",{property:"og:image",content:r.ogImage}),', "", "og:image")
    d = sub_once(d, '(0,p.jsx)("meta",{name:"twitter:image",content:r.ogImage}),', "", "twitter:image")
    d, n = re.subn(r'\(0,p\.jsx\)\("link",\{rel:"apple-touch-icon".*?href:"/img/favicon/favicon\.ico"\}\),',
                   lambda m: '(0,p.jsx)("link",{rel:"icon",type:"image/svg+xml",href:' + js(FAVICON) + '}),', d, flags=re.S)
    if n != 1:
        raise SystemExit(f"[erro] favicons: {n} ocorrências")
    d = sub_once(d, '(0,p.jsx)("link",{rel:"canonical",href:`${"https://promeat.store".replace(/\\/$/,"")}${n}`.replace(/\\/$/,"")}),', "", "canonical")
    d = sub_once(d, '(0,p.jsx)("link",{rel:"preload",href:(0,ev.h)("/fonts/verbena_normal.woff2"),as:"font",type:"font/woff2",crossOrigin:"anonymous"}),', "", "preload verbena")
    d = sub_once(d, '(0,p.jsx)("meta",{property:"og:url",content:"https://promeat.store"+("/"===n?"":n)}),', "", "og:url")
    d = sub_once(d, '(0,p.jsx)("meta",{property:"og:locale",content:"ru"})', '(0,p.jsx)("meta",{property:"og:locale",content:"pt_BR"})', "og:locale")
    # Permite zoom por pinça (acessibilidade).
    d = sub_once(d, 'content:"width=device-width, initial-scale=1, maximum-scale=1"', 'content:"width=device-width, initial-scale=1"', "viewport")
    # Envio do formulário do template (o acougue.js o intercepta e abre o WhatsApp); remove o endereço da marca original.
    d = sub_once(d, '"https://promeat.store/launch/mail.php"', '"/launch/mail.php"', "mail.php")
    d = sub_once(d, 'recipient_email:"Info@promeat.store"', f"recipient_email:{js(EMAIL)}", "recipient_email")
    # Crédito da agência do template no rodapé.
    d, n = re.subn(r'\(0,p\.jsxs\)\(es\(\),\{className:"copyright chipsa-copyright".*?\]\}\)(?=\]\}\)\]\}\)\};let ec=)',
                   lambda m: '(0,p.jsx)("div",{className:"copyright chipsa-copyright",children:(0,p.jsx)("div",{className:"copyright__text caption-1",children:' + js(CREDITO) + '})})', d, flags=re.S)
    if n != 1:
        raise SystemExit(f"[erro] crédito do rodapé: {n} ocorrências")
    save(APP, d)


def patch_cuts():
    d = load(CUTS)
    todos = dict(CORTES)
    for i in BLEND_IDS:
        todos[i] = BLEND
    for pid, (nome, desc, preco) in todos.items():
        pat = (r'description:\{ru:"[^"]*",en:"[^"]*"\},title:\{ru:("[^"]*"|\'[^\']*\'),en:"[^"]*"\},price:[\d.]+,id:"'
               + pid + '"')
        new = lambda m, nome=nome, desc=desc, preco=preco, pid=pid: (
            f'description:{{ru:{js(desc)},en:{js(desc)}}},title:{{ru:{m.group(1)},en:{js(nome)}}},price:{preco},id:"{pid}"')
        d, n = re.subn(pat, new, d)
        if n != 1:
            raise SystemExit(f"[erro] corte {pid}: {n} ocorrências")

    for key, nome in REGIOES.items():
        k = f'"{key}"' if "-" in key else key
        d, n = re.subn(re.escape(k) + r':\{ru:((?:\(0,h\.tp\)\()?"[^"]*"\)?),en:"' + re.escape(key) + r'"\}',
                       lambda m: f"{k}:{{ru:{m.group(1)},en:{js(nome)}}}", d)
        if n != 1:
            raise SystemExit(f"[erro] região {key}: {n} ocorrências")

    d = sub_once(d, 'toCurrency=A=>A.toLocaleString("ru")',
                 'toCurrency=A=>"R$ "+A.toLocaleString("pt-BR",{minimumFractionDigits:2,maximumFractionDigits:2})', "moeda")
    d = sub_once(d, '," ₽"]', ',"/kg"]', "símbolo do rublo")
    save(CUTS, d)


def patch_alts():
    for rel in (HORECA, FARMS, INDEX):
        d = load(rel)
        for en, pt in ALTS.items():
            d = d.replace(f'alt:"{en}"', f"alt:{js(pt)}")
        if rel == HORECA:
            d = sub_once(d, 'children:"horeca"', 'children:"churras"', "palavra horeca")
        if rel == INDEX:
            # O selo original é um PNG com "GRAIN FATTENING" escrito na imagem.
            d = sub_once(d, 'src:"/img/grain-fattening-en.png",width:225,height:225,',
                         f'src:{js(SELO)},width:225,height:225,unoptimized:!0,', "selo grain-fattening")
        save(rel, d)


def patch_main():
    # O HTML salvo é um retrato da página já animada, nunca bate com o que o React espera
    # (erros 418/423) e ele acabava montando tudo duas vezes. Monta direto, sem hidratar.
    d = load(MAIN)
    d = sub_once(d, "en=w.default.hydrateRoot(r,o,{onRecoverableError:Q.default})",
                 "(en=w.default.createRoot(r,{onRecoverableError:Q.default})).render(o)", "hydrateRoot")
    save(MAIN, d)


def patch_html():
    d = load(HTML)
    desc = f"{MARCA}: carnes nobres cortadas na hora, kits para churrasco e entrega no bairro. Picanha, ancho, fraldinha e muito mais."
    d = d.replace('<html lang="ru"', '<html lang="pt-BR"')
    d = d.replace("Home — PRO meat", f"Início — {MARCA}")
    d = d.replace("PROmeat — premium marbled beef. Buy selected steaks and cuts with high marbling", desc)
    d = d.replace('"baseTitle":"PRO meat"', f'"baseTitle":"{MARCA}"').replace('"title":"Home"', '"title":"Início"')
    d = d.replace('content="ru"', 'content="pt_BR"')
    # Caminhos relativos: funcionam em qualquer pasta (ex.: /P0-TAPAJOS/ no Live Server).
    tags = '<link rel="stylesheet" href="./acougue/acougue.css"><script defer src="./acougue/acougue.js"></script>'
    d = sub_once(d, "</head>", tags + "</head>", "fim do head")
    # Primeiro script da página: registra o Service Worker (sw.js) que resolve os caminhos absolutos.
    d = sub_once(d, "<head>", '<head><script src="./acougue/boot.js"></script>', "início do head")

    # Metadados da marca original: URL, canonical, favicons e imagem de compartilhamento.
    d = re.sub(r"<!-- saved from url=[^>]*-->\s*", "", d)
    d = re.sub(r'<meta property="og:url" content="[^"]*">', "", d)
    d = re.sub(r'<link rel="canonical" href="[^"]*">', "", d)
    d = re.sub(r'<meta (?:property="og:image"|name="twitter:image") content="[^"]*">', "", d)
    d = re.sub(r'<link rel="(?:apple-touch-icon|icon|shortcut icon)"[^>]*>',
               "", d)
    d = d.replace("initial-scale=1, maximum-scale=1", "initial-scale=1")
    # Preloads e favicon relativos: o navegador os pede antes do Service Worker (e do domínio raiz no GitHub Pages).
    d = sub_once(d, "</head>", '<link rel="icon" type="image/svg+xml" href="./acougue/favicon.svg"></head>', "favicon relativo")

    # Sem isso o HTML continua em inglês, o React percebe a diferença e monta a página inteira de novo.
    ssr = os.path.join(ROOT, SSR)
    if os.path.isfile(ssr):
        with open(ssr, encoding="utf-8") as f:
            corpo = f.read()
        for en, pt in ARIA.items():
            corpo = corpo.replace(f'aria-label="{en}"', f'aria-label="{pt}"')
        corpo = corpo.replace('aria-label="privacy policy"', f'aria-label="{ARIA_POLITICA}"')
        corpo = corpo.replace("/upload/privacy_en.pdf", POLITICA_URL)
        corpo = re.sub(r'<a class="copyright chipsa-copyright".*?</a>',
                       f'<div class="copyright chipsa-copyright"><div class="copyright__text caption-1">{CREDITO}</div></div>',
                       corpo, flags=re.S)
        a = d.index('<div id="__next">') + len('<div id="__next">')
        b = d.index('<script id="__NEXT_DATA__"')
        d = d[:a] + corpo + "</div>" + d[b:]
    save(HTML, d)


REMOTOS = ("https://cdn.promeat.chipsa.design", "https://promeat.chipsa.design")


def limpar_hosts():
    """Tira o endereço do servidor original dos arquivos de texto: tudo passa a ser pedido ao próprio site."""
    alvos = [os.path.join(ROOT, HTML), os.path.join(ROOT, SSR)]
    pasta = os.path.join(ROOT, FILES)
    alvos += [os.path.join(pasta, f) for f in os.listdir(pasta) if f.endswith((".transferir", ".css"))]
    for caminho in alvos:
        if not os.path.isfile(caminho):
            continue
        with open(caminho, encoding="utf-8") as f:
            d = f.read()
        novo = re.sub(r'<link rel="preconnect" href="https://cdn\.promeat\.chipsa\.design/?"[^>]*>', "", d)
        for host in REMOTOS:
            novo = novo.replace(host, "")
        if caminho.endswith(HTML):
            # Preloads relativos (o navegador os pede antes do Service Worker); a Verbena foi trocada pela Caveat.
            novo = re.sub(r'<link rel="preload" href="/fonts/verbena_normal\.woff2"[^>]*>', "", novo)
            novo = re.sub(r'(<link rel="preload" href=")/(fonts/)', lambda m: m.group(1) + "./" + m.group(2), novo)
        if novo != d:
            with open(caminho, "w", encoding="utf-8", newline="") as f:
                f.write(novo)
            print("sem host remoto:", os.path.relpath(caminho, ROOT))


def salvar_ssr(arquivo_cdp):
    """Guarda o #__next renderizado em português (exportado do browser) em acougue/ssr_next.html."""
    with open(arquivo_cdp, encoding="utf-8") as f:
        corpo = json.load(f)["result"]["value"]
    with open(os.path.join(ROOT, SSR), "w", encoding="utf-8", newline="") as f:
        f.write(corpo)
    print("ok", SSR, len(corpo))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--ssr":
        salvar_ssr(sys.argv[2])
        patch_html()
        limpar_hosts()
        raise SystemExit
    patch_app()
    patch_cuts()
    patch_alts()
    patch_main()
    patch_html()
    limpar_hosts()
    print("pronto. Recarregue a página no browser.")
