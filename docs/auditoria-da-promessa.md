# Auditoria da promessa dos mais de 600 modelos

Escrevi esta página porque a conta importa. Se alguém divulga um repositório dizendo que existem mais de 600 modelos gratuitos, a pessoa tem o direito de abrir o repositório e encontrar esses modelos lá dentro.

## O que eu conferi

Em 28 de dezembro de 2026, conferi o repositório público [Motionsites-AI/claude-skill](https://github.com/Motionsites-AI/claude-skill), no commit `325d8ba22464cd21de405968d17f7bf1e4ab22ac`.

O texto principal do próprio repositório anunciava:

- 4 skills gratuitas.
- 39 designs com prompts completos.
- Uma biblioteca maior no plano pago, anunciada como mais de 1.000 prompts, sites 3D e modelos.

Também contei os arquivos de prompt por skill:

| Skill conferida | Prompts ou exemplos no repositório |
| --- | ---: |
| Cinematic Scroll Websites | 10 |
| Walk-In Websites | 7 |
| 3D Websites | 8 |
| Web Builder | 16 arquivos de exemplo |
| Total de arquivos | 41 |
| Designs únicos anunciados | 39 |

A diferença entre 41 arquivos e 39 designs únicos se explica por repetição de design entre skills. O número que o próprio repositório anuncia para a parte gratuita é 39.

## A conclusão, sem exagero

O repositório conferido não entregava mais de 600 modelos gratuitos dentro dele. Ele entregava uma amostra gratuita de 39 designs e vendia acesso à biblioteca maior.

Isso não quer dizer que o trabalho deles seja ruim. As skills são bem montadas e a amostra é generosa para conhecer o formato. O problema está na divulgação que transforma biblioteca paga em promessa gratuita. Quem compartilha desse jeito induz a pessoa a instalar esperando uma coisa e encontrar outra.

Também não afirmo que a biblioteca paga tenha ou não tenha a quantidade anunciada. Eu não assinei o plano para conferir, então não vou chutar. A auditoria cobre só o repositório público gratuito.

## Licença e cópia

A licença daquele repositório separa o conteúdo. Instruções e código das skills, além dos prompts de scroll cinematográfico, walk-in e 3D, estavam sob MIT. Já os exemplos e mídias do Web Builder tinham direitos reservados, com permissão de uso em sites construídos com a skill, sem revenda ou redistribuição como coleção.

Este projeto não copia prompts, imagens, vídeos ou textos de lá. A estrutura de 40 segmentos por 16 estruturas, os textos em português, as skills, as demonstrações e o validador foram escritos para este repositório. A inspiração é o formato geral de skill para construir site cinematográfico, não o conteúdo deles.

## A conta deste repositório

Aqui a promessa é conferível sem assinar nada:

- 40 segmentos em [dados/catalogo-base.json](../dados/catalogo-base.json).
- 16 estruturas no mesmo arquivo.
- 640 receitas geradas em [modelos](../modelos/INDICE.md).
- 462 combinações fortes, 108 possíveis e 70 experimentais, marcadas em cada arquivo.
- Validador em [scripts/modelos.py](../scripts/modelos.py) que reprova se faltar arquivo, seção, prompt ou entrada no índice.

Rode `python3 scripts/modelos.py validar` e veja a resposta com os próprios olhos. Se um dia a contagem mudar, esta página e o README precisam mudar junto. Promessa pública sem prova atualizada vira exatamente o problema que este projeto nasceu para corrigir.
