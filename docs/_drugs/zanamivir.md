---
layout: default
title: Zanamivir
parent: Kun modellprediksjon (L5)
nav_order: 457
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Zanamivir: predikert ny indikasjon Pyelonefritt (evidensnivå L5). Opprinnelig indikasjon: Influenza (Influenza, Human)"
monitor_inn: "ZANAMIVIR"
predicted_indications: ["pyelonephritis", "disorder of tyrosine metabolism"]
---

# Zanamivir
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **2** stk.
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

## Zanamivir: Fra influensa til pyelonefritt
{: .text-alpha }

## Oppsummering i én setning

Zanamivir er en nevraminidasehemmer som opprinnelig brukes til behandling av influensa (Influenza, Human).
TxGNN-modellen predikerer at legemidlet kan ha effekt mot **pyelonefritt**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen.
Den høye modellscoren ser ut til å være et beregningsmessig artefakt og ikke et resultat av biologisk evidens.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Influenza (Influenza, Human) |
| Predikert ny indikasjon | Pyelonefritt |
| TxGNN-prediksjonsscore | 0,9984 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er (eller er ikke) denne prediksjonen rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Zanamivir (uoffisiell oversettelse): «Zanamivir er et antiviralt legemiddel med aktivitet mot influensavirus. […] Zanamivir er en hemmer av influensavirusets nevraminidase (NA), et enzym som frigjør viruspartikler fra plasmamembranen i infiserte celler og fremmer virusspredning i luftveiene. I nevraminidasehemmingsanalyser er zanamivir aktivt mot alle NA-enzymsubtyper fra N1 til N9.» Engelsk originaltekst: "Zanamivir is an antiviral drug with activity against influenza virus. […] Zanamivir is an inhibitor of influenza virus neuraminidase (NA), an enzyme that releases viral particles from the plasma membrane of infected cells and promotes virus spread in the respiratory tract. In neuraminidase inhibition assays, zanamivir is active against all NA enzyme subtypes N1 to N9." ([DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d), versjon av 2026-07-23; hentet 2026-11-19). Basert på kjent informasjon er zanamivir en hemmer av det virale enzymet nevraminidase, med aktivitet mot influensa A og B.

Pyelonefritt er vanligvis en bakteriell nyreinfeksjon, oftest forårsaket av *E. coli*. Det finnes bakterielle nevraminidaser (sialidaser), men zanamivir er ikke kjent for å ha klinisk meningsfull antibakteriell aktivitet, og det foreligger ingen støttende data. Det er dermed ingen etablert mekanistisk kobling mellom den opprinnelige og den predikerte indikasjonen.

Den svært høye TxGNN-scoren (0,9984) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Prediksjonen bør derfor betraktes som en hypotese uten støtte.

Merk også at den nest rangerte prediksjonen, **forstyrrelse i tyrosinmetabolismen** (score 0,9902), heller ikke har noen plausibel mekanistisk kobling. Nevraminidase har ingen kjent rolle i tyrosinkatabolismen. De tre publikasjonene som ble hentet frem, handler om resistens mot nevraminidasehemmere (oseltamivir-resistens, en SPR-analyse og en N294S-mutasjon i nevraminidase) og er urelaterte til tyrosinmetabolisme. Treffet skyldes trolig et nøkkelordartefakt («tyrosin» mot aminosyremutasjoner).

---

## Klinisk studieevidens

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig finnes ingen relatert litteratur for pyelonefritt.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004102 | Dectova | zanamivir | Influenza, Human | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-zanamivir-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, og det finnes 1 gyldig markedsføringstillatelse av 1 for zanamivir i dataene.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-zanamivir-1 -->

---

<!-- review:begin no-lsmpc-20261225-zanamivir-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Dectova (EMA-produktnummer EMEA/H/C/004102), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Dectova er indisert til behandling av komplisert og potensielt livstruende influensa type A og B virusinfeksjon hos voksne og barn (alder ≥6 måneder) når:
> • Pasientens influensavirus er resistent eller mistenkt for å være resistent mot andre legemidler mot influensa enn zanamivir, og/eller
> • Andre antivirale legemidler for behandling av influensa, inkludert inhalert zanamivir, ikke er hensiktsmessig for pasienten.

Kilde: [Dectova — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/dectova-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004102; preparatomtale oppdatert 10/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-zanamivir-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (PrimeKG, ikke preparatomtale):** epilepsi, kronisk obstruktiv lungesykdom (KOLS), tidligdebuterende alvorlig KOLS, bronkiale sykdommer og delirium. Disse er relasjoner fra en kunnskapsgraf og må verifiseres mot preparatomtalen.
- **Legemiddelinteraksjoner (8 funnet):**
  - Insulin human (inhalasjon, hurtigvirkende): **moderat**
  - Klaritromycin, loratadin, montelukast, ketotifen, feksofenadin, ibuprofen og diklofenak: alvorlighetsgrad ukjent

Informasjon om advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelig. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for pyelonefritt har kun modellstøtte (L5), uten kliniske studier, uten litteratur og uten plausibel mekanistisk kobling.

<!-- review:begin no-lic-20261124b-zanamivir-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg er den eneste norske/europeiske godkjenningen kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-zanamivir-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel)
- Data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Prekliniske data (in vitro) som viser eventuell antibakteriell aktivitet mot uropatogener som *E. coli*
- Vurdering av administrasjonsvei og farmakokinetikk (nyre-/urinkonsentrasjoner) for den predikerte indikasjonen
- Systematisk litteratursøk målrettet mot pyelonefritt

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d) |
| 2026-11-24 | Fjernet: «I tillegg er den eneste norske/europeiske godkjenningen kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Dectova lagt inn som sitat | Avsnitt med kilder lagt til | [Dectova — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/dectova-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

