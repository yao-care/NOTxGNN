---
layout: default
title: Melphalan Hydrochloride
parent: Kun modellprediksjon (L5)
nav_order: 309
evidence_level: L5
indication_count: 6
drugbank_id: DB01042
monitor_inn: "Melphalan"
predicted_indications: ["female breast carcinoma", "rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
last_modified_at: 2026-12-22
description: "Melphalan Hydrochloride: predikert ny indikasjon Kvinnelig brystkarsinom (female breast carcinoma) (evidensnivå L5). Opprinnelig indikasjon: Multiple Myeloma"
---

# Melphalan Hydrochloride
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **6** stk.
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

## Melphalan Hydrochloride: Kvinnelig brystkarsinom (female breast carcinoma)
{: .text-alpha }

## Oppsummering

Melphalan hydroklorid er et alkylerende cellegiftmiddel (nitrogensennepsderivat). TxGNN-modellen predikerer at det kan ha effekt ved **kvinnelig brystkarsinom (female breast carcinoma)**. Det finnes **3 kliniske studier** og **20 publikasjoner** i de innsamlede dataene, men de er i hovedsak små, tidlige eller eldre studier, og ingen av dem er en moderne studie der melphalan er hovedbehandlingen ved brystkreft.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Multiple Myeloma;Hodgkin Disease;Lymphoma, Non-Hodgkin;Precursor Cell Lymphoblastic Leukemia-Lymphoma;Leukemia, Myeloid, Acute;Neuroblastoma;Ovarian Neoplasms;Hematopoietic Stem Cell Transplantation |
| Predikert ny indikasjon | Kvinnelig brystkarsinom (female breast carcinoma) |
| TxGNN-prediksjonsscore | 0.9967 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Proceed with Guardrails |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Melphalan Hydrochloride (uoffisiell oversettelse): «Melfalan er et alkylerende middel av bikloretylamintypen. Cytotoksisiteten ser derfor ut til å være relatert til omfanget av kryssbindinger mellom DNA-trådene, sannsynligvis ved binding i N 7-posisjonen på guanin.» Engelsk originaltekst: "Melphalan is an alkylating agent of the bischloroethylamine type. As a result, its cytotoxicity appears to be related to the extent of its interstrand cross-linking with DNA, probably by binding at the N 7 position of guanine." ([DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c), versjon av 2026-09-15; hentet 2026-12-21). Melphalan er imidlertid kjent som et bifunksjonelt alkylerende middel av nitrogensennepstypen. Det danner kryssbindinger mellom DNA-tråder, noe som fører til stans i cellesyklus og apoptose i raskt delende tumorceller. Denne mekanismen er generell for cellegiftmidler og er biologisk plausibel også ved brystkarsinom.

Støtte for dette finnes i en prekliniske studie fra 2023 (PMID 37596331), der melphalan i kombinasjon med curcumin ga stans i cellesyklus og apoptose i brystkreftcellelinjen MDA-MB-231. Eldre cellelinje- og xenograftstudier beskriver også varierende følsomhet for melphalan i brystkreftmodeller.

Den høye TxGNN-scoren (0,9967) er et støttende signal, men ikke klinisk evidens. Den tilgjengelige kliniske dokumentasjonen kommer hovedsakelig fra høydose- og transplantasjonssammenheng, samt en randomisert sammenligning fra 1995 der melphalan var komparator. Relevansen for dagens standardbehandling er uklar.

## Kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT00003425](https://clinicaltrials.gov/study/NCT00003425) | Fase 1/2 | Fullført | 25 | Doseeskalering av melphalan med autolog stamcellestøtte og amifostin som cytobeskyttelse. Melphalan er hovedprøvemiddelet. Liten studie som sier lite om effekt. |
| [NCT00003086](https://clinicaltrials.gov/study/NCT00003086) | Fase 1/2 | Avsluttet tidlig | 12 | Samarium-153 som del av dobbel sekvensiell autolog benmargstransplantasjon ved stadium IV brystkreft. Melphalan er trolig del av kondisjoneringen, men er ikke det testede middelet. |
| [NCT00523809](https://clinicaltrials.gov/study/NCT00523809) | Fase 2 | Avsluttet tidlig | 5 | Ikke-myeloablativ allogen stamcelletransplantasjon med bevacizumab ved avanserte solide svulster. Melphalans rolle er uklar, og studien er i praksis ikke informativ. |

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [7595708](https://pubmed.ncbi.nlm.nih.gov/7595708/) | 1995 | RCT | J Clin Oncol | Randomisert sammenligning av vinorelbin og melphalan ved antracyklin-refraktær avansert brystkreft. Melphalan var komparator. |
| [7602368](https://pubmed.ncbi.nlm.nih.gov/7602368/) | 1995 | Oversikt | J Clin Oncol | Oversikt over farmakologi og kliniske studier med høydose intravenøs melphalan. |
| [10918405](https://pubmed.ncbi.nlm.nih.gov/10918405/) | 2000 | Kohort | Bone Marrow Transplant | Høydose busulfan, melphalan og tiotepa som konsolidering ved høyrisiko brystkreft (121 pasienter), vurdert for toksisitet og effekt. |
| [7042073](https://pubmed.ncbi.nlm.nih.gov/7042073/) | 1982 | Klinisk studie | Cancer | Adjuvant melphalan alene sammenlignet med kombinasjonsregimer (CFP, CFP + BCG) ved stadium II–III brystkreft. Melphalangruppen hadde i startfasen høyere residivrate. |
| [7226038](https://pubmed.ncbi.nlm.nih.gov/7226038/) | 1981 | Kasuistikk | Cancer | Kjemoterapi, inkludert melphalan, ved lymfangiosarkom etter mastektomi. |
| [37596331](https://pubmed.ncbi.nlm.nih.gov/37596331/) | 2023 | Preklinisk | Sci Rep | Curcumin og melphalan ga stans i cellesyklus og apoptose i MDA-MB-231-brystkreftceller. |
| [32717133](https://pubmed.ncbi.nlm.nih.gov/32717133/) | 2020 | Preklinisk | Cancer Med | Melflufen (peptidkonjugert melphalan) var effektivt i brystkreftcellelinjer. |
| [6375862](https://pubmed.ncbi.nlm.nih.gov/6375862/) | 1984 | Oversikt | Cancer Treat Rev | Alkylerende midler som melphalan er forbundet med høy forekomst av sekundære maligniteter, særlig akutt leukemi. |

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005173 | Phelinun | melphalan hydrochloride | Multiple Myeloma; Hodgkin Disease; Lymphoma, Non-Hodgkin; Precursor Cell Lymphoblastic Leukemia-Lymphoma; Leu… | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Konvensjonelt cytotoksisk middel (alkylerende middel, nitrogensennep) |
| Risiko for myelosuppresjon | Høy, særlig ved høydosebehandling med stamcellestøtte |
| Emetogenitetsklassifisering | Moderat til høy ved høye doser |
| Overvåkingspunkter | Fullstendig blodstatus med differensialtelling, lever- og nyrefunksjon, elektrolytter |
| Håndteringsbeskyttelse | Må håndteres i henhold til regelverk for cytotoksiske legemidler |

Se preparatomtalen for detaljerte advarsler og forholdsregler.

## Sikkerhetsvurderinger

- **Sekundære maligniteter**: Litteraturen i de innsamlede dataene beskriver at alkylerende midler som melphalan er forbundet med høy forekomst av sekundære maligniteter, hovedsakelig akutt leukemi (PMID 6375862).

For øvrig sikkerhetsinformasjon, se preparatomtalen.

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails**

**Begrunnelse:**
Det finnes både tidlige kliniske studier og eldre publikasjoner knyttet til melphalan ved brystkreft, og mekanismen er biologisk plausibel. Evidensen består likevel hovedsakelig av små eller avsluttede studier, høydose- og transplantasjonssammenheng og en komparatorarm fra 1995, og er derfor ikke tilstrekkelig til en uforbeholden anbefaling. Den høye TxGNN-scoren er et støttende signal, ikke klinisk bevis.

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme
- Gjennomgang av preparatomtalens advarsler og kontraindikasjoner
- Vurdering av relevans mot dagens standardbehandling ved brystkreft
- Evaluering av sikkerhetsprofilen, inkludert risiko for myelosuppresjon og sekundære maligniteter
- Mer målrettet klinisk evidens der melphalan er det undersøkte middelet ved brystkarsinom

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

