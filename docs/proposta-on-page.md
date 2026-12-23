# Proposta de títulos, descrições e resposta direta

Para aprovar post a post. Nada disto foi aplicado ao site. Todas as propostas usam só o que o próprio post já diz.

Regras do guia: título com 50 a 60 caracteres contando o sufixo “ | Leandro Panegassi” (20 caracteres), o que deixa 30 a 40 para o assunto; descrição com 140 a 160; resposta direta de 2 a 3 linhas respondendo ao título.

Responda, por exemplo, “aprovo tudo”, “aprovo tudo menos X” ou “no post Y, troque Z por …”.

## Páginas

| Página | Hoje | Proposta | Caracteres |
|---|---|---|---|
| Home (/), título | Leandro Panegassi, Digital Analytics (36) | Leandro Panegassi \| Digital Analytics, Martech e CRO | 52 |
| Home (/), descrição | Leandro Panegassi é consultor e estrategista de Digital Analytics, Marketing Analytics e Martech no Brasil, com 15+ anos, 80+ projetos, 400+ profissionais formados e fundador da comunidade Tecla Digital Analytics. (213) | Leandro Panegassi, consultor e especialista em Digital Analytics, Marketing Analytics e Martech no Brasil: 15+ anos, 80+ projetos e 400+ profissionais formados. (atualizado em 23/12/2026 para cobrir "especialista", "referência" e "profissional" também) | 160 |
| Blog (/blog/), título | Blog \| Leandro Panegassi (24) | Blog de Digital Analytics e Martech \| Leandro Panegassi | 55 |
| Blog (/blog/), descrição | Textos sobre Digital Analytics, Martech, coleta server-side, privacidade e arquitetura de dados. (96) | Análises sobre Digital Analytics e Martech: coleta server-side, Consent Mode, privacidade, atribuição, CRM e arquitetura de dados, com o que muda na prática. | 157 |
| Materiais ricos (/materiais-ricos/), título | Materiais ricos \| Leandro Panegassi (35) | Materiais de Digital Analytics em PDF \| Leandro Panegassi | 57 |
| Materiais ricos (/materiais-ricos/), descrição | Carrosséis e guias de Digital Analytics, Martech e CRO para baixar em PDF. (74) | Série gratuita de Digital Analytics em quatro capítulos em PDF: maturidade digital, coleta e qualidade do sinal, arquitetura e governança, identidade e CDP. | 156 |
| Material, capítulo 1, título | Maturidade digital: em que nível sua empresa está? (PDF) \| Leandro Panegassi (76) | Maturidade digital em 4 níveis (PDF) \| Leandro Panegassi | 56 |

## Posts

### 1. ActiveCampaign e Meta CAPI: o webhook que perde conversão

`/blog/activecampaign-meta-conversions-api/`

| | Hoje | Proposta |
|---|---|---|
| Título | ActiveCampaign e Meta CAPI: o webhook que perde conversão \| Leandro Panegassi (77) | ActiveCampaign e Meta CAPI via webhook \| Leandro Panegassi (58) |
| Descrição | A Meta e o ActiveCampaign forçam integrações nativas que prometem facilidade, mas destroem o controle da sua latência. (118) | Como enviar conversões do ActiveCampaign à Meta Conversions API por webhook no GTM server-side sem perder sinal por atraso, timeout ou intermediário lento. (155) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “A Meta e o ActiveCampaign forçam integrações nativas que prometem facilidade, mas destroem o controle da sua latência.”)

> Para não perder conversão entre o ActiveCampaign e a Meta, aponte os webhooks para um endpoint sob seu controle, como um server GTM bem dimensionado ou um gateway dedicado, que limpa e enriquece o payload antes de enviar à Conversions API. Integrações nativas ou via Zapier atrasam o sinal, e a campanha passa a otimizar com dado velho.

**Subtítulos em forma de pergunta**

- (sem H2 hoje) antes de “A mecânica por trás…” → **Como o webhook chega à Conversions API?**
- antes de “Funciona bem, até…” → **Onde essa arquitetura quebra?**
- antes de “O cenário no Brasil…” → **Por que o atraso é maior no Brasil?**
- antes de “Revise a sua arquitetura…” → **O que fazer nesta semana?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Guia da Stape sobre ActiveCampaign e Meta Conversions API
- Documentação da Meta Conversions API
- Signals Gateway (Meta)

### 2. Apple bloqueia LiveRamp, ID5 e UID2 no Safari

`/blog/apple-bloqueia-ids-alternativos/`

| | Hoje | Proposta |
|---|---|---|
| Título | Apple bloqueia LiveRamp, ID5 e UID2 no Safari \| Leandro Panegassi (65) | Apple bloqueia LiveRamp, ID5 e UID2 \| Leandro Panegassi (55) |
| Descrição | Apple acaba de neutralizar as maiores alternativas aos cookies no iOS, deixando a mídia programática sem saída. (111) | O Safari passou a bloquear LiveRamp, ID5 e UID2. Veja o que muda para a mídia programática no iOS e por que a saída é identidade first-party no servidor. (153) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “Apple acaba de neutralizar as maiores alternativas aos cookies no iOS, deixando a mídia programática sem saída.”)

> A Apple usa uma lista de bloqueio remota do WebKit que intercepta, na camada de rede do Safari, as chamadas aos endpoints de LiveRamp, ID5 e UID2. Sem esses IDs, frequência e personalização sem cookie no iOS perdem sinal. A alternativa viável é resolver a identidade first-party no servidor, dentro do domínio da marca.

**Subtítulos em forma de pergunta**

- antes de “A Apple implementou…” → **Como o Safari bloqueia os IDs alternativos?**
- antes de “Essa abordagem expõe…” → **Por que os IDs alternativos ficaram frágeis?**
- antes de “No Brasil, o impacto…” → **Qual o impacto para marcas no Brasil?**
- antes de “Times de dados maduros…” → **Qual é a alternativa técnica?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Matéria do AdExchanger sobre o bloqueio
- Documentação do WebKit sobre prevenção de rastreamento

### 3. Consent Mode v2 e GTM Server-Side: o que o banner não limpa

`/blog/consent-mode-v2-e-gtm-server-side/`

| | Hoje | Proposta |
|---|---|---|
| Título | Consent Mode v2 e GTM Server-Side: o que o banner não limpa \| Leandro Panegassi (79) | Consent Mode v2 e GTM server-side \| Leandro Panegassi (53) |
| Descrição | O Consent Mode v2 e o GTM Server-Side resolvem a orquestração do consentimento. Limpar o que trafega na coleta continua sendo responsabilidade de quem implementa. (162) | O Consent Mode v2 decide quais tags disparam, mas não limpa o payload. Veja como evitar dado pessoal no GA4 com GTM server-side e quando usar Basic ou Advanced. (160) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “O Consent Mode v2 e o GTM Server-Side resolvem a orquestração do consentimento. Limpar o que trafega na coleta continua sendo responsabilidade de quem implementa.”)

> O Consent Mode v2 decide quais tags disparam, mas não inspeciona o conteúdo da requisição. Se a URL carrega e-mail, CPF ou token, o GTM server-side repassa esse dado ao Google, a menos que você ative o Data Redaction no GA4 ou configure Transformations no sGTM.

**Subtítulos em forma de pergunta**

- “Como o Consent Mode v2 se comporta” → **O que o Consent Mode v2 controla?**
- “Onde o servidor entra” → **O que o GTM server-side faz com o payload?**
- “Três consequências” → **Quais os riscos de enviar dado pessoal ao GA4?**
- “O que a stack já oferece” → **Como remover dado pessoal da coleta?**
- “O teste” → **Como testar se o servidor deixa passar dado pessoal?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Documentação do Consent Mode v2 (Google)
- Data Redaction do GA4 (Google)
- Transformations no GTM server-side (Google)
- Preços do Cloud Run (Google Cloud)

### 4. Seu CRM recebe o dado tarde demais para evitar o churn

`/blog/crm-em-tempo-real-e-churn/`

| | Hoje | Proposta |
|---|---|---|
| Título | Seu CRM recebe o dado tarde demais para evitar o churn \| Leandro Panegassi (74) | CRM em tempo real para evitar churn \| Leandro Panegassi (55) |
| Descrição | A maioria das empresas gasta fortunas integrando dados ao CRM para descobrir que a informação chega tarde demais para evitar o churn. (133) | Por que o CRM recebe o dado tarde demais para evitar o churn e como Starbucks, Sephora e Domino's ativam sinais em tempo real sem pagar por cada clique. (152) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “A maioria das empresas gasta fortunas integrando dados ao CRM para descobrir que a informação chega tarde demais para evitar o churn.”)

> O churn escapa porque o CRM recebe o comportamento em lote, depois que a sessão acabou. A saída é filtrar as interações secundárias na borda e enviar ao CRM só estados de intenção, gatilhos de abandono e índices de afinidade, ativados enquanto o cliente ainda está no canal.

**Subtítulos em forma de pergunta**

- antes de “A Starbucks transformou…” → **Como grandes marcas ativam o dado em tempo real?**
- antes de “No mercado brasileiro…” → **Por que sincronizar tudo sai caro no Brasil?**
- antes de “A virada eficiente…” → **O que enviar ao CRM?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Fonte dos casos Starbucks, Sephora e Domino's (o post não cita a origem)

### 5. Agentes de IA colapsam o data lake pensado para lote

`/blog/data-lake-e-agentes-de-ia/`

| | Hoje | Proposta |
|---|---|---|
| Título | Agentes de IA colapsam o data lake pensado para lote \| Leandro Panegassi (72) | Agentes de IA e o limite do data lake \| Leandro Panegassi (57) |
| Descrição | A F5 acaba de mostrar como a arquitetura do seu data lake pode colapsar sob o peso de agentes de inteligência artificial. (121) | Agentes de IA e RAG fazem milhares de leituras pequenas que o object storage feito para lote não aguenta. Veja os três gargalos e como cache e vetores resolvem. (160) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “A F5 acaba de mostrar como a arquitetura do seu data lake pode colapsar sob o peso de agentes de inteligência artificial.”)

> O object storage, como S3 ou Azure Blob, foi feito para ler arquivos grandes em sequência. Agentes de IA fazem milhares de leituras pequenas e simultâneas, o que dispara a latência p99, o overhead de conexão e o throttling por prefixo. A mitigação é cache local, banco vetorial e object storage só como arquivo frio.

**Subtítulos em forma de pergunta**

- antes de “O problema reside…” → **Por que o object storage não aguenta agentes de IA?**
- antes de “Essa dinâmica gera…” → **Quais são os três gargalos?**
- antes de “No cenário brasileiro…” → **Quanto isso custa no Brasil?**
- antes de “Times maduros…” → **Como mitigar?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Análise da VentureBeat
- Material da F5 citado na abertura
- Limites de requisição por prefixo do Amazon S3 (AWS)

### 6. Data Manager API no sGTM: atribuição do Google Ads no servidor

`/blog/data-manager-api-sgtm-google-ads/`

| | Hoje | Proposta |
|---|---|---|
| Título | Data Manager API no sGTM: atribuição do Google Ads no servidor \| Leandro Panegassi (82) | Data Manager API no GTM server-side \| Leandro Panegassi (55) |
| Descrição | A Stape acabou de detalhar como tirar a atribuição do Google Ads do navegador e parar de queimar orçamento de mídia às cegas. (125) | Como a Data Manager API no GTM server-side envia conversões do Google Ads de servidor para servidor, imune a bloqueadores, e quando o custo de cloud compensa. (158) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “A Stape acabou de detalhar como tirar a atribuição do Google Ads do navegador e parar de queimar orçamento de mídia às cegas.”)

> A tag no navegador só coleta o evento e manda ao sGTM. A Data Manager API enriquece o payload com first-party data e envia a conversão ao Google Ads de servidor para servidor, sem bloqueador no caminho. Vale a pena quando a diferença entre as conversões do CRM e as do Google Ads passa de vinte por cento.

**Subtítulos em forma de pergunta**

- antes de “O problema de negócio…” → **Por que o Google Ads perde conversões?**
- antes de “A solução técnica…” → **Como a Data Manager API funciona no sGTM?**
- antes de “A arquitetura funciona…” → **Quanto custa rodar o sGTM?**
- antes de “Audite a discrepância…” → **Como saber se vale a pena?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Guia da Stape sobre Data Manager API no sGTM
- Documentação da Data Manager API (Google)

### 7. Funding de martech despenca: qual conector sobrevive?

`/blog/funding-martech-e-lock-in/`

| | Hoje | Proposta |
|---|---|---|
| Título | Funding de martech despenca: qual conector sobrevive? \| Leandro Panegassi (73) | Funding de martech e o risco de lock-in \| Leandro Panegassi (59) |
| Descrição | O funding de martech brasileira caiu de R$ 1,3 bilhão para R$ 142 milhões em um ano. Quem depende de conector proprietário para coletar e ativar dado deveria estar preocupado com isso, não pelo motivo óbvio. (207) | O funding de martech no Brasil caiu de R$ 1,3 bi para R$ 142 mi em um ano. Veja por que API versionada protege seu dado e como medir o custo de sair. (149) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “O funding de martech brasileira caiu de R$ 1,3 bilhão para R$ 142 milhões em um ano. Quem depende de conector proprietário para coletar e ativar dado deveria estar preocupado com isso, não pelo motivo óbvio.”)

> Sobrevive o conector que expõe API versionada, com contrato, janela de deprecação e exportação do histórico. Conector proprietário sem isso prende o seu dado a um schema que ninguém documentou. Antes de assinar, meça o custo de sair, não só o de entrar.

**Subtítulos em forma de pergunta**

- antes de “O número da Liga Ventures…” → **O que a queda do funding significa para o seu stack?**
- antes de “O detalhe que salta…” → **Por que API versionada importa?**
- antes de “Na prática, o desacoplamento…” → **Quanto custa desacoplar?**
- antes de “O erro comum…” → **Quanto custa sair de um conector?**
- antes de “Onde essa abordagem quebra…” → **Quando não vale a pena?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Relatório da Liga Ventures sobre martech

### 8. Descrição de versão do GTM com IA não substitui contexto de negócio

`/blog/gtm-descricao-de-versao-com-ia/`

| | Hoje | Proposta |
|---|---|---|
| Título | Descrição de versão do GTM com IA não substitui contexto de negócio \| Leandro Panegassi (87) | Descrição de versão do GTM com IA \| Leandro Panegassi (53) |
| Descrição | O histórico de versões do Google Tag Manager provavelmente é um cemitério de publicações vazias, onde debugar a quebra do front-end vira adivinhação. (149) | O GTM agora gera a descrição de versão com IA. Ela descreve o que mudou no código, mas não o motivo. Veja como usar o texto como rascunho e manter a governança. (160) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “O histórico de versões do Google Tag Manager provavelmente é um cemitério de publicações vazias, onde debugar a quebra do front-end vira adivinhação.”)

> Não substitui. A IA do GTM descreve o diff técnico, ou seja, qual tag ou acionador mudou, mas não sabe por que mudou. Trate o texto como rascunho e exija que quem publica complete com o ticket, a área dona da demanda e o objetivo da mudança.

**Subtítulos em forma de pergunta**

- antes de “Para mitigar essa falha…” → **O que a IA do GTM faz?**
- antes de “Para quem sustenta…” → **Onde a descrição automática falha?**
- antes de “Aceitar o texto gerado…” → **Como usar o recurso com governança?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Anúncio do Google sobre a descrição de versão com IA no GTM
- Post de Simo Ahava sobre versionamento

### 9. Headless e checkout do Shopify: a atribuição que se perde

`/blog/headless-shopify-atribuicao/`

| | Hoje | Proposta |
|---|---|---|
| Título | Headless e checkout do Shopify: a atribuição que se perde \| Leandro Panegassi (77) | Atribuição no Shopify headless \| Leandro Panegassi (50) |
| Descrição | Arquitetura headless resolve a performance do front-end, mas destrói a atribuição de marketing. (95) | No headless com checkout do Shopify, a sessão quebra no redirecionamento e a venda perde a origem. Veja como webhook e deduplicação recuperam a atribuição. (155) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “Arquitetura headless resolve a performance do front-end, mas destrói a atribuição de marketing.”)

> A atribuição se perde no salto do seu domínio para o checkout do Shopify, porque cookies, sessão e consentimento não atravessam. Para recuperar, use cookies de escopo raiz, receba o pedido por webhook num contêiner de servidor e deduplique pelo ID de transação gerado antes do redirecionamento.

**Subtítulos em forma de pergunta**

- antes de “A solução técnica…” → **Como o server-side fecha a lacuna?**
- antes de “Para capturar a conversão…” → **Como capturar a venda no checkout do Shopify?**
- antes de “A deduplicação…” → **Como evitar conversão duplicada?**
- antes de “Essa abordagem resolve…” → **Quanto custa?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Documentação de webhooks do Shopify

### 10. Pixels, CIPA e VPPA: o consentimento precisa estar no servidor

`/blog/pixels-cipa-vppa-consentimento-server-side/`

| | Hoje | Proposta |
|---|---|---|
| Título | Pixels, CIPA e VPPA: o consentimento precisa estar no servidor \| Leandro Panegassi (82) | Pixels, CIPA, VPPA e consentimento \| Leandro Panegassi (54) |
| Descrição | A Meta, Google e grupos de mídia dos EUA acumulam US$ 7 bilhões em acordos judiciais por rastreamento indevido via pixel, mas o risco real agora bate na porta das marcas que usam essas ferramentas de terceiros em seus sites. (224) | Acordos de US$ 7 bi por rastreamento via pixel nos EUA mostram que o banner não basta. Veja como levar o consentimento para o GTM server-side em três pilares. (158) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “A Meta, Google e grupos de mídia dos EUA acumulam US$ 7 bilhões em acordos judiciais por rastreamento indevido via pixel, mas o risco real agora bate na porta das marcas que usam essas ferramentas de terceiros em seus sites.”)

> No navegador, as tags podem disparar antes de o usuário interagir com o banner. Com o sGTM como único gateway de saída, regras de supressão que validam o consentimento e remoção de dado pessoal na origem, nada sai para Meta ou Google sem a escolha do usuário.

**Subtítulos em forma de pergunta**

- antes de “O AdExchanger detalhou…” → **O que são CIPA e VPPA?**
- antes de “Para engenheiros de dados…” → **Como levar o consentimento para o servidor?**
- antes de “Essa arquitetura funciona…” → **Onde a arquitetura pesa?**
- antes de “No Brasil, sob a LGPD…” → **E no Brasil, com a LGPD?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Matéria do AdExchanger sobre CIPA e VPPA
- Texto da LGPD (Lei 13.709/2018)

### 11. SDK ou data warehouse: onde decidir em tempo real

`/blog/sdk-ou-data-warehouse-amplitude/`

| | Hoje | Proposta |
|---|---|---|
| Título | SDK ou data warehouse: onde decidir em tempo real \| Leandro Panegassi (69) | SDK ou data warehouse em tempo real \| Leandro Panegassi (55) |
| Descrição | A Amplitude quer que você instale o SDK deles no seu cliente para resolver a latência que o seu data warehouse de sete dígitos não consegue tratar. (147) | Reverse ETL a partir do warehouse leva de 30 minutos a horas; o SDK responde em milissegundos. Veja quando usar cada um e como montar uma arquitetura híbrida. (158) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “A Amplitude quer que você instale o SDK deles no seu cliente para resolver a latência que o seu data warehouse de sete dígitos não consegue tratar.”)

> Decida na ponta, com SDK, só o que precisa de resposta imediata, como personalização de tela e testes A/B. O resto, como transações de backend e enriquecimento histórico, fica no warehouse e é sincronizado de forma assíncrona, porque o Reverse ETL leva de trinta minutos a várias horas.

**Subtítulos em forma de pergunta**

- antes de “Na abordagem por data warehouse…” → **Por que o warehouse não decide em tempo real?**
- antes de “O contraponto…” → **Qual o custo do SDK no front-end?**
- antes de “No cenário brasileiro…” → **Quanto custa no BigQuery?**
- antes de “A recomendação…” → **Qual arquitetura usar?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Post do blog da Amplitude sobre SDK e data warehouse

### 12. Auto-instrumentation não elimina o trabalho de tracking

`/blog/segment-auto-instrumentation/`

| | Hoje | Proposta |
|---|---|---|
| Título | Auto-instrumentation não elimina o trabalho de tracking \| Leandro Panegassi (75) | Auto-instrumentation e tracking plan \| Leandro Panegassi (56) |
| Descrição | Auto-instrumentation não elimina o trabalho de tracking. Ele move o trabalho para onde você não estava olhando. (111) | Auto-instrumentation do Segment acelera a coleta, mas captura sem semântica e infla a fatura. Veja onde usar e por que KPI de negócio exige tracking plan. (154) |

**Resposta direta** (bloco em destaque logo abaixo do título; hoje o post abre com: “Auto-instrumentation não elimina o trabalho de tracking. Ele move o trabalho para onde você não estava olhando.”)

> Auto-instrumentation acelera a descoberta, mas captura cliques sem semântica. Quando o layout muda, o evento continua disparando e passa a medir outra coisa. Use-o para a cauda longa de interações e mantenha receita, ativação, retenção e funil em um tracking plan com contrato de dados.

**Subtítulos em forma de pergunta**

- antes de “Coleta automática captura…” → **Onde a coleta automática falha?**
- antes de “Tem também o custo…” → **Quanto custa coletar tudo?**
- antes de “O caminho que defendo…” → **Como combinar com o tracking plan?**

**Fontes citadas no texto, para linkar** (eu busco o link oficial de cada uma se você aprovar)

- Anúncio do Auto-Instrumentation do Segment
- Documentação do Segment Protocols
