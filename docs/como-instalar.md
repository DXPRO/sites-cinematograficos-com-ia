# Como instalar nas ferramentas de IA

Você pode usar este repositório de três jeitos: copiando o prompt de um modelo, instalando o plugin no Claude Code ou pedindo para outro agente ler a skill principal. O resultado muda conforme a ferramenta, mas a regra de verdade continua a mesma.

## Jeito 1: copiar e colar o prompt

É o caminho de quem não programa. Abra o [índice dos modelos](../modelos/INDICE.md), escolha a receita, copie o prompt completo e cole na IA que você já usa. Complete nome, dados reais e fotos do negócio.

Este caminho não instala nada. Também não garante que a IA vai conferir o site no celular. Peça captura e lista de pendências no próprio pedido.

## Jeito 2: Claude Code

No Claude Code, instale o plugin assim:

```text
/plugin marketplace add DXPRO/sites-cinematograficos-com-ia
/plugin install sites-cinematograficos-com-ia@sites-cinematograficos
```

Você recebe as 5 skills do projeto. Depois peça o site em linguagem normal, dizendo o segmento, o objetivo e os dados que não podem ser inventados.

Se a instalação por nome falhar na sua versão, use o endereço completo do repositório no primeiro comando e confira a mensagem de erro antes de repetir. Não instale plugin de terceiro com nome parecido sem conferir o dono do repositório.

## Jeito 3: Codex, Cursor ou outro agente

Clone o repositório e aponte o agente para a skill principal:

```text
Clone https://github.com/DXPRO/sites-cinematograficos-com-ia, leia skills/criar-site-cinematografico/SKILL.md e siga o método. Use o catálogo em modelos/catalogo.json, escolha uma combinação forte e construa o site para o meu negócio sem inventar dado.
```

Agente que lê arquivo e roda comando consegue buscar no catálogo, gerar o prompt e validar a contagem. Agente que só conversa precisa receber o prompt copiado do modelo.

## Claude.ai e aplicativo de conversa

Neste repositório, o caminho garantido para conversa comum é copiar o prompt completo do modelo. Não prometo pacote de skill para upload em toda interface, porque cada produto muda o formato e a permissão de execução. Prompt copiado funciona em qualquer lugar e deixa você ver exatamente o que está pedindo.

## Depois de instalar, teste com um pedido pequeno

Peça uma primeira tela ou uma página curta para um negócio fictício claramente marcado como exemplo. Veja se o agente escolhe combinação forte, explica a escolha em uma frase, marca dado faltante e mostra captura. Se ele inventar avaliação, preço ou cliente logo no teste, corrija a instrução antes de usar em trabalho real.
