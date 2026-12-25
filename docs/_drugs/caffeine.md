---
layout: default
title: Caffeine
parent: Kun modellprediksjon (L5)
nav_order: 77
drugbank_id: DB00201
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Caffeine: predikert ny indikasjon Nesehulesykdom (nasal cavity disease) (evidensnivå L5). Opprinnelig indikasjon: Apné"
monitor_inn: "Caffeine"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
---

# Caffeine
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

## Koffein: Fra apné til nesehulesykdom
{: .text-alpha }

## Enkel oppsummering

Koffein er godkjent for behandling av apné (pustestopp) hos premature spedbarn. TxGNN-modellen forutsier at det kan ha effekt ved **nesehulesykdom** (nasal cavity disease), med en prediksjonsscore på 0,9991. Evidensen er svært svak: det finnes **ingen kliniske studier** og bare **3 publikasjoner**, hvorav ingen viser behandlingseffekt på nesehulesykdom.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Apné |
| Predikert ny indikasjon | Nesehulesykdom (nasal cavity disease) |
| TxGNN-prediksjonsscore | 0,9991 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

Merk: Godkjenningsnumrene i dataene er EMA-numre (EMEA/H/C/...), ikke nasjonale norske numre.

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Caffeine (uoffisiell oversettelse): «Koffein er strukturelt beslektet med andre metylxantiner, teofyllin og teobromin. Det er et middel som relakserer glatt muskulatur i bronkiene, et CNS-stimulerende middel, et hjertemuskelstimulerende middel og et diuretikum. Selv om virkningsmekanismen til koffein ved apné hos premature ikke er kjent, er det fremsatt hypoteser om flere mekanismer.» Engelsk originaltekst: "Caffeine is structurally related to other methylxanthines, theophylline, and theobromine. It is a bronchial smooth muscle relaxant, a CNS stimulant, a cardiac muscle stimulant, and a diuretic. Although the mechanism of action of caffeine in apnea of prematurity is not known, several mechanisms have been hypothesized." ([DailyMed: caffeine citrate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f38c395-0093-4afd-89ec-f96e5dc0934a), versjon av 2026-07-29; hentet 2026-11-19). Ut fra kjent farmakologi er koffein en adenosinreseptorantagonist (A1, A2A, A2B, A3) og fosfodiesterasehemmer. Det påvirker også kalsiumfrigjøring via IP3R1 og ryanodinreseptorene (RyR1–3).

Koblingen mellom apné og nesehulesykdom er svak. Apné behandles via stimulering av respirasjonssenteret, mens nesehulesykdom er et lokalt slimhinne- eller anatomisk problem. Den eneste mekanistiske tråden er at bitre smaksreseptorer (TAS2R) i luftveisepitelet, inkludert nesehulen, responderer på koffein og kan modulere medfødt forsvar. Dette er en hypotese på prekliniske nivå. Den eneste nesespesifikke studien gjelder nasal levering av koffein for kognisjon (en studie av administrasjonsvei, ikke behandling av nesesykdom).

---

## Evidens fra kliniske studier

Det er for tiden ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [26272040](https://pubmed.ncbi.nlm.nih.gov/26272040/) | 2015 | Oversiktsartikkel | Pharmacol Ther | Beskriver bitre smaksreseptorer (T2R) i luftveiene, inkludert nesehulen, og deres farmakologi. Hypotesenivå |
| [35579146](https://pubmed.ncbi.nlm.nih.gov/35579146/) | 2022 | Preklinisk formuleringsstudie | Curr Drug Deliv | Termosensitiv nasal in situ-gel med koffein for bedre kognisjon etter søvnmangel. Gjelder administrasjonsvei, ikke nesesykdom |
| [9751618](https://pubmed.ncbi.nlm.nih.gov/9751618/) | 1998 | Dyrestudie | Cancer Res | Svart te og koffein hemmet lungekarsinogenese hos rotter. Ikke relevant for nesehulesykdom |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001014 | Peyona (previously Nymusa) | Caffeine citrate | Apnea | Gyldig |
| EMEA/H/C/005435 | Gencebok | Caffeine citrate | Apnea | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-caffeine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Gencebok (EMA-produktnummer EMEA/H/C/005435), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling av primær apné hos premature barn.

Kilde: [Gencebok — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/gencebok-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005435; preparatomtale oppdatert 12/03/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-caffeine-1 -->

## Sikkerhetsvurderinger

**Kontraindikasjoner fra kunnskapsgraf (ikke fra preparatomtale):** TxGNN-kunnskapsgrafen (PrimeKG) knytter koffein til følgende tilstander som mulige kontraindikasjoner. Dette er ikke bekreftet av godkjent produktinformasjon:
- Hjerte- og karsykdommer: hypertensjon, ortostatisk hypotensjon, posturalt ortostatisk takykardisyndrom, multisystematrofi, langt QT-syndrom (også familiært)
- Nevrologiske og psykiske lidelser: epilepsi, søvnløshet, angstlidelse, nevrotisk lidelse, dystymi
- Lunge: kols (inkludert alvorlig tidlig debuterende)
- Mage-tarm, lever og galle: magesår, ulcerøs sykdom i fordøyelseskanalen, betennelsessykdom i tarm, pankreatitt, leversvikt, leversykdom, gallblæresykdom
- Nyre og urinveier: nyresykdom, pyoureter
- Stoffskifte og endokrine: arvelig porfyri, porfyrisykdommer, hypotyreose (inkludert myxødem og medfødt)
- Blod: trombocytopeni

**Legemiddelinteraksjoner:** Det er ikke identifisert klassiske legemiddel-legemiddelinteraksjoner. De registrerte oppføringene (8) gjelder koffeins farmakologiske mål: adenosinreseptorene A1, A2A, A2B og A3, samt IP3R1 og RyR1, RyR2 og RyR3.

Se preparatomtalen for fullstendig sikkerhetsinformasjon, siden omtalen med advarsler og kontraindikasjoner ikke var tilgjengelig i datagrunnlaget.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
- Prediksjonen for nesehulesykdom bygger kun på modellscore (L5). Det finnes ingen kliniske studier, og litteraturen viser ingen terapeutisk effekt.

<!-- review:begin no-lic-20261201s-caffeine-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Koffein er markedsført i Norge, med 2 gyldige markedsføringstillatelser av 2.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-caffeine-1 -->

**For å gå videre kreves:**
- Hent og gjennomgå preparatomtale (advarsler og kontraindikasjoner), som er en blokkerende datamangel for sikkerhetsscreening
- Hent mekanismedata (MOA) fra DrugBank
- Prekliniske studier som undersøker koffein ved nesehulesykdom (f.eks. via TAS2R i nesepitel)
- Avklare hvilken nesehulesykdom som menes, og om lokal (nasal) administrasjon er aktuelt

**Andre prediksjoner med noe sterkere støtte (til informasjon):** Hypnisk hodepine (L4, trinn S1, anbefalt som «Research Question»), nevralgi og trigeminal autonom cefalalgi (begge L4). For hypnisk hodepine beskriver oversiktsartikler koffein som førstelinjebehandling basert på kasuistikker og små serier, uten randomiserte kontrollerte studier. Medikamentoverbrukshodepine er en relevant sikkerhetsrisiko.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: caffeine citrate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f38c395-0093-4afd-89ec-f96e5dc0934a) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Gencebok lagt inn som sitat | Avsnitt med kilder lagt til | [Gencebok — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/gencebok-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

