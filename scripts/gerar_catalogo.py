#!/usr/bin/env python3
"""Gera as 640 receitas do catálogo a partir de dados/catalogo-base.json.

A conta é pública e conferível: 40 segmentos x 16 estruturas = 640 arquivos.
Cada arquivo é uma receita completa de modelo, com roteiro, direção visual,
mídia, celular, acessibilidade, prompt pronto e checklist de aceite.
Não são 640 sites prontos nem 640 desenhos feitos à mão.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "dados" / "catalogo-base.json"
MODELS_DIR = ROOT / "modelos"

SIGNATURES = [
    ("moldura fina e muito respiro", "título alinhado à esquerda", "botão principal no canto inferior da primeira tela"),
    ("imagem sangrando até a borda", "título sobre área limpa da foto", "botão principal logo abaixo da prova curta"),
    ("grade assimétrica com um bloco dominante", "texto em coluna estreita", "botão principal repetido ao fim de cada bloco de decisão"),
    ("cartões com cantos bem marcados", "título centralizado só na abertura", "botão principal em barra inferior no celular"),
    ("faixas horizontais que mudam de ritmo", "rótulos curtos como sinalização", "botão principal depois da primeira prova"),
    ("coluna lateral fixa no computador", "conteúdo principal largo e calmo", "botão principal visível na coluna e no fechamento"),
    ("recorte orgânico na mídia principal", "título grande com quebra manual", "botão principal encostado na mídia, sem cobrir o assunto"),
    ("fundo texturizado com véu de leitura", "blocos alternando alinhamento", "botão principal em cor de ação única em toda a página"),
]

HEADLINES = [
    "Veja de perto antes de decidir",
    "O cuidado aparece nos detalhes",
    "Entre, conheça e escolha sem pressa",
    "Feito para quem quer acertar na primeira vez",
    "A experiência começa antes da visita",
    "Clareza para decidir, beleza para lembrar",
    "Do primeiro olhar ao próximo passo",
    "Conheça o trabalho por dentro",
]


PRACTICE_NOTES = [
    "Na prática, o que segura esta página não é o efeito. É {detail1} aparecendo na hora certa, com {place1} reconhecível para quem já conhece o lugar ou o produto.",
    "Se eu tivesse que escolher um detalhe para caprichar, seria {detail2}. É o tipo de coisa pequena que faz a pessoa acreditar no resto.",
    "Comece pelo básico bem feito: {place2} com luz decente, texto curto e botão fácil de achar. O movimento entra depois, para guiar o olho, não para esconder falta de conteúdo.",
    "Este modelo funciona melhor quando a página parece feita para um negócio só. Troque foto genérica por {detail3} e o visitante percebe a diferença sem ninguém precisar explicar.",
    "Não tente mostrar tudo de uma vez. Mostre {heroi}, prove uma coisa de cada vez e deixe o botão fazer o trabalho dele no fim.",
    "A cena pode ser bonita, mas quem decide é a confiança. Por isso {proof_short} precisa aparecer perto da oferta, não escondido no rodapé.",
]

MOTION_NOTES = [
    "Movimento bom explica, guia ou responde ao toque. Se ele só enfeita, corte. Página cansativa no celular perde cliente antes de mostrar a oferta.",
    "Escolha um momento para a pessoa lembrar e deixe o resto quieto. Efeito em toda seção vira ruído, pesa no aparelho e denuncia modelo pronto.",
    "A regra aqui é simples: a mão do visitante manda. Rolou, avançou. Voltou, a cena volta junto. Nada disputando atenção com preço, prova e botão.",
    "Animação não conserta texto fraco. Primeiro a pessoa entende o que você vende. Depois o movimento ajuda ela a continuar olhando.",
]

MEDIA_NOTES = [
    "Se o negócio ainda não tem mídia boa, não trave o projeto e não finja que tem. Comece com foto real bem iluminada, tipografia forte e cor bem usada. Junto da entrega, deixe uma lista curta de fotos e vídeos para produzir, com enquadramento, duração e onde cada arquivo entra.",
    "Falta de vídeo não é desculpa para imagem inventada. Uma foto verdadeira, bem tirada no celular, costuma passar mais confiança que cena bonita de outro negócio.",
    "Quando a mídia ideal não existir, entregue a versão honesta primeiro e anote o que falta produzir. O dono do negócio precisa saber exatamente o que fotografar, não receber um pedido vago de mais conteúdo.",
    "Não use imagem errada para preencher buraco. Item sem foto coerente entra sem foto, com texto claro. Buraco honesto é melhor que vitrine mentindo.",
]

CONTRAST_NOTES = [
    "Confira o contraste de cada texto sobre o fundo onde ele realmente aparece. Texto comum precisa de pelo menos 4,5 para 1. Se a cor da marca não passar no texto, use um tom mais escuro ou mais claro da mesma família e mantenha a cor original em área grande ou no botão, conferindo também o texto do botão.",
    "Cor bonita que ninguém lê não serve. Teste título, texto comum e botão sobre o fundo real da página. O mínimo para texto comum é 4,5 para 1.",
    "Antes de fechar a paleta, olhe a página no celular com brilho comum, fora do ambiente escuro do escritório. Se precisar apertar o olho para ler, o contraste ainda não está bom.",
    "A paleta é ponto de partida, não camisa de força. Ajuste o tom até o texto passar em 4,5 para 1 e preserve a identidade da marca nas áreas grandes.",
]


STRONG = {
    "filme-na-rolagem": "all",
    "entrar-no-lugar": {"barbearia","salao-de-beleza","clinica-odontologica","clinica-de-estetica","academia","estudio-de-pilates","restaurante","cafeteria","padaria","hotel-e-pousada","imobiliaria","arquitetura-e-interiores","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","pet-shop-e-veterinaria","oficina-mecanica","loja-de-veiculos","escola-e-cursos","advocacia","contabilidade","consultoria-empresarial","agencia-de-marketing","fotografo-e-videomaker","evento-e-casamento","turismo-e-passeios","construtora","limpeza-e-manutencao"},
    "produto-que-se-abre": {"restaurante","pizzaria","hamburgueria","cafeteria","padaria","confeitaria","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","pet-shop-e-veterinaria","loja-de-veiculos","software-saas","aplicativo-mobile","energia-solar","delivery-e-lanchonete","produto-fisico-premium"},
    "produto-3d-giratorio": {"imobiliaria","arquitetura-e-interiores","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","loja-de-veiculos","software-saas","aplicativo-mobile","construtora","energia-solar","produto-fisico-premium"},
    "hero-vivo": "all",
    "historia-em-capitulos": "all",
    "antes-e-depois": {"salao-de-beleza","clinica-odontologica","clinica-de-estetica","academia","estudio-de-pilates","arquitetura-e-interiores","loja-de-moda","pet-shop-e-veterinaria","oficina-mecanica","agencia-de-marketing","fotografo-e-videomaker","construtora","energia-solar","limpeza-e-manutencao"},
    "vitrine-viva": {"restaurante","pizzaria","hamburgueria","cafeteria","padaria","confeitaria","hotel-e-pousada","imobiliaria","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","pet-shop-e-veterinaria","loja-de-veiculos","escola-e-cursos","software-saas","aplicativo-mobile","fotografo-e-videomaker","musico-e-banda","evento-e-casamento","turismo-e-passeios","delivery-e-lanchonete","produto-fisico-premium"},
    "tour-por-ambientes": {"barbearia","salao-de-beleza","clinica-odontologica","clinica-de-estetica","academia","estudio-de-pilates","restaurante","cafeteria","padaria","hotel-e-pousada","imobiliaria","arquitetura-e-interiores","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","pet-shop-e-veterinaria","oficina-mecanica","loja-de-veiculos","escola-e-cursos","advocacia","contabilidade","consultoria-empresarial","agencia-de-marketing","fotografo-e-videomaker","evento-e-casamento","turismo-e-passeios","construtora","limpeza-e-manutencao"},
    "prova-em-numeros": {"clinica-odontologica","clinica-de-estetica","academia","hotel-e-pousada","imobiliaria","oficina-mecanica","loja-de-veiculos","escola-e-cursos","advocacia","contabilidade","consultoria-empresarial","agencia-de-marketing","software-saas","aplicativo-mobile","turismo-e-passeios","construtora","energia-solar"},
    "processo-passo-a-passo": "all",
    "colecao-em-carrossel-3d": {"restaurante","pizzaria","hamburgueria","cafeteria","padaria","confeitaria","imobiliaria","arquitetura-e-interiores","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","pet-shop-e-veterinaria","loja-de-veiculos","agencia-de-marketing","fotografo-e-videomaker","musico-e-banda","evento-e-casamento","turismo-e-passeios","delivery-e-lanchonete","produto-fisico-premium","portfolio-pessoal"},
    "configurador-visual": {"pizzaria","hamburgueria","confeitaria","hotel-e-pousada","imobiliaria","arquitetura-e-interiores","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","loja-de-veiculos","escola-e-cursos","agencia-de-marketing","software-saas","aplicativo-mobile","evento-e-casamento","turismo-e-passeios","construtora","energia-solar","delivery-e-lanchonete","produto-fisico-premium"},
    "mapa-e-rota": {"barbearia","salao-de-beleza","clinica-odontologica","clinica-de-estetica","academia","estudio-de-pilates","restaurante","pizzaria","hamburgueria","cafeteria","padaria","confeitaria","hotel-e-pousada","imobiliaria","loja-de-moda","loja-de-calcados","joalheria","otica","perfumaria-e-cosmeticos","pet-shop-e-veterinaria","oficina-mecanica","loja-de-veiculos","escola-e-cursos","advocacia","contabilidade","fotografo-e-videomaker","evento-e-casamento","turismo-e-passeios","construtora","limpeza-e-manutencao","delivery-e-lanchonete"},
    "revista-editorial": "all",
    "pagina-direta-de-vendas": "all",
}

EXPERIMENTAL = {
    "entrar-no-lugar": {"software-saas","aplicativo-mobile","produto-fisico-premium","portfolio-pessoal"},
    "produto-que-se-abre": {"advocacia","contabilidade","consultoria-empresarial","escola-e-cursos","agencia-de-marketing","fotografo-e-videomaker","musico-e-banda","evento-e-casamento","turismo-e-passeios","limpeza-e-manutencao","portfolio-pessoal"},
    "produto-3d-giratorio": {"advocacia","contabilidade","consultoria-empresarial","escola-e-cursos","evento-e-casamento","turismo-e-passeios","limpeza-e-manutencao"},
    "antes-e-depois": {"advocacia","contabilidade","consultoria-empresarial","escola-e-cursos","software-saas","aplicativo-mobile","musico-e-banda","evento-e-casamento","turismo-e-passeios"},
    "vitrine-viva": {"advocacia","contabilidade","consultoria-empresarial","construtora","energia-solar","limpeza-e-manutencao"},
    "tour-por-ambientes": {"pizzaria","hamburgueria","confeitaria","software-saas","aplicativo-mobile","musico-e-banda","energia-solar","delivery-e-lanchonete","produto-fisico-premium","portfolio-pessoal"},
    "colecao-em-carrossel-3d": {"clinica-odontologica","clinica-de-estetica","escola-e-cursos","advocacia","contabilidade","consultoria-empresarial","construtora","energia-solar","limpeza-e-manutencao"},
    "configurador-visual": {"clinica-odontologica","clinica-de-estetica","advocacia","fotografo-e-videomaker","musico-e-banda","limpeza-e-manutencao","portfolio-pessoal"},
    "mapa-e-rota": {"consultoria-empresarial","agencia-de-marketing","software-saas","aplicativo-mobile","musico-e-banda","produto-fisico-premium","portfolio-pessoal"},
}


def fit_for(segment: dict, structure: dict) -> tuple[str, str]:
    strong = STRONG.get(structure["slug"], set())
    if strong == "all" or segment["slug"] in strong:
        return "forte", "A estrutura combina naturalmente com este segmento. Comece por ela quando o objetivo da página for o mesmo descrito aqui."
    if segment["slug"] in EXPERIMENTAL.get(structure["slug"], set()):
        return "experimental", "A combinação é possível, mas exige tradução cuidadosa: transforme itens, ambientes ou camadas em serviços, etapas, provas ou objetos reais deste segmento. Se a tradução ficar forçada, escolha uma combinação forte em vez de enfeitar a página."
    return "possível", "A combinação funciona quando a mídia e a prova reais sustentam a cena. Confira o roteiro antes de construir e troque de estrutura se o visitante precisar de decisão mais rápida."



def fill(text: str, segment: dict) -> str:
    values = {
        "heroi": segment["heroi"],
        "ambiente1": segment["ambientes"][0],
        "ambiente2": segment["ambientes"][1],
        "ambiente3": segment["ambientes"][2],
        "ambiente4": segment["ambientes"][3],
        "publico": segment["publico"],
        "desejo": segment["desejo"],
        "oferta": segment["oferta"],
        "acao": segment["acao"],
        "prova": segment["prova"],
        "nome": segment["nome"],
    }
    result = text
    for key, value in values.items():
        result = result.replace("{" + key + "}", value)
    return result


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def model_markdown(segment: dict, structure: dict, segment_index: int, structure_index: int, fonts: list[dict]) -> tuple[str, dict]:
    model_id = f"{segment['codigo']}-{structure_index + 1:02d}"
    filename = f"{model_id}-{segment['slug']}-{structure['slug']}.md"
    font = fonts[(segment_index * 3 + structure_index) % len(fonts)]
    signature = SIGNATURES[(segment_index + structure_index * 2) % len(SIGNATURES)]
    headline = HEADLINES[(segment_index + structure_index) % len(HEADLINES)]
    scenes = []
    for scene in structure["cenas"]:
        filled = fill(scene, segment)
        scenes.append(filled[:1].upper() + filled[1:])
    palette = segment["paleta"]
    fit, fit_note = fit_for(segment, structure)
    practice = PRACTICE_NOTES[(segment_index + structure_index) % len(PRACTICE_NOTES)].format(
        detail1=segment["detalhes"][0],
        detail2=segment["detalhes"][1],
        detail3=segment["detalhes"][2],
        place1=segment["ambientes"][0],
        place2=segment["ambientes"][1],
        heroi=segment["heroi"],
        proof_short=segment["prova"],
    )
    motion_note = MOTION_NOTES[(segment_index * 2 + structure_index) % len(MOTION_NOTES)]
    media_note = MEDIA_NOTES[(segment_index + structure_index * 3) % len(MEDIA_NOTES)]
    contrast_note = CONTRAST_NOTES[(segment_index * 3 + structure_index) % len(CONTRAST_NOTES)]

    sections = "\n".join(
        f"{index}. **{section}.** " + [
            f"Mostre {segment['heroi']} e deixe claro, em uma frase, que a oferta é {segment['oferta']}.",
            f"Conecte a cena ao desejo real de {segment['publico']}: {segment['desejo']}.",
            f"Traga a prova sem enfeite: {segment['prova']}.",
            f"Explique condição, limite e próximo passo em linguagem simples. {segment['cuidado']}",
            f"Feche com um único botão chamado \"{segment['acao']}\" e um canal real de contato.",
        ][index - 1]
        for index, section in enumerate(structure["secoes"], start=1)
    )
    scene_lines = "\n".join(f"{index}. {scene}" for index, scene in enumerate(scenes, start=1))
    detail_lines = "\n".join(f"- {detail}" for detail in segment["detalhes"])
    place_lines = "\n".join(f"- {place}" for place in segment["ambientes"])

    prompt = f"""Crie um site completo para [NOME REAL DO NEGÓCIO], do segmento {segment['nome'].lower()}, usando o modelo {model_id}: {structure['nome']}.

Público: {segment['publico']}.
Desejo principal: {segment['desejo']}.
Oferta real: {segment['oferta']}.
Ação principal: {segment['acao']}.
Prova permitida: {segment['prova']}.
Assunto visual principal: {segment['heroi']}.
Força da combinação: {fit}. {fit_note}

Estrutura obrigatória, nesta ordem:
{chr(10).join(f"{i}. {name}" for i, name in enumerate(structure['secoes'], start=1))}

Roteiro visual:
{chr(10).join(f"{i}. {scene}" for i, scene in enumerate(scenes, start=1))}

Composição: {structure['composicao']} Assinatura visual deste modelo: {signature[0]}, {signature[1]}, {signature[2]}.
Movimento: {structure['movimento']}
Interação: {structure['interacao']}
Mídia: {structure['midia']}
Celular: {structure['celular']}
Técnica: {structure['tecnica']}

Direção visual inicial: fundo {palette['fundo']}, cor de destaque {palette['destaque']}, texto {palette['texto']}. Confira o contraste e ajuste o tom sem trocar a identidade. Tipografia sugerida: {font['titulo']} nos títulos e {font['texto']} no texto. Se a marca já tiver fonte e cor próprias, use as da marca.

Texto: escreva em português simples, com frases curtas. Título de partida: "{headline}". Adapte ao nome e à oferta reais. Não use elogio vazio no lugar de prova.

Regras que não podem ser quebradas:
1. Não invente preço, prazo, endereço, horário, avaliação, cliente, prêmio, garantia nem resultado.
2. Dado que eu não fornecer entra como [PREENCHER: nome do dado] e aparece numa lista final de pendências.
3. Foto de cliente, aluno, paciente ou obra só entra com autorização e representando o trabalho real.
4. O botão principal precisa levar a um destino real. Formulário que não envia nada deve dizer que é prévia.
5. A página precisa funcionar no celular, com teclado, com leitor de tela e com a preferência de menos movimento ligada.
6. Sem mídia boa, entregue versão forte com tipografia, cor e foto real disponível. Não invente endereço de imagem nem vídeo.
7. Antes de entregar, aplique a régua de qualidade completa: capturas olhadas em 360, 390, 768 e 1280 pixels, sem rolagem horizontal, sem botão quebrado ou escondido e sem dois botões iguais competindo na mesma tela.
8. Calcule o contraste de cada texto e de cada botão sobre o fundo real, incluindo botão secundário, botão fixo, selo, preço e nota de rodapé. Texto comum com pelo menos 4,5 para 1.
9. Rode testadores persona usando o site como gente de verdade: apressada em 360 pixels com fonte em 200 por cento, pessoa mais velha, teclado e leitor de tela, conexão lenta com movimento reduzido e quem volta e recarrega. Objetivo sem roteiro decorado, capturas numeradas, defeito reproduzido antes de corrigir e defeito confirmado virando teste no checklist.
10. Antes de construir em projeto existente, inspecione produto, tecnologia e conferências atuais e preserve o que funciona. Registre decisão, qualidade e publicação em documento próprio. Entregue prova em três níveis: arquivo presente, configuração completa e integração testada no publicado. Só o terceiro autoriza dizer pronto.
11. Meça PageSpeed ou Lighthouse com meta de 100 em Performance, Acessibilidade, Boas práticas e SEO, no celular e no computador. No celular, rode 3 vezes e use a mediana. Corrija as auditorias que falharem e meça de novo. Só afirme 100 em tudo citando endereço e número de execuções. Se ficar abaixo, entregue a nota real com o motivo.

Entregue o site funcionando, a lista do que foi inventado como texto de exemplo e a lista do que eu preciso fornecer para publicar."""

    content = f"""---
id: {yaml_string(model_id)}
segmento: {yaml_string(segment['nome'])}
estrutura: {yaml_string(structure['nome'])}
publico: {yaml_string(segment['publico'])}
acao_principal: {yaml_string(segment['acao'])}
forca_da_combinacao: {yaml_string(fit)}
---

# {model_id}: {segment['nome']}: {structure['nome']}

{structure['resumo']}

## Para quem este modelo serve

- **Segmento:** {segment['nome']}
- **Público:** {segment['publico']}
- **Desejo que a página precisa despertar:** {segment['desejo']}
- **Oferta que a página apresenta:** {segment['oferta']}
- **Ação principal:** {segment['acao']}
- **Prova que sustenta a página:** {segment['prova']}

**Use quando:** {structure['quando_usar']}

**Evite quando:** {structure['quando_evitar']}

**Força desta combinação: {fit}.** {fit_note}

{practice}

## Roteiro em cinco cenas

{scene_lines}

## Estrutura da página

{sections}

## Direção visual

- **Assunto principal:** {segment['heroi']}
- **Composição:** {structure['composicao']}
- **Assinatura deste modelo:** {signature[0]}, {signature[1]}, {signature[2]}.
- **Paleta de partida:** fundo `{palette['fundo']}`, destaque `{palette['destaque']}`, texto `{palette['texto']}`.
- **Tipografia de partida:** {font['titulo']} nos títulos e {font['texto']} no texto. Marca com identidade própria manda mais que esta sugestão.
- **Título de partida:** "{headline}". Troque pelo nome, pela oferta e pela prova reais antes de publicar.

{contrast_note}

### Ambientes e assuntos para fotografar ou filmar

{place_lines}

### Detalhes que dão verdade à página

{detail_lines}

## Movimento e interação

{structure['movimento']}

{structure['interacao']}

{motion_note}

## Mídia necessária

{structure['midia']}

{media_note}

## Celular, acessibilidade e velocidade

{structure['celular']}

- Título, preço, condição e botão precisam ser lidos sem zoom em uma tela de 390 pixels de largura.
- Alvo de toque com pelo menos 44 por 44 pixels e espaço entre botões vizinhos.
- Foco de teclado visível, ordem de leitura igual à ordem visual e texto alternativo que descreve a função da imagem.
- Com menos movimento ligado no aparelho, a história continua completa sem filme, parallax ou contagem animada.
- A primeira tela mostra fundo, título e imagem inicial antes de qualquer vídeo ou 3D terminar de carregar.
- Imagem fora da primeira tela carrega depois. Vídeo de fundo não pode bloquear botão, texto nem rolagem.
- Topo, marca e botão cabem em uma linha no celular. Se o nome inteiro do botão não couber, o topo usa nome curto e o botão principal da página mantém o nome completo.
- Botão fixo não duplica o botão do topo na mesma tela. Ele aparece quando o botão principal saiu de vista e some perto do formulário.

## Régua de qualidade antes de dizer pronto

- Responsividade olhada em capturas de 360, 390, 768 e 1280 pixels, incluindo primeira tela, topo, cenas, serviços ou produtos, formulário e rodapé.
- Filme na rolagem contínuo, acompanhando o dedo do começo ao fim das cenas e voltando ao rolar para cima, testado cena por cena no celular. Seção longa demais, salto de cena ou cena em branco esperando imagem reprova.
- Contraste calculado de cada texto e de cada botão sobre o fundo real. Texto comum com pelo menos 4,5 para 1, mirando 5 para 1 ou mais em texto pequeno e sobre foto.
- PageSpeed ou Lighthouse com meta de 100 em Performance, Acessibilidade, Boas práticas e SEO, no celular e no computador, medindo o endereço publicado quando ele existir.
- No celular, 3 execuções e mediana. Auditoria que falhar vira correção e nova medição, não nota arredondada na conversa.
- Imagem da primeira tela em WebP ou AVIF, com variantes para celular e computador, largura e altura no HTML e prioridade alta só para ela. O resto carrega depois.
- Entrega com capturas olhadas, notas medidas com endereço e número de execuções, pares de contraste principais e pendências declaradas.
- Fundação e evidência: projeto existente inspecionado e preservado, um componente adotado por vez, decisão registrada em documento próprio e prova em três níveis, arquivo presente, configuração completa e integração testada no publicado. Método em docs/fundacao-e-evidencia.md.
- Testadores persona rodados com objetivo real: apressada em 360 pixels com fonte em 200 por cento, pessoa mais velha, teclado e leitor de tela, conexão lenta com movimento reduzido, outro idioma quando prometido e quem volta, recarrega e gira o celular. Achado reproduzido antes de corrigir e defeito confirmado virando teste repetível no checklist. Método em docs/testadores-persona.md.

## Nota técnica para quem for construir

{structure['tecnica']}

Em projeto existente, construa dentro da tecnologia e das convenções que já estão lá. Sem projeto, um `index.html` completo com CSS e JavaScript no próprio arquivo e mídia em pasta `assets` resolve a maioria dos casos. Biblioteca externa entra com versão fixada e somente quando resolve um problema real da cena.

## Cuidado com a promessa

{segment['cuidado']}

## Prompt completo para colar na sua IA

Troque os trechos entre colchetes pelos dados reais do negócio. Se ainda não tiver um dado, mantenha o marcador e peça a lista de pendências no fim.

```text
{prompt}
```

## Checklist de aceite

- [ ] O nome, a oferta e a ação principal são reais e aparecem sem rodeio.
- [ ] Nenhum preço, prazo, avaliação, cliente, garantia ou resultado foi inventado.
- [ ] A primeira tela funciona antes do vídeo, do 3D ou da fonte terminar de carregar.
- [ ] A rolagem avança e volta sem salto, e o botão principal continua alcançável.
- [ ] No celular, não há rolagem lateral, texto cortado nem botão escondido atrás de barra fixa.
- [ ] Com menos movimento ligado, todo o conteúdo continua acessível.
- [ ] Teclado alcança links, botões, filtros e controles na ordem visual.
- [ ] Contraste conferido no texto comum, no texto grande e no botão.
- [ ] Formulário envia de verdade ou se apresenta claramente como prévia.
- [ ] Capturas de 360, 390, 768 e 1280 pixels foram olhadas antes da entrega.
- [ ] Nenhum botão quebra em duas linhas sem necessidade, fica escondido ou duplica outro botão igual na mesma tela.
- [ ] PageSpeed ou Lighthouse medido no celular e no computador, com meta de 100 em Performance, Acessibilidade, Boas práticas e SEO.
- [ ] Nota abaixo de 100 foi entregue com o número real, a auditoria que falhou e a correção feita ou pendente.
- [ ] Integração testada no endereço publicado, com decisão registrada e pendência nomeada. Arquivo presente não conta como pronto.
- [ ] Testadores persona cumpriram o objetivo principal ou o defeito achado foi reproduzido, corrigido e virou teste neste checklist.
- [ ] A lista de dados e mídias pendentes foi entregue junto com o site.
"""

    record = {
        "id": model_id,
        "arquivo": f"modelos/{filename}",
        "segmento": segment["nome"],
        "segmento_slug": segment["slug"],
        "estrutura": structure["nome"],
        "estrutura_slug": structure["slug"],
        "publico": segment["publico"],
        "acao_principal": segment["acao"],
        "resumo": structure["resumo"],
        "forca_da_combinacao": fit,
    }
    return content, record


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    segments = data["segmentos"]
    structures = data["estruturas"]
    fonts = data["pares_de_fontes"]
    if len(segments) != 40 or len(structures) != 16:
        raise SystemExit(f"Base fora do contrato: {len(segments)} segmentos e {len(structures)} estruturas.")

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    for old in MODELS_DIR.glob("*.md"):
        old.unlink()

    records: list[dict] = []
    for segment_index, segment in enumerate(segments):
        for structure_index, structure in enumerate(structures):
            content, record = model_markdown(segment, structure, segment_index, structure_index, fonts)
            path = ROOT / record["arquivo"]
            path.write_text(content, encoding="utf-8")
            records.append(record)

    catalog = {
        "versao": data["versao"],
        "conta": "40 segmentos x 16 estruturas = 640 receitas de modelos",
        "total": len(records),
        "modelos": records,
    }
    (MODELS_DIR / "catalogo.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (MODELS_DIR / "catalogo.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    lines = [
        "# Índice dos 640 modelos",
        "",
        "Conta aberta: 40 segmentos x 16 estruturas = 640 receitas completas.",
        "Cada receita traz roteiro, estrutura, direção visual, mídia, celular, acessibilidade, prompt pronto e checklist de aceite.",
        "Não são 640 sites prontos nem 640 desenhos feitos à mão. A transparência faz parte da promessa.",
        "",
        "Para buscar pelo terminal, rode `python3 scripts/modelos.py buscar barbearia` na raiz do repositório.",
        "",
    ]
    for segment in segments:
        lines.append(f"## {segment['nome']}")
        lines.append("")
        for record in records:
            if record["segmento_slug"] == segment["slug"]:
                filename = Path(record["arquivo"]).name
                lines.append(f"- [{record['id']}: {record['estrutura']}]({filename})")
        lines.append("")
    (MODELS_DIR / "INDICE.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Geradas {len(records)} receitas em {MODELS_DIR}")


if __name__ == "__main__":
    main()
