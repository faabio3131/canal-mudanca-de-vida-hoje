# Triagem de exportação do Mudança de Vida Hoje

Antes de enviar a Fábio, executar na raiz desta branch com Python 3.10+, Pillow, ffmpeg e ffprobe no PATH. A operação local lê os arquivos, sem upload, publicação ou monitoramento. Usar o MP4, a legenda e **todos os planos individuais efetivamente utilizados**, já recortados. Não passar uma prancha inteira nem uma miniatura no lugar de uma cena.

```powershell
python -m unittest test_controle_av
python -X utf8 controle_av.py episodio.mp4 corte.srt abertura.webp entrega.webp --perfil hd
```

Perfis hd (1920×1080), 4k (3840×2160) e short (1080×1920). O programa calcula SHA-256 do MP4, decodifica áudio e vídeo, mede loudness e pico real com loudnorm, confere dimensões, codecs, cadência, estéreo 48 kHz, diferença de duração até 250 ms, SRT e tamanho das imagens. Tolerância editorial proposta de −17 a −15 LUFS e pico até −1 dBTP. A análise lê o vídeo inteiro e pode demorar.

- Saída 0 encaminha à revisão humana. Guardar o JSON na ficha da versão.
- Saída 1 indica correção. Corrigir a fonte, exportar e testar novamente.
- Qualquer outra saída é inconclusiva. Conferir ferramentas, formatos e arquivos. Nunca liberar por ausência de resultado.

O teste não detecta ampliação prévia, recortes omitidos, quadros repetidos por intenção, licença, qualidade artística, sincronismo palavra a palavra ou promessa editorial. Exige inspeção humana integral. O resultado não autoriza postagem. Executar novamente quando mudar o corte.