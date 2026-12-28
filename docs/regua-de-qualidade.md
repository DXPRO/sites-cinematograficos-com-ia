# Régua de qualidade antes de dizer pronto

Site bonito no computador e quebrado no celular não está pronto. Site rápido sem contraste também não. Esta régua é obrigatória para qualquer site construído com as skills deste repositório.

O agente só pode dizer que o site está pronto depois de medir, olhar e corrigir. Se alguma conferência não puder ser feita, ele diz qual foi, por que não foi feita e o que falta. Silêncio não vira aprovação.

## 1. Responsividade de verdade

Confira e olhe capturas nestas larguras, no mínimo:

- 360 pixels, celular pequeno.
- 390 pixels, celular comum.
- 768 pixels, tablet ou celular grande deitado.
- 1280 pixels, computador.

Em cada largura, confira primeira tela, topo, menu, botões, cada cena importante, serviços ou produtos, formulário e rodapé. Reprova se houver:

- rolagem horizontal;
- texto cortado, sobreposto ou apertado contra a borda;
- botão que quebra em duas linhas sem necessidade, muda de tamanho ao rolar ou fica escondido atrás de barra fixa;
- dois botões iguais competindo na mesma tela, como topo e botão fixo dizendo a mesma coisa ao mesmo tempo;
- imagem esticada, rosto cortado no ponto errado ou assunto principal fora do quadro;
- título gigante empurrando o botão para fora da primeira tela sem motivo;
- alvo de toque menor que 44 por 44 pixels ou botões vizinhos colados.

Botão de topo no celular usa nome curto quando o nome inteiro não cabe em uma linha. O nome completo pode continuar no botão principal da página. Marca, menu e botão precisam caber sem espremer uns aos outros.

## 2. Movimento que acompanha o dedo

Filme na rolagem precisa passar conforme a pessoa rola, do começo ao fim das cenas, e voltar quando ela rola para cima. Reprova se travar, saltar de cena, ficar preso numa foto só ou exigir rolagem longa demais para acontecer alguma coisa.

- A mistura entre cenas é contínua, ligada ao progresso da rolagem, não um corte seco a cada trecho.
- No celular, a seção do filme tem orçamento de altura: em geral 260 a 320 por cento da altura da tela para 4 cenas. Mais que isso cansa o dedo e parece travamento.
- A próxima cena carrega antes de entrar. Cena em branco esperando imagem reprova.
- Animação só com transformação e opacidade, atualizada com `requestAnimationFrame`, sem recalcular layout a cada evento de rolagem.
- Teste rolando de verdade no celular, para baixo e para cima, cena por cena, e olhe as capturas do meio da transição, não só das cenas paradas.
- Com menos movimento ligado, as cenas viram conteúdo parado e completo, sem prender a pessoa numa seção longa.

## 3. Contraste de cada botão e de cada texto

Contraste se calcula sobre o fundo real onde o texto aparece, não sobre a cor imaginada no projeto.

- Texto comum: pelo menos 4,5 para 1. Para texto pequeno, miúdo ou sobre foto, mire 5 para 1 ou mais.
- Texto grande e título: pelo menos 3 para 1, mirando acima disso.
- Botão principal, botão secundário, botão fixo, selo, rótulo, preço, nota de rodapé e texto de formulário entram na conta. Nenhum fica de fora por ser detalhe.
- Texto sobre foto precisa de véu, fundo sólido ou sombra suficiente para o contraste não depender da sorte da imagem. Se a foto trocar, o texto continua legível.
- Opacidade em texto pequeno costuma derrubar o contraste. Prefira cor sólida calculada.
- Cor da marca que não passa no texto pode ficar em área grande, borda ou detalhe. O texto muda de tom dentro da mesma família.
- Estado de foco, hover, selecionado e desabilitado também precisa ser visível sem depender só de cor.
- Número aprovado não basta se o botão parece sujo na tela. Tom médio terroso com texto preto, por exemplo, pode passar na conta e continuar sem força sobre foto. Olhe a captura no celular: botão principal precisa saltar da tela sem apertar o olho. Na dúvida, use par de extremos da paleta, como fundo claro com texto escuro ou fundo escuro com texto claro, e deixe a cor da marca para detalhe, borda e área grande. Sobre fundo escuro ou foto, botão branco puro com texto escuro é a escolha segura: salta da tela e não depende do tom da imagem.

Registre os pares principais com a razão calculada quando entregar. Exemplo de registro: texto escuro sobre botão dourado, 6,9 para 1, aprovado.

## 4. PageSpeed e Lighthouse: meta 100 em tudo

A meta é 100 em Performance, Acessibilidade, Boas práticas e SEO, no celular e no computador.

Como medir sem se enganar:

1. Meça o endereço publicado quando ele existir. Medição local ajuda a corrigir, mas não substitui o publicado, porque hospedagem, cache, compressão e rede mudam o resultado.
2. Rode 3 vezes no celular e use a mediana. Uma execução isolada pode oscilar por ruído do ambiente, principalmente em tempo de bloqueio.
3. Rode também no computador.
4. Leia as auditorias que falharam, não só a nota. Corrija a causa, publique de novo e meça outra vez.
5. Só afirme 100 em tudo citando quantas execuções foram feitas e em qual endereço. Se a mediana ficar em 99 por ruído comprovado, diga isso com os números, sem arredondar para 100 na conversa.

O que costuma derrubar a nota e precisa nascer certo:

- Imagem da primeira tela no tamanho da tela, em WebP ou AVIF, com `srcset`, `sizes`, largura e altura no HTML e prioridade alta só para ela.
- Imagem fora da primeira tela com carregamento tardio e espaço reservado. Cena de filme na rolagem que ainda está longe não pode competir com a primeira tela.
- Nada de imagem gigante servida para celular. Variante de 720 e 960 pixels resolve a maioria dos casos.
- CSS e JavaScript minificados na publicação, sem biblioteca externa sem problema real para resolver.
- Fonte do sistema ou fonte própria com carregamento que não bloqueie o título. Nada de tela esperando fonte.
- Sem recurso externo desnecessário: rastreador, fonte remota, mapa incorporado e vídeo de terceiro entram só com decisão consciente e medição depois.
- HTML semântico, um título principal, ordem de títulos sem pulo, texto alternativo útil, nome acessível igual ao texto visível do botão.
- Compressão de texto e cache de arquivos estáticos conferidos na hospedagem.
- Console sem erro, nenhum arquivo faltando, nenhum link quebrado.

## 5. Conferência final antes da entrega

Antes de dizer pronto, o agente entrega junto:

- capturas olhadas de celular e computador;
- notas de celular e computador, com número de execuções e endereço medido;
- pares de contraste principais com a razão calculada;
- o que foi corrigido depois da primeira medição;
- o que continua pendente, como dado real, foto real ou conferência em aparelho físico.

Se a nota não chegou a 100, a entrega diz a nota real e o motivo. Prometer 100 sem medir é o mesmo defeito que este repositório nasceu para combater, só que com outro número.
