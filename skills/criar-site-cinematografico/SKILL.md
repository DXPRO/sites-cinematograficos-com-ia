---
name: criar-site-cinematografico
description: Cria site cinematográfico, landing page, página de produto, tour de lugar físico ou página de vendas em português, escolhendo uma receita forte do catálogo de 640 modelos deste repositório. Use quando a pessoa pedir site bonito, imersivo, animado, com rolagem que conta história, entrada no lugar, produto 3D ou página que vende sem inventar dado.
---

# Criar site cinematográfico

Site bonito que mente não serve. Site bonito que ninguém entende também não. O trabalho aqui é juntar cena forte, texto claro e prova verdadeira, nessa ordem de importância quando houver conflito.

## Comece pelo negócio, não pelo efeito

Descubra ou deduza com cuidado: o que o negócio vende, para quem vende, qual é a ação principal e qual prova real existe. Pergunte só o que você não pode inventar: nome real, cidade ou área atendida, preço quando a página for de venda, canal de contato e se existem fotos ou vídeos próprios.

Nunca invente preço, prazo, endereço, horário, avaliação, cliente, prêmio, garantia, estoque ou resultado. Dado faltante entra como `[PREENCHER: nome do dado]` e aparece na lista final de pendências.

## Escolha uma receita do catálogo

O catálogo fica em `../../modelos/catalogo.json`, com índice legível em `../../modelos/INDICE.md`. A conta é 40 segmentos x 16 estruturas = 640 receitas. Cada receita marca a força da combinação: forte, possível ou experimental.

Escolha nesta ordem:

1. Segmento igual ou mais perto pelo jeito de vender.
2. Estrutura que combina com a decisão do cliente.
3. Combinação forte sempre que existir uma adequada.
4. Possível só com mídia e prova que sustentem a cena.
5. Experimental só quando a tradução para o segmento ficar natural e você explicar o risco em uma frase.

Diga qual modelo escolheu e por quê, em uma frase curta. Exemplo de tom: escolhi BAR-02 porque a barbearia vende ambiente e confiança antes do agendamento. Não transforme a escolha em palestra.

Leia a receita completa antes de construir. Ela traz roteiro, estrutura, direção visual, mídia, celular, acessibilidade, prompt e checklist. Se o pedido da pessoa conflitar com a receita, o pedido real e a verdade dos dados vencem.

## Skills especialistas

Quando a estrutura escolhida for uma destas, leia também a skill especialista:

- Filme na rolagem: `../filme-na-rolagem/SKILL.md`
- Entrar no lugar: `../entrar-no-lugar/SKILL.md`
- Produto 3D giratório ou produto que se abre: `../produto-3d/SKILL.md`
- Página direta de vendas: `../pagina-que-vende/SKILL.md`

As outras estruturas seguem a receita do catálogo e as regras desta skill.

## Plano curto antes do código

Escreva o plano em poucas linhas: primeira tela, cenas ou seções, prova, oferta, botão e mídia que falta. Se a pessoa puder responder, mostre o plano antes de construir. É o momento mais barato para corrigir direção.

Direção visual precisa nascer do assunto. Barbearia pede couro, madeira, espelho e luz quente no rosto. Pizzaria pede forno, farinha, queijo puxando e mesa cheia. Software pede tela real do produto, não desenho genérico de foguete. Se a página puder servir para qualquer empresa trocando só o nome, volte e refaça a direção.

Gaste a ousadia em um lugar. Um momento memorável, o resto quieto e bem feito. Efeito em toda seção cansa, pesa no celular e denuncia página gerada por modelo.

## Construa no contexto real

Em projeto existente, construa dentro da tecnologia, das convenções e dos componentes que já estão lá. Sem projeto, entregue um `index.html` completo, com CSS e JavaScript no arquivo e mídia em `assets/`, salvo pedido diferente.

Regras de construção:

- Fundo, título e imagem inicial aparecem antes de vídeo, 3D ou fonte terminar de carregar. Nada de tela preta esperando efeito.
- HTML semântico, título real da página, texto alternativo útil e foco de teclado visível.
- Contraste de texto comum de pelo menos 4,5 para 1 sobre o fundo real.
- Alvo de toque de pelo menos 44 por 44 pixels.
- Sem rolagem horizontal em 360 e 390 pixels de largura. Topo, marca e botão cabem em uma linha no celular, com nome curto no botão quando o nome inteiro não couber.
- Com menos movimento ligado, conteúdo, prova, preço e botão continuam acessíveis.
- Imagem fora da primeira tela carrega depois, com espaço reservado para o layout não pular.
- Biblioteca externa só com versão fixada e problema real para resolver. Sem biblioteca, a página ainda precisa funcionar no conteúdo principal.
- Nunca invente endereço de imagem, vídeo, fonte ou integração. Sem mídia boa, use foto real disponível, tipografia e cor, e entregue a lista do que produzir.

Texto em português simples. Título promete só o que a página prova. Botão diz o que acontece e mantém o mesmo nome para a mesma ação. Preço, taxa, prazo, garantia e limite entram antes do formulário, sem letra miúda.

## Mídia com verdade

Prefira nesta ordem: mídia real do negócio, mídia produzida para o negócio com autorização, ilustração claramente ilustrativa, página forte sem foto. Nunca use imagem de outro negócio como se fosse o lugar, o produto ou o cliente da pessoa.

Foto de cliente, aluno, paciente, obra ou antes e depois só entra com autorização e representando o trabalho real. Antes e depois pede mesmo ângulo e mesma luz. Item sem foto coerente entra sem foto, nunca com imagem errada.

## Confira olhando, não relatando

Sirva a página localmente quando ela usar vídeo, módulo ou arquivo externo. Tire captura de computador e celular e olhe as capturas. Confira primeira tela, cada cena importante, rolagem para baixo e para cima, toque, teclado, contraste, links, formulário, console do navegador e arquivos faltando.

Corrija primeiro o que bloqueia: mídia quebrada, texto cortado, botão escondido, rolagem lateral, contraste ruim e destino errado. Depois melhore os dois pontos mais fracos do visual e capture de novo.

Se você não conseguir capturar ou abrir a página, diga isso com todas as letras. Não declare conferência visual que não aconteceu.


## Régua de qualidade obrigatória

Antes de dizer que está pronto, aplique a régua completa de `../../docs/regua-de-qualidade.md`. Resumo que não pode ser pulado:

- Responsividade olhada em capturas de 360, 390, 768 e 1280 pixels: sem rolagem horizontal, sem texto cortado, sem botão quebrado em duas linhas sem necessidade, sem botão escondido atrás de barra fixa e sem dois botões iguais competindo na mesma tela.
- Filme na rolagem contínuo, acompanhando o dedo do começo ao fim das cenas e voltando ao rolar para cima, testado cena por cena no celular. Seção longa demais, salto de cena ou cena em branco esperando imagem reprova.
- Contraste calculado sobre o fundo real de cada texto e de cada botão, incluindo botão secundário, botão fixo, selo, preço e nota de rodapé. Texto comum com pelo menos 4,5 para 1, mirando 5 para 1 ou mais em texto pequeno e sobre foto.
- PageSpeed e Lighthouse com meta de 100 em Performance, Acessibilidade, Boas práticas e SEO, no celular e no computador. Meça o endereço publicado quando existir, rode 3 vezes no celular e use a mediana. Leia as auditorias que falharam, corrija a causa e meça de novo.
- Só afirme 100 em tudo citando endereço e número de execuções. Se ficar em 99, entregue 99 com o motivo. Nunca arredonde nota na conversa.
- Entrega inclui capturas olhadas, notas medidas, pares de contraste principais e pendências. Conferência que não pôde ser feita é declarada, nunca omitida.

## Entrega

Entregue o site funcionando, como abrir ou onde ele entrou no projeto, captura final de computador e celular, notas medidas de PageSpeed ou Lighthouse com endereço e número de execuções, pares de contraste principais, modelo escolhido e o que foi adaptado. Liste separadamente texto de exemplo, dado pendente e mídia que precisa ser produzida.

Formulário que não envia nada se apresenta como prévia. Botão sem destino real não pode fingir agendamento, compra ou reserva concluída.

## Testadores persona antes de dizer pronto

Além da régua, rode personas usando o site como gente de verdade, conceito adaptado dos testadores com agentes em celulares. Método completo em `docs/testadores-persona.md`.

- Mínimo: apressada em 360 pixels com fonte em 200 por cento, pessoa mais velha com toque impreciso, teclado e leitor de tela, conexão lenta com movimento reduzido, outro idioma quando o site promete e quem volta, recarrega e gira o celular.
- Dê objetivo, não roteiro decorado. Cada persona explora sozinha e relata onde travou, com capturas numeradas e gravidade: bloqueia, atrapalha, polimento.
- Achado não é verdade automática: reproduza antes de corrigir.
- Defeito confirmado vira teste no checklist de aceite, repetível, para não voltar na próxima versão.
- Persona não substitui teste determinístico de pagamento, login e dado íntegro. Ponha teto de personas e tempo antes de começar.

## Fundação e evidência

Método completo em `docs/fundacao-e-evidencia.md`, conceito adaptado de kits de trabalho com agentes, com texto próprio e sem copiar código de terceiros.

- Projeto existente se inspeciona antes: produto, tecnologia, instruções e conferências atuais. Preserve o que funciona e adote um componente por vez.
- Caminho da entrega: entender, desenhar, planejar quando o tamanho pede, construir, verificar e revisar. Um escritor por arquivo, revisor somente leitura.
- Decisão, qualidade e publicação têm documento próprio e atualizado na mesma entrega. Conhecimento precisa sobreviver à sessão.
- Prova em três níveis, sem misturar: arquivo presente, configuração completa e integração testada no publicado. Só o terceiro autoriza dizer pronto.
- Revisão olha a mudança exata, de preferência por quem não construiu. Pendência e risco restante ficam escritos, sem maquiagem.
