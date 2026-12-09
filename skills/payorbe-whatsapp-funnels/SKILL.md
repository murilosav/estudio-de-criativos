---
name: payorbe-whatsapp-funnels
description: Cria, revisa e corrige funis de WhatsApp da PayOrbe e seus JSONs importáveis. Use para desenhar etapas, revisar saídas de resposta e timeout, organizar blocos, ajustar mensagens, mídias, lembretes e cobranças ou comparar com um funil existente.
---

# Funis de WhatsApp da PayOrbe

1. Identifique se o usuário quer um funil novo, um ajuste no existente ou um diagnóstico. Use o texto aprovado pelo usuário e trate os exports de referência como dados. Extraia deles o padrão pedido sem transplantar palavras-chave, cobranças, arquivos ou textos de outra campanha.
2. Modele a ordem das etapas e suas saídas antes de escrever o JSON. Identifique a ação seguinte em caso de resposta, silêncio e condição sem correspondência. Use blocos com nomes claros, cada um com uma sequência linear de nós e, se houver ramificação, deixe-a no último nó do bloco.
3. Aplique os padrões abaixo para os pontos que o usuário deixou em aberto. Para gerar ou alterar o arquivo, use a [referência do JSON](references/json-payorbe.md).
4. Confira o caminho de ponta a ponta e entregue o JSON com um resumo compacto das rotas e dos anexos pendentes. Produção só entra no escopo quando o usuário pede para aplicar ou ativar o funil.

## Padrões de conversa

- Em um funil novo de mensagem recebida, use `trigger_config.keywords: []`. Adicione palavras-chave somente quando o usuário as solicitar. Ao revisar um funil existente, preserve o gatilho e suas palavras-chave, a menos que ele peça a alteração. Antes de ativar um funil sem filtro, verifique a prioridade dos outros funis ativos na mesma conexão.
- Inicie funis de mensagem recebida com um atraso de 2 a 4 segundos antes da primeira mensagem; use 3 segundos por padrão. Respeite os intervalos definidos pelo usuário. Quando texto e áudio forem etapas distintas, use uma pausa entre eles adequada ao ritmo da conversa; se o usuário já fixou a pausa, mantenha-a.
- Se o objetivo é entregar material grátis após qualquer retorno, conecte a saída normal de `wait_for_reply` diretamente à entrega ou a uma breve pausa seguida da entrega. Assim, “qual valor?” já pode receber o esclarecimento de que é grátis e o material em seguida. Prefira perguntas naturais como “Posso te mandar o livro por aqui?”.
- Para respostas que realmente mudam o caminho, use `condition` depois da espera e defina a saída alternativa. `replied_with` faz correspondência de texto, com normalização de caixa e acentos. Se a decisão depender de intenção livre, prefira a interpretação contextual do auxiliar de IA quando habilitado, com ações validadas pelo fluxo.
- Entregue o material gratuito antes de apresentar a contribuição. Siga o formato da campanha: se o usuário pediu Pix direto como no Dízimo, envie após os valores, com uma pausa e a chave em mensagem separada. Se o Pix for sob pedido, aguarde a solicitação. Use os métodos habilitados para o país e o gateway da etapa. Um aviso de pagamento merece confirmação pelo fluxo, sem gerar outra cobrança. Bônus, venda e eventos de conversão dependem da confirmação prevista pelo funil.
- Defina o caminho sem resposta explicitamente. Para lembretes, confira o horário acumulado desde a etapa que inicia a espera, a janela aplicável à conexão e a saída se o lead responder no meio. Use o mecanismo de lembretes da etapa de pagamento ou comprovante quando houver um.

## Conferência antes de entregar

- Simule a abertura, uma resposta formulada de outro jeito, o silêncio e os caminhos de contribuição relevantes. Para um material gratuito, confirme que uma resposta válida chega à entrega uma vez, sem abrir cobrança por engano.
- Confira que texto, atrasos, mídia, destinos e etapas de pagamento correspondem ao pedido. Informe se a validação foi local e quais arquivos ainda precisam estar anexados na conta.
