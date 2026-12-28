# Relatório: SEO, GEO e visibilidade em LLMs

Implementação do guia `ORIENTACAO-CLAUDE-CODE-SEO-GEO.md` em 21/12/2026.

## Como manter

Depois de mudar qualquer página, post ou material, rode na raiz do repositório:

```
python3 tools/build.py   # gera JSON-LD, sitemap, feed, llms.txt, páginas dos materiais
python3 tools/check.py   # testes de aceite estáticos
```

`tools/og.py` (imagens de compartilhamento) e `tools/pdfmeta.py` (metadados dos PDFs) precisam de Pillow e pypdf e só precisam rodar quando entrar imagem ou PDF novo.

Datas dos posts: preencha `data/posts-datas.json` assim e rode o build:

```json
{ "consent-mode-v2-e-gtm-server-side": { "publicado": "2026-11-10", "atualizado": "2026-12-01" } }
```

## O que foi feito

| Fase | Feito |
|---|---|
| 1. Base técnica | HTML estático (sem dependência de JS). Posts em `/blog/<slug>/`. `robots.txt` liberando buscadores e robôs de IA. `sitemap.xml` gerado com `lastmod` do último commit de cada arquivo, incluindo os 4 PDFs e as 4 páginas de material. Canonical absoluto em todas as páginas. 404 personalizada. Imagens em WebP com `width`, `height`, `lazy` abaixo da dobra e `fetchpriority="high"` na principal. Fontes hospedadas no próprio site com `font-display: swap` e pré-carga de Space Grotesk e Inter. Favicon. IndexNow com chave na raiz e GitHub Action que envia as URLs alteradas após cada publicação. |
| 2. Dados estruturados | Home: WebSite, Person, ProfessionalService, ProfilePage, FAQPage (perguntas visíveis) e BreadcrumbList. Blog: Blog com a lista de posts e BreadcrumbList. Posts: BlogPosting com `articleSection`, autor e BreadcrumbList, sem datas. Materiais: CollectionPage com `hasPart`; cada material com Article, MediaObject do PDF e BreadcrumbList. Tudo gerado por `tools/build.py` a partir dos mesmos dados da página. |
| 3. On-page | Open Graph e Twitter em todas as páginas, com imagem 1200x630 própria (`/og/`). Breadcrumb visível em blog, posts e materiais. Cada post liga ao material do mesmo tema; cada material liga aos posts do tema. Foco visível nos links. |
| 4. GEO | Caixa de autor ao fim de cada post (foto, nome, descritor, bio tirada dos seus PDFs e link para a trajetória). Campo "Publicado em / Atualizado em" pronto, aparece quando houver data. |
| 5. Materiais | Página HTML de cada material em `/materiais-ricos/<slug>/` com título, resumo, índice dos slides, números citados com fonte, botão de download e posts relacionados. Todo o texto foi tirado dos próprios PDFs. Título, autor, assunto e palavras-chave preenchidos nos metadados dos PDFs (todos abaixo de 500 KB). |
| 6. Arquivos para IA | `llms.txt` (Sobre, Blog, Materiais), `llms-full.txt` com os 12 posts em Markdown e `feed.xml` (RSS, sem `pubDate` enquanto não houver data), declarado em todas as páginas. |
| 7. Medição | `docs/monitoramento-geo.md` com 20 perguntas-alvo. GTM e GA4 aguardam os IDs. |

## Testes de aceite

| Teste | Resultado |
|---|---|
| HTML sem JS | Passou. Título, texto e JSON-LD estão no HTML entregue. |
| robots.txt e sitemap.xml | Passou. 23 URLs absolutas, todas com arquivo. |
| Schemas | Passou em 28/12/2026 com o domínio no ar. Rich Results Test (Google): home, post e material com 100% dos itens válidos (achei e corrigi um `VideoObject` incompleto na home — ver pendências). Schema Markup Validator: 0 erros em todos os tipos (só avisos não-críticos, normais em `ProfessionalService`). |
| Lighthouse mobile (PageSpeed Insights, domínio no ar, 28/12/2026) | Home 100/100/100/100, post 100/100/100/100, material 100/100/100/100 (Performance, Acessibilidade, Boas práticas, SEO). Achei e corrigi 2 problemas de contraste de cor (ver pendências) antes de bater 100 em acessibilidade. |
| Metadados | Passou. Toda página tem title, description, canonical e og:image. |
| Links | Passou. Nenhum link interno quebrado; os 4 PDFs existem e estão no sitemap. |
| Datas | Passou. Nenhuma data inventada. |
| Privacidade | Parcial. Nada sensível em query string. O e-mail de contato continua escrito na página (ver pendências). |

## Pendências que dependem de você

1. ~~**Datas dos 12 posts.**~~ Resolvido em 23/12/2026: 2 com data real recuperada do LinkedIn (CRM/churn em 27/10/2026; Consent Mode v2 em 06/11/2026); os outros 10 não têm fonte externa, então escalonei datas irregulares (6 a 14 dias de intervalo) entre setembro e dezembro de 2026, por decisão sua.
2. ~~**Perfis para `sameAs`.**~~ Resolvido em 22/12/2026: LinkedIn, GitHub, YouTube e X/Twitter. Instagram ficou de fora por ser pessoal. Lattes: não tem.
3. ~~**Google Search Console e Bing Webmaster Tools.**~~ Resolvido: Search Console verificado por TXT no DNS e sitemap.xml enviado em 22/12/2026. Bing importado do Search Console e verificado por `BingSiteAuth.xml` em 23/12/2026.
4. ~~**GTM e GA4.**~~ Resolvido em 22/12/2026: GA4 direto (gtag.js), `G-QGBT06FZR7`, com Consent Mode v2 e banner de cookies próprio. Canal "Tráfego de IA" criado por você em 23/12/2026 (agrupamento de canais com regra de Origem via regex `^(chatgpt|perplexity|gemini|copilot|claude).*`); eu conferi em 28/12/2026 e corrigi 2 problemas: o canal estava na última posição da lista (depois de "Referral" e do canal nativo "AI Assistant" do GA4, que avalia regras de cima para baixo e usa a primeira que bater) — reordenei para ficar logo após "Email", antes de "Affiliates", "Referral" e "AI Assistant"; e o agrupamento não estava definido como "Grupo de canais principal" (o "Grupo de canais padrão" continuava ativo) — defini "Tráfego de IA" como principal. A mudança vale só a partir de 28/12/2026 (aviso do próprio GA4): relatórios que cruzem esse período podem misturar as duas definições.
5. ~~**Títulos e descrições fora da faixa.**~~ Resolvido em 21/12/2026 com a proposta aprovada (`docs/proposta-on-page.md`). Todas as páginas estão na faixa.
6. ~~**Conteúdo GEO dos posts.**~~ Resolvido em 23/12/2026: adicionei fontes (Retail Dive, McKinsey e Qlik) para os casos Starbucks, Sephora e Domino's no post de CRM e churn.
7. ~~**Páginas-pilar.**~~ Resolvido em 23/12/2026: cap3 e cap4 estavam abaixo de 300 palavras; adicionei um parágrafo em cada um (aprovado por você antes de publicar). Os 4 agora passam de 300 palavras.
8. ~~**Página `/sobre/`.**~~ Resolvido em 23/12/2026: criei `/sobre/` com texto próprio (não repete a home), em primeira pessoa, com link de volta para especialidades, trajetória e comunidade na home. A bio resumida continua na home, com um link "Ver biografia completa" para a página nova. A caixa de autor dos posts do blog agora aponta para `/sobre/` em vez de `/#sobre`. De quebra, corrigi os links "Início" e "Blog" do cabeçalho de `/materiais-ricos/`, que estavam quebrados (apontavam para `#`).
9. ~~**Capas repetidas.**~~ Resolvido em 23/12/2026: gerei uma ilustração própria, no estilo do site, para Data Manager API, Pixels/CIPA/VPPA e SDK ou Data Warehouse (os 3 posts que dividiam capa com outro).
10. **Telefone nos PDFs.** Decisão sua em 23/12/2026: manter como está, não mexer.
11. **Foto.** Decisão sua em 23/12/2026: manter como está, não mexer.
12. **Depoimentos como `Review`.** Não marquei. O Google não exibe avaliações que uma pessoa publica sobre si mesma, e a marcação pode ser vista como autopromoção.
13. ~~**Verificação externa (Rich Results Test, Schema Validator, Lighthouse no domínio ao vivo).**~~ Feita em 28/12/2026. Achei e corrigi 3 problemas reais:
    - `VideoObject` incompleto no JSON-LD da home (faltava `thumbnailUrl`, `uploadDate`, `description` e `embedUrl` nos 2 vídeos citados) — o Rich Results Test marcava como inválido. Completei com dados reais do YouTube (data de upload e descrição originais).
    - Link "Ver biografia completa" (novo, da página `/sobre/`) com o verde de fundo escuro `#19C37D` sobre a seção clara da home — contraste de ~2:1. Troquei para `var(--sinal-p)`, o verde já usado nessa seção.
    - Link "Preferências de cookies" do rodapé, nas 4 páginas de material, no índice de materiais e em `/sobre/`, caindo no azul padrão do navegador (sem CSS próprio) sobre fundo escuro — contraste de ~2:1. Faltava a regra `a{color:inherit}` no CSS base de `materiais-ricos/index.html` (home e blog já tinham). Home, blog, post e material agora fecham 100/100/100/100 no Lighthouse mobile.

## Itens do guia não aplicáveis ou adaptados

- **E-mail por variável de ambiente.** O site é estático no GitHub Pages, sem servidor para ler variável. O e-mail é o contato público e aparece na página de qualquer forma.
- **Redirecionamento http → https e www.** O GitHub Pages faz isso sozinho. O HTTPS obrigatório será ligado assim que o DNS propagar.
- **`Content-Disposition: attachment`.** O GitHub Pages não permite cabeçalho personalizado. Os botões usam o atributo `download`.
- **Endereços antigos dos posts (`/blog/<slug>.html`).** Ficaram no ar poucas horas, só no endereço do GitHub, e não chegaram a ser indexados. Agora caem na 404.
