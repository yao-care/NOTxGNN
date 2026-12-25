---
layout: default
title: Palbociclib
parent: Kun modellprediksjon (L5)
nav_order: 305
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "PALBOCICLIB"
predicted_indications: ["hyperthyroidism", "rheumatoid arthritis", "thrombotic disease", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta"]
description: "Palbociclib: predikert ny indikasjon Hyperthyroidism (evidensnivå L5). Opprinnelig indikasjon: Breast Neoplasms"
---

# Palbociclib
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Palbociclib: Hyperthyroidism
{: .text-alpha }

## Oppsummering i én setning

Palbociclib er en CDK4/6-hemmer som opprinnelig brukes til behandling av brystkreft.
TxGNN-modellen predikerer at legemidlet kan være effektivt mot **revmatoid artritt** (den best underbygde av de fire prediksjonene), men støtten består foreløpig bare av **1 kasuistikk**, **2 prekliniske studier** og **1 observasjonsstudie**. Det finnes **ingen registrerte kliniske studier**.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Breast Neoplasms |
| Predikert ny indikasjon | Hyperthyroidism |
| TxGNN-prediksjonsscore | 0.9944 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Antall tillatelser | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold (formuler forskningsspørsmål før videre klinisk utvikling) |

**Merknad om valg av indikasjon:** Den høyest rangerte prediksjonen er hypertyreose (score 0,9944), men den har verken kliniske studier, litteratur eller et støttet mekanistisk bindeledd (evidensnivå L5). Revmatoid artritt er derfor valgt som hovedfokus, siden den har mest relevant biologisk og klinisk støtte. De øvrige prediksjonene omtales kort nedenfor.

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Palbociclib (uoffisiell oversettelse): «Palbociklib er en hemmer av syklinavhengige kinaser (CDK) 4 og 6. Syklin D1 og CDK4/6 ligger nedstrøms for signalveier som fører til celleproliferasjon. In vitro reduserte palbociklib celleproliferasjonen i østrogenreseptor (ER)-positive brystkreftcellelinjer ved å blokkere cellens progresjon fra G1- til S-fasen i cellesyklusen.» Engelsk originaltekst: "Palbociclib is an inhibitor of cyclin-dependent kinases (CDK) 4 and 6. Cyclin D1 and CDK4/6 are downstream of signaling pathways which lead to cellular proliferation. In vitro, palbociclib reduced cellular proliferation of estrogen receptor (ER)-positive breast cancer cell lines by blocking progression of the cell from G1 into S phase of the cell cycle." ([DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792), versjon av 2026-07-06; hentet 2026-11-19). Palbociclib er kjent som en hemmer av syklinavhengige kinaser 4 og 6 (CDK4/6), som styrer celleinndelingen i G1-fasen. Effekten ved brystkreft er godt etablert.

Ved revmatoid artritt driver unormal celleproliferasjon i synovialfibroblaster og immunceller sykdomsprosessen. Prekliniske data tyder på at hemming av cellesyklus kan dempe leddbetennelse uten å svekke ervervet immunitet (PMID 25165034). En musestudie fra 2025 peker på at synovial hyperplasi er avhengig av CDK6, men ikke av CDK4 (PMID 39940918). En kasuistikk beskriver bedring av revmatoid artritt hos en brystkreftpasient som fikk palbociclib (PMID 33587021).

Evidensen er likevel begrenset til én kasuistikk, prekliniske data og observasjonsdata. Den bør derfor ses som grunnlag for et forskningsspørsmål, for eksempel selektiv CDK6-hemming eller en pilotstudie, og ikke som dokumentasjon på effekt.

**Øvrige prediksjoner:**
- **Hypertyreose** (0.9944) og **tyroideahormonresistens ved THRB-mutasjon** (0.9930): Ingen studier, ingen litteratur og ingen kjent mekanistisk kobling mellom CDK4/6-hemming og disse tilstandene. Kun beregningsbaserte prediksjoner (L5, Hold).
- **Trombotisk sykdom** (0.9932): Litteraturen beskriver tromboembolisme som en *bivirkning* av CDK4/6-hemmere, ikke som en behandlingseffekt. Effektretningen er sannsynligvis motsatt, og repurposing støttes ikke (L4, Hold).

---

## Dokumentasjon fra kliniske studier

Foreløpig finnes ingen relaterte kliniske studier registrert.

---

## Litteraturbevis

Revmatoid artritt:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [33587021](https://pubmed.ncbi.nlm.nih.gov/33587021/) | 2021 | Kasuistikk | Modern Rheumatology Case Reports | 56 år gammel kvinne med revmatoid artritt og brystkreft; artritten bedret seg under palbociclib-behandling |
| [40504547](https://pubmed.ncbi.nlm.nih.gov/40504547/) | 2025 | Kohortestudie | The Oncologist | Forekomst av eksisterende og nye immunmedierte sykdommer hos brystkreftpasienter på CDK4/6-hemmere og endokrin behandling |
| [25165034](https://pubmed.ncbi.nlm.nih.gov/25165034/) | 2016 | Preklinisk (dyr) | Annals of the Rheumatic Diseases | Cellesyklushemming kombinert med cytokinblokade ga forsterket antiartritt-effekt uten økt immunsuppresjon |
| [39940918](https://pubmed.ncbi.nlm.nih.gov/39940918/) | 2025 | Preklinisk (dyr/in vitro) | International Journal of Molecular Sciences | CDK6-avhengig, CDK4-uavhengig synovial hyperplasi i artrittmus; palbociclib er utforsket som mulig RA-behandling |

Trombotisk sykdom (sikkerhetssignal, ikke behandlingseffekt):

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [36794339](https://pubmed.ncbi.nlm.nih.gov/36794339/) | 2023 | Farmakovigilans og systematisk oversikt | Expert Opinion on Drug Safety | Undersøker sammenhengen mellom CDK4/6-hemmere og trombose |
| [39123221](https://pubmed.ncbi.nlm.nih.gov/39123221/) | 2024 | Farmakovigilans (FAERS) | BMC Pharmacology & Toxicology | Sammenligning av bivirkningsprofiler for CDK4/6-hemmere |
| [35300061](https://pubmed.ncbi.nlm.nih.gov/35300061/) | 2022 | Retrospektiv kohorte | Cancer Management and Research | Tromboemboliske hendelser ved ribociklib hos brystkreftpasienter |
| [38390439](https://pubmed.ncbi.nlm.nih.gov/38390439/) | 2024 | Kasuistikk | SAGE Open Medical Case Reports | Cerebral venetrombose hos pasient behandlet med ribociklib |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003853 | Ibrance | Palbociclib | Breast Neoplasms | Gyldig |
| EMEA/H/C/006624 | Palbociclib Viatris | Palbociclib | Breast Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-palbociclib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ibrance (EMA-produktnummer EMEA/H/C/003853), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> IBRANCE er indisert til behandling av hormonreseptor (HR) positiv, human epidermal vekstfaktorreseptor 2 (HER2) negativ lokalavansert eller metastatisk brystkreft:
> - i kombinasjon med en aromatasehemmer;
> - i kombinasjon med fulvestrant hos kvinner som tidligere har fått endokrinbehandling (se
> pkt. 5.1)

Kilde: [Ibrance — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ibrance-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003853; preparatomtale oppdatert 19/05/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-palbociclib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet behandling (CDK4/6-hemmer) |
| Risiko for myelosuppresjon | Medium til høy; prekliniske studier beskriver palbociclib-indusert myelosuppresjon (PMID 39940918) |
| Emetogenisitet | Lav til medium |
| Overvåkingspunkter | Fullstendig blodstatus (CBC), lever- og nyrefunksjon |
| Håndtering og beskyttelse | Se preparatomtalen for krav til håndtering |

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner:** Totalt 100 interaksjoner er funnet i datagrunnlaget. Eksempler på de mest alvorlige (Major): **klaritromycin**, **kobicistat**, **deferipron** og **samarium (153Sm) lexidronam**. Flere moderate interaksjoner er også registrert, blant andre aprepitant, deksametason, cimetidin, simvastatin, cilostazol, cisaprid og mikonazol.
- **Tromboembolisme:** Farmakovigilansanalyser av CDK4/6-hemmere viser et signal for tromboemboliske hendelser, noe som er særlig relevant ved vurdering av nye indikasjoner.
- **Immunmedierte sykdommer:** Observasjonsdata (PMID 40504547) undersøker både eksisterende og nye immunmedierte sykdommer under CDK4/6-hemmer, relevant for sykdomsforløp og sikkerhet.

Ytterligere sikkerhetsinformasjon om advarsler og kontraindikasjoner må hentes fra preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Revmatoid artritt har en plausibel biologisk begrunnelse, men evidensen er begrenset til én kasuistikk, prekliniske data og observasjonsdata (L4), uten registrerte kliniske studier.

**For å gå videre kreves følgende:**
- Innhenting av preparatomtale med advarsler og kontraindikasjoner (kritisk datamangel som i dag hindrer sikkerhetsscreening)
- Data om virkningsmekanisme (MOA) fra DrugBank
- Et tydelig forskningsspørsmål, for eksempel selektiv CDK6-hemming eller en pilotstudie ved revmatoid artritt
- Vurdering av sikkerhet, særlig myelosuppresjon, tromboembolisme og interaksjoner, i en ikke-kreftpopulasjon
- Avklaring av reguleringsstatus og tilgjengelig legemiddelform i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ibrance lagt inn som sitat | Avsnitt med kilder lagt til | [Ibrance — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ibrance-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

