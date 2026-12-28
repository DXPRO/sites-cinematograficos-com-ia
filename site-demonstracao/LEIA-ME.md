# Site de demonstração

Esta pasta guarda a página pública de demonstração do catálogo Sites Cinematográficos com IA.

## Arquivos para publicar

Publique estes quatro arquivos juntos, na mesma pasta do servidor:

- `index.html`
- `estilos.css`
- `dados.js`
- `app.js`

Todos os caminhos internos são relativos. A página funciona em subpasta, por exemplo em `/sites-cinematograficos/`, sem depender de fonte, imagem, biblioteca ou serviço externo. Os únicos links para fora apontam para o repositório no GitHub.

## Como atualizar os dados

O arquivo `dados.js` nasce do catálogo principal. Não edite ele na mão.

Depois de atualizar `../modelos/catalogo.json`, rode nesta pasta:

```bash
python3 gerar-dados.py
```

O script confere se o catálogo continua com 640 modelos e regrava `dados.js`.

## O que a página mostra

- A conta aberta: 40 segmentos x 16 estruturas = 640 receitas.
- A divisão honesta das combinações: 462 fortes, 108 possíveis e 70 experimentais.
- Busca e filtros sobre os 640 registros, com detalhe e link para a receita completa no GitHub.
- As 16 estruturas, exemplos de escolha e uma história curta na rolagem.

Receita completa não é site pronto. É roteiro, estrutura, direção visual, mídia necessária, cuidado com celular e acessibilidade, prompt pronto e checklist de aceite.
