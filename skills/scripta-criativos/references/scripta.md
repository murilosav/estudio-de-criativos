# Montagem e exportação no SCRIPTA

## Direção

- Use a Fábrica do SCRIPTA e seu catálogo de títulos, legendas, transições e sons. Trabalhe com ativos e uma ordem de cenas escolhida. Para batching com API, confirme os endpoints e opções na versão do app instalada antes de chamar e preserve os criativos e lotes anteriores.
- Dê ao público uma fala ou situação reconhecível logo no primeiro segundo. Experimente fala direta em tela cheia e tela dividida com uma imagem original de apoio. Use a faixa `red-torn-ctr` no encontro entre as metades. O título deve funcionar junto com a frase dita e em leitura rápida.
- Marque a entrada e a saída da fala na fonte. Se ela já carrega boas legendas, desative a legenda duplicada naquele trecho. Aplique o preset nativo à narração seguinte. Para o criativo de dízimo, escreva **2 Coríntios 9:7** como referência bíblica. Prefira uma linha ou um bloco de duas linhas. Evite efeitos que se sobreponham a rostos.
- Na entrega usada para o funil de dízimo, mantenha os trechos de Bíblia, oração e culto ligados ao texto, sem exibir o PDF. Volte à apresentadora em planos próprios de consulta ou escuta.
- Faça a voz do pregador entrar limpa. Use uma transição e um acento sonoro na passagem para o miolo. Inclua efeitos em mudanças motivadas e mantenha a trilha instrumental mais evidente nos respiros. Use redução de música sob fala e confirme a inteligibilidade e os picos no arquivo renderizado.
- Um único overlay de CTA fixa a posição mesmo quando o plano de fundo muda. Deixe a locução terminar por inteiro e prolongue vídeo e trilha por sete segundos no padrão adotado para WhatsApp. Os sete segundos finais levam só a trilha.

## Vozes

Use o Fish Audio com o `reference_id` listado em `vozes-religiosas.json`. Em testes no plano gratuito, configure explicitamente `s2.1-pro-free` e trate modelo indisponível ou cota esgotada antes de continuar. Carregue credenciais da configuração autorizada ou de variável de ambiente. Guarde cortes de áudio por roteiro, modelo e voz para repetir o lote sem gastar chamadas para o mesmo trecho. Verifique pronúncia em PT-BR e compare a locução com o texto.

## MP4 para entrega

Depois da última mixagem, use o script para H.264 SDR + AAC. Ele remuxa mantendo os codecs, remove tags de usuário, capítulos e mensagens SEI do vídeo, e verifica resolução, duração e tags restantes. Se o AAC ainda carrega uma assinatura textual conhecida do codificador, ele reexporta o áudio em modo que omite a assinatura e verifica de novo. Trate outros formatos à parte para preservar recursos como HDR, legendas em trilha ou áudio espacial. Abra os MP4s finais e confira o primeiro e último quadro, a fala e o CTA após o remux.

O MP4 ainda inclui informações técnicas que permitem sua reprodução. Não há evidência de que ocultar o editor melhore a entrega em redes sociais. Mantenha a fonte e a autorização registradas no manifesto, fora do MP4.
