(function () {
  "use strict";

  var modelos = [];
  var buscaIniciada = false;
  var carregandoDados = null;
  var limiteAtual = 24;
  var resultadosAtuais = modelos.slice();

  var campoTexto = document.getElementById("campo-texto");
  var campoSegmento = document.getElementById("campo-segmento");
  var campoEstrutura = document.getElementById("campo-estrutura");
  var campoForca = document.getElementById("campo-forca");
  var botaoLimpar = document.getElementById("limpar-filtros");
  var contagem = document.getElementById("resultado-contagem");
  var grade = document.getElementById("resultados");
  var botaoMais = document.getElementById("mostrar-mais");
  var dialogo = document.getElementById("detalhe-modelo");

  function normalizar(texto) {
    return String(texto || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase();
  }

  function valoresUnicos(campo) {
    var vistos = {};
    var valores = [];
    modelos.forEach(function (modelo) {
      if (!vistos[modelo[campo]]) {
        vistos[modelo[campo]] = true;
        valores.push(modelo[campo]);
      }
    });
    return valores.sort(function (a, b) {
      return a.localeCompare(b, "pt-BR");
    });
  }

  function preencherSelect(select, valores) {
    valores.forEach(function (valor) {
      var opcao = document.createElement("option");
      opcao.value = valor;
      opcao.textContent = valor;
      select.appendChild(opcao);
    });
  }

  function classeForca(forca) {
    if (forca === "forte") return "selo selo-forte";
    if (forca === "possível") return "selo selo-possivel";
    return "selo selo-experimental";
  }

  function criarTexto(tag, classe, texto) {
    var elemento = document.createElement(tag);
    if (classe) elemento.className = classe;
    elemento.textContent = texto;
    return elemento;
  }

  function filtrar() {
    var termos = normalizar(campoTexto.value).split(/\s+/).filter(Boolean);
    var segmento = campoSegmento.value;
    var estrutura = campoEstrutura.value;
    var forca = campoForca.value;

    resultadosAtuais = modelos.filter(function (modelo) {
      if (segmento && modelo.segmento !== segmento) return false;
      if (estrutura && modelo.estrutura !== estrutura) return false;
      if (forca && modelo.forca_da_combinacao !== forca) return false;
      if (!termos.length) return true;
      var texto = normalizar([
        modelo.id,
        modelo.segmento,
        modelo.estrutura,
        modelo.publico,
        modelo.acao_principal,
        modelo.resumo,
        modelo.forca_da_combinacao
      ].join(" "));
      return termos.every(function (termo) {
        return texto.indexOf(termo) !== -1;
      });
    });

    var ordem = { "forte": 0, "possível": 1, "experimental": 2 };
    resultadosAtuais.sort(function (a, b) {
      var diferenca = ordem[a.forca_da_combinacao] - ordem[b.forca_da_combinacao];
      return diferenca || a.id.localeCompare(b.id, "pt-BR");
    });
  }

  function renderizar() {
    grade.textContent = "";
    var total = resultadosAtuais.length;
    var visiveis = resultadosAtuais.slice(0, limiteAtual);

    if (total === 0) {
      contagem.textContent = "Nenhum modelo com esses filtros. Tire uma palavra ou limpe os filtros e tente de novo.";
      var vazio = criarTexto(
        "p",
        "vazio",
        "Nada por aqui com essa combinação de filtros. O catálogo continua com 640 receitas: o problema é só o recorte que você fez agora."
      );
      grade.appendChild(vazio);
      botaoMais.hidden = true;
      return;
    }

    contagem.textContent =
      total === 640
        ? "640 receitas no catálogo. Mostrando " + visiveis.length + " agora, começando pelas combinações fortes."
        : total + (total === 1 ? " modelo encontrado" : " modelos encontrados") +
          ". Mostrando " + visiveis.length + " agora.";

    visiveis.forEach(function (modelo) {
      var cartao = document.createElement("article");
      cartao.className = "resultado";

      var topo = document.createElement("div");
      topo.className = "resultado-topo";
      topo.appendChild(criarTexto("span", "codigo", modelo.id));
      topo.appendChild(criarTexto("span", classeForca(modelo.forca_da_combinacao), modelo.forca_da_combinacao));
      cartao.appendChild(topo);

      cartao.appendChild(criarTexto("h3", "", modelo.segmento + ": " + modelo.estrutura));
      cartao.appendChild(criarTexto("p", "", modelo.resumo));
      cartao.appendChild(criarTexto("p", "publico", "Para " + modelo.publico + "."));

      var acao = criarTexto("p", "acao", "");
      var rotuloAcao = document.createElement("strong");
      rotuloAcao.textContent = "Ação principal: ";
      acao.appendChild(rotuloAcao);
      acao.appendChild(document.createTextNode(modelo.acao_principal));
      cartao.appendChild(acao);

      var botao = document.createElement("button");
      botao.type = "button";
      botao.textContent = "Ver detalhe";
      botao.setAttribute("aria-label", "Ver detalhe do modelo " + modelo.id + ", " + modelo.segmento + ", " + modelo.estrutura);
      botao.addEventListener("click", function () {
        abrirDetalhe(modelo);
      });
      cartao.appendChild(botao);
      grade.appendChild(cartao);
    });

    botaoMais.hidden = visiveis.length >= total;
    if (!botaoMais.hidden) {
      botaoMais.textContent = "Mostrar mais modelos (" + (total - visiveis.length) + " restantes)";
    }
  }

  function atualizar(reiniciarLimite) {
    if (reiniciarLimite) limiteAtual = 24;
    filtrar();
    renderizar();
  }

  function abrirDetalhe(modelo) {
    document.getElementById("detalhe-codigo").textContent = modelo.id;
    document.getElementById("detalhe-titulo").textContent = modelo.segmento + ": " + modelo.estrutura;
    var selo = document.getElementById("detalhe-forca");
    selo.className = classeForca(modelo.forca_da_combinacao);
    selo.textContent = "combinação " + modelo.forca_da_combinacao;
    document.getElementById("detalhe-resumo").textContent = modelo.resumo;
    document.getElementById("detalhe-publico").textContent = modelo.publico;
    document.getElementById("detalhe-acao").textContent = modelo.acao_principal;
    document.getElementById("detalhe-link").href =
      "https://github.com/DXPRO/sites-cinematograficos-com-ia/blob/main/" + modelo.arquivo;

    if (typeof dialogo.showModal === "function") {
      if (!dialogo.open) dialogo.showModal();
    } else {
      dialogo.setAttribute("open", "");
    }
    document.getElementById("fechar-detalhe").focus();
  }

  function fecharDetalhe() {
    if (typeof dialogo.close === "function" && dialogo.open) {
      dialogo.close();
    } else {
      dialogo.removeAttribute("open");
    }
  }

  function iniciarBusca() {
    if (buscaIniciada) return;
    buscaIniciada = true;
    preencherSelect(campoSegmento, valoresUnicos("segmento"));
    preencherSelect(campoEstrutura, valoresUnicos("estrutura"));
    atualizar(true);
  }

  function carregarDados() {
    if (buscaIniciada) return Promise.resolve();
    if (carregandoDados) return carregandoDados;
    carregandoDados = new Promise(function (resolve, reject) {
      var script = document.createElement("script");
      script.src = "dados.js";
      script.onload = function () {
        modelos = (window.CATALOGO_MODELOS || {}).modelos || [];
        resultadosAtuais = modelos.slice();
        iniciarBusca();
        resolve();
      };
      script.onerror = reject;
      document.head.appendChild(script);
    });
    return carregandoDados;
  }

  [campoTexto, campoSegmento, campoEstrutura, campoForca].forEach(function (campo) {
    campo.addEventListener("input", function () { carregarDados().then(function () { atualizar(true); }); });
    campo.addEventListener("change", function () { carregarDados().then(function () { atualizar(true); }); });
  });

  document.getElementById("filtros").addEventListener("submit", function (evento) {
    evento.preventDefault();
    carregarDados().then(function () { atualizar(true); });
  });

  botaoLimpar.addEventListener("click", function () {
    campoTexto.value = "";
    campoSegmento.value = "";
    campoEstrutura.value = "";
    campoForca.value = "";
    carregarDados().then(function () { atualizar(true); });
    campoTexto.focus();
  });

  botaoMais.addEventListener("click", function () {
    limiteAtual += 24;
    renderizar();
  });

  document.querySelectorAll("[data-estrutura]").forEach(function (botao) {
    botao.addEventListener("click", function () {
      campoTexto.value = "";
      campoSegmento.value = "";
      campoEstrutura.value = botao.getAttribute("data-estrutura");
      campoForca.value = "";
      carregarDados().then(function () { atualizar(true); });
      document.getElementById("buscar").scrollIntoView({ behavior: "smooth", block: "start" });
      campoEstrutura.focus({ preventScroll: true });
    });
  });

  document.querySelectorAll("[data-exemplo]").forEach(function (botao) {
    botao.addEventListener("click", function () {
      campoTexto.value = botao.getAttribute("data-exemplo");
      campoSegmento.value = "";
      campoEstrutura.value = "";
      campoForca.value = botao.getAttribute("data-forca") || "";
      carregarDados().then(function () { atualizar(true); });
      campoTexto.focus();
    });
  });

  document.querySelectorAll("[data-abrir-modelo]").forEach(function (botao) {
    botao.addEventListener("click", function () {
      var codigo = botao.getAttribute("data-abrir-modelo");
      carregarDados().then(function () {
        var modelo = modelos.filter(function (item) { return item.id === codigo; })[0];
        if (modelo) abrirDetalhe(modelo);
      });
    });
  });

  document.getElementById("fechar-detalhe").addEventListener("click", fecharDetalhe);
  dialogo.addEventListener("click", function (evento) {
    if (evento.target === dialogo) fecharDetalhe();
  });

  var secaoBusca = document.getElementById("buscar");
  if ("IntersectionObserver" in window && secaoBusca) {
    var observadorBusca = new IntersectionObserver(function (entradas) {
      if (entradas[0].isIntersecting) {
        carregarDados();
        observadorBusca.disconnect();
      }
    }, { rootMargin: "900px 0px" });
    observadorBusca.observe(secaoBusca);
  } else {
    carregarDados();
  }

  var cenas = Array.prototype.slice.call(document.querySelectorAll(".cena"));
  var codigo = document.getElementById("historia-codigo");
  var titulo = document.getElementById("historia-titulo");
  var texto = document.getElementById("historia-texto");
  var barra = document.getElementById("historia-barra");

  function ativarCena(cena) {
    cenas.forEach(function (item) {
      item.classList.toggle("ativa", item === cena);
    });
    codigo.textContent = cena.getAttribute("data-codigo");
    titulo.textContent = cena.getAttribute("data-titulo");
    texto.textContent = cena.getAttribute("data-texto");
    var indice = cenas.indexOf(cena);
    barra.style.width = ((indice + 1) / cenas.length * 100) + "%";
  }

  if ("IntersectionObserver" in window && cenas.length) {
    var observador = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (entrada.isIntersecting) ativarCena(entrada.target);
      });
    }, { rootMargin: "-38% 0px -42% 0px", threshold: 0.01 });
    cenas.forEach(function (cena) { observador.observe(cena); });
    ativarCena(cenas[0]);
  } else {
    cenas.forEach(function (cena) { cena.classList.add("ativa"); });
  }
})();
