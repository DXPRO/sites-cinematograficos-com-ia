---
name: produto-3d
description: Cria página com produto 3D giratório, produto que se abre em camadas, configurador visual ou cena interativa de objeto no navegador. Use para produto premium, equipamento, embalagem, peça, veículo, imóvel em miniatura e qualquer objeto que precise ser inspecionado antes da compra.
---

# Produto 3D

3D bom coloca um objeto grande no centro, com luz boa, respondendo à mão do visitante. 3D ruim coloca uma forma girando atrás de texto e chama isso de inovação. Se o modelo ficar pior que uma foto boa, use foto boa.

Leia primeiro `../criar-site-cinematografico/SKILL.md` e a receita escolhida no catálogo.

## Um objeto, grande e bem iluminado

O objeto principal ocupa metade da tela ou mais na abertura. Fundo com cor ou brilho que recorte a silhueta. Luz de ambiente, uma luz principal forte e um contorno colorido discreto costumam resolver mais que detalhe de modelagem.

Título, preço, condição e botão são HTML de verdade ao redor da cena. Texto desenhado dentro do 3D só quando o efeito exigir, mantendo o mesmo conteúdo acessível fora da cena.

## De onde vem o objeto

Use nesta ordem: modelo real do produto fornecido pelo dono, objeto simples construído em código quando a forma permite, sequência de fotos em volta do produto, foto forte com detalhe ampliável. Garrafa, lata, caixa, cartão, estojo e anel costumam funcionar em código. Rosto, comida complexa e produto com textura crítica pedem foto ou modelo de verdade.

Nunca entregue uma massa aproximada chamando de produto. Cor, material, medida, fecho, rótulo e acessório precisam bater com o que chega na caixa do cliente.

## Interação que ensina

Arrastar gira. Pinçar ou rolar com controle claro aproxima. Botões levam a ângulos importantes. Pontos de detalhe abrem explicação curta sem sair da cena. Variação real muda cor, tamanho ou acabamento e atualiza o resumo da escolha.

No celular, o dedo sobre o objeto gira o objeto, mas a página ainda precisa rolar. Deixe área clara fora do objeto ou botão de continuar. Página presa dentro do 3D perde cliente.

Um único valor suavizado deve mandar em giro, câmera, luz e texto quando a cena for guiada por rolagem. Voltar a rolagem precisa desfazer o caminho sem salto.

## Desempenho e reserva

A primeira tela mostra pôster, título e botão antes do 3D carregar. Reduza nitidez e efeito em aparelho fraco. Pause a cena fora da tela e quando a aba estiver escondida. Sem WebGL, com erro de contexto gráfico ou com menos movimento ligado, mostre fotos e o mesmo conteúdo de decisão.

Informe o peso total do que a página baixa. Modelo bonito que demora a abrir no celular comum não está pronto para vender.

## Confira pelo pior ângulo

Capture abertura, giro, detalhe, variação e fechamento no computador e no celular. Olhe o objeto pelo ângulo menos favorável: buraco, face preta, brilho estourado, texto cortado e peça flutuando reprovam a cena. Toque, teclado e leitor de tela precisam alcançar detalhe, variação e botão.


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
