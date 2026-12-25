---
layout: default
title: Decitabine
parent: Kun modellprediksjon (L5)
nav_order: 117
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Decitabine: predikert ny indikasjon Refraktær cytopeni hos barn (evidensnivå L5). Opprinnelig indikasjon: Myeloid leukemi"
monitor_inn: "DECITABINE"
predicted_indications: ["refractory cytopenia of childhood"]
---

# Decitabine
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **1** stk.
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

## Decitabin: Fra myeloid leukemi til refraktær cytopeni hos barn
{: .text-alpha }

## Oppsummering

Decitabin er et hypometylerende nukleosidanalog som opprinnelig ble godkjent for behandling av myeloid leukemi.
TxGNN-modellen predikerer at legemidlet kan være effektivt ved **refraktær cytopeni hos barn** (pediatrisk myelodysplastisk syndrom),
men foreløpig er det kun **2 publikasjoner** (en kohortstudie og en kasuistikk) og **ingen registrerte kliniske studier** som støtter denne retningen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Myeloid leukemi |
| Predikert ny indikasjon | Refraktær cytopeni hos barn |
| TxGNN-prediksjonsscore | 0,9903 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Decitabine (uoffisiell oversettelse): «Decitabin antas å utøve sine antineoplastiske effekter etter fosforylering og direkte inkorporering i DNA og hemming av DNA-metyltransferase, noe som forårsaker hypometylering av DNA og cellulær differensiering eller apoptose. Decitabin hemmer DNA-metylering in vitro, noe som oppnås ved konsentrasjoner som ikke forårsaker betydelig suppresjon av DNA-syntesen.» Engelsk originaltekst: "Decitabine is believed to exert its antineoplastic effects after phosphorylation and direct incorporation into DNA and inhibition of DNA methyltransferase, causing hypomethylation of DNA and cellular differentiation or apoptosis. Decitabine inhibits DNA methylation in vitro, which is achieved at concentrations that do not cause major suppression of DNA synthesis." ([DailyMed: decitabine prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5975fa81-1e29-4d56-e063-6394a90a9cd5), versjon av 2026-11-03; hentet 2026-11-19). Basert på kjent kunnskap om legemiddelklassen er decitabin en hypometylerende forbindelse som hemmer DNA-metyltransferase. Effekten ved myeloide neoplasier er etablert, og legemidlet brukes også ved myelodysplastiske syndromer hos voksne.

Refraktær cytopeni hos barn er den vanligste undergruppen av pediatrisk myelodysplastisk syndrom. Delt biologi, med epigenetisk dysregulering og klonal hematopoese, gir en plausibel mekanistisk kobling til den opprinnelige indikasjonen.

Den svært høye TxGNN-scoren (0,9903) er i tråd med dette, men det er en beregningsbasert prediksjon og ikke klinisk evidens. Koblingen er utledet fra generell kunnskap om legemiddelklassen, ikke fra mekanismedata i datagrunnlaget.

---

## Evidens fra kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [35624441](https://pubmed.ncbi.nlm.nih.gov/35624441/) | 2022 | Kohortstudie (trolig retrospektiv) | BMC Pediatrics | Erfaring fra ett senter med decitabin kombinert med minimalt myelosuppressivt regime som brobehandling før allogen stamcelletransplantasjon hos barn med MDS |
| [42125547](https://pubmed.ncbi.nlm.nih.gov/42125547/) | 2026 | Kasuistikk | Experimental and Therapeutic Medicine | Decitabin som monoterapi hos en 8 år gammel pasient med refraktær cytopeni hos barn som ikke var aktuell for stamcelletransplantasjon eller immunsuppresjon |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002221 | Dacogen | decitabine | Leukemia, Myeloid | Gyldig |
| EMEA/H/C/005823 | Inaqovi | cedazuridine; decitabine | Leukemia, Myeloid | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-decitabine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Dacogen (EMA-produktnummer EMEA/H/C/002221), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Dacogen er indisert til behandling av voksne pasienter med nydiagnostisert de novo eller sekundær akutt myeloid leukemi (AML), i henhold til Verdens helseorganisasjons (WHO) klassifisering, som ikke er kandidater for standard induksjonskjemoterapi.

Kilde: [Dacogen — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/dacogen-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002221; preparatomtale oppdatert 09/12/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-decitabine-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Konvensjonelt cytotoksisk / hypometylerende middel (nukleosidanalog) |
| Risiko for myelosuppresjon | Høy forventet; kunnskapsgrafen lister trombocytopeni, nøytropeni og agranulocytose som kontraindikasjonsrelaterte tilstander |
| Emetogenisitet | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Komplett blodstatus (CBC) med differensialtelling, lever- og nyrefunksjon |
| Håndteringsbeskyttelse | Følg gjeldende regelverk for håndtering av cytotoksiske legemidler |

---

## Sikkerhetsvurderinger

- **Tilstander markert i kunnskapsgrafen (TxGNN/PrimeKG, ikke preparatomtale):** nyresykdom, pyoureter, leversykdom, gallblæresykdom, trombocytopeni, diabetes mellitus, diabetisk ketoacidose, nøytropeni og agranulocytose.
- **Legemiddelinteraksjoner:** 100 interaksjoner er identifisert totalt. Blant de som er gjennomgått er flere av alvorlighetsgrad **Major**:
  - Deferipron
  - Samarium (153Sm) lexidronam
  - Adalimumab
  - Baricitinib

  Flere interaksjoner av moderat alvorlighetsgrad er også registrert, blant annet med merkaptopurin, zidovudin, gemcitabin, ganciklovir, azatioprin, alemtuzumab, aldesleukin, kloramfenikol, roflumilast og strontiumklorid Sr-89. Mange av disse er trolig knyttet til additiv myelosuppresjon eller immunsuppresjon.

Ytterligere sikkerhetsinformasjon, inkludert advarsler og kontraindikasjoner, finnes i pakningsvedlegget.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er biologisk plausibel, men bygger i hovedsak på modellscore, én retrospektiv kohortstudie og én kasuistikk. Det finnes ingen registrerte kliniske studier. Viktige sikkerhetsdata mangler. Foreløpig er dette et forskningsspørsmål (evidensnivå L4).

<!-- review:begin no-lic-20261106-decitabine-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Dessuten er alle norske/europeiske godkjenninger opphevet, og viktige sikkerhetsdata mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-decitabine-1 -->

**For å gå videre kreves følgende:**
- Hente og analysere preparatomtale (advarsler og kontraindikasjoner), som er et blokkerende datagap for sikkerhetsscreening
- Innhente data om virkningsmekanisme fra DrugBank
- Gjennomføre systematisk litteratursøk og vurdere relevans for pediatrisk MDS
- Vurdere en prospektiv studie eller et register for decitabin ved refraktær cytopeni hos barn
- Utarbeide en sikkerhetsplan for barn, med overvåking av blodstatus og vurdering av interaksjoner

<!-- review:begin no-lic-20261106-decitabine-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklare hvorfor godkjenningene er opphevet, og om legemidlet er tilgjengelig i Norge på annen måte / Gjennomføre systematisk litteratursøk og vurdere relevans for pediatrisk MDS» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-decitabine-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Dessuten er alle norske/europeiske godkjenninger opphevet, og v» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «Avklare hvorfor godkjenningene er opphevet, og om legemidlet er tilgjengelig i Norge på annen måte» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: decitabine prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5975fa81-1e29-4d56-e063-6394a90a9cd5) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Dacogen lagt inn som sitat | Avsnitt med kilder lagt til | [Dacogen — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/dacogen-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

