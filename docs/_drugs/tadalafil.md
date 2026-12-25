---
layout: default
title: Tadalafil
parent: Kun modellprediksjon (L5)
nav_order: 396
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "TADALAFIL"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
description: "Tadalafil: predikert ny indikasjon Ambras type hypertrichosis universalis congenita (evidensnivå L5). Opprinnelig indikasjon: Erectile Dysfunction"
---

# Tadalafil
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

## Tadalafil: Ambras type hypertrichosis universalis congenita
{: .text-alpha }

## Oppsummering i én setning

Tadalafil er en PDE5-hemmer som opprinnelig brukes mot **erektil dysfunksjon** og **pulmonal arteriell hypertensjon**.
TxGNN-modellen forutsier at legemidlet kan være effektivt mot **Ambras-type hypertrichosis universalis congenita** (score 0,9998), men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne prediksjonen. Den er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Erectile Dysfunction; Hypertension, Pulmonary; Pulmonary Arterial Hypertension |
| Predikert ny indikasjon | Ambras type hypertrichosis universalis congenita |
| TxGNN-prediksjonsscore | 0.9998 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 6 av 6) |
| Antall godkjenninger | 6 (gyldige: 6) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Tadalafil (uoffisiell oversettelse): «Penil ereksjon under seksuell stimulering forårsakes av økt blodstrøm i penis som følge av relaksasjon av penisarteriene og den glatte muskulaturen i corpus cavernosum. Denne responsen medieres av frigjøring av nitrogenoksid (NO) fra nerveender og endotelceller, som stimulerer syntesen av cGMP i glatte muskelceller. […] Tadalafil hemmer PDE5.» Engelsk originaltekst: "Penile erection during sexual stimulation is caused by increased penile blood flow resulting from the relaxation of penile arteries and corpus cavernosal smooth muscle. This response is mediated by the release of nitric oxide (NO) from nerve terminals and endothelial cells, which stimulates the synthesis of cGMP in smooth muscle cells. […] Tadalafil inhibits PDE5." ([DailyMed: Cialis (tadalafil) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895), versjon av 2026-06-03; hentet 2026-11-19). Tadalafil er imidlertid kjent som en PDE5-hemmer som øker cGMP og gir vasodilatasjon. Dette er grunnlaget for effekten ved erektil dysfunksjon og pulmonal arteriell hypertensjon.

Ambras syndrom er en sjelden genetisk lidelse med økt hårvekst, knyttet til kromosomale omleiringer som påvirker reguleringen av TRPS1. Det er ikke påvist noen mekanistisk sammenheng med PDE5-hemming. En kobling via hårsekkenes blodforsyning eller cGMP-signalering er spekulativ.

Minoxidil, et vasodilaterende middel som gir hypertrichosis, virker via åpning av kaliumkanaler, altså en annen mekanisme. Hypertrichosis er dessuten vanligvis en bivirkning man vil unngå, ikke et behandlingsmål.

### Andre predikerte indikasjoner i datasettet

| Rang | Predikert indikasjon | TxGNN-score | Evidensnivå | Vurdering |
|------|------|------|------|------|
| 2 | Hypertrichosis | 0,9998 | L5 | Kun prediksjon, ingen klinisk evidens |
| 3 | Misdannelsessyndrom med tann-/periodontal komponent | 0,9997 | L5 | Ingen plausibel mekanisme |
| 4 | Syndrom med Dandy-Walker-malformasjon | 0,9997 | L5 | Ingen plausibel mekanisme |
| 5 | Isolert genetisk hårskaftavvik | 0,9996 | L5 | Ingen plausibel mekanisme |
| 6 | Familiær isolert trikomegali | 0,9965 | L5 | Spekulativ, ikke noe terapeutisk behov |
| 7 | Kyfoskoliotisk hjertesykdom | 0,9943 | L5 | Mest biologisk plausibel: teoretisk rasjonale via pulmonal vasodilatasjon og redusert etterbelastning på høyre ventrikkel (WHO gruppe 3, ikke gruppe 1) |
| 8 | Migrene med hjernestammeaura | 0,9908 | L5 | Kun en kasuistikk som tyder på utløsning av aura, altså et sikkerhetssignal |

---

## Evidens fra kliniske studier

For den primære prediksjonen (Ambras-type hypertrichosis) er det for tiden ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

For den primære prediksjonen er det for tiden ingen relevant litteratur tilgjengelig.

Til orientering finnes én publikasjon knyttet til en annen predikert indikasjon (migrene med hjernestammeaura):

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [17059442](https://pubmed.ncbi.nlm.nih.gov/17059442/) | 2006 | Kasuistikk | Cephalalgia | Tadalafil var forbundet med typisk migreneaura uten hodepine. Dette er et bivirkningssignal, ikke et tegn på terapeutisk nytte. |

---

## Informasjon om det norske markedet

<!-- review:begin no-lic-20261106-tadalafil-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Totalt finnes 6 godkjenninger, og alle er opphevet. Den sjette (Yuvanci, pulmonal arteriell hypertensjon) er ikke vist i tabellen, som er begrenset til fem.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Setningen om hvor mange godkjenninger den tidligere tabellen viste, er også fjernet: lisenstabellen lages nå av programmet og viser alle godkjenningene i dataene (2026-11-24). Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-tadalafil-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000436 | Cialis | tadalafil | Erectile Dysfunction | Gyldig |
| EMEA/H/C/001021 | Adcirca (previously Tadalafil Lilly) | tadalafil | Hypertension, Pulmonary | Gyldig |
| EMEA/H/C/003787 | Tadalafil Mylan | tadalafil | Erectile Dysfunction | Gyldig |
| EMEA/H/C/004297 | Talmanco (previously Tadalafil Generics) | tadalafil | Hypertension, Pulmonary | Gyldig |
| EMEA/H/C/004666 | Tadalafil Lilly | tadalafil | Erectile Dysfunction | Gyldig |
| EMEA/H/C/005001 | Yuvanci | macitentan; tadalafil | Pulmonary Arterial Hypertension | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-tadalafil-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Adcirca (previously Tadalafil Lilly) (EMA-produktnummer EMEA/H/C/001021), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Voksne
> Behandling av pulmonal arteriell hypertensjon (PAH), klassifisert som WHO funksjonsklasse II og III, for å forbedre arbeidskapasiteten (se pkt. 5.1).

Kilde: [Adcirca (previously Tadalafil Lilly) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/adcirca-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001021; preparatomtale oppdatert 27/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-tadalafil-1 -->

## Sikkerhetsvurderinger

**Kontraindikasjoner fra kunnskapsgrafen** (ikke fra preparatomtale): Kunnskapsgrafen (PrimeKG) knytter tadalafil til blant annet følgende tilstander:
- **Hjerte og kar:** aortastenose, hypotensjon, akutt koronarsyndrom, hjerteinfarkt, hypertrofisk kardiomyopati
- **Hjerne og kar:** hjerneslag, cerebrovaskulære sykdommer, hjerneinfarkt
- **Blod:** blodkoagulasjonsforstyrrelser, sigdcelleanemi, hemoglobinopati, plasmacellemyelom, leukemi
- **Penis:** priapisme, Peyronies sykdom
- **Øvrige:** leversvikt, epilepsi, hørselstap, synstap

**Legemiddelinteraksjoner:** Totalt 100 interaksjoner er registrert. Blant dem er flere av moderat alvorlighetsgrad, blant annet aprepitant, deksametason, klaritromycin, cimetidin, mikonazol, klotrimazol, lorkaserin, sapropterin og SGLT2-hemmere (kanagliflozin, dapagliflozin, empagliflozin, ertugliflozin). Papaverin er vurdert som mindre alvorlig.

**Migrene:** Kasuistikken tyder på at tadalafil kan utløse migreneaura, sannsynligvis via nitrogenoksid/cGMP-mediert vasodilatasjon. Forsiktighet er påkrevd hos pasienter med migreneaura.

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for Ambras-type hypertrichosis bygger kun på modellscore (L5), uten kliniske studier, litteratur eller plausibel mekanisme.

<!-- review:begin no-lic-20261106-tadalafil-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen for Ambras-type hypertrichosis bygger kun på modellscore (L5), uten kliniske studier, litteratur eller plausibel mekanisme. Alle norske godkjenninger er dessuten opphevet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-tadalafil-2 -->

**For å gå videre kreves følgende:**
- Gjennomgang av preparatomtale for advarsler og kontraindikasjoner (blokkerende datamangel)
- Data om virkningsmekanisme (MOA) fra DrugBank
- Målrettet litteratursøk for kyfoskoliotisk hjertesykdom, som er den mest biologisk plausible kandidaten, ev. som en prioritert alternativ indikasjon
- Avklaring av legemidlets reguleringsstatus i Norge dersom videre utvikling er aktuelt

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Totalt finnes 6 godkjenninger, og alle er opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «Alle norske godkjenninger er dessuten opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Cialis (tadalafil) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Adcirca (previously Tadalafil Lilly) lagt inn som sitat | Avsnitt med kilder lagt til | [Adcirca (previously Tadalafil Lilly) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/adcirca-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

