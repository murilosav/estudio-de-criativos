---
name: scripta-criativos
description: Produza, revise e exporte lotes de criativos verticais no SCRIPTA. Use para variar ganchos de vídeo, tela dividida, legendas, trilha, vozes do Fish Audio e fechamento de WhatsApp a partir de uma oferta ou funil já definido.
---

# Criativos no SCRIPTA

1. Fixe a oferta, idioma, destino e CTA. Use o funil ou roteiro aprovado para as promessas e os detalhes. Se o usuário pedir um funil a partir do zero, use a skill `payorbe-whatsapp-funnels`.
2. Para ampliar o banco de cenas, use `referencias-video-social`. Catalogue URL, autor, trecho e situação de uso. Em criativos religiosos, selecione púlpito, oração, congregação e ações que ilustrem a frase. Priorize cenas limpas e cortes com enquadramento de rosto. Use captação própria ou autorização compatível para o anúncio final.
3. Monte uma matriz de variantes antes de renderizar. Combine falas de abertura, enquadramentos e presets existentes do SCRIPTA. Ao testar só o gancho, preserve miolo, trilha e CTA. Quando o lote pede variedade de voz e arte, registre a combinação por versão para não atribuir um resultado a uma variável sem controle.
4. Use a fala original inteira na abertura. A versão dividida alterna pregador e imagem ilustrativa em metades, com a faixa vermelha do SCRIPTA na emenda e fora do rosto. Legende apenas quando necessário. Na passagem para o roteiro, sinalize a troca de voz e use corte ou transição guiada pelo assunto. Evite que a montagem atribua o CTA ao pregador.
5. Para narração religiosa, use o [banco de vozes](references/vozes-religiosas.json). Mantenha a mesma voz na ponte, miolo e CTA de cada vídeo. Distribua vozes diferentes no lote e marque o que é protótipo. Para modelos com nome de personalidade, confirme a autorização antes de veicular com essa voz. Leia [montagem e exportação](references/scripta.md) para detalhes de corte e mix.
6. Na revisão, abra o vídeo completo. Confira primeiros quadros, pontes, leitura de legendas, última palavra, último quadro e níveis de áudio. No padrão de WhatsApp aprovado para dízimo, use overlay estável sobre o vídeo em movimento e deixe sete segundos de trilha após a última fala. Rode `scripts/exportar-mp4-limpo.py` no arquivo final e verifique a mídia já limpa. Preserve créditos e decisões num manifesto separado do MP4.
