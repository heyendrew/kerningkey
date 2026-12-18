// Palavra órfã: acha blocos de texto com alguma linha de uma palavra só (PRINCIPIOS.md, seção 2b).
// Uso em site: executar o arquivo inteiro na página (javascript_tool ou console), em 1440 e em 390; devolve a lista.
// Uso em peça: tools/medir_slides.py injeta este arquivo e chama acharOrfas(slide, tamanhoDeTitulo).
// Exceção: título (h1 a h4 ou fonte >= tamanhoDeTitulo) com 3 linhas ou mais.
function acharOrfas(raiz, tamanhoDeTitulo, paragrafosLargos) {
  tamanhoDeTitulo = tamanhoDeTitulo || 32;
  function bloco(el) {
    while (el.parentElement && el !== raiz) {
      var c = getComputedStyle(el), d = c.display;
      // sobe por spans e por caixas só de efeito (animação palavra a palavra), mas para em botão e rótulo com fundo
      var casca = d === "inline-block" && c.backgroundColor === "rgba(0, 0, 0, 0)" && parseFloat(c.borderTopWidth) === 0 && parseFloat(c.paddingLeft) === 0;
      if (d !== "inline" && d !== "contents" && !casca) break;
      el = el.parentElement;
    }
    return el;
  }
  var blocos = new Map(), w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT), n;
  while ((n = w.nextNode())) {
    var el = n.parentElement;
    if (!el || el.closest("script,style,noscript,select,textarea,pre,code,[data-decorativo]")) continue;
    var c = getComputedStyle(el);
    if (c.visibility === "hidden" || c.display === "none") continue;
    var re = /[^ \t\r\n\f]+/g, m;
    while ((m = re.exec(n.textContent))) {
      var g = document.createRange(); g.setStart(n, m.index); g.setEnd(n, m.index + m[0].length);
      var r = g.getClientRects()[0];
      if (!r || r.width < 1 || r.height < 1) continue;
      // palavras presas por &nbsp; contam separadas; pontuação solta não conta
      var qtd = m[0].split(/ +/).filter(function (p) { return /[\p{L}\p{N}]/u.test(p); }).length;
      var b = bloco(el);
      if (!blocos.has(b)) blocos.set(b, []);
      blocos.get(b).push({ t: m[0], qtd: qtd, meio: r.top + r.height / 2, alt: r.height });
    }
  }
  var achados = [];
  blocos.forEach(function (palavras, b) {
    var linhas = [];
    palavras.forEach(function (p) {
      var l = linhas[linhas.length - 1];
      if (!l || Math.abs(p.meio - l.meio) > Math.min(p.alt, l.alt) / 2) linhas.push((l = { meio: p.meio, alt: p.alt, qtd: 0, texto: [] }));
      l.qtd += p.qtd; l.texto.push(p.t);
    });
    if (linhas.length < 2) return;
    var titulo = !!b.closest("h1,h2,h3,h4") || parseFloat(getComputedStyle(b).fontSize) >= tamanhoDeTitulo;
    if (paragrafosLargos && !titulo && b.matches("p") && !b.closest('[role="heading"]')) {
      var total = linhas.reduce(function (soma, l) { return soma + Array.from(l.texto.join(" ")).length; }, 0);
      var media = total / linhas.length;
      if (media > 75) paragrafosLargos.push({ media: media, texto: b.innerText.replace(/\s+/g, " ").trim().slice(0, 60) });
    }
    if (titulo && linhas.length >= 3) return;
    linhas.forEach(function (l, i) {
      if (l.qtd === 1) achados.push({ palavra: l.texto.join(" "), linha: i + 1, linhas: linhas.length,
        texto: b.textContent.replace(/\s+/g, " ").trim().slice(0, 60) });
    });
  });
  return achados;
}
document.body ? acharOrfas(document.body) : null;
