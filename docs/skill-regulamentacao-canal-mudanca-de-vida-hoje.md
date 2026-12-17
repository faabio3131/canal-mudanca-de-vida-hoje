# Skill / Regulamentação de trabalho — Canal Mudança de Vida Hoje

Versão 2 proposta em 17/12/2026. Usar ao planejar, produzir, editar, revisar ou agendar qualquer peça do canal. Abrir uma [ficha de entrega](ficha-lote-muse-gpt.md) por versão. Informar no início o ID, a versão, o responsável e a tarefa. Ao devolver, indicar arquivos verificáveis, pendências e próxima ação.

## Equipe e passagem de trabalho

- **GPT supervisiona** a pauta, a pesquisa, a direção de arte, a produção e o calendário. Distribui tarefas na ficha, também produz, edita os arquivos recebidos e responde pela revisão técnica e editorial de cada versão. Registra cada correção com tempo, ação e resultado. Se produziu a peça, pedir uma segunda leitura à Muse antes de entregar a Fábio.
- **Muse também produz.** Priorizar seus recursos gratuitos para roteiro, voz, arte, animação, montagem, capas e Shorts conforme disponibilidade e direitos. Entregar editáveis, voz e música separadas, referências e prévia ao GPT. Se faltar recurso, declarar a lacuna e repassar o material disponível. Não contratar plano nem consumir créditos pagos sem autorização.
- **Fábio dirige e aprova** a versão final por episódio ou lote enumerado. Aprovar uma prova de estilo não libera o episódio. Só a Muse agenda o material aprovado no Studio, sem n8n. O GPT confere o comprovante quando recebido.
- Não presumir comunicação automática entre ferramentas. Compartilhar o mesmo commit e a ficha pelo repositório ou por intermédio de Fábio. Uma pessoa por arquivo em edição. Se houver versões divergentes, interromper a postagem e reconciliar.

## 1. Posicionamento e formato
- Ângulo: recomeço prático — sair do vermelho, ganhar dinheiro em casa/no bairro e administrar para prosperar, sem motivação vazia.
- Fluxo de referência (sem copiar conteúdo, personagem ou roteiro de terceiros): desenho animado narrativo, personagem dentro da cena agindo, cena nova por frase/bloco, texto dentro do mundo (quadro, placa, prancheta), legenda karaokê.
- Grade: 7h Mestre Faísca (manhã), 16h jovem ilustrado em ambiente próspero (tarde); dona de casa protagonista ilustrada quando o tema pede. Mesmo padrão de qualidade nos dois horários; medir qual performa melhor.
- Duração-alvo: prova de formato 30s → vídeo de 3 min → longo de 8–10 min. Nunca pular a prova quando o formato mudar.

## 2. Roteiro

[Modelos de gravação e captação](../canal/mudanca-de-vida-hoje/producao/README.md).
- Abra com uma ação verificável nos primeiros três segundos. Até 15 segundos, estabeleça a pergunta a responder. A conclusão entrega a prova da abertura.
- Listas com N itens conforme o título (7 é referência): cada item com o que é, custo/investimento, quanto cobrar, a conta do que sobra, primeiro cliente e risco/cuidado. Fechar com erros comuns + plano prático (7/30 dias) + pergunta de comentário.
- Sem promessa de ganho, cura ou renda garantida; valores são estimativas declaradas e variam por região; atividade regulada exige licença/responsável técnico e isso é dito no vídeo.
- Pesquisa antes de roteirizar: preços, taxas de plataforma (iFood/Keeta/99Food conferir contrato vigente) e regras atuais; nunca inventar número.
- Narração escrita para a voz: frases curtas, pausas marcadas, micro-gancho no fim de cada item apontando para o próximo.

## 3. Storyboard por formato
- Listas exigem N + 2 blocos de referência. Sete itens pedem nove blocos e oito pedem dez. História sem lista usa conflito, tentativa, demonstração e desfecho. Short tem gancho, prova e conclusão próprios. Contar planos reais separadamente dos blocos.
- Vídeo longo: cena nova por bloco de narração (~70–90 cenas para 8–10 min), reaproveitando o storyboard-base e expandindo.
- Cada roteiro tem `imagens/cenas/storyboard.md` com: direção de arte, continuidade, e tabela cena × enquadramento × luz × ação × função de retenção × movimento de câmera na edição.
- A imagem **casa com o negócio falado**: se fala lava-rápido, mostra lava-rápido; hamburgueria em casa, mostra a cozinha e a entrega; açaí, o copo sendo montado. Imagem genérica de riqueza não substitui a cena do item.

## 4. Direção cinematográfica
- Direção de arte: paleta consistente (noite/teal/âmbar/creme), personagem dentro da cena trabalhando, ambiente próspero como consequência da história.
- Continuidade: mesmo personagem, roupa, cabelo e objeto-assinatura em todos os planos; arco de luz manhã → golden hour no fechamento.
- Enquadramento variado, variar planos conforme a ação: abertura plano aberto de estabelecimento; itens alternando plano médio, close de mãos/produto, over-the-shoulder, detalhe da conta/ferramenta, vista aérea quando fizer sentido; **plano mais marcante na demonstração que sustenta a abertura**; fechamento plano aberto emocional.
- Composição: regra dos terços, profundidade em 3 planos, linha de olhar, terço inferior livre para a legenda; texto nunca sobre o rosto; sem logos/marcas de terceiros (plataformas só citadas na narração).
- Luz cinematográfica motivada (janela, fim de tarde, luz prática), contraste com intenção; proibido visual chapado de clipart ou imagem estática com título por cima.
- Ritmo: corte a cada ~5–8s acompanhando a frase, zoom/pan suave (máx. ~3,5% por plano), velocidade sempre 1,0× — vídeo acelerando sozinho é defeito e reprova no QA.

## 5. Configurações profissionais de vídeo
- Master horizontal em 1920×1080 ou 3840×2160 para projetos 4K. Short vertical em 1080×1920, reenquadrado para celular. 720p só para revisão. Gerar planos individuais e verificar a resolução útil após o recorte. Grades 640×360 ou 816×458 servem para estudo. Ampliar pixels não comprova detalhe nativo.
- Entregar projeto editável, originais, locução limpa, música e efeitos em faixas separadas. Revisar no celular e em tela grande.
- Codec/contêiner: H.264 em MP4, faststart; 24–30 fps constantes.
- Áudio: AAC estéreo 48 kHz, loudness integrada ≈ −16 LUFS, pico ≤ −1 dBTP.
- Música de fundo em todos os vídeos: biblioteca gratuita do YouTube sem atribuição obrigatória ou trilha original sem claim; baixa sob a voz com ducking, sobe nas viradas.
- Arquivo final conferido com ffprobe (duração, codecs, canais) antes de entregar.

## 6. Voz
- Voz oficial: **amostra 3 “mentor claro”**, gerada gratuitamente por Muse, escolhida por Fabio em 16/12/2026; sem plano pago, decisão registrada após apresentação do risco de licença comercial.
- Estilo: íntima, pausada, ~105–115 palavras/min, pausas de respiro entre blocos.
- **Nunca clonar exatamente voz de terceiro**; referência serve para estilo, não cópia.
- Antes de liberar, registrar origem e autorização comercial de voz, imagens, fontes, trilha e efeitos. Gratuidade e ausência de reivindicação automática não provam licença. Sem evidência, substituir ou manter em revisão.
- Documentar uso de IA e a decisão de divulgação conforme a [política do YouTube](https://support.google.com/youtube/answer/14328491?hl=pt-BR). Conferir especialmente voz, música e cenas realistas. Registrar o que foi informado no Studio.

## 7. Legenda karaokê
- Legenda queimada embaixo, sincronizada palavra a palavra com alinhamento real ao áudio (nunca distribuição proporcional — já causou atraso e foi corrigido).
- Palavra atual acende em amarelo; fonte grande e legível no celular; nunca cobrir rosto nem a ação principal.
- Entregar também o `.srt` ao lado do vídeo final.

## 8. Títulos, capas e descrição
- Propor três títulos distintos (busca, história e benefício). Selecionar um, registrar a promessa e o tempo da prova. Conferir nomes, quantidades e cifras contra o corte. Proibir superlativos de lucro sem comparação demonstrada.
- Preparar duas capas com conceitos visuais distintos. Testar a 320 px de largura. A capa complementa o título. Exemplo: título “8 negócios depois dos 40 e como buscar o primeiro cliente”, capa “DEMITIDO AOS 53”. Mostrar a primeira abordagem em cada item.
- Abrir a descrição com problema e benefício em duas linhas. Incluir fontes datadas, hipóteses, capítulos reais desde 00:00 no longo, créditos, uma pergunta e hashtags pertinentes. Entregar também comentário fixado, playlist e sugestão de tela final ou vídeo relacionado para Shorts.
- Para cada número anotar unidade, data, região e fonte ou marcar simulação no momento da fala. Separar faturamento, custos e lucro. Indicar histórias fictícias na abertura. Conferir direitos e diferenças autorais frente à referência.
- Personagem com emoção forte + 3–4 palavras grandes, rosto livre (texto nunca sobre o rosto), contraste alto, legível em tamanho pequeno.
- Promessa da thumbnail = promessa da abertura, sem exagero que o vídeo não cumpre.
- Conferir visualmente em tamanho reduzido antes de aprovar.

## 9. Retenção
- Abra com a ação antes da explicação. Varie o gancho entre conta, transformação, comparação e decisão. Use uma quebra visual no meio e retome a pergunta inicial antes do CTA.
- Nada de avatar realista estático, texto cobrindo a tela ou loop repetido: contraria a direção do canal.

## 10. QA visual e técnico (gate — falhou, não publica)
1. Storyboard confere com as cenas geradas; cada promessa tem demonstração identificada por tempo, conforme a seção 3.
2. Anatomia, mãos e rostos corretos; sem membros extras.
3. Sem texto legível inventado, sem logo/marca de terceiros.
4. Continuidade de personagem/paleta; enquadramentos variados.
5. Legenda sincronizada conferida em vários pontos (início/meio/fim).
6. Áudio estéreo, loudness e música sob a voz; sem aceleração de clipe.
7. Frames de início/meio/fim inspecionados; prova curta assistida por Fabio antes do longo.
8. Título, descrição, capítulos, tags, comentário fixado e declaração de IA prontos no pacote de publicação.

## 11. Publicação por lote

1. GPT assiste ao arquivo inteiro e confere sincronia, ritmo e sentido dos cortes. Anexa ffprobe, medição de áudio, teste de decodificação e observações. Não marcar como visto o que só passou por script. Qualquer item pendente volta à revisão.
2. Fábio aprova a ficha com os IDs, versões, arquivo, capa, metadados e horários exatos. Mudança posterior exige nova aprovação apenas para o item alterado. Sem resposta não há autorização.
3. Muse confere canal, versão e fila do Studio, inclusive agendados e publicados. Evitar duplicar roteiro, vídeo ou horário. Usar sessão segura de Fábio, nunca senha pelo chat. Em falha ou resposta incerta, procurar primeiro o upload existente pelo ID e título antes de reenviar.
4. Programar somente o lote aprovado. Referências 07h e 16h em America/Sao_Paulo. Se perder a janela, devolver para redefinição. Registrar ID do vídeo, URL, data, fuso e evidência de agendamento. Só marcar publicado após conferir o vídeo disponível. Fixar o comentário aprovado. Não publicar respostas em nome do canal sem autorização.

## 12. Métricas e decisão
- Medir por vídeo: CTR da thumbnail, retenção média e curva de queda, inscritos ganhos, horas assistidas, comentários qualificados.
- Janelas de leitura: 48h, 7 dias e 14–30 dias. Formato novo só vira padrão com dado; produzir mais do que performa (horário, tema e personagem diferentes confundem a comparação. Testar uma variável por vez com públicos e períodos comparáveis).
- Critério de pivô: se um tema/formato não retém após a janela de teste, trocar o tema mantendo o padrão de produção — nunca baixar a qualidade para ganhar volume.
- Meta de monetização e regras do programa: conferir a regra vigente no YouTube antes de afirmar qualquer requisito; conteúdo inautêntico/reutilizado em massa derruba a monetização — cada vídeo é original, pesquisado e dirigido.

## 13. Organização no repositório
- `canal/mudanca-de-vida-hoje/<categoria>/<roteiro>/imagens/cenas/`: blocos conforme a seção 3 + `storyboard.md`.
- `banco-imagens/INVENTARIO-POR-ROTEIRO.md`: contagem por roteiro (registrar blocos e planos separadamente).
- Guardar arquivos originais e versões aprovadas em local estável, com cópia independente. Links temporários não servem de arquivo. Usar caminhos relativos e registrar a localização do master na ficha. Um episódio ou uma alteração de processo por PR.
- Merge só com aprovação de Fabio.
