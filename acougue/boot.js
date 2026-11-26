/*
 * Roda antes de qualquer outro script. Registra o Service Worker (../sw.js) que redireciona os
 * caminhos absolutos do Next.js para os arquivos locais. Na primeira visita a página ainda não é
 * controlada pelo worker, então ela é interrompida e recarregada uma vez.
 */
(function () {
  var sw = navigator.serviceWorker;
  if (!sw) return;
  if (sw.controller) {
    try {
      sessionStorage.removeItem("aq-sw");
    } catch (_) {}
    return;
  }

  var tentativas = 0;
  try {
    tentativas = Number(sessionStorage.getItem("aq-sw") || 0);
  } catch (_) {}
  if (tentativas >= 3) return; // evita laço infinito se o navegador bloquear o worker

  try {
    sessionStorage.setItem("aq-sw", String(tentativas + 1));
  } catch (_) {}

  var recarregar = function () {
    location.reload();
  };
  sw.register(new URL("../sw.js", document.currentScript.src).href).then(function () {
    return sw.ready;
  }).then(function () {
    if (sw.controller) recarregar();
    else sw.addEventListener("controllerchange", recarregar);
  });

  // Impede o Next de iniciar sem os arquivos; a página volta no reload.
  window.stop();
})();
