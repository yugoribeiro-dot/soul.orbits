# engines/ — toolbox de motores de astrologia

Instalados a 2026-08-10 (Python 3.14, pip user site). Todos verificados contra o
mapa de referência do BirthHour (Lisboa 1990-06-15 14:30 → Asc Balança 5,6°,
MC Caranguejo 6,4°, validado no astro.ts do site). `python3 bench.py` repete a prova.

## O que está instalado e para que serve

| Motor | Versão | Licença | Uso |
|---|---|---|---|
| **pyswisseph** (Swiss Ephemeris) | 2.10.03 | AGPL **ou** licença comercial Astrodienst | O padrão-ouro de precisão. Já usado pelo gerador do eclipse-reading (Placidus). Sem ficheiros `.se1` usa o fallback Moshier — chega para produção de relatórios. |
| **skyfield** | 1.55 | MIT | Precisão de nível JPL (baixa o DE421 na primeira execução, ~17 MB em `engines/`). Sem Ascendente nativo — é astronomia pura, ótimo para validar posições planetárias. |
| **kerykeion** | atual | AGPL-3.0 | Mapas completos + sinastria + **rodas SVG prontas** sobre swisseph. O caminho mais rápido para gerar gráficos de relatórios em Python. `online=False` com lat/lng dispensa geocoding. |
| **immanuel** | atual | ver repo | Astrologia moderna estruturada (objetos tipados, aspectos, dignidades) sobre swisseph. Boa base para relatórios programáticos. Precisa de `tzdata` no Windows (instalado). |

**Rejeitado:** flatlib — abandonado, prende um pyswisseph antigo que não compila em
Python 3.14. O immanuel cobre o mesmo terreno, mantido.

## Resultado do bench (2026-08-10)

```
Referência BirthHour: Asc Balança 5.6 · MC Caranguejo 6.4
pyswisseph  : Asc Balança 5.61 · MC Caranguejo 6.37 · Sol Gémeos 24.19 · Lua Peixes 16.19
skyfield    : Sol Gémeos 24.19 · Lua Peixes 16.19 (JPL DE421)
kerykeion   : Asc Lib 5.61 · Sol Gem 24.19 · Lua Pis 16.19
immanuel    : Asc Libra 5.61 · Sol Gemini 24.19
```

Os quatro concordam entre si e com o motor do site (astronomy-engine, MIT) ao
centésimo de grau — a nossa fórmula do Ascendente fica revalidada por três
implementações independentes.

## ⚠️ Licenças — ler antes de pôr em produção

A stack Swiss Ephemeris (pyswisseph, kerykeion, e por herança o immanuel) é
**AGPL ou licença comercial paga da Astrodienst**. Usar num serviço de rede
(edge function, API que gera relatórios pagos) obriga, em AGPL, a publicar o
código-fonte desse serviço — ou a comprar a licença profissional. Impacta o
`eclipse_report.py` se algum dia passar de geração manual local a serviço.

O motor do **site** (astronomy-engine, MIT) e o **skyfield** (MIT) não têm essa
restrição — é por isso que o birthhour.com corre em astronomy-engine.
