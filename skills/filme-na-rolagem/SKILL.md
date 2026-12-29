---
name: filme-na-rolagem
description: Cria site em que a rolagem funciona como play, com filme, sequência de imagens ou cena desenhada avançando e voltando conforme a pessoa rola. Use para produto que se transforma, processo que precisa ser visto, história de marca e landing page cinematográfica com cenas.
---

# Filme na rolagem

A rolagem é a mão do visitante no controle. Rolou, a história anda. Voltou, a história volta. Se a cena anda sozinha, pula ou briga com o texto, o encanto acaba rápido.

Leia primeiro `../criar-site-cinematografico/SKILL.md` e a receita escolhida no catálogo. Esta skill cuida do mecanismo da cena.

## Roteiro antes de técnica

Escreva de 4 a 6 cenas, uma linha cada: o que a câmera vê, o que a página diz e o que a pessoa deve entender ali. A última cena carrega prova, oferta ou botão. Cena sem função sai, mesmo que seja bonita.

A abertura mostra o assunto mais reconhecível do negócio. Nada de começar com fundo abstrato e frase vaga enquanto o cliente tenta descobrir o que você vende.

## Um progresso manda em tudo

Use um único valor de progresso, de 0 a 1, calculado da rolagem e suavizado com cuidado. Filme, texto, legenda, barra de progresso e botão leem esse mesmo valor. É isso que faz voltar a rolagem funcionar de graça e evita cada elemento andando no seu relógio.

Palco fixo em tela cheia durante o filme e página normal depois dele costuma ser a estrutura mais segura. Texto curto, fora do centro do assunto, com fundo de leitura quando a imagem for movimentada.

## Filme sem travar

Não dependa de mudar o tempo do vídeo a cada evento de rolagem. Em muitos aparelhos isso engasga, atrasa e quebra a ilusão. Prefira sequência de imagens otimizada, quadros decodificados e desenhados em canvas, ou cena construída em código com transformações leves.

A primeira imagem aparece de imediato, como pôster e como fundo do palco. Vídeo ou sequência pesada carrega depois, sem tela preta. No celular, use enquadramento vertical e arquivo mais leve. Se a conexão falhar, a primeira imagem e o texto ainda contam a história.

Cada clipe precisa começar no quadro em que o anterior terminou quando houver ligação entre cenas. Corte escondido no meio do movimento quebra a sensação de filme contínuo.

## Texto no ritmo da cena

Texto entra quando a imagem já mostrou o assunto, fica tempo suficiente para ler e sai antes de competir com a próxima cena. Frase curta. Uma ideia por parada. Botão principal aparece quando a prova já foi mostrada e continua alcançável no fechamento.

Não coloque preço, condição importante ou botão só dentro do filme. Informação de decisão mora em HTML de verdade, legível por leitor de tela e buscador.

## Celular e menos movimento

Em 390 pixels de largura, confira assunto cortado, título quebrando palavra, legenda sobre rosto ou produto e botão escondido atrás de barra fixa. O enquadramento do celular pode ser outro recorte da mesma cena, desde que não mude a verdade do que está sendo mostrado.

Com menos movimento ligado, troque o filme por sequência de imagens paradas com texto completo. A história continua, o enjoo não.

## Confira como visitante

Role devagar do topo ao fim e volte. A cena precisa acompanhar nos dois sentidos, sem salto, sem texto atrasado e sem botão aparecendo na cena errada. Capture cada parada importante no computador e no celular. Console limpo e nenhum arquivo faltando fazem parte da entrega.


## Régua de qualidade obrigatória

Antes de dizer que está pronto, aplique a régua completa de `../../docs/regua-de-qualidade.md`. Resumo que não pode ser pulado:

- Responsividade olhada em capturas de 360, 390, 768 e 1280 pixels: sem rolagem horizontal, sem texto cortado, sem botão quebrado em duas linhas sem necessidade, sem botão escondido atrás de barra fixa e sem dois botões iguais competindo na mesma tela.
- Filme na rolagem contínuo, acompanhando o dedo do começo ao fim das cenas e voltando ao rolar para cima, testado cena por cena no celular. Seção longa demais, salto de cena ou cena em branco esperando imagem reprova.
- Contraste calculado sobre o fundo real de cada texto e de cada botão, incluindo botão secundário, botão fixo, selo, preço e nota de rodapé. Texto comum com pelo menos 4,5 para 1, mirando 5 para 1 ou mais em texto pequeno e sobre foto.
- PageSpeed e Lighthouse com meta de 100 em Performance, Acessibilidade, Boas práticas e SEO, no celular e no computador. Meça o endereço publicado quando existir, rode 3 vezes no celular e use a mediana. Leia as auditorias que falharam, corrija a causa e meça de novo.
- Só afirme 100 em tudo citando endereço e número de execuções. Se ficar em 99, entregue 99 com o motivo. Nunca arredonde nota na conversa.
- Entrega inclui capturas olhadas, notas medidas, pares de contraste principais e pendências. Conferência que não pôde ser feita é declarada, nunca omitida.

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
