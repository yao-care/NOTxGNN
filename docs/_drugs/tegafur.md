---
layout: default
title: Tegafur
parent: Kun modellprediksjon (L5)
nav_order: 403
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "TEGAFUR"
predicted_indications: ["cecum villous adenoma", "cecum neuroendocrine tumor G1", "lipoma of colon", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "colonic lymphangioma", "cavernous hemangioma of colon"]
description: "Tegafur: predikert ny indikasjon Villøst adenom i blindtarmen (cecum villous adenoma) (evidensnivå L5). Sentrale EU-godkjenninger (EMA): 1 (gyldige: 1)"
---

# Tegafur
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **8** stk.
{: .fs-6 .fw-300 }

---

## Innholdsfortegnelse
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Farmasøytens vurderingsrapport

</div>

## Tegafur: Villøst adenom i blindtarmen (cecum villous adenoma)
{: .text-alpha }

## Oppsummering

Tegafur er en oral fluorpyrimidin-prodrug som omdannes til 5-fluorouracil og brukes som kreftlegemiddel. TxGNN-modellen predikerer at tegafur kan ha effekt ved **villøst adenom i blindtarmen (cecum villous adenoma)**, med en prediksjonsscore på 0,9986. Det finnes **ingen kliniske studier og ingen publikasjoner** som direkte undersøker denne sykdommen, så prediksjonen bygger kun på modellen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke registrert i de lokale dataene |
| Predikert ny indikasjon | Villøst adenom i blindtarmen (cecum villous adenoma) |
| TxGNN-prediksjonsscore | 0.9986 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor kan prediksjonen være rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Tegafur (uoffisiell oversettelse): «RNA-hemmer; Tymidylatsyntasehemmer; DNA-hemmer». Engelsk originaltekst: "RNA inhibitor; Thymidylate synthase inhibitor; DNA inhibitor" ([ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883), CC BY-SA 3.0; hentet 2026-11-19). Tegafur er en prodrug av 5-fluorouracil. Etter omdanning i kroppen hemmer virkestoffet DNA-syntese i celler som deler seg raskt, og dette er grunnlaget for effekten i kreftbehandling.

Villøst adenom er en godartet, prekankrøs svulst i tykktarmen. Den kan i prinsippet dele celleveksttrekk med kreftformer som behandles med fluorpyrimidiner. Den vanlige behandlingen er imidlertid endoskopisk eller kirurgisk fjerning, og cytostatika er normalt ikke aktuelt for godartede lesjoner. Den høye scoren er derfor et modellsignal uten støtte i kliniske eller mekanistiske data. En biologisk begrunnelse for å bruke et cellegiftmiddel mot denne tilstanden er svak.

---

## Klinisk studieevidens

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

---

## Informasjon om markedet i Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001242 | Teysuno | tegafur; gimeracil; oteracil | Stomach Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisk klassifisering | Konvensjonell cytotoksisk (fluorpyrimidin) |
| Risiko for myelosuppresjon | Moderat (generell klasseegenskap for fluorpyrimidiner; se preparatomtalen) |
| Emetogent potensial | Lavt til moderat (generell klasseegenskap; se preparatomtalen) |
| Overvåkingsparametere | Fullstendig blodtelling med differensialtelling, lever- og nyrefunksjon, elektrolytter |
| Håndteringsbeskyttelse | Følg gjeldende regler for håndtering av cytotoksiske legemidler |

---

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Det er ikke funnet registrerte legemiddelinteraksjoner i de innsamlede dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger bare på en høy modellscore, uten kliniske studier eller litteratur som direkte omhandler villøst adenom i blindtarmen. Tilstanden er godartet og behandles vanligvis med endoskopi eller kirurgi, så nytten av cytostatika er usannsynlig.

**For å gå videre kreves følgende:**
- Direkte data (kliniske studier eller publikasjoner) som undersøker tegafur ved denne tilstanden
- Data om virkningsmekanisme (MOA)
- Advarsler og kontraindikasjoner fra preparatomtalen for en sikkerhetsvurdering
- En vurdering av nytte og risiko sammenlignet med standardbehandling for godartede lesjoner

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

