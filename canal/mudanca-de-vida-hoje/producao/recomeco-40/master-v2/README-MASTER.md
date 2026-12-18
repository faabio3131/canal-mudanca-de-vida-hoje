# EP001 | corte cinematográfico ilustrado v2
Base preservada: PR #3, commit eab42024ecdda907ba70f1880c812b2f43d5269b. Esta pasta contém uma nova montagem, sem sobrescrever o corte preliminar.
## Entrega
- Roteiro autoral original mantido, 55 blocos, oito negócios e plano de 30 dias.
- Nova narração portuguesa (Piper Faber), 215 trechos com tempos medidos por áudio de frase; sem usar relógio estimado pelo tamanho do texto.
- Ilustrações em 1672×941, cenas individuais reconstruídas para fábricas, padaria e negócios; enquadramento/zoom, cortes em pausas, gráficos de custos, demonstração de 20/15 vendas, capítulos e tela de fechamento.
- Trilha original procedural, mix normalizado com ducking e limitação; voz e trilha separadas no pacote de stems.
- Duas capas 1280×720, versão A/B testada visualmente a 320×180.
- Não há filmagem real nem animação de personagem/lip-sync; trata-se de documentário ilustrado com movimentos de câmera e gráficos. UHD é ampliação do master Full HD, não captação 4K nativa. A voz é sintética; verificação humana de naturalidade e pronúncia é necessária antes de publicação.
## Reprodução
Python 3.12, FFmpeg/FFprobe, Pillow, NumPy, SciPy, piper-tts==1.9.2. Instale localmente em ambiente virtual, sem contratar serviço. Fonte Lato (SIL OFL, no sistema) ou Arial em Windows. O modelo não é incluído no Git:
- https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_BR/faber/medium
- Guarde MODEL_CARD, pt_BR-faber-medium.onnx e pt_BR-faber-medium.onnx.json sob model/.
- Confirme SHA256 do ONNX: 75e913eb463db0b6ac7ddf68d3e4c9ac19ace36dc3b710a81039b448352b8ffc. Não usar a versão velha baseada em Lessac. O cartão copiado é model/MODEL_CARD.
- Na pasta: python gerar_voz_piper.py; python render_master.py --width 1920. A síntese pode variar; para reproduzir timings e mix existentes, preserve o PCM/timing originais do lote. No pacote de stems, extraia piper-segments.json e converta o FLAC sem perdas: ffmpeg -i voz-piper.flac -f s16le -ar 48000 -ac 1 voice-primary.pcm.
- Para a versão 4K da entrega, amplie com: ffmpeg -i EP001-master-1920x1080.mp4 -vf scale=3840:2160:flags=lanczos -c:v libx264 -preset veryfast -crf 24 -c:a copy -c:s copy -movflags +faststart EP001-master-3840x2160.mp4
- As fontes artísticas JPEG são arquivos persistentes. PNGs gerados originais foram preservados como arquivos de imagem; não depender de URLs de geração.
## Licenças
O roteiro e a trilha procedural foram produzidos para o canal. Imagens ilustrativas originais geradas por IA. O modelo efetivamente baixado tem dataset CC0 e base hifi_tts_92; consta na lista do mantenedor de cadeia de treinamento comercialmente compatível: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md. Leia as ressalvas da página. Base SLR109 CC BY 4.0 https://www.openslr.org/109/; incluir créditos na descrição. A voz HeyGen Free, testada na revisão privada, NÃO compõe o master e não deve ser publicada; o plano gratuito restringe uso comercial: https://help.heygen.com/en/articles/8300187-heygen-terms-and-conditions.
## Gate
Arquivos finais grandes estão nos arquivos persistentes do proprietário; manifesto registra sha256 e referência. Git contém os JPEGs de montagem, roteiro, código e metadados. Não publicar nem agendar sem revisão da Muse e aprovação explícita de Fábio. Não houve merge.
