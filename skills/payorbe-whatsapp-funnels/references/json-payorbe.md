# JSON portátil de funil

Use [o exemplo mínimo](../assets/funil-resposta-livre.json) como base apenas para funis novos. Para editar um existente, peça ou use uma exportação recente do próprio funil. A exportação também é a fonte dos detalhes de configuração de cada tipo de nó.

## Contrato da importação

- Use `kind: "payorbe.whatsapp.funnel"`, `version: 1`, `name`, `trigger_type`, `trigger_config`, `nodes` e `edges`. Para mensagem recebida, o gatilho é `inbound_message`.
- Cada nó usa `ref`, `type`, `config` e pode ter `x` e `y`. O grafo deve ter um único `start`. Use referências únicas e conecte todas as etapas ao fluxo.
- Cada conexão usa `from`, `to`, `label`, `condition_value` e `position`. Os destinos são referências dos nós. Nas etapas lineares, use uma conexão com `condition_value: {}`.
- Em `wait_for_reply`, defina `config.timeout_minutes`. Para resposta, use `condition_value: {}` ou `{"match":"reply"}`. Para timeout, use `{"match":"timeout"}`. O campo `label` serve para exibição no editor.
- Em `condition` com `config.kind: "replied_with"`, use `condition_value.matches` para alternativas explícitas. A saída `{}` recebe as demais respostas. A correspondência considera a mensagem inteira, incluindo pontuação. Prefira uma única saída padrão por condição.
- Cada item de `editor.blocks` usa `id`, `title`, `color`, `x`, `y` e `node_refs` em ordem de execução. Coloque o início fora dos blocos. Dê espaço para as rotas entre os blocos e conecte pontos de entrada e saída consistentes com a sequência.
- Em `send_media`, use o tipo correto (`audio`, `document`, etc.). Para um arquivo ainda indisponível, marque `config._needs_upload` e acrescente um item em `pending_imports` com `ref`, `kind: "media"`, `media_kind`, `count` e `description`. Confirme o anexo no editor antes de ativar.

## Conversão no fluxo de comprovante

- Ao replicar o padrão do Dízimo, adicione a ação `tag_lead` com `params.tag_name: "ARQUIVOS ENVIADOS"` logo após a entrega do material. Na saída `received` da etapa de comprovante, aplique `PAGOU` e, em seguida, dispare o evento `Purchase` quando solicitado. As saídas de imagem inválida, valor abaixo do mínimo e timeout seguem seus próprios caminhos.
- Se o convite promete bônus, complete a saída `received` com agradecimento e um `send_media` contendo os arquivos prometidos após a tag e o Pixel. Se os bônus ainda não existem na conta, declare a quantidade em `pending_imports` e indique a pendência antes da ativação.
- Para o comprovante que representa o objetivo de pagamento, use `config.mark_primary_conversion: true` no `wait_for_receipt`. Só uma etapa do funil pode ser a conversão principal. O marcador de conversão, a tag e o evento do Pixel são configurações distintas.
- Em WhatsApp Web, use `send_to_pixel: true` e `send_to_waba: false`. Use o valor reconhecido do pagamento ou comprovante; defina um valor fixo de fallback apenas se o usuário pedir. Identifique o Pixel da própria campanha e liste a credencial CAPI como pendente se não estiver disponível. O export portátil exclui o token.
- Agende o último lembrete antes do timeout. Se ambos estiverem no mesmo minuto, o último lembrete não é agendado pelo motor.

## Atualização de um funil existente

Preserve `source_flow_id`, `source_flow_version`, `ref`, `key` e o tipo de cada nó existente que continuar cumprindo a mesma função. Isso ajuda a PayOrbe a preservar recursos e execuções. Antes de atualizar, compare o ID do próprio funil aberto com `source_flow_id`; nomes parecidos não identificam o destino. A importação pode recolocar em execução ou abortar leads em nós removidos. Antes de remover um nó ativo, verifique os leads estacionados e para onde o importador os encaminharia. Se receber `funnel_changed`, reexporte e reaplique o ajuste sobre a versão atual.

O JSON portátil pode representar mídias, tags e credenciais que precisam ser vinculadas na conta de destino. Confira as pendências da importação. Evite copiar identificadores de mídia de outra conta ou colocar segredos no arquivo. Ao portar um fluxo para outra conexão, verifique as capacidades do provedor e os métodos de pagamento habilitados.

## Validação no repositório da PayOrbe

Use `apps/integrations/whatsapp/services/snapshot_validator.py::validate_snapshot` com os tipos de `FunnelNode.NODE_TYPE_CHOICES` e os parâmetros do provedor real. Execute em ambiente local ou isolado. A inspeção manual deve conferir também a intenção e os horários de cada rota, pois o validador verifica principalmente a estrutura. O comportamento do importador e a preservação de recursos ficam em `apps/integrations/whatsapp/views/api.py::api_funnel_import`.
