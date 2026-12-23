(() => {
  const $ = (id) => document.getElementById(id);
  const SOLA = "M44 4C74 2 97 30 97 74C97 110 85 134 85 170C85 206 88 256 52 256C18 256 16 214 18 178C20 142 5 112 5 70C5 30 18 6 44 4Z";
  const PLURAL = { "Chinelo": "Chinelos", "Slide": "Slides", "Sapatilha": "Sapatilhas", "Rasteira": "Rasteiras", "Tamanco": "Tamancos", "Babuche": "Babuches", "Tênis": "Tênis", "Sandália": "Sandálias", "Bota": "Botas", "Mule": "Mules", "Papete": "Papetes", "Loafer": "Loafers", "Mocassim": "Mocassins", "Scarpin": "Scarpins", "Outros": "Outros" };
  const itens = [...CATALOGO].sort((a, b) => a.vendido - b.vendido);
  const estado = { numero: null, tipo: null };
  let aberto = null, tamanho = null, abriuAqui = false;

  // Lembra o número entre visitas, se o navegador deixar.
  const guardar = (v) => { try { v ? localStorage.setItem("numero", v) : localStorage.removeItem("numero"); } catch {} };
  try { estado.numero = Number(localStorage.getItem("numero")) || null; } catch {}

  const criar = (tag, props = {}, ...filhos) => {
    const el = Object.assign(document.createElement(tag), props);
    el.append(...filhos);
    return el;
  };
  const serve = (i, n) => i.tamanhos.includes(n) && !i.vendido;
  const numeros = [...new Set(itens.filter((i) => !i.vendido).flatMap((i) => i.tamanhos))].sort((a, b) => a - b);
  if (!numeros.includes(estado.numero)) estado.numero = null;
  const tipos = [...new Set(itens.map((i) => i.tipo))];
  const modelos = (n) => `${n} ${n === 1 ? "modelo" : "modelos"}`;

  function montarNumeros() {
    const menor = numeros[0];
    numeros.forEach((n) => {
      const escala = Math.min(1, 0.76 + (n - menor) * 0.04);
      const b = criar("button", { type: "button", className: "numero" });
      b.dataset.n = n;
      b.setAttribute("aria-label", `Número ${n}, ${modelos(itens.filter((i) => serve(i, n)).length)}`);
      b.innerHTML = `<svg viewBox="0 0 102 260" aria-hidden="true"><g transform="translate(${51 * (1 - escala)} ${260 * (1 - escala)}) scale(${escala})"><path class="forma" d="${SOLA}"/></g><text x="${51}" y="${260 - 176 * escala}">${n}</text></svg>`;
      b.onclick = () => {
        estado.numero = estado.numero === n ? null : n;
        guardar(estado.numero);
        desenhar();
        if (estado.numero) mostrarModelos();
      };
      $("numeros").append(b);
    });
  }

  // Leva até o resultado: em tela baixa ele fica fora da vista e o toque parece não ter efeito.
  const mostrarModelos = () => document.querySelector(".barra").parentElement.scrollIntoView({
    behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
  });

  function montarTipos() {
    if (tipos.length < 2) return;
    [null, ...tipos].forEach((t) => {
      const b = criar("button", { type: "button", textContent: t ? PLURAL[t] || t : "Todos" });
      b.dataset.t = t || "";
      b.onclick = () => { estado.tipo = t; desenhar(); };
      $("tipos").append(b);
    });
  }

  function cartao(i) {
    const tams = criar("div", { className: "tams" });
    if (i.vendido) tams.textContent = "Vendido";
    else i.tamanhos.forEach((n) => tams.append(criar(n === estado.numero ? "b" : "span", { textContent: n })));
    const quadro = criar("div", { className: "quadro" }, criar("img", { src: i.fotos[0], alt: "", loading: "lazy", width: 800, height: 800 }));
    if (i.exemplo) quadro.append(criar("span", { className: "exemplo", textContent: "Exemplo" }));
    const legenda = criar("div", { className: "legenda" }, criar("div", { className: "nome", textContent: i.nome }), tams);
    if (i.preco && !i.vendido) legenda.append(criar("div", { textContent: i.preco }));
    const a = criar("a", { className: "par" + (i.vendido ? " vendido" : ""), href: "#" + i.id }, quadro, legenda);
    a.onclick = () => { abriuAqui = true; };
    return criar("li", {}, a);
  }

  function desenhar() {
    const { numero, tipo } = estado;
    const lista = itens.filter((i) => (!numero || serve(i, numero)) && (!tipo || i.tipo === tipo));
    document.querySelectorAll(".numero").forEach((b) => b.setAttribute("aria-pressed", Number(b.dataset.n) === numero));
    document.querySelectorAll("#tipos button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.t === (tipo || "")));
    $("resultado").textContent = modelos(lista.length) + (numero ? ` no ${numero}` : "");
    if (numero) {
      const limpar = criar("button", { type: "button", textContent: "Ver todos os números" });
      limpar.onclick = () => { estado.numero = null; guardar(null); desenhar(); };
      $("resultado").append(limpar);
    }
    $("grade").replaceChildren(...lista.map(cartao));
    $("vazio").hidden = lista.length > 0;
  }

  // Contato: WhatsApp com a mensagem pronta; sem número configurado, Instagram.
  function mensagem() {
    if (!aberto) return "Oi! Vi o site da Allariz e queria saber dos calçados.";
    return `Oi! Tenho interesse no ${aberto.nome}${aberto.ref ? ` (${aberto.ref})` : ""}${tamanho ? `, número ${tamanho}` : ""}. Ainda tem?`;
  }
  const link = () => CONFIG.whatsapp
    ? `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(mensagem())}`
    : `https://ig.me/m/${CONFIG.instagram}`;

  function atualizarContato() {
    const a = $("interesse");
    a.href = link();
    a.target = "_blank";
    a.rel = "noopener";
    $("ajuda").textContent = CONFIG.whatsapp
      ? "Abre o WhatsApp com a mensagem já escrita."
      : "Abre a conversa no Instagram. A mensagem fica copiada, é só colar.";
  }
  $("interesse").onclick = () => {
    if (!CONFIG.whatsapp) navigator.clipboard?.writeText(mensagem()).catch(() => {
      $("ajuda").textContent = `Escreva na conversa: “${mensagem()}”`;
    });
  };

  function mostrarFicha(i) {
    aberto = i;
    tamanho = i.tamanhos.includes(estado.numero) ? estado.numero : i.tamanhos.length === 1 ? i.tamanhos[0] : null;
    $("fichaNome").textContent = i.nome;
    $("fichaDetalhe").textContent = [i.preco, i.ref && `Referência ${i.ref}`, i.exemplo && "Modelo de exemplo, com desenho no lugar da foto."].filter(Boolean).join(". ");
    $("trilho").replaceChildren(...i.fotos.map((f, k) => criar("img", { src: f, alt: `${i.nome}, foto ${k + 1} de ${i.fotos.length}` })));
    $("trilho").scrollLeft = 0;
    const minis = i.fotos.length < 2 ? [] : i.fotos.map((f, k) => {
      const b = criar("button", { type: "button" }, criar("img", { src: f, alt: "" }));
      b.setAttribute("aria-label", `Ver foto ${k + 1}`);
      b.setAttribute("aria-current", k === 0);
      b.onclick = () => { $("trilho").scrollLeft = k * $("trilho").clientWidth; };
      return b;
    });
    $("miniaturas").replaceChildren(...minis);
    $("interesse").hidden = $("ajuda").hidden = i.vendido;
    if (i.vendido) $("fichaTamanhos").textContent = "Este par já foi vendido.";
    else {
      const grupo = criar("div", { className: "escolha" });
      grupo.setAttribute("role", "group");
      grupo.setAttribute("aria-label", "Números disponíveis");
      i.tamanhos.forEach((n) => {
        const b = criar("button", { type: "button", textContent: n });
        b.setAttribute("aria-pressed", n === tamanho);
        b.onclick = () => {
          tamanho = n;
          grupo.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b));
          atualizarContato();
        };
        grupo.append(b);
      });
      $("fichaTamanhos").replaceChildren(criar("p", { textContent: "Números disponíveis" }), grupo);
    }
    atualizarContato();
    if (!$("ficha").open) $("ficha").showModal();
    $("ficha").scrollTop = 0;
    document.documentElement.style.overflow = "hidden";
  }

  $("trilho").addEventListener("scroll", () => {
    const k = Math.round($("trilho").scrollLeft / $("trilho").clientWidth);
    [...$("miniaturas").children].forEach((b, j) => b.setAttribute("aria-current", j === k));
  }, { passive: true });

  // Cada modelo tem endereço próprio (#id), então dá para mandar o link e o botão voltar funciona.
  function rota() {
    const i = itens.find((x) => x.id === decodeURIComponent(location.hash.slice(1)));
    if (i) mostrarFicha(i);
    else if ($("ficha").open) $("ficha").close();
  }
  $("ficha").addEventListener("close", () => {
    document.documentElement.style.overflow = "";
    aberto = null;
    if (!location.hash || location.hash === "#modelos") return;
    if (abriuAqui) history.back();
    else history.replaceState(null, "", location.pathname + location.search);
    abriuAqui = false;
  });
  $("fechar").onclick = () => $("ficha").close();
  $("ficha").onclick = (e) => { if (e.target === $("ficha")) $("ficha").close(); };
  $("verTodos").onclick = () => { estado.numero = estado.tipo = null; guardar(null); desenhar(); };
  window.addEventListener("hashchange", rota);

  document.querySelectorAll("[data-contato]").forEach((a) => { a.href = link(); a.target = "_blank"; a.rel = "noopener"; });
  montarNumeros();
  montarTipos();
  desenhar();
  rota();
})();
