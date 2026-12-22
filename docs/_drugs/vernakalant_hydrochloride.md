---
layout: default
title: Vernakalant Hydrochloride
parent: Kun modellprediksjon (L5)
nav_order: 528
evidence_level: L5
indication_count: 5
drugbank_id: DB06217
monitor_inn: "Vernakalant"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "sarcoglycanopathy", "Wildervanck syndrome", "ABri amyloidosis"]
last_modified_at: 2026-12-22
description: "Vernakalant Hydrochloride: predikert ny indikasjon Hjerneslag (stroke disorder) (evidensnivå L5). Opprinnelig indikasjon: Atrial Fibrillation"
---

# Vernakalant Hydrochloride
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **5** stk.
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

## Vernakalant Hydrochloride: Hjerneslag (stroke disorder)
{: .text-alpha }

## Oppsummering i én setning

Vernakalant er en atrial-selektiv antiarytmika som brukes til hurtig konvertering av nyoppstått atrieflimmer. TxGNN-modellen predikerer at legemidlet kan være aktuelt ved **hjerneslag (stroke disorder)**, men de samlede dataene for denne rapporten inneholder **ingen kliniske studier** og **17 publikasjoner** som alle handler om atrieflimmer og kardioversjon, ikke om hjerneslag som sykdom. Støtten er derfor kun modellbasert.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Atrial Fibrillation |
| Predikert ny indikasjon | Hjerneslag (stroke disorder) |
| TxGNN-prediksjonsscore | 0.9983 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Vernakalant Hydrochloride (uoffisiell oversettelse): «Kir3.1/Kir3.4-blokker; blokker av den spenningsstyrte kaliumkanalsubenheten Kv1.5; HERG-blokker; blokker av den spenningsstyrte kaliumkanalsubenheten Kv4.3». Engelsk originaltekst: "Kir3.1/Kir3.4 blocker; Voltage-gated potassium channel subunit Kv1.5 blocker; HERG blocker; Voltage-gated potassium channel subunit Kv4.3 blocker" ([ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383), CC BY-SA 3.0; hentet 2026-12-21). Ut fra tilgjengelig informasjon virker vernakalant som en atrial-selektiv blokker av flere ionekanaler: kanaler som aktiveres tidlig (kalium, som IKur og IK,ACh) og frekvensavhengig natriumkanalblokade.

Koblingen til hjerneslag er indirekte. Atrieflimmer er en viktig risikofaktor for kardioembolisk hjerneslag, og i teorien kan gjenoppretting av sinusrytme redusere denne risikoen. Den innhentede litteraturen omhandler imidlertid behandling av atrieflimmer og kardioversjon, ikke forebygging eller behandling av hjerneslag. Ingenting viser at vernakalant reduserer forekomsten av hjerneslag eller bedrer utfallet etter slag.

Den svært høye scoren (0,9983) gjenspeiler sannsynligvis nærheten mellom atrieflimmer og hjerneslag i modellens nettverk, ikke direkte farmakologisk evidens. Kardioversjon i seg selv medfører også risiko for tromboemboliske hendelser.

## Kliniske studier

Foreløpig er ingen relevante kliniske studier registrert.

## Litteraturevidens

Ingen av publikasjonene undersøker hjerneslag som sykdom direkte; de gjelder atrieflimmer. Et utvalg:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38828867](https://pubmed.ncbi.nlm.nih.gov/38828867/) | 2024 | Systematisk oversikt/metaanalyse | Cochrane Database of Systematic Reviews | Nettverksmetaanalyse av elektrisk og farmakologisk kardioversjon ved atrieflimmer, flutter og atrietakykardi |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Oversikt | Lancet | Behandling av atrieflimmer, risikostratifisering for hjerneslag og nye perorale antikoagulantia |
| [17371199](https://pubmed.ncbi.nlm.nih.gov/17371199/) | 2007 | Oversikt | Expert Opinion on Investigational Drugs | Mekanismeegenskaper og utvikling av vernakalant for akutt konvertering av atrieflimmer |
| [22576674](https://pubmed.ncbi.nlm.nih.gov/22576674/) | 2012 | Oversikt | Current Hypertension Reports | Nyere studier av atrieflimmer ved hypertensjon, inkludert effekt og sikkerhet av dronedaron og vernakalant |
| [22382136](https://pubmed.ncbi.nlm.nih.gov/22382136/) | 2012 | Oversikt | Herz | Nye antikoagulantia og antiarytmika (vernakalant, dronedaron) ved atrieflimmer |
| [24886207](https://pubmed.ncbi.nlm.nih.gov/24886207/) | 2014 | Observasjonsstudie | Journal of Cardiothoracic Surgery | Opptrappende strategi med vernakalant, flekainid og elektrisk kardioversjon ved atrieflimmer etter hjertekirurgi |
| [27292602](https://pubmed.ncbi.nlm.nih.gov/27292602/) | 2016 | Enkeltsenterstudie | American Journal of Emergency Medicine | Sikkerhet og effekt av farmakologisk kardioversjon ved nyoppstått atrieflimmer, inkludert tromboembolisme etter 30 dager |
| [24526513](https://pubmed.ncbi.nlm.nih.gov/24526513/) | 2014 | Register | Cardiology Journal | Behandlingsmønstre og suksessrate for kardioversjon i Polen |
| [25004988](https://pubmed.ncbi.nlm.nih.gov/25004988/) | 2014 | Kommentar | Current Cardiology Reviews | Status for nye perorale antikoagulantia, dronedaron og vernakalant |
| [21323608](https://pubmed.ncbi.nlm.nih.gov/21323608/) | 2011 | Oversikt | Expert Opinion on Pharmacotherapy | Antiarytmika ved atrieflimmer: konvertering og rytme-/frekvenskontroll |

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001215 | Brinavess | vernakalant hydrochloride | Atrial Fibrillation | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsmomenter

Det foreligger ingen sikkerhetsdata fra preparatomtalen i de sammenstilte dataene. Se preparatomtalen for informasjon om advarsler, kontraindikasjoner og interaksjoner.

Det bør likevel nevnes at kardioversjon medfører risiko for tromboemboliske hendelser, noe som er relevant i en slagsammenheng.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen om hjerneslag bygger kun på modellscore. Ingen kliniske studier eller publikasjoner undersøker vernakalant ved hjerneslag direkte, og koblingen via atrieflimmer er indirekte. Evidensnivået er derfor L5.

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datahull for sikkerhetsvurdering)
- Detaljerte mekanismedata (MOA) fra legemiddeldatabasen
- Studier som direkte undersøker om vernakalant påvirker forekomst eller utfall av hjerneslag
- Vurdering av tromboembolisk risiko ved kardioversjon og av begrensninger i bruk hos kardiovaskulære pasienter

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

