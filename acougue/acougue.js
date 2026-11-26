(() => {
  const LOJA = {
    nome: "Açougue Tapajós",
    whatsapp: "5593999999999",
    telefone: "(93) 99999-9999",
    telefoneLink: "+5593999999999",
    endereco: "Av. Tapajós, 1000 — Centro, Santarém/PA",
    mapa: "https://www.google.com/maps/search/?api=1&query=Av.+Tapaj%C3%B3s+1000+Santar%C3%A9m+PA",
    horario: [
      ["Segunda a sexta", "7h às 20h"],
      ["Sábado", "7h às 18h"],
      ["Domingo e feriados", "7h às 13h"],
    ],
  };

  const VITRINE = [
    { nome: "Picanha", tag: "a mais pedida", preco: 99.9, img: "6.2.ec6c2956", dica: "Na brasa com sal grosso, gordura sempre virada para cima." },
    { nome: "Bife ancho", tag: "marmoreio alto", preco: 119.9, img: "2.3.7100d974", dica: "Grelha bem quente, três minutos de cada lado e descanso." },
    { nome: "Fraldinha", tag: "custo-benefício", preco: 54.9, img: "7.1.769e67c2", dica: "Assada inteira e fatiada contra a fibra na hora de servir." },
    { nome: "Maminha", tag: "macia", preco: 59.9, img: "6.4.81370a7b", dica: "Ótima no espeto ou no forno, com bastante suculência." },
    { nome: "Short rib", tag: "fogo lento", preco: 59.9, img: "2.5.b0883357", dica: "Quatro horas em fogo baixo e a carne desmancha no garfo." },
    { nome: "Medalhão de mignon", tag: "jantar especial", preco: 109.9, img: "4.4.59b1f0ea", dica: "Selado na manteiga com alho e alecrim, ao ponto." },
  ];

  const KITS = [
    {
      nome: "Kit Boteco",
      pessoas: "4 pessoas",
      preco: 139.9,
      itens: ["800 g de fraldinha", "500 g de linguiça toscana", "500 g de coração de frango", "Sal grosso de brinde"],
    },
    {
      nome: "Kit Família",
      pessoas: "10 pessoas",
      preco: 319.9,
      destaque: true,
      itens: ["1,2 kg de picanha", "1,5 kg de fraldinha", "1 kg de linguiça toscana", "1 kg de asinha temperada", "Carvão 3 kg de brinde"],
    },
    {
      nome: "Kit Premium",
      pessoas: "6 pessoas",
      preco: 389.9,
      itens: ["1,2 kg de picanha", "800 g de bife ancho", "1 kg de short rib", "Manteiga de alho artesanal"],
    },
  ];

  const PASSOS = [
    ["Escolha o corte", "Pelo site, pelo WhatsApp ou direto no balcão. Não sabe qual levar? A gente indica."],
    ["Cortamos na hora", "Na espessura que você pedir: limpo, porcionado e temperado, se quiser."],
    ["Retire ou receba", "Embalado a vácuo, pronto para retirar ou entregue no mesmo dia no bairro."],
  ];

  const SELOS = ["Inspeção SIF", "Cortado na hora", "Embalado a vácuo", "Entrega no mesmo dia", "Pix e cartão"];
  const FAIXA = ["picanha", "fraldinha", "bife ancho", "costela", "maminha", "cupim", "linguiça artesanal", "short rib"];

  const brl = (v) => "R$ " + v.toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const kg = (v) => v.toLocaleString("pt-BR", { maximumFractionDigits: 1 }) + " kg";
  const img = (id, w = 640) => `/nextapi/optimize?src=${encodeURIComponent(`/_next/static/media/${id}.png`)}&w=${w}&q=75`;
  const wa = (texto) => `https://wa.me/${LOJA.whatsapp}?text=${encodeURIComponent(texto)}`;

  const zap = `<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>`;

  const vitrine = VITRINE.map((c) => `
    <article class="aq-card aq-reveal">
      <div class="aq-card__img"><img src="${img(c.img)}" alt="${c.nome}" loading="lazy" decoding="async"></div>
      <span class="aq-tag">${c.tag}</span>
      <h3 class="aq-card__nome">${c.nome}</h3>
      <p class="aq-card__dica">${c.dica}</p>
      <div class="aq-card__base">
        <span class="aq-preco">${brl(c.preco)}<small>/kg</small></span>
        <a class="aq-btn aq-btn--dark" target="_blank" rel="noreferrer" href="${wa(`Olá! Quero encomendar ${c.nome}. Qual a disponibilidade?`)}">pedir</a>
      </div>
    </article>`).join("");

  const kits = KITS.map((k) => `
    <article class="aq-kit aq-reveal${k.destaque ? " is-destaque" : ""}">
      ${k.destaque ? '<span class="aq-kit__selo">mais vendido</span>' : ""}
      <span class="aq-caption">${k.pessoas}</span>
      <h3 class="aq-kit__nome">${k.nome}</h3>
      <ul>${k.itens.map((i) => `<li>${i}</li>`).join("")}</ul>
      <div class="aq-kit__base">
        <span class="aq-preco">${brl(k.preco)}</span>
        <a class="aq-btn" target="_blank" rel="noreferrer" href="${wa(`Olá! Quero o ${k.nome} (${k.pessoas}).`)}">quero esse</a>
      </div>
    </article>`).join("");

  const faixa = Array(2).fill(FAIXA.map((p) => `<span>${p}</span><i>✦</i>`).join("")).join("");

  const html = `
  <div class="aq-faixa" aria-hidden="true"><div class="aq-faixa__trilho">${faixa}</div></div>

  <section class="aq-sec" id="vitrine">
    <div class="aq-head aq-reveal">
      <span class="aq-caption">vitrine da semana</span>
      <h2 class="aq-titulo">Do balcão direto <br>para a sua brasa</h2>
      <span class="aq-script">escolha o seu corte</span>
    </div>
    <div class="aq-grid">${vitrine}</div>
    <p class="aq-nota">Preços por quilo, sujeitos à disponibilidade do dia. Cortamos na espessura que você pedir.</p>
  </section>

  <section class="aq-sec aq-sec--escuro" id="kits">
    <div class="aq-head aq-reveal">
      <span class="aq-caption">kits churrasco</span>
      <h2 class="aq-titulo">O churrasco pronto, <br>é só acender a brasa</h2>
      <span class="aq-script">separado e embalado</span>
    </div>
    <div class="aq-kits">${kits}</div>
  </section>

  <section class="aq-sec aq-sec--areia" id="calculadora">
    <div class="aq-calc aq-reveal">
      <div class="aq-calc__texto">
        <span class="aq-caption">calculadora de churrasco</span>
        <h2 class="aq-titulo">Quanto de carne <br>eu compro?</h2>
        <p>Diga quantas pessoas vêm e a gente calcula a quantidade certa, sem faltar e sem sobrar.</p>
      </div>
      <form class="aq-calc__form" onsubmit="return false">
        <div class="aq-campo"><span>Adultos</span><div class="aq-step" data-campo="adultos"><button type="button" data-d="-1">−</button><output>10</output><button type="button" data-d="1">+</button></div></div>
        <div class="aq-campo"><span>Crianças</span><div class="aq-step" data-campo="criancas"><button type="button" data-d="-1">−</button><output>2</output><button type="button" data-d="1">+</button></div></div>
        <div class="aq-campo"><span>Fome da turma</span>
          <div class="aq-opcoes">
            <label><input type="radio" name="fome" value="0.35"><span>leve</span></label>
            <label><input type="radio" name="fome" value="0.45" checked><span>normal</span></label>
            <label><input type="radio" name="fome" value="0.55"><span>caprichada</span></label>
          </div>
        </div>
        <div class="aq-resultado">
          <div class="aq-total"><span class="aq-caption">total de carne</span><strong data-total></strong></div>
          <ul data-lista></ul>
          <a class="aq-btn aq-btn--carne" target="_blank" rel="noreferrer" data-pedir>pedir esse churrasco</a>
        </div>
      </form>
    </div>
  </section>

  <section class="aq-sec" id="como-funciona">
    <div class="aq-head aq-reveal">
      <span class="aq-caption">como funciona</span>
      <h2 class="aq-titulo">Açougue de bairro, <br>padrão de casa de carnes</h2>
    </div>
    <div class="aq-passos">${PASSOS.map(([t, p], i) => `
      <div class="aq-passo aq-reveal"><span class="aq-passo__n">0${i + 1}</span><h3>${t}</h3><p>${p}</p></div>`).join("")}
    </div>
    <ul class="aq-selos aq-reveal">${SELOS.map((s) => `<li>${s}</li>`).join("")}</ul>
  </section>

  <section class="aq-sec aq-sec--carne" id="visite">
    <div class="aq-visite aq-reveal">
      <div>
        <span class="aq-caption">visite o açougue</span>
        <h2 class="aq-titulo">A brasa começa <br>no nosso balcão</h2>
        <p class="aq-endereco">${LOJA.endereco}</p>
        <div class="aq-acoes">
          <a class="aq-btn aq-btn--claro" target="_blank" rel="noreferrer" href="${LOJA.mapa}">como chegar</a>
          <a class="aq-btn" href="tel:${LOJA.telefoneLink}">${LOJA.telefone}</a>
        </div>
      </div>
      <dl class="aq-horario">${LOJA.horario.map(([d, h]) => `<div><dt>${d}</dt><dd>${h}</dd></div>`).join("")}</dl>
    </div>
  </section>`;

  const root = document.createElement("div");
  root.className = "aq-root";
  root.innerHTML = html;

  const botao = document.createElement("a");
  botao.className = "aq-zap";
  botao.target = "_blank";
  botao.rel = "noreferrer";
  botao.href = wa(`Olá, ${LOJA.nome}! Quero fazer um pedido.`);
  botao.innerHTML = `${zap}<span>peça pelo WhatsApp</span>`;
  botao.setAttribute("aria-label", "Pedir pelo WhatsApp");

  const calc = { adultos: 10, criancas: 2 };
  const calcular = () => {
    const fome = parseFloat(root.querySelector('input[name="fome"]:checked').value);
    const total = calc.adultos * fome + calc.criancas * 0.2;
    const partes = [
      ["Picanha", 0.3],
      ["Fraldinha", 0.25],
      ["Maminha ou ancho", 0.15],
      ["Linguiça toscana", 0.18],
      ["Asinha ou coração", 0.12],
    ].map(([n, p]) => [n, Math.round(total * p * 10) / 10]);
    const carvao = Math.max(3, Math.ceil(total / 3) * 3);
    root.querySelector("[data-total]").textContent = kg(total);
    root.querySelector("[data-lista]").innerHTML =
      partes.map(([n, q]) => `<li><span>${n}</span><b>${kg(q)}</b></li>`).join("") +
      `<li class="is-extra"><span>Carvão</span><b>${carvao} kg</b></li>`;
    const msg = `Olá! Vou fazer um churrasco para ${calc.adultos} adultos e ${calc.criancas} crianças. Quero:\n` +
      partes.map(([n, q]) => `- ${n}: ${kg(q)}`).join("\n") + `\n- Carvão: ${carvao} kg`;
    root.querySelector("[data-pedir]").href = wa(msg);
  };

  root.querySelectorAll(".aq-step").forEach((step) => {
    step.addEventListener("click", (e) => {
      const d = e.target.closest("button")?.dataset.d;
      if (!d) return;
      const campo = step.dataset.campo;
      calc[campo] = Math.min(80, Math.max(campo === "adultos" ? 1 : 0, calc[campo] + Number(d)));
      step.querySelector("output").textContent = calc[campo];
      calcular();
    });
  });
  root.querySelectorAll('input[name="fome"]').forEach((r) => r.addEventListener("change", calcular));
  calcular();

  const revelar = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => {
      if (e.isIntersecting) {
        e.target.classList.add("is-in");
        revelar.unobserve(e.target);
      }
    });
  }, { threshold: 0.15 });
  root.querySelectorAll(".aq-reveal").forEach((el) => revelar.observe(el));

  // O formulário do template enviava para o servidor original; aqui ele vira uma conversa no WhatsApp.
  document.addEventListener("submit", (e) => {
    const form = e.target;
    if (!form.matches?.("form.form")) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    const nome = form.querySelector('[name="name"]')?.value.trim();
    const fone = form.querySelector('[name="phone"]')?.value.trim();
    const vazio = [...form.querySelectorAll('[name="name"],[name="phone"]')].find((i) => !i.value.trim());
    if (vazio) return vazio.focus();
    window.open(wa(`Olá! Sou ${nome} (WhatsApp ${fone}) e quero fazer um pedido.`), "_blank", "noreferrer");
  }, true);

  // Os PDFs de política do template (/upload/*.pdf) são de outra marca e estão em inglês.
  // Qualquer link para eles abre a política de privacidade do Açougue Tapajós.
  const corrigirPolitica = (e) => {
    const a = e.target.closest?.('a[href^="/upload/"]');
    if (a) a.setAttribute("href", "/acougue/politica-de-privacidade.html");
  };
  document.addEventListener("pointerdown", corrigirPolitica, true);
  document.addEventListener("click", corrigirPolitica, true);

  const montar = () => {
    const footer = document.querySelector("#__next footer.footer");
    if (!footer) return false;
    if (root.nextElementSibling !== footer) {
      footer.before(root);
      setTimeout(() => window.dispatchEvent(new Event("resize")), 300);
    }
    if (!botao.isConnected) document.body.appendChild(botao);
    // O botão flutuante cobria o copyright; some enquanto o rodapé está na tela.
    if (footer.dataset.aqVigiado !== "1") {
      footer.dataset.aqVigiado = "1";
      new IntersectionObserver(([e]) => botao.classList.toggle("aq-zap--oculto", e.isIntersecting), { threshold: 0.05 }).observe(footer);
    }
    return true;
  };

  const vigia = new MutationObserver(() => {
    if (!root.isConnected || !botao.isConnected) observar();
  });
  const observar = () => {
    montar();
    vigia.disconnect();
    const next = document.getElementById("__next") || document.body;
    vigia.observe(next, { childList: true });
    if (root.parentElement && root.parentElement !== next) vigia.observe(root.parentElement, { childList: true });
  };
  const iniciar = () => {
    if (!montar()) {
      const espera = new MutationObserver(() => montar() && (espera.disconnect(), observar()));
      espera.observe(document.getElementById("__next") || document.body, { childList: true, subtree: true });
      return;
    }
    observar();
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", iniciar);
  else iniciar();
})();
