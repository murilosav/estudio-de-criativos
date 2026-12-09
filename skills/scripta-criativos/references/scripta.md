# Montagem e exportação no SCRIPTA

## Do funil à montagem

- Traduza o funil em uma sequência que faça sentido para quem ainda está rolando o feed. Dê ao público uma fala, ação ou situação reconhecível logo no começo. Em seguida, desenvolva a promessa com um exemplo concreto, uma demonstração, uma história ou um diálogo. Feche com a ação que inicia o funil.
- Use as referências aprovadas para entender ritmo, legibilidade e relação entre som e imagem. Escolha cenários e pessoas de acordo com o público. Um tutorial pode mostrar o processo, uma objeção pode virar diálogo, e uma oferta pode pedir uma demonstração ou um exemplo em uso.
- Na Fábrica do SCRIPTA, use o catálogo real de títulos, legendas, transições e sons. Oriente a ordem dos ativos, os tempos de entrada e saída, o enquadramento e a função de cada tomada. Ao trabalhar pela API, confirme os endpoints e as opções na versão instalada e preserve lotes anteriores.
- Para uma abertura com fala de arquivo, deixe a pessoa concluir o pensamento e marque a passagem para a narração do criativo. Preserve o sentido do trecho e evite atribuir o CTA à pessoa filmada. Se a fala já tem legenda incorporada, evite cobri-la com outra. Em tela dividida, a faixa `red-torn-ctr` pode ficar na emenda e deixar livre o rosto.
- Se o lote explora formatos, combine um corte curto com versões que tenham espaço para instrução, história ou conversa. Varie com intenção e registre gancho, formato, duração e vozes por versão. Em diálogos, mantenha as vozes nos mesmos papéis e corte nas mudanças de fala. Use planos alternados para sustentar conversas longas e reserve os retornos de uma pessoa a momentos que pedem continuidade.

## Legendas, áudio e fechamento

- Alinhe com o áudio efetivamente usado, depois dos cortes e da remoção de silêncios. Se houver fala original inserida antes da narração, conte a duração desse trecho na linha do tempo. Valide o início de cada fala e a última frase do miolo. Quando o CTA já contém seu próprio texto, retire a legenda narrativa a partir da entrada do CTA.
- Use linha única ou duas linhas curtas, com contraste suficiente na imagem real. Prefira presets que deixam a fala legível desde a entrada da legenda. Confira a sobreposição de legendas e títulos, especialmente quando houver um rosto no mesmo quadro.
- Trate música, fala e efeitos separadamente. Reforce transições que marcam uma mudança real e reduza a trilha sob a fala. Use a música para preencher os respiros. Confira as palavras de passagem e os picos no MP4 final.
- Para CTA em overlay, mantenha o cartão estável mesmo quando o fundo muda. Preserve a última palavra e deixe o tempo de leitura combinado para aquele funil.

## Vozes do Fish Audio

- O banco salvo vale para todo nicho ou subnicho religioso. Combine a voz com o público, tom e papel de cada fala. No lote, alterne os modelos que se encaixam na proposta. Se o usuário indicar IDs específicos para o criativo, use os indicados.
- Para os demais nichos, obtenha os IDs ou links das vozes escolhidas antes da síntese. Aproveite as escolhas informadas no briefing e pergunte apenas pelos papéis que ainda precisam de voz. Use o ID do modelo como `reference_id`.
- Em testes gratuitos, selecione explicitamente `s2.1-pro-free` e trate indisponibilidade sem trocar automaticamente para um modelo pago. Guarde os takes por texto, voz e modelo. Para vozes de terceiros, confirme que o uso publicitário é autorizado.

## Referência aprovada para dízimo

- Use púlpito, oração, congregação e Bíblia quando sustentarem a fala. A apresentadora pode voltar em planos próprios de consulta ou escuta. O PDF fica fora da imagem.
- A chamada curta, o tutorial, o exemplo de oração, a história e o ensaio a duas vozes são opções de estrutura. Escreva a referência bíblica como **2 Coríntios 9:7** e preserve a promessa de entrega gratuita do guia.
- No CTA de WhatsApp aprovado, deixe sete segundos só de trilha e vídeo em movimento após a última fala, com o letreiro fixo.

## MP4 para entrega

Use `exportar-mp4-limpo.py` após a mixagem nos MP4s SDR H.264 + AAC. O script remove tags de usuário, capítulos e mensagens SEI no vídeo e verifica resolução, duração e tags restantes. Quando encontra uma assinatura textual conhecida do codificador no AAC, reexporta o áudio com omissão dessa assinatura e verifica de novo. Trate HDR, outras trilhas e áudio espacial separadamente.

No arquivo final, use `ffprobe -show_format -show_streams -show_chapters` para conferir as tags do contêiner e das trilhas. Preserve as informações de reprodução e mantenha os créditos e as autorizações num manifesto externo. Abra o MP4 limpo e confira a fala, as legendas e o CTA.
