# BirthHour — Leitura Pessoal dos Eclipses de Agosto 2026

Produto sazonal (vender até fim de agosto; arquivar em setembro). Preço: **12 €** (BR: R$ 34,90).
Entrega manual em 24h — cada relatório demora **menos de 1 minuto** a gerar.

## Ficheiros

- `eclipse_report.py` — gerador (dados de nascimento → markdown personalizado)
- `interpretacoes_pt.py` — biblioteca de interpretação PT (editável; o tom vive aqui)
- `seed-eclipse-reading.sql` — SKU + traduções PT/EN/ES para a loja
- `exemplo_sofia.md` / `Exemplo-Leitura-Eclipses-BirthHour.pdf` — exemplo de saída

## Requisitos (uma vez)

```bash
pip install pyswisseph weasyprint markdown --break-system-packages
```

## Processar uma encomenda

```bash
# 1. Gerar o relatório (cidades atalho: Lisboa, Porto, Madrid, SaoPaulo, Rio)
python3 eclipse_report.py --name "Nome da Cliente" \
    --date 1992-06-04 --time 08:45 --city Lisboa \
    --out cliente.md

# Outra cidade qualquer: usar --lat --lng --tz (ex.: --lat 41.5 --lng -8.4 --tz Europe/Lisbon)

# 2. Converter a PDF (usa o md_to_pdf da skill astro-transitos-pessoais)
python3 <caminho-da-skill>/scripts/md_to_pdf.py \
    --input cliente.md \
    --output "Os-teus-eclipses-BirthHour.pdf" \
    --title "Os teus eclipses de agosto — BirthHour"

# 3. Rever 2 minutos (nomes, gramática, tom) e enviar por email
```

## Sem hora de nascimento?

As casas dependem da hora. Se a cliente não a souber:
- oferecer a ferramenta grátis `/descobrir-hora-de-nascimento` primeiro; ou
- gerar só a secção de aspectos (os contactos planeta-a-planeta não dependem da hora) e
  dizer honestamente que a leitura de casas fica de fora. Nunca inventar um Ascendente.

## Validação técnica

- Momentos das sizígias calculados com Swiss Ephemeris:
  solar 2026-08-12 17:36:43 UTC (20°01' Leão) · lunar 2026-08-28 04:18:32 UTC (4°54' Vir/Pei).
- Posições natais verificadas contra 3 motores independentes (Kerykeion, immanuel, flatlib).
- Orbe máxima de aspectos: 5°; um aspecto por ponto natal (o mais apertado); máx. 4 por eclipse.

## Marketing imediato (a janela é 10–28 ago)

- CTA nos artigos de eclipses já publicados (pt/br/es-eclipses-agosto + pt-pilar-eclipses-agosto).
- Email à lista: "o eclipse de dia 12 cai numa casa exacta do teu mapa — sabe qual".
- Depois do dia 12, mudar o ângulo: "o segundo eclipse (dia 28) ainda vem a caminho".
- Após 28 ago: arquivar SKU; o gerador fica reutilizável para os eclipses de fev/2027
  (basta actualizar as constantes JD e os textos sazonais).
