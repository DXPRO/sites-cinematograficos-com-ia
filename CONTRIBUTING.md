# Como contribuir sem quebrar a promessa

Este repositório nasceu de uma conta que não fechava na divulgação de outro projeto. Por isso, contribuição aqui tem uma regra simples: o que a página promete precisa existir em arquivo contável.

## Antes de enviar

Rode os testes e o validador:

```bash
python3 scripts/gerar_catalogo.py
python3 scripts/gerar_demos.py
python3 scripts/modelos.py validar
python3 -m unittest discover -s testes -v
```

Se a sua alteração muda a contagem, atualize README, índice, auditoria e site de demonstração na mesma entrega. Número público desatualizado é o defeito que este projeto tenta corrigir.

## Modelo novo

Segmento novo entra completo em `dados/catalogo-base.json`, com público, desejo, oferta, ação, prova, assunto visual, ambientes, detalhes, cuidado com a promessa e paleta. Estrutura nova entra com resumo, quando usar, quando evitar, composição, movimento, seções, mídia, interação, celular, técnica e cinco cenas.

Depois gere o catálogo de novo. Não edite os 640 arquivos gerados um por um, porque a próxima geração apaga o remendo e a fonte da verdade fica confusa.

## Texto

Escreva em português brasileiro simples, do jeito que você explicaria para um dono de negócio sem paciência para jargão. Frase curta quando a decisão é rápida. Exemplo concreto quando a regra parecer abstrata. Nada de elogio vazio, promessa sem prova, emoji ou travessão nos textos do projeto.

Não invente cliente, depoimento, preço, avaliação, prêmio ou resultado para deixar a página mais convincente. Se o exemplo for fictício, marque como demonstração.

## Demonstração nova ou alterada

Demonstração precisa abrir sem internet, funcionar no celular, respeitar menos movimento e não esconder conteúdo atrás de efeito. Capture computador e celular antes de enviar e descreva o que você conferiu.
