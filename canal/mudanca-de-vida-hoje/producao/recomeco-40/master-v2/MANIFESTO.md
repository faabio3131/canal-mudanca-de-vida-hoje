# EP001 — entregáveis persistentes e conferência
Roteiro: 8 negócios para começar depois dos 40 e como conseguir o primeiro cliente.
Data do lote: 17/12/2026. A PR #3 preserva o corte 720p original e contém os arquivos de montagem da v2. Não publicar sem aprovação de Fábio e revisão da Muse.

## Download dos arquivos do proprietário
| Arquivo | Localização persistente | Tamanho (bytes) | SHA256 |
|---|---|---:|---|
| EP001-master-1920x1080.mp4 | [Biblioteca Full HD](https://chatgpt.com/library?file_id=libfile_8176c6c872988191864027dc4a1e97f5&account_id=12fe3100-f5b3-4106-a485-574b3a53391c) | 106125810 | a731c5ec6ab5a77a3ee8295811f995c7c75ebdb3c9db354a9defb01b6ec59cd1 |
| EP001-master-3840x2160.mp4 | [Biblioteca UHD](https://chatgpt.com/library?file_id=libfile_035e1c0388b08191bc3b99a573db90f9&account_id=12fe3100-f5b3-4106-a485-574b3a53391c) | 246545671 | fe6f0cd5a41ca5ef84be1051bf40877c4bfb1f3c4b7c7d1d7deb0874cbed153c |
| EP001-stems-e-legendas.zip | [Biblioteca Stems](https://chatgpt.com/library?file_id=libfile_9d08c0cb10788191a16faeb3417b07f4&account_id=12fe3100-f5b3-4106-a485-574b3a53391c) | 52526082 | 78fb5b367204a4f8f87c9f10ca0614b24ec3160c959e28061862cb682ed938d5 |

Os dois masters excedem 100 MiB do GitHub para arquivo comum (Full HD = 106125810 bytes; UHD = 246545671 bytes); não foram colocados como blobs no Git. O proprietário deve baixar o arquivo da sua Biblioteca para disponibilizá-lo à Muse. Sem URL assinada temporária. Os arquivos de edição/arte, metadados e testes ficam no Git. A versão UHD é um upscale, não material nativo 4K.
Conferência após download: PowerShell `Get-FileHash -Algorithm SHA256 -Path "EP001-master-3840x2160.mp4"` ou Linux `sha256sum EP001-master-3840x2160.mp4`. Comparar integralmente com a tabela.

## Revisão
- [Descrição, título, tags e calendário](PUBLICACAO-FINAL.md)
- [Instruções de reprodução e licenças](README-MASTER.md)
- [Capa A](thumbs/capa-A.jpg) · [Capa B](thumbs/capa-B.jpg)
- [Legenda](master-legendas.srt) · [Capítulos](master-capitulos.txt)
- [Quadro de inspeção visual](QC-contato.jpg)
- [QA Full HD](QA-1080.json) · [QA UHD](QA-4K.json)
- Roteiros dos oito Shorts permanecem em shorts.md; montagem vertical fica como próximo lote, não foi publicada.
