# Sites Cinematográficos com IA

Criei este repositório porque cansei de ver número grande na divulgação e arquivo de menos no repositório.

Aqui a promessa é simples de conferir: **640 receitas completas de modelos de site**, em português, com 5 skills para agentes de IA, 16 demonstrações que abrem no navegador, guias para quem não programa e um validador que conta tudo de novo.

A conta é esta:

| Conta | Resultado |
| --- | ---: |
| 40 segmentos de negócio | 40 |
| 16 estruturas de página | 16 |
| 40 x 16 | **640 receitas** |
| Combinações fortes | 462 |
| Combinações possíveis | 108 |
| Combinações experimentais | 70 |

Cada receita traz roteiro em cinco cenas, estrutura da página, direção visual, mídia necessária, cuidados com celular e acessibilidade, prompt completo para colar na IA e checklist de aceite. Não é só um nome bonito numa lista.

Quer ver funcionando antes de baixar qualquer coisa? A [demonstração pública](https://2base64.org/sites-cinematograficos/) tem busca real sobre os 640 modelos, com filtro por segmento, estrutura e força da combinação. E a [Casa Navalha](https://2base64.org/modelo-barbearia/) mostra um modelo único aplicado até o fim: barbearia fictícia com entrar no lugar, filme na rolagem, serviços e agendamento em prévia.

## Sendo direto sobre o que tem aqui

Isto é um catálogo de **receitas de modelos**. Você escolhe o segmento e a estrutura, pega o prompt completo e pede para sua IA construir o site com os dados reais do negócio.

Não são 640 sites prontos. Também não são 640 desenhos feitos à mão, e eu não vou fingir que são. O que existe são 640 arquivos completos na pasta [modelos](modelos/INDICE.md), um para cada combinação, e qualquer pessoa pode contar.

Nem toda combinação tem a mesma força, e isso também está marcado. Pizzaria com vitrine viva é combinação forte. Advocacia com carrossel 3D é experimental, porque exige traduzir a ideia com cuidado para não virar enfeite. Prefiro mostrar essa diferença a vender o catálogo como se tudo servisse para tudo.

## Comece em 3 minutos, sem programar

1. Abra o [índice dos 640 modelos](modelos/INDICE.md).
2. Encontre o seu segmento, como barbearia, pizzaria, hotel ou software.
3. Escolha uma estrutura marcada como forte no arquivo do modelo.
4. Copie a parte chamada **Prompt completo para colar na sua IA**.
5. Troque o nome do negócio e confira os dados reais antes de enviar.
6. Peça captura de computador e celular antes de aceitar o site.

Guia completo em linguagem simples: [Comece aqui](COMECE-AQUI.md).

## Instale no Claude Code

```text
/plugin marketplace add DXPRO/sites-cinematograficos-com-ia
/plugin install sites-cinematograficos-com-ia@sites-cinematograficos
```

Depois peça, por exemplo:

```text
Crie um site de entrar no lugar para minha barbearia. Use o catálogo, escolha uma combinação forte e não invente preço, horário nem avaliação.
```

## Use com Codex, Cursor ou outra IA

Clone o repositório e peça para o agente ler a skill principal:

```text
Clone https://github.com/DXPRO/sites-cinematograficos-com-ia, leia skills/criar-site-cinematografico/SKILL.md e siga o método. Depois crie um site para o meu negócio usando uma combinação forte do catálogo.
```

## As 5 skills

| Skill | Para que serve |
| --- | --- |
| Criar site cinematográfico | Escolhe o modelo certo no catálogo, monta o plano e conduz a construção até a conferência visual. |
| Filme na rolagem | Transforma a rolagem em play: produto, processo ou história avançam e voltam com a mão do visitante. |
| Entrar no lugar | Faz o visitante atravessar a porta e chegar ao ponto que vende o espaço físico. |
| Produto 3D | Coloca um objeto grande no centro, com giro, detalhe, variação e alternativa em foto quando 3D não compensa. |
| Página que vende | Página direta para anúncio e decisão rápida, com oferta, prova, condição real e botão sem rodeio. |

## As 16 estruturas

1. Filme na rolagem
2. Entrar no lugar
3. Produto que se abre
4. Produto 3D giratório
5. Primeira tela viva
6. História em capítulos
7. Antes e depois
8. Vitrine viva
9. Tour por ambientes
10. Prova em números
11. Processo passo a passo
12. Coleção em carrossel 3D
13. Configurador visual
14. Mapa e rota
15. Revista editorial
16. Página direta de vendas

Cada estrutura foi combinada com 40 segmentos, de barbearia e pizzaria até advocacia, energia solar, software e portfólio pessoal.

## Demonstrações funcionais

A pasta [demos](demos/) traz 16 páginas HTML, uma para cada estrutura. Elas funcionam sem internet, sem biblioteca externa e sem imagem remota. Baixe o repositório, abra `demos/index.html` no navegador e teste no computador e no celular.

As demonstrações provam a estrutura e a interação. Elas não fingem ser sites de clientes reais.

## Busque pelo terminal

Quem programa pode buscar, mostrar o prompt e validar o catálogo com Python 3, sem instalar pacote:

```bash
python3 scripts/modelos.py contar
python3 scripts/modelos.py buscar pizzaria --forte
python3 scripts/modelos.py mostrar BAR-02
python3 scripts/modelos.py prompt BAR-02
python3 scripts/modelos.py validar
```

O validador confere 40 segmentos, 16 estruturas, 640 combinações únicas, arquivos existentes, seções obrigatórias, prompt completo e presença de todos os modelos no índice.

## Regras de verdade do catálogo

- Nenhum modelo inventa preço, prazo, endereço, horário, avaliação, cliente, prêmio, garantia ou resultado.
- Dado que o dono do negócio não forneceu entra como `[PREENCHER: nome do dado]` e vai para a lista de pendências.
- Foto de cliente, aluno, paciente ou obra só entra com autorização e representando o trabalho real.
- Botão principal precisa levar a destino real. Formulário que não envia nada se apresenta como prévia.
- Sem mídia boa, a página nasce forte com foto real, tipografia e cor. Endereço de imagem ou vídeo nunca é inventado.
- Site só é entregue depois de olhar captura de computador e celular, testar rolagem, toque, teclado, contraste e links.
- Antes de entregar, testadores persona usam o site com objetivo real: apressada em 360 pixels com fonte em 200 por cento, pessoa mais velha, teclado e leitor de tela, conexão lenta e quem volta e recarrega. Defeito confirmado vira teste no checklist.
- A régua de qualidade é obrigatória: responsividade em 360, 390, 768 e 1280 pixels, contraste calculado de cada botão e PageSpeed ou Lighthouse com meta de 100 em Performance, Acessibilidade, Boas práticas e SEO, medido 3 vezes no celular com mediana. Nota abaixo de 100 é entregue com o número real, nunca arredondada.

## Por que eu fiz isso

Vi um repositório neste formato sendo divulgado como se tivesse mais de 600 modelos gratuitos. Fui conferir. Na página oficial, em 28 de dezembro de 2026, o próprio texto anunciava 4 skills e 39 designs gratuitos. A biblioteca maior ficava no plano pago.

Nada contra vender biblioteca. O problema é divulgar como gratuito o que não está no repositório.

Deixei a auditoria completa em [docs/auditoria-da-promessa.md](docs/auditoria-da-promessa.md), com data, commit conferido e contagem por pasta. Este projeto não copia prompts, imagens, vídeos ou textos de lá e não tem ligação com a empresa. A proposta aqui é mais simples: português claro, conta aberta e um arquivo contável para cada modelo prometido.

## Guias para leigos

- [Comece aqui](COMECE-AQUI.md)
- [Como usar sem programar](docs/como-usar-sem-programar.md)
- [Como escolher o modelo certo](docs/como-escolher-modelo.md)
- [Como instalar nas ferramentas de IA](docs/como-instalar.md)
- [Fotos e vídeos que fazem o site parecer filme](docs/midia-fotos-e-videos.md)
- [Textos que vendem sem mentir](docs/textos-que-vendem-sem-mentir.md)
- [Celular, acessibilidade e velocidade](docs/celular-acessibilidade-e-velocidade.md)
- [Confira antes de publicar](docs/conferir-antes-de-publicar.md)
- [Régua de qualidade: responsividade, contraste e PageSpeed 100](docs/regua-de-qualidade.md)
- [Testadores persona: usar o site como gente de verdade](docs/testadores-persona.md)
- [Fundação e evidência: construir sem perder o fio](docs/fundacao-e-evidencia.md)
- [Perguntas frequentes](docs/perguntas-frequentes.md)
- [Glossário sem juridiquês de tecnologia](docs/glossario.md)

## Exemplos prontos

A pasta [exemplos](exemplos/) traz pedidos completos para barbearia, pizzaria, clínica odontológica, hotel, loja de moda, software, energia solar e portfólio pessoal. Cada exemplo mostra como preencher o pedido sem inventar dado.

## Licença

MIT. Você pode usar, copiar, modificar e usar em trabalho para cliente, mantendo o aviso de licença. Veja [LICENSE](LICENSE).

## Contribua sem quebrar a promessa

Modelo novo só entra com arquivo completo, combinação única, força declarada e validador verde. Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes de enviar alteração.
