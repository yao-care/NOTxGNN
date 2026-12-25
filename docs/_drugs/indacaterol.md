---
layout: default
title: Indacaterol
parent: Kun modellprediksjon (L5)
nav_order: 214
evidence_level: L5
indication_count: 10
drugbank_id: DB05039
last_modified_at: 2026-12-25
description: "Indacaterol: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (evidensnivå L5). Opprinnelig indikasjon: Kronisk obstruktiv lungesykdom (KOLS)"
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
---

# Indacaterol
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **10** stk.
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

## Indakaterol: Fra kronisk obstruktiv lungesykdom til nefrogent syndrom med uhensiktsmessig antidiurese
{: .text-alpha }

## Oppsummering

Indakaterol er en inhalert, ultralangtidsvirkende beta2-agonist som opprinnelig brukes mot **kronisk obstruktiv lungesykdom (KOLS)** og astma.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **nefrogent syndrom med uhensiktsmessig antidiurese**.
Det finnes foreløpig **ingen kliniske studier og ingen publikasjoner** som støtter denne prediksjonen. Den er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Kronisk obstruktiv lungesykdom (KOLS) |
| Predikert ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese |
| TxGNN-prediksjonsscore | 0,9954 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 8 av 10) |
| Antall godkjenninger | 10 (gyldige: 8) |
| Anbefalt beslutning | Hold (avvent) |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Indacaterol (uoffisiell oversettelse): «Beta-2-adrenerg reseptoragonist». Engelsk originaltekst: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; hentet 2026-12-01). Indakaterol er en ultralangtidsvirkende beta2-agonist. Den slapper av glatt muskulatur i luftveiene ved å aktivere beta2-adrenerge reseptorer og øke cAMP. Effekten er godt dokumentert ved KOLS og astma.

Nefrogent syndrom med uhensiktsmessig antidiurese skyldes en aktiverende (gain-of-function) mutasjon i V2-reseptoren for vasopressin. Dataene som er sammenstilt for denne rapporten viser ingen plausibel mekanistisk kobling mellom beta2-agonisme og denne mekanismen. Den opprinnelige indikasjonen (lungesykdom) og den predikerte indikasjonen (en sjelden nyresykdom/væskebalanseforstyrrelse) har heller ingen åpenbar likhet.

Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Prediksjonen bør betraktes som en hypotese uten støtte i data.

---

## Evidens fra kliniske studier

Foreløpig ingen relaterte kliniske studier registrert.

---

## Evidens fra litteratur

Foreløpig ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

Legemidlet er markedsført i Norge.

<!-- review:begin no-lic-20261106-indacaterol-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, med 10 gyldige godkjenninger av 10.» Fjernet: antallet eller statusen for godkjenningene stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Setningen om hvor mange godkjenninger den tidligere tabellen viste, er også fjernet: lisenstabellen lages nå av programmet og viser alle godkjenningene i dataene (2026-11-24). Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-indacaterol-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001114 | Onbrez Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/002679 | Ultibro Breezhaler | indacaterol; glycopyrronium bromide | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/003755 | Xoterna Breezhaler | indacaterol; glycopyrronium bromide | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/003875 | Ulunar Breezhaler | glycopyrronium bromide; indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/005061 | Enerzair Breezhaler | indacaterol; glycopyrronium bromide; mometasone | Asthma | Gyldig |
| EMEA/H/C/005067 | Atectura Breezhaler | indacaterol acetate; mometasone furoate | Asthma | Gyldig |
| EMEA/H/C/005516 | Bemrist Breezhaler | indacaterol; mometasone furoate | Asthma | Gyldig |
| EMEA/H/C/005518 | Zimbus Breezhaler | glycopyrronium bromide; Indacaterol (acetate); mometasone furoate | Asthma | Gyldig |
| EMEA/H/C/001210 | Oslif Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Trukket tilbake |
| EMEA/H/C/001211 | Hirobriz Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Trukket tilbake |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-indacaterol-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Onbrez Breezhaler (EMA-produktnummer EMEA/H/C/001114), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Onbrez Breezhaler er indisert som bronkodilaterende vedlikeholdsbehandling av luftveisobstruksjon hos voksne pasienter med kronisk obstruktiv lungesykdom (KOLS).

Kilde: [Onbrez Breezhaler — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/onbrez-breezhaler-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001114; preparatomtale oppdatert 18/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-indacaterol-1 -->

## Sikkerhetshensyn

Kontraindikasjoner fra kunnskapsgrafen (TxGNN/PrimeKG). Disse er ikke hentet fra preparatomtalen, men antyder tilstander der forsiktighet er påkrevd:

- **Hjerte og kar:** hypertensjon, langt QT-syndrom (inkludert familiært), plutselig hjertestans, ledningsforstyrrelser i hjertet, koronarsykdom
- **Stoffskifte og hormoner:** hyperglykemi, diabetes mellitus, diabetisk ketoacidose, hypokalemi (kaliummangel), tyreotoksikose/hypertyreose, Graves sykdom
- **Nevrologi:** epilepsi

**Legemiddelinteraksjoner** (100 registrert i alt, hvorav de viktigste er):

- **Moderat:** akarbose, isometepten, famotidin, epinefrin, albiglutid, alogliptin, metformin, pioglitazon, kanagliflozin, klorpropamid, klaritromycin, dapagliflozin, saksagliptin
- **Mild:** kortikosteroider (hydrokortison, triamcinolon, deksametason, beklometason, betametason, budesonid) og aprepitant

Mange av interaksjonene gjelder antidiabetika, noe som samsvarer med risikoen for hyperglykemi og hypokalemi ved beta2-agonister. For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore, uten kliniske studier, litteratur eller et plausibelt mekanistisk grunnlag. Legemidlet er markedsført i Norge.

<!-- review:begin no-lic-20261106-indacaterol-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge (10 gyldige godkjenninger av 10).» Fjernet: antallet eller statusen for godkjenningene stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-indacaterol-2 -->

**For å gå videre kreves:**
- Dokumentasjon av en mulig mekanistisk kobling mellom beta2-agonisme og V2-reseptor-/vasopressinveien, for eksempel gjennom prekliniske studier
- Systematisk litteratursøk og søk i studieregistre for denne indikasjonen
- Data om virkningsmekanisme og preparatomtale for en fullstendig sikkerhetsvurdering
- Vurdering av administrasjonsvei, siden indakaterol gis som inhalasjon

**Merknad om andre prediksjoner:** Blant de ti øverste prediksjonene har kun «bronkial sykdom» (rang 7) klinisk evidens. Den dekker i praksis legemidlets eksisterende bruk ved KOLS og astma og er ikke en reell ny indikasjon. Evidensnivået der (L1) bør verifiseres mot den fullstendige studielisten, siden flere av studiene gjelder kombinasjonspreparater og de store pivotale studiene ikke er blant de oppførte.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «med 10 gyldige godkjenninger av 10» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «(10 gyldige godkjenninger av 10)» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Onbrez Breezhaler lagt inn som sitat | Avsnitt med kilder lagt til | [Onbrez Breezhaler — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/onbrez-breezhaler-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

