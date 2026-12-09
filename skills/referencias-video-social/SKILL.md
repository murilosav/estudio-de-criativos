---
name: referencias-video-social
description: Pesquisa no TikTok ou Instagram, seleciona e baixa referências de vídeo em uma pasta para edição. Use quando o usuário der um tema e pedir vídeos naturais, limpos e coerentes entre si, com MP4s locais e manifesto para um editor.
---

# Referências de vídeo para edição

1. Transforme o tema em 3–5 tipos de cena que possam formar uma sequência. Procure a ação concreta, por exemplo “mãos sovando pão caseiro”, “massa caindo na forma” e “café sendo servido”. Busque primeiro na plataforma pedida. Se ela estiver disponível só no navegador, use a busca e o player da interface normal.
2. Abra os candidatos. Julgue o vídeo em reprodução, não só a capa ou descrição. Prefira enquadramento vertical, luz natural, assunto reconhecível no primeiro segundo, pouco texto incorporado, poucos cortes e tomadas variadas. Anote os segundos utilizáveis quando houver texto ou transições em parte do vídeo. Prefira 1080p para montagem e indique claramente quando um clipe social tiver resolução menor.
3. Para TikTok, use `python3 scripts/baixar_tiktok.py <url-canônica> <pasta>/videos/01-clipe.mp4`. O script usa `yt-dlp` para selecionar a versão pública de reprodução e excluir os formatos de download com marca-d’água. Confira quadros em pontos diferentes do MP4, pois a marca pode mudar de posição. Preserve os elementos inseridos pelo criador. Se a versão limpa falhar ou ainda tiver a marca da plataforma, registre o link em `references`. Para Instagram, verifique o download no próprio Reel. Registre o link original e o autor.
4. Para preencher uma cena faltante destinada à montagem, use arquivo próprio, autorizado ou de banco com licença compatível quando o usuário aceitar outras fontes. A autorização para reutilizar vídeo ou música em anúncio deve ser verificada à parte.
5. Crie a pasta indicada pelo usuário, com os originais em `videos/`, nomes numerados pela ordem sugerida e `manifest.json` na raiz. Preserve os arquivos baixados. Não edite nem publique conteúdo se o pedido for só coletar referências.
6. Use `scripts/catalogar.py <pasta-do-projeto> <lista-de-origens.json>` para validar resolução, duração, codec e duplicatas. A lista de origens é um objeto JSON com `tema`, `clips` e, se aplicável, `references`. Cada clip tem `file` relativo a `videos/`, `platform`, `source_url`, `creator`, `scene` e `usage` (`reference` ou `editable`). Campos extras, como `license_url` e `suggested_range`, são preservados. Links sem arquivo ficam em `references`.
7. Confirme a contagem e assista a trechos dos arquivos locais. Entregue a pasta, uma ordem de montagem e os limites observados em poucas linhas. Diferencie clipes que só servem como referência dos liberados para a montagem.
