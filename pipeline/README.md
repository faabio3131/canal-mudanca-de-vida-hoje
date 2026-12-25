# Pipeline Gemini ↔ Muse — Mudança de Vida Hoje

Fluxo de produção de vídeos do canal em parceria com o Gemini.

## Contrato

- **Gemini escreve:**
  - `episodios/<id>/roteiro.md` — roteiro do episódio
  - `episodios/<id>/cenas.json` — JSON de cenas, validado contra `pipeline/schemas/cenas.schema.json`
- **Muse lê:** `episodios/<id>/cenas.json`
- **Muse gera** os clipes no Muse Video 2 e **grava o resultado/log em** `episodios/<id>/status.json`
  - `status`: estado do episódio (ex.: `pendente`, `processando`, `concluido`, `erro`)
  - `cenas_processadas`: array com o resultado de cada cena processada

## Regras

- Um episódio por pasta em `episodios/<id>/`, com `outputs/` para os arquivos gerados.
- Vídeos e áudios gerados (`*.mp4`, `*.mov`, `*.mkv`, `*.wav`) não são versionados (ver `.gitignore`).
- Roteiros (`roteiro.md`), `cenas.json` e `status.json` são versionados.
- Nenhuma geração roda sem aprovação do Fabio.
