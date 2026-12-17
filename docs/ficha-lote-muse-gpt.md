# Ficha de produção e aprovação por lote

Copiar para a pasta do episódio. Usar a [regulamentação](skill-regulamentacao-canal-mudanca-de-vida-hoje.md) como referência e corrigir o caminho relativo ao copiar. Começar em REVISÃO. Campos vazios não representam aprovação.

## Identificação

- Lote, ID da peça, versão, canal, formato, pasta e commit dos materiais:
- Responsável pela produção (Muse ou GPT), supervisor GPT, segunda leitura, prazo:
- Estado: REVISÃO → CORREÇÃO → REVISÃO → APTO PARA FÁBIO → APROVADO → AGENDADO → PUBLICADO. Se não houver correção, ir direto de REVISÃO para APTO PARA FÁBIO.
- No PC usar Vídeos / Mudança de Vida Hoje. Em 01 - Revisao manter provas e correções. Em 02 - Prontos guardar só os aprovados por Fábio. Mover para 03 - Agendados e 04 - Publicados conforme os comprovantes. Estar numa pasta não substitui aprovação.

## Pedido do GPT para a produção

- Público, problema, pergunta central, diferencial frente às referências, personagem:
- Ação dos 3 primeiros segundos, promessa até 15 s, demonstração com tempo, conclusão e pergunta final:
- Fontes, data, hipóteses, cálculos e riscos. Listar o que ainda precisa de confirmação:
- Plano de cenas, fala, enquadramento, ação, luz, transição, som e duração. Identificar o arquivo de cada plano:
- Para formato novo, indicar prova de 30 s vista por Fábio, piloto de 3 min e decisão sobre o longo:

## Retorno da produção ao GPT

- Arquivos editáveis, originais, master, faixas de som, SRT, storyboard, direitos e termos de uso comercial:
- Três títulos, duas opções de capa, descrição, capítulos, hashtags, tags, playlist, CTA, comentário, créditos e decisão sobre IA:
- Situação dos recursos gratuitos, itens indisponíveis e substituições necessárias:

## Parecer do GPT

Marcar cada item com evidência. Falha ou dúvida impede liberação. Rever o corte completo após editar.

- [ ] Fontes e contas verificadas. Ficção e simulações identificadas. Promessas comprovadas no corte.
- [ ] Direitos de todos os materiais verificados e documentos preservados.
- [ ] Assistido integralmente em velocidade natural. Sem repetições acidentais, deformações, cortes de fala ou quadro final sobrando.
- [ ] Imagens correspondem às ações. Personagem, objetos e luz mantêm continuidade. Resolução útil conferida.
- [ ] Voz oficial, música e efeitos revisados. Anexar medições de volume e pico, relatório ffprobe e decodificação.
- [ ] Karaokê alinhado à voz, SRT revisado, leitura em celular e tela grande.
- [ ] Capa legível a 320 px, título e descrição fiéis. Capítulos conferidos após a última edição.
- [ ] Registro da segunda leitura, se o GPT produziu. Versão e pacote final conferidos.

| Tempo | Achado | Correção e responsável | Evidência da nova revisão |
|---|---|---|---|
| preencher | preencher | preencher | pendente |

## Decisão e execução

Uma linha por peça, inclusive Short. Calcular o SHA-256 do MP4 com Get-FileHash. Registrar a versão exata dos textos e capas pelo commit ou pelo hash do pacote. Nunca inserir dados de login.

| ID e versão | SHA-256 do MP4 | Capa e textos | Data e hora de São Paulo | Parecer GPT | Decisão de Fábio e data | ID, URL e prova da Muse |
|---|---|---|---|---|---|---|
| a definir | pendente | pendente | pendente | em revisão | sem aprovação | não agendado |

Exemplo de aprovação para Fábio preencher: “Aprovo o lote [ID], somente as peças [IDs e versões] da ficha [revisão], com as capas, textos e horários indicados.” Uma resposta genérica sem identificação do lote não libera arquivos indefinidos.

Antes do envio, Muse compara o arquivo e a ficha, verifica duplicatas no Studio e confirma o canal. Se houver alteração, horário ocupado, upload incerto ou falta de acesso, parar o item e registrar a causa. Confirmar agendamento e publicação em momentos distintos.

## Aprendizado

Em 48 h, 7 dias e 14–30 dias registrar por peça impressões, CTR quando disponível, retenção aos 30 s quando aplicável, duração média, horas, inscritos, comentários úteis e maior queda com tempo. Para Shorts, incluir escolha de assistir versus deslizar. Comparar formatos equivalentes. Anotar uma hipótese, a única variável a mudar e a data da próxima leitura.

## Exemplo de triagem real — EP001, Recomeço aos 40

**CORREÇÃO. Sem aprovação e sem postagem.** Referência [PR 3, eab4202](https://github.com/faabio3131/canais-dark/pull/3). Triagem do código e dos dados da prévia. A exibição integral para revisão editorial ainda está pendente.

- Muse pode produzir uma prova de 30 s com a voz “mentor claro”, após comprovar licença. Mostrar a encomenda, o coração na conversa fictícia e a comanda ausente. A pergunta é “Quem confirmou o bolo?”.
- Recriar planos individuais. Os recortes de 816 × 458 e o MP4 720p servem de referência. Na resolução da história, mostrar a ficha de confirmação e o bolo. A entrega de pão não comprova o desfecho.
- GPT deve reescrever trechos para a duração escolhida, remover o ajuste de 1,28× do corte, alinhar palavras à voz definitiva, substituir as legendas proporcionais, finalizar animação e som. Recalcular capítulos. Conferir a edição completa e os termos de uso.
- Proposta de título: “8 negócios depois dos 40 e como buscar o primeiro cliente”. A/B de capa: “Demitido aos 53” versus “Por onde começar?”. Não anunciar faturamento como lucro.
- Só enviar a Fábio para liberação do episódio quando houver nova versão verificada. A aprovação da prova de 30 s autoriza apenas o próximo estágio.
