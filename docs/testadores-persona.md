# Testadores persona: usar o site como gente de verdade

Checklist confere o que a gente já sabe procurar. Persona encontra o que ninguém pensou em testar.

O conceito vem dos testadores com agentes em celulares, como o projeto [mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers): cada testador encarna uma pessoa, com aparelho, idioma e limitação próprios, usa o produto tentando cumprir um objetivo e relata onde travou, com capturas. Aqui o conceito foi adaptado para site, com texto próprio e sem copiar código de lá.

## As 6 personas mínimas

1. **Apressada no celular pequeno.** Tela de 360 pixels, fonte do sistema em 200 por cento, uma mão só. Objetivo: achar preço e o botão principal em menos de um minuto.
2. **Pessoa mais velha.** Toque impreciso, leitura devagar, medo de errar. Objetivo: concluir a ação principal sem precisar voltar.
3. **Teclado e leitor de tela.** Sem mouse, foco visível, ordem de leitura fazendo sentido. Objetivo: chegar ao botão principal e entender o que ele faz.
4. **Conexão lenta e movimento reduzido.** Rede fraca, imagens demorando, animação desligada no sistema. Objetivo: entender a oferta mesmo sem o filme carregar.
5. **Outro idioma.** Quando o site promete outro idioma, testar nele, incluindo texto longo e leitura da direita para a esquerda quando aplicável. Objetivo: nenhum texto cortado, nenhum botão quebrado.
6. **Quem volta.** Recarrega no meio, usa o botão voltar, gira o celular, fecha e abre de novo. Objetivo: nada quebra, nada some, nada duplica.

Troque personas conforme o negócio: mãe com criança no colo para delivery, motorista para oficina, paciente com dor para clínica. Persona genérica demais não encontra nada.

## Como rodar

1. Dê um objetivo, não um roteiro decorado. "Marque um horário para sábado" encontra mais defeito que "clique no terceiro botão".
2. Cada persona explora sozinha, sem ajuda das outras e sem saber onde o defeito mora.
3. Capturas numeradas de cada tela importante, na ordem do caminho.
4. Relate onde travou: o que tentou, o que esperava, o que aconteceu, com a captura. Gravidade em três níveis: bloqueia, atrapalha, polimento.
5. Achado de persona não é verdade automática. Reproduza antes de corrigir. Testador também erra.
6. Defeito confirmado vira teste: o caminho que achou o bug entra no checklist de aceite, repetível sem depender de sorte, para o mesmo defeito não voltar na próxima versão.

## Limites honestos

- Persona não substitui teste de pagamento, login e dado íntegro. Isso precisa de teste determinístico, sempre igual.
- Rodada de persona varia: duas rodadas podem achar coisas diferentes. Trate como exploração, não como garantia de cobertura.
- Ponha teto antes de começar: quantas personas, quanto tempo, quando parar. Sem teto, teste vira passeio.
- Comece em sombra: rode, leia os relatórios e só promova a obrigatório o que achou defeito real.

## Entrega

Junto das capturas e das notas da régua de qualidade, entregue: personas usadas, objetivo de cada uma, defeitos achados com gravidade, quais foram reproduzidos e corrigidos e quais viraram teste no checklist.
