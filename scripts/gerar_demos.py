#!/usr/bin/env python3
"""Gera as 16 demonstrações funcionais, uma para cada estrutura do catálogo.

As páginas são exemplos de estrutura e interação. Não são clientes reais,
não usam imagem externa e funcionam abrindo o arquivo no navegador.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMOS = ROOT / "demos"

BASE_CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--ink);line-height:1.55}
a{color:inherit}button,input,select{font:inherit}button{cursor:pointer}.wrap{width:min(1120px,calc(100% - 32px));margin-inline:auto}
.top{display:flex;justify-content:space-between;gap:16px;align-items:center;padding:20px 0}.brand{font-weight:800;letter-spacing:-.02em}.tag{font-size:.9rem;opacity:.78}
h1{font-size:clamp(2.4rem,7vw,5.8rem);line-height:.95;letter-spacing:-.055em;margin:.2em 0}.lead{font-size:clamp(1.05rem,2vw,1.35rem);max-width:42rem}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:12px 20px;border:0;border-radius:999px;background:var(--accent);color:var(--on-accent);font-weight:800;text-decoration:none}
.btn.secondary{background:transparent;color:var(--ink);border:1px solid color-mix(in srgb,var(--ink) 35%,transparent)}
.card{background:var(--surface);border:1px solid color-mix(in srgb,var(--ink) 14%,transparent);border-radius:24px;padding:24px;box-shadow:0 20px 50px rgb(0 0 0/.08)}
.note{font-size:.92rem;opacity:.78}.grid{display:grid;gap:18px}.grid.two{grid-template-columns:repeat(2,1fr)}.grid.three{grid-template-columns:repeat(3,1fr)}
:focus-visible{outline:3px solid var(--accent);outline-offset:3px}footer{padding:48px 0}.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:16px;background:var(--surface);padding:10px;z-index:10}
@media(max-width:760px){.grid.two,.grid.three{grid-template-columns:1fr}.top{align-items:flex-start;flex-direction:column}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important}}
"""


def page(slug: str, title: str, description: str, palette: tuple[str, str, str, str], css: str, body: str, script: str = "") -> dict:
    bg, surface, ink, accent = palette
    on_accent = "#ffffff" if accent not in {"#d7ff3f", "#facc15", "#f2a007"} else "#17130f"
    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Demonstração</title>
<meta name="description" content="{description}">
<style>:root{{--bg:{bg};--surface:{surface};--ink:{ink};--accent:{accent};--on-accent:{on_accent}}}{BASE_CSS}{css}</style>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="wrap top"><a class="brand" href="index.html">Sites Cinematográficos</a><span class="tag">Demonstração de estrutura, sem cliente fictício fingindo ser real</span></header>
<main id="conteudo" class="wrap">{body}</main>
<footer class="wrap"><p class="note">Exemplo funcional da estrutura {title}. Troque texto, mídia e dados pelos do negócio real antes de publicar. <a href="index.html">Voltar para todas as demonstrações</a>.</p></footer>
<script>{script}</script>
</body>
</html>
"""
    path = DEMOS / f"{slug}.html"
    path.write_text(html, encoding="utf-8")
    return {"slug": slug, "title": title, "description": description, "file": path.name}


def build() -> list[dict]:
    DEMOS.mkdir(parents=True, exist_ok=True)
    demos: list[dict] = []

    demos.append(page(
        "01-filme-na-rolagem", "Filme na rolagem", "A rolagem avança e volta as cenas de uma história curta.",
        ("#17130f", "#241c15", "#f7ead7", "#c98a3d"),
        ".film{height:340vh}.stage{position:sticky;top:0;height:100vh;display:grid;place-items:center;overflow:hidden}.scene{width:min(760px,92vw);aspect-ratio:16/10;border-radius:32px;background:radial-gradient(circle at var(--x,20%) 35%,#f4c47c,transparent 28%),linear-gradient(135deg,#3a2818,#120d09);display:grid;place-items:end start;padding:28px;transition:background .2s}.scene strong{font-size:clamp(1.6rem,4vw,3rem);line-height:1}.bar{height:6px;background:#ffffff2b;border-radius:99px;overflow:hidden;margin-top:18px}.bar i{display:block;height:100%;width:0;background:var(--accent)}",
        "<section class='film' id='film'><div class='stage'><div><p class='tag'>Role para avançar. Volte para desfazer.</p><div class='scene' id='scene'><strong id='sceneText'>A porta abre.</strong></div><div class='bar' aria-hidden='true'><i id='bar'></i></div><p id='sceneNote'>Cena 1 de 4: o visitante reconhece o lugar.</p></div></div></section><section class='card'><h2>Depois do filme, a página continua normal</h2><p>Prova, oferta e botão moram em texto de verdade, não escondidos dentro da cena.</p><a class='btn' href='index.html'>Ver outras estruturas</a></section>",
        "const scenes=[['A porta abre.','Cena 1 de 4: o visitante reconhece o lugar.',20],['O detalhe aparece.','Cena 2 de 4: cuidado vira prova visual.',45],['O trabalho acontece.','Cena 3 de 4: processo sem corte escondido.',70],['O convite entra.','Cena 4 de 4: botão depois da prova.',92]];const film=document.getElementById('film');function update(){const r=film.getBoundingClientRect();const total=film.offsetHeight-innerHeight;const p=Math.min(1,Math.max(0,-r.top/total));const i=Math.min(3,Math.floor(p*4));document.getElementById('sceneText').textContent=scenes[i][0];document.getElementById('sceneNote').textContent=scenes[i][1];document.getElementById('scene').style.setProperty('--x',scenes[i][2]+'%');document.getElementById('bar').style.width=(p*100)+'%'}addEventListener('scroll',update,{passive:true});update();",
    ))

    demos.append(page(
        "02-entrar-no-lugar", "Entrar no lugar", "Uma visita guiada por paradas, da rua até o ponto que vende o espaço.",
        ("#fbf3e7", "#ffffff", "#2f2118", "#8a5a33"),
        ".door{height:460px;border-radius:32px;background:linear-gradient(90deg,#6b4426 0 18%,#f7d9ae 18% 82%,#6b4426 82%);display:grid;place-items:center;text-align:center;padding:24px;transition:.35s}.door strong{font-size:clamp(2rem,6vw,4.5rem);line-height:.95}.controls{display:flex;gap:12px;flex-wrap:wrap;margin:18px 0}",
        "<h1>Entre. A casa é sua.</h1><p class='lead'>A visita começa fora, atravessa a porta e para onde a confiança nasce.</p><section class='door' id='door'><div><p id='stopLabel'>Parada 1 de 4</p><strong id='stopTitle'>A fachada</strong><p id='stopText'>Quem passa na rua reconhece o lugar.</p></div></section><div class='controls'><button class='btn secondary' id='prev'>Voltar</button><button class='btn' id='next'>Entrar mais um pouco</button></div>",
        "const stops=[['A fachada','Quem passa na rua reconhece o lugar.'],['A porta','A câmera atravessa sem corte brusco.'],['O ponto principal','Aqui o visitante entende o cuidado da casa.'],['O convite','Endereço real, horário real e botão para agir.']];let i=0;function show(){stopLabel.textContent='Parada '+(i+1)+' de 4';stopTitle.textContent=stops[i][0];stopText.textContent=stops[i][1];door.style.filter='brightness('+(1+i*.07)+')'}next.onclick=()=>{i=Math.min(3,i+1);show()};prev.onclick=()=>{i=Math.max(0,i-1);show()};show();",
    ))

    demos.append(page(
        "03-produto-que-se-abre", "Produto que se abre", "Camadas se separam com um controle simples e voltam a fechar.",
        ("#111111", "#1d1d1d", "#f7f2e7", "#c8a96a"),
        ".layers{height:430px;display:grid;place-items:center;perspective:900px}.layer{width:min(420px,80vw);height:72px;border-radius:20px;display:grid;place-items:center;font-weight:800;margin:-8px;transition:transform .25s}.l1{background:#f2d492;color:#241a0d}.l2{background:#c0392b}.l3{background:#f7ead7;color:#241a0d}.l4{background:#7a4a21}input[type=range]{width:100%;min-height:44px}",
        "<h1>Abra para entender.</h1><p class='lead'>Arraste e veja cada camada ganhar nome. Volte e o produto fecha de novo.</p><section class='card'><div class='layers' id='layers'><div class='layer l1'>Acabamento</div><div class='layer l2'>Recheio ou função principal</div><div class='layer l3'>Estrutura</div><div class='layer l4'>Base</div></div><label for='open'>Abrir o produto</label><input id='open' type='range' min='0' max='100' value='0'><p class='note'>Em produto real, cada camada precisa existir de verdade. Nada de peça inventada para enfeitar a cena.</p></section>",
        "const input=document.getElementById('open');const layers=[...document.querySelectorAll('.layer')];function update(){const v=input.value/100;layers.forEach((el,i)=>{el.style.transform='translateY('+((i-1.5)*v*54)+'px) rotateX('+(v*8)+'deg)'})}input.addEventListener('input',update);update();",
    ))

    demos.append(page(
        "04-produto-3d-giratorio", "Produto 3D giratório", "Arraste para girar o objeto e use botões para ângulos importantes.",
        ("#0f172a", "#16233d", "#f8fafc", "#38bdf8"),
        ".stage{height:480px;display:grid;place-items:center;perspective:1000px;touch-action:pan-y}.object{width:230px;height:320px;border-radius:42px;background:linear-gradient(145deg,#e0f2fe,#38bdf8 45%,#075985);display:grid;place-items:center;color:#082f49;font-weight:900;font-size:2rem;box-shadow:0 40px 80px rgb(0 0 0/.35);cursor:grab;user-select:none}.controls{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}",
        "<h1>Gire com a mão.</h1><p class='lead'>Arraste o objeto, toque nos ângulos e confira o detalhe antes de decidir.</p><section class='card'><div class='stage'><div class='object' id='object' tabindex='0' role='img' aria-label='Objeto de demonstração que gira com arraste ou setas do teclado'>OBJETO</div></div><div class='controls'><button class='btn secondary' data-angle='-35'>Lado esquerdo</button><button class='btn' data-angle='0'>Frente</button><button class='btn secondary' data-angle='35'>Lado direito</button></div><p class='note'>Sem WebGL ou com modelo ruim, foto boa e detalhe ampliável vencem o 3D forçado.</p></section>",
        "let angle=0,drag=false,start=0;const obj=document.getElementById('object');function draw(){obj.style.transform='rotateY('+angle+'deg) rotateX(4deg)'}obj.addEventListener('pointerdown',e=>{drag=true;start=e.clientX;obj.setPointerCapture(e.pointerId)});obj.addEventListener('pointermove',e=>{if(!drag)return;angle+=(e.clientX-start)*.45;start=e.clientX;draw()});obj.addEventListener('pointerup',()=>drag=false);obj.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')angle-=12;if(e.key==='ArrowRight')angle+=12;draw()});document.querySelectorAll('[data-angle]').forEach(b=>b.onclick=()=>{angle=+b.dataset.angle;draw()});draw();",
    ))

    demos.append(page(
        "05-primeira-tela-viva", "Primeira tela viva", "A primeira tela mostra o mundo do negócio, a promessa provada e o botão.",
        ("#120f1d", "#1d1830", "#fff4ed", "#ff5c39"),
        ".hero{min-height:78vh;display:grid;align-content:center;position:relative;overflow:hidden;border-radius:36px;padding:clamp(24px,6vw,72px);background:radial-gradient(circle at 78% 22%,#ffb199,transparent 24%),linear-gradient(135deg,#24143d,#120f1d 62%)}.orb{position:absolute;width:340px;height:340px;border-radius:50%;right:-70px;top:12%;background:conic-gradient(from 40deg,#ff5c39,#facc15,#7c3aed,#ff5c39);filter:blur(2px);opacity:.85;animation:spin 18s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}.hero>*{position:relative;z-index:1}",
        "<section class='hero'><div class='orb' aria-hidden='true'></div><p class='tag'>Primeira tela com assunto, prova curta e botão</p><h1>O cliente entende em segundos.</h1><p class='lead'>Movimento ambiente ajuda a olhar. Quem convence é a oferta clara com prova verdadeira do lado.</p><p><a class='btn' href='#prova'>Ver como funciona</a></p></section><section id='prova' class='grid three' style='margin-top:18px'><article class='card'><h2>Assunto claro</h2><p>A imagem mostra o mundo do negócio, não um fundo qualquer.</p></article><article class='card'><h2>Prova perto</h2><p>Avaliação, processo ou trabalho real aparece antes da dúvida crescer.</p></article><article class='card'><h2>Botão sem concorrência</h2><p>Uma ação principal, com nome que diz o que acontece.</p></article></section>",
    ))

    demos.append(page(
        "06-historia-em-capitulos", "História em capítulos", "Texto e imagem fixa contam uma história curta em capítulos.",
        ("#f7f5ef", "#ffffff", "#1c2430", "#1d4ed8"),
        ".chapters{display:grid;grid-template-columns:1fr 1fr;gap:28px}.visual{position:sticky;top:24px;height:70vh;border-radius:32px;display:grid;place-items:end start;padding:28px;color:white;background:linear-gradient(160deg,#1d4ed8,#0f172a);font-size:2rem;font-weight:850;line-height:1}.chapter{min-height:70vh;display:grid;align-content:center}.chapter p{font-size:1.15rem}@media(max-width:760px){.chapters{grid-template-columns:1fr}.visual{height:42vh;top:12px}.chapter{min-height:52vh}}",
        "<h1>Uma história curta, sem enrolação.</h1><div class='chapters'><div class='visual' id='visual'>O desejo</div><div><section class='chapter' data-visual='O desejo'><h2>1. O desejo</h2><p>A pessoa chega querendo resolver uma coisa concreta. A página nomeia esse desejo sem dramatizar.</p></section><section class='chapter' data-visual='O obstáculo'><h2>2. O obstáculo</h2><p>O medo aparece com respeito: preço, prazo, vergonha, dúvida ou falta de tempo.</p></section><section class='chapter' data-visual='O método'><h2>3. O método</h2><p>A empresa mostra como trabalha, com bastidor real e cuidado que dá para ver.</p></section><section class='chapter' data-visual='A prova'><h2>4. A prova</h2><p>Trabalho entregue, avaliação autorizada ou processo conferido sustentam o convite final.</p><a class='btn' href='index.html'>Voltar às estruturas</a></section></div></div>",
        "const visual=document.getElementById('visual');const obs=new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting)visual.textContent=e.target.dataset.visual})},{threshold:.55});document.querySelectorAll('.chapter').forEach(c=>obs.observe(c));",
    ))

    demos.append(page(
        "07-antes-e-depois", "Antes e depois", "Arraste a linha e compare a transformação no mesmo enquadramento.",
        ("#f2fbf8", "#ffffff", "#173a36", "#0d9488"),
        ".compare{position:relative;height:480px;border-radius:32px;overflow:hidden;background:linear-gradient(135deg,#9ca3af,#4b5563)}.after{position:absolute;inset:0;background:linear-gradient(135deg,#99f6e4,#0d9488);clip-path:inset(0 0 0 var(--pos,50%))}.label{position:absolute;top:20px;padding:8px 14px;border-radius:999px;background:#ffffffdd;font-weight:800}.before-label{left:20px}.after-label{right:20px}.line{position:absolute;top:0;bottom:0;left:var(--pos,50%);width:4px;background:white}input[type=range]{width:100%;min-height:44px}",
        "<h1>Veja a mudança.</h1><p class='lead'>Arraste a linha. Em trabalho real, antes e depois precisam do mesmo ângulo, da mesma luz e de autorização.</p><section class='card'><div class='compare' id='compare'><span class='label before-label'>Antes</span><div class='after'></div><span class='label after-label'>Depois</span><div class='line'></div></div><label for='pos'>Comparar antes e depois</label><input id='pos' type='range' min='0' max='100' value='50'><p class='note'>Esta demonstração usa cor para provar o controle. Foto de cliente só entra com autorização e sem truque de luz.</p></section>",
        "const input=document.getElementById('pos');const box=document.getElementById('compare');function update(){box.style.setProperty('--pos',input.value+'%')}input.addEventListener('input',update);update();",
    ))

    demos.append(page(
        "08-vitrine-viva", "Vitrine viva", "Categorias filtram itens e o detalhe aparece sem perder a pessoa.",
        ("#fff6e8", "#ffffff", "#2e1a12", "#c0392b"),
        ".filters{display:flex;gap:10px;flex-wrap:wrap;margin:20px 0}.filters button{min-height:44px;border-radius:999px;border:1px solid #0003;background:white;padding:8px 16px;font-weight:750}.filters button[aria-pressed=true]{background:var(--accent);color:white}.item{min-height:190px;display:grid;align-content:end;background:linear-gradient(160deg,#fff,#ffe3c2)}.item[hidden]{display:none}",
        "<h1>Escolha sem se perder.</h1><p class='lead'>Categoria clara, item com descrição curta e preço somente quando ele é real.</p><div class='filters' aria-label='Filtrar itens'><button aria-pressed='true' data-filter='todos'>Todos</button><button aria-pressed='false' data-filter='classicos'>Clássicos</button><button aria-pressed='false' data-filter='especiais'>Especiais</button><button aria-pressed='false' data-filter='doces'>Doces</button></div><section class='grid three' id='items'><article class='card item' data-cat='classicos'><h2>Item clássico</h2><p>Descrição curta e honesta do item.</p></article><article class='card item' data-cat='especiais'><h2>Item especial</h2><p>O diferencial aparece sem adjetivo vazio.</p></article><article class='card item' data-cat='doces'><h2>Item doce</h2><p>Foto real entra aqui quando existir.</p></article><article class='card item' data-cat='classicos'><h2>Outro clássico</h2><p>Disponibilidade precisa estar certa.</p></article><article class='card item' data-cat='especiais'><h2>Especial da casa</h2><p>Ingrediente e tamanho sem surpresa.</p></article><article class='card item' data-cat='doces'><h2>Doce do dia</h2><p>Item sem foto coerente entra sem foto.</p></article></section>",
        "document.querySelectorAll('[data-filter]').forEach(btn=>btn.onclick=()=>{document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed','false'));btn.setAttribute('aria-pressed','true');document.querySelectorAll('.item').forEach(item=>item.hidden=btn.dataset.filter!=='todos'&&item.dataset.cat!==btn.dataset.filter)});",
    ))

    demos.append(page(
        "09-tour-por-ambientes", "Tour por ambientes", "Mapa simples e imagem do ambiente atual trabalham juntos.",
        ("#f4f7f5", "#ffffff", "#17332d", "#2f6f62"),
        ".tour{display:grid;grid-template-columns:280px 1fr;gap:18px}.map{display:grid;gap:10px}.map button{min-height:52px;text-align:left;border-radius:16px;border:1px solid #0002;background:white;padding:12px 16px;font-weight:750}.map button[aria-current=true]{background:var(--accent);color:white}.room{min-height:460px;border-radius:32px;display:grid;place-items:end start;padding:28px;color:white;background:linear-gradient(150deg,#2f6f62,#17332d);transition:.3s}.room strong{font-size:clamp(2rem,5vw,4rem);line-height:1}@media(max-width:760px){.tour{grid-template-columns:1fr}}",
        "<h1>Conheça cada ambiente.</h1><p class='lead'>Toque em uma parada. O mapa, a imagem e o texto contam a mesma história.</p><section class='tour'><nav class='map' aria-label='Ambientes do tour'><button aria-current='true' data-room='Recepção|O primeiro cuidado aparece na chegada.'>Recepção</button><button aria-current='false' data-room='Sala principal|Estrutura real, sem foto de outro lugar.'>Sala principal</button><button aria-current='false' data-room='Detalhe de conforto|O pequeno cuidado que a pessoa lembra.'>Detalhe de conforto</button><button aria-current='false' data-room='Fechamento|Regra clara, contato real e botão para agir.'>Fechamento</button></nav><div class='room' id='room'><div><strong id='roomTitle'>Recepção</strong><p id='roomText'>O primeiro cuidado aparece na chegada.</p></div></div></section>",
        "document.querySelectorAll('[data-room]').forEach(btn=>btn.onclick=()=>{document.querySelectorAll('[data-room]').forEach(b=>b.setAttribute('aria-current','false'));btn.setAttribute('aria-current','true');const [title,text]=btn.dataset.room.split('|');roomTitle.textContent=title;roomText.textContent=text;room.style.filter='hue-rotate('+(Math.random()*18-9)+'deg)'});",
    ))

    demos.append(page(
        "10-prova-em-numeros", "Prova em números", "Número real ganha contexto, fonte e período ao lado.",
        ("#071827", "#0d2438", "#e0f2fe", "#facc15"),
        ".numbers{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.number{font-size:clamp(3rem,8vw,6rem);font-weight:900;letter-spacing:-.06em;line-height:1}@media(max-width:760px){.numbers{grid-template-columns:1fr}}",
        "<h1>Número bom tem fonte.</h1><p class='lead'>Esta demonstração usa valores de exemplo marcados como exemplo. Em página real, número sem período e sem fonte não entra.</p><section class='numbers'><article class='card'><div class='number' data-count='640'>0</div><p>receitas neste catálogo, contadas pelo validador.</p></article><article class='card'><div class='number' data-count='40'>0</div><p>segmentos combinados com as estruturas.</p></article><article class='card'><div class='number' data-count='16'>0</div><p>estruturas de página, cada uma com demonstração.</p></article></section><p class='note'>Fonte destes números: arquivos do próprio repositório. Período: versão atual do catálogo.</p>",
        "const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;document.querySelectorAll('[data-count]').forEach(el=>{const target=+el.dataset.count;if(reduced){el.textContent=target;return}let start;function tick(t){start??=t;const p=Math.min(1,(t-start)/1100);el.textContent=Math.round(target*p);if(p<1)requestAnimationFrame(tick)}requestAnimationFrame(tick)});",
    ))

    demos.append(page(
        "11-processo-passo-a-passo", "Processo passo a passo", "Etapas claras mostram o caminho inteiro antes da decisão.",
        ("#f5f8f7", "#ffffff", "#17332f", "#0f766e"),
        ".steps{display:grid;gap:14px;counter-reset:step}.step{display:grid;grid-template-columns:56px 1fr;gap:16px;align-items:start;text-align:left;width:100%;border:1px solid #0002;background:white;border-radius:22px;padding:20px}.step b{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:#e6f4f1}.step[aria-current=true]{border-color:var(--accent);box-shadow:0 16px 36px rgb(0 0 0/.08)}.step[aria-current=true] b{background:var(--accent);color:white}",
        "<h1>Sem surpresa no meio do caminho.</h1><p class='lead'>Toque em cada etapa e veja o que você faz, o que a empresa faz e onde a conferência acontece.</p><section class='steps'><button class='step' aria-current='true'><b>1</b><span><strong>Primeiro contato</strong><br>Você conta o problema. A empresa responde com o próximo passo e o que precisa saber.</span></button><button class='step' aria-current='false'><b>2</b><span><strong>Avaliação</strong><br>Nada é prometido antes de conferir o caso real.</span></button><button class='step' aria-current='false'><b>3</b><span><strong>Execução</strong><br>Responsável, prazo e cuidado aparecem sem letra miúda.</span></button><button class='step' aria-current='false'><b>4</b><span><strong>Conferência e entrega</strong><br>Erro é pego antes da entrega, com garantia ou suporte real.</span></button></section>",
        "document.querySelectorAll('.step').forEach(step=>step.onclick=()=>{document.querySelectorAll('.step').forEach(s=>s.setAttribute('aria-current','false'));step.setAttribute('aria-current','true')});",
    ))

    demos.append(page(
        "12-colecao-em-carrossel-3d", "Coleção em carrossel 3D", "Itens giram em prateleira curva e o centro abre a história.",
        ("#17121c", "#241a2e", "#f7eef3", "#c08497"),
        ".shelf{height:460px;display:grid;place-items:center;perspective:1100px;overflow:hidden}.ring{position:relative;width:220px;height:300px;transform-style:preserve-3d;transition:transform .55s}.item{position:absolute;inset:0;border-radius:26px;display:grid;place-items:end start;padding:22px;font-weight:850;background:linear-gradient(160deg,#f7eef3,#c08497);color:#2b1622;backface-visibility:hidden}.controls{display:flex;gap:12px;justify-content:center}",
        "<h1>Gire a coleção.</h1><p class='lead'>O item do centro ganha nome, história e botão. Os outros continuam visíveis para comparar.</p><section class='card'><div class='shelf'><div class='ring' id='ring'></div></div><div class='controls'><button class='btn secondary' id='prev'>Anterior</button><button class='btn' id='next'>Próximo</button></div><p class='note' id='caption'>Item 1 de 6: capa forte, detalhe curto e ação clara.</p></section>",
        "const names=['Coleção um','Coleção dois','Coleção três','Coleção quatro','Coleção cinco','Coleção seis'];const ring=document.getElementById('ring');names.forEach((name,i)=>{const el=document.createElement('div');el.className='item';el.textContent=name;el.style.transform='rotateY('+(i*60)+'deg) translateZ(330px)';ring.appendChild(el)});let index=0;function show(){ring.style.transform='rotateY('+(-index*60)+'deg)';caption.textContent='Item '+(index+1)+' de 6: '+names[index]+', com detalhe e ação no item escolhido.'}next.onclick=()=>{index=(index+1)%6;show()};prev.onclick=()=>{index=(index+5)%6;show()};show();",
    ))

    demos.append(page(
        "13-configurador-visual", "Configurador visual", "Escolhas atualizam a prévia e o resumo na hora.",
        ("#f6f7fb", "#ffffff", "#172554", "#2563eb"),
        ".config{display:grid;grid-template-columns:1.1fr .9fr;gap:18px}.preview{min-height:440px;border-radius:32px;display:grid;place-items:center;background:var(--preview,#dbeafe);transition:.3s}.product{width:210px;height:280px;border-radius:38px;background:var(--product,#2563eb);display:grid;place-items:center;color:white;font-weight:900;transform:scale(var(--scale,1));transition:.3s}.options{display:grid;gap:18px}.choice{display:flex;gap:10px;flex-wrap:wrap}.choice button{min-height:44px;border-radius:999px;border:1px solid #0003;background:white;padding:8px 16px;font-weight:750}.choice button[aria-pressed=true]{background:var(--accent);color:white}@media(max-width:760px){.config{grid-template-columns:1fr}}",
        "<h1>Monte e veja na hora.</h1><p class='lead'>Escolha cor e tamanho. O resumo acompanha sem código interno e sem preço inventado.</p><section class='config'><div class='preview' id='preview'><div class='product' id='product'>PRODUTO</div></div><div class='card options'><div><h2>Cor</h2><div class='choice' data-group='cor'><button aria-pressed='true' data-value='Azul' data-color='#2563eb'>Azul</button><button aria-pressed='false' data-value='Verde' data-color='#0f766e'>Verde</button><button aria-pressed='false' data-value='Vinho' data-color='#9f1239'>Vinho</button></div></div><div><h2>Tamanho</h2><div class='choice' data-group='tamanho'><button aria-pressed='false' data-value='Pequeno' data-scale='.82'>Pequeno</button><button aria-pressed='true' data-value='Médio' data-scale='1'>Médio</button><button aria-pressed='false' data-value='Grande' data-scale='1.16'>Grande</button></div></div><p id='summary'><strong>Resumo:</strong> cor Azul, tamanho Médio.</p><button class='btn' type='button'>Enviar esta configuração</button><p class='note'>Preço calculado só entra quando a tabela real permite conta verdadeira.</p></div></section>",
        "const state={cor:'Azul',tamanho:'Médio'};function summary(){document.getElementById('summary').innerHTML='<strong>Resumo:</strong> cor '+state.cor+', tamanho '+state.tamanho+'.'}document.querySelectorAll('.choice').forEach(group=>{group.querySelectorAll('button').forEach(btn=>btn.onclick=()=>{group.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed','false'));btn.setAttribute('aria-pressed','true');state[group.dataset.group]=btn.dataset.value;if(btn.dataset.color)product.style.background=btn.dataset.color;if(btn.dataset.scale)product.style.setProperty('--scale',btn.dataset.scale);summary()})});",
    ))

    demos.append(page(
        "14-mapa-e-rota", "Mapa e rota", "A rota é desenhada até o lugar, com referências e botão de ação.",
        ("#eef8f5", "#ffffff", "#12333d", "#0e7490"),
        ".map{border-radius:32px;background:linear-gradient(135deg,#dff3ec,#e0f2fe);padding:24px}.route{fill:none;stroke:var(--accent);stroke-width:7;stroke-linecap:round;stroke-dasharray:900;stroke-dashoffset:900;transition:stroke-dashoffset 1.4s ease}.map.drawn .route{stroke-dashoffset:0}.point{fill:white;stroke:var(--accent);stroke-width:5}.controls{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}",
        "<h1>Chegar sem se perder.</h1><p class='lead'>A rota aparece, as referências ajudam e o botão leva para o aplicativo de mapas com endereço real.</p><section class='map' id='map'><svg viewBox='0 0 900 420' role='img' aria-label='Mapa esquemático de demonstração com rota até o destino'><path class='route' d='M70 340 C230 300 250 150 420 190 S690 90 820 110'/><circle class='point' cx='70' cy='340' r='18'/><circle class='point' cx='420' cy='190' r='18'/><circle class='point' cx='820' cy='110' r='24'/><text x='45' y='385' font-weight='800'>Você</text><text x='365' y='150' font-weight='800'>Referência real</text><text x='760' y='70' font-weight='800'>Destino</text></svg><div class='controls'><button class='btn' id='draw'>Desenhar a rota</button><button class='btn secondary' type='button'>Abrir no aplicativo de mapas</button></div><p class='note'>Distância, tempo e estacionamento só entram com dado real. Mapa esquemático precisa se apresentar como esquemático.</p></section>",
        "draw.onclick=()=>map.classList.toggle('drawn');setTimeout(()=>map.classList.add('drawn'),350);",
    ))

    demos.append(page(
        "15-revista-editorial", "Revista editorial", "Capa, texto com ritmo, bastidor e convite final em grade editorial.",
        ("#fbf7f0", "#ffffff", "#3b2d20", "#b08d57"),
        ".cover{min-height:76vh;display:grid;align-content:end;border-radius:36px;padding:clamp(24px,6vw,72px);color:white;background:linear-gradient(180deg,transparent,#241a12),radial-gradient(circle at 75% 20%,#e7c58a,transparent 28%),linear-gradient(135deg,#8a6a45,#3b2d20)}.columns{display:grid;grid-template-columns:1.2fr .8fr;gap:28px;margin-top:28px}.quote{font-size:clamp(1.6rem,4vw,3rem);line-height:1.05;letter-spacing:-.04em}@media(max-width:760px){.columns{grid-template-columns:1fr}}",
        "<section class='cover'><p>Matéria de capa</p><h1>O trabalho por dentro.</h1><p class='lead'>História, bastidor e prova com ritmo de revista boa, sem texto genérico ocupando espaço.</p></section><section class='columns'><article><h2>Um ponto de vista, não um slogan</h2><p>A página editorial funciona quando a marca tem algo para dizer. O texto conta como o trabalho é feito, o que ele recusa fazer e onde o cuidado aparece. Serviço entra como capítulo, não como lista fria.</p><p>Foto editorial real, retrato autorizado e detalhe do processo sustentam a leitura. Banco de imagem genérico enfraquece justamente o modelo que depende de verdade.</p></article><aside class='card'><p class='quote'>Detalhe pequeno, feito todo dia, vira reputação.</p><p class='note'>Citação de demonstração. Em página real, citação precisa de autor e autorização quando envolver cliente.</p><a class='btn' href='index.html'>Ver outras estruturas</a></aside></section>",
    ))

    demos.append(page(
        "16-pagina-direta-de-vendas", "Página direta de vendas", "Oferta, prova, condição, perguntas e formulário curto sem rodeio.",
        ("#fff7ed", "#ffffff", "#2a120b", "#dc2626"),
        ".offer{display:grid;grid-template-columns:1.1fr .9fr;gap:22px;align-items:center}.price{font-size:clamp(2.4rem,6vw,4.5rem);font-weight:900;letter-spacing:-.05em;line-height:1}form{display:grid;gap:14px}label{font-weight:750}input{width:100%;min-height:50px;border:1px solid #0003;border-radius:14px;padding:12px 14px}details{border-top:1px solid #0002;padding:16px 0}summary{font-weight:850;cursor:pointer}@media(max-width:760px){.offer{grid-template-columns:1fr}}",
        "<section class='offer'><div><p class='tag'>Oferta de demonstração, sem preço real de cliente</p><h1>Decida sem caçar informação.</h1><p class='lead'>O que é, para quem é, qual é a prova, qual é a condição e onde clica. Tudo antes do formulário.</p><ul><li>Benefício ligado a prova, não a adjetivo solto.</li><li>Taxa, prazo e limite antes do pedido.</li><li>Botão com o mesmo nome do começo ao fim.</li></ul></div><div class='card'><p class='note'>Exemplo de apresentação de preço</p><div class='price'>R$ 99</div><p>Valor fictício desta demonstração. Em página real, preço, parcela, taxa e garantia precisam ser verdadeiros.</p><form id='form' novalidate><div><label for='name'>Seu nome</label><input id='name' name='name' autocomplete='name' required></div><div><label for='phone'>WhatsApp</label><input id='phone' name='phone' autocomplete='tel' inputmode='tel' required></div><button class='btn' type='submit'>Quero começar</button><p class='note' id='feedback' role='status'>Formulário de prévia: ele não envia dados nesta demonstração.</p></form></div></section><section class='card' style='margin-top:22px'><h2>Perguntas que removem o medo final</h2><details><summary>Como funciona?</summary><p>Em três passos simples, com o que você faz e o que a empresa faz em cada um.</p></details><details><summary>Existe taxa escondida?</summary><p>Se existir taxa real, ela aparece antes do formulário. Nesta demonstração, nenhum valor é cobrança de verdade.</p></details><details><summary>E se eu me arrepender?</summary><p>Regra de troca, cancelamento ou garantia real entra aqui, sem letra miúda.</p></details></section>",
        "form.addEventListener('submit',e=>{e.preventDefault();if(!name.value.trim()||!phone.value.trim()){feedback.textContent='Preencha nome e WhatsApp para continuar. Nada foi enviado.';return}feedback.textContent='Prévia conferida. Em página real, este ponto confirma o recebimento de verdade.'});",
    ))

    cards = "\n".join(
        f"<article class='card'><p class='tag'>Estrutura {index:02d}</p><h2>{demo['title']}</h2><p>{demo['description']}</p><a class='btn secondary' href='{demo['file']}'>Abrir demonstração</a></article>"
        for index, demo in enumerate(demos, start=1)
    )
    index_body = f"""
<h1>16 estruturas para abrir e testar.</h1>
<p class='lead'>Cada demonstração prova uma estrutura e uma interação. Elas não fingem ser clientes reais e funcionam sem internet, sem biblioteca externa e sem imagem remota.</p>
<section class='grid three'>{cards}</section>
<section class='card' style='margin-top:22px'><h2>Como usar</h2><p>Abra no computador e no celular. Role, toque, use o teclado e ligue menos movimento no aparelho. Depois escolha a receita completa no catálogo de 640 modelos e troque texto, mídia e dados pelos do negócio real.</p></section>
"""
    page(
        "index", "Demonstrações das 16 estruturas", "Índice das demonstrações funcionais das 16 estruturas do catálogo.",
        ("#f7f5ef", "#ffffff", "#1c2430", "#1d4ed8"), "", index_body,
    )
    return demos


if __name__ == "__main__":
    built = build()
    print(f"Geradas {len(built)} demonstrações e o índice em {DEMOS}")
