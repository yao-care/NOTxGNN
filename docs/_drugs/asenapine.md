---
layout: default
title: Asenapine
parent: Kun modellprediksjon (L5)
nav_order: 39
drugbank_id: DB06216
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "Asenapine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "hydranencephaly (disease)", "syndromic myopia", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia 26, X-linked, female-limited", "atypical glycine encephalopathy"]
description: "Asenapine: predikert ny indikasjon Retinal dystrofi med eller uten ekstraokulære avvik (retinal dystrophy with or without extraocular anomalies) (evidensnivå L5)."
---

# Asenapine
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **9** stk.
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

## Asenapine: Retinal dystrofi med eller uten ekstraokulære avvik (retinal dystrophy with or without extraocular anomalies)
{: .text-alpha }

## Énlinjes sammendrag

Asenapin er et antipsykotikum som opprinnelig er godkjent for behandling av bipolar lidelse.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **retinal dystrofi med eller uten ekstraokulære avvik**, men dette er en ren modellprediksjon: det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter den.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Bipolar Disorder |
| Predikert ny indikasjon | Retinal dystrofi med eller uten ekstraokulære avvik (retinal dystrophy with or without extraocular anomalies) |
| TxGNN-prediksjonsscore | 0.9977 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Asenapine (uoffisiell oversettelse): «Virkningsmekanismen til asenapin ved schizofreni og bipolar lidelse type I er ukjent. Det er foreslått at effekten av asenapin ved schizofreni kan være mediert gjennom en kombinasjon av antagonistaktivitet ved D 2- og 5-HT 2A-reseptorer.» Engelsk originaltekst: "The mechanism of action of asenapine, in schizophrenia and bipolar I disorder, is unknown. It has been suggested that the efficacy of asenapine in schizophrenia could be mediated through a combination of antagonist activity at D 2 and 5-HT 2A receptors." ([DailyMed: Saphris (asenapine maleate) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5429f134-839f-4ffc-9944-55f51238def8), versjon av 2025-01-31; hentet 2026-11-19). Ut fra farmakologiske data virker asenapin på flere reseptorer: serotonin 5-HT1A, 5-HT1B, 5-HT1D, 5-HT1E og 5-HT2A, dopamin D2 og histamin H1. Dette er en typisk profil for et atypisk antipsykotikum, med sterkere affinitet for 5-HT2A enn for D2.

Det er ikke påvist noen mekanistisk sammenheng mellom denne reseptorprofilen og arvelig retinal dystrofi. Den høye modellscoren (0,9977) er en beregnet prediksjon uten støtte i studier eller publikasjoner. Forholdet mellom den opprinnelige og den nye indikasjonen er ikke vurdert (ikke fastslått), og ruteforenlighet er heller ikke vurdert.

Det samme mønsteret gjelder de øvrige høyt rangerte prediksjonene (blant annet glykosyleringsdefekt, hydranencefali, ulike former for myopi, Charcot-Marie-Tooth type 1G, polymikrogyri og atypisk glycinencefalopati): ingen av dem har kliniske data eller en plausibel farmakologisk begrunnelse. Dopaminerg signalering er generelt omtalt i myopiforskning, men dette er kun en spekulativ kobling.

Den overlapper direkte med asenapins eksisterende indikasjon (manisk eller blandet episode ved bipolar I-lidelse), og er derfor ikke et reelt repurposing-funn.

---

## Evidens fra kliniske studier

For toppprediksjonen (retinal dystrofi) er det foreløpig ingen relaterte kliniske studier registrert. Det er heller ingen registrerte studier for noen av de ti predikerte indikasjonene.

---

## Litteraturevidens

For toppprediksjonen (retinal dystrofi) finnes det foreløpig ingen relatert litteratur.

Utvalget under gjelder i hovedsak den eksisterende indikasjonen:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [23719049](https://pubmed.ncbi.nlm.nih.gov/23719049/) | 2013 | Metaanalyse av RCT-er | Int Clin Psychopharmacol | Effekt og tolerabilitet av asenapin ved akutt mani ved bipolar I-lidelse (fire RCT-er) |
| [26891297](https://pubmed.ncbi.nlm.nih.gov/26891297/) | 2016 | Systematisk oversikt | Int J Mol Sci | Atypiske antipsykotika ved bipolar depresjon med blandede trekk; evidensen er begrenset og motstridende |
| [20420486](https://pubmed.ncbi.nlm.nih.gov/20420486/) | 2010 | Oversikt | Expert Rev Neurother | Farmakologi og effekt av asenapin ved manske og blandede tilstander |
| [37815563](https://pubmed.ncbi.nlm.nih.gov/37815563/) | 2023 | Oversikt | JAMA | Diagnostikk og behandling av bipolar lidelse |
| [33460070](https://pubmed.ncbi.nlm.nih.gov/33460070/) | 2020 | Oversikt | Acta Psychiatr Scand | Evidensbaserte behandlingsvalg ved mani |
| [29170943](https://pubmed.ncbi.nlm.nih.gov/29170943/) | 2018 | Oversikt | Paediatr Drugs | Asenapin hos barn og unge med bipolar I-lidelse eller schizofreni |
| [28741044](https://pubmed.ncbi.nlm.nih.gov/28741044/) | 2017 | Åpen RCT | CNS Drugs | Asenapin sammenlignet med olanzapin ved borderline personlighetsforstyrrelse |
| [20135021](https://pubmed.ncbi.nlm.nih.gov/20135021/) | 2009 | Oversikt | Drugs Today | Asenapinmaleat ved schizofreni og bipolar mani |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001177 | Sycrest | asenapine maleate | Bipolar Disorder | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-asenapine-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Denne tillatelsen er gyldig. Det finnes dermed én gyldig markedsføringstillatelse av totalt én for asenapin i datagrunnlaget, og legemidlet er markedsført.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-asenapine-1 -->

---

<!-- review:begin no-lsmpc-20261225-asenapine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Sycrest (EMA-produktnummer EMEA/H/C/001177), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Sycrest er indisert for behandling av moderate til alvorlige maniske episoder assosiert med bipolar I lidelse hos voksne.

Kilde: [Sycrest — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/sycrest-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001177; preparatomtale oppdatert 03/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-asenapine-1 -->

## Sikkerhetsvurderinger

Informasjon fra preparatomtalen (advarsler og kontraindikasjoner) mangler i datagrunnlaget. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

**Kontraindikasjoner fra kunnskapsgrafen (PrimeKG, ikke fra preparatomtale):** Følgende tilstander er knyttet til legemidlet som kontraindikasjoner i TxGNNs kunnskapsgraf og bør verifiseres mot offisiell produktinformasjon:

- **Hjerte og kretsløp:** langt QT-syndrom (inkludert familiær form), torsades de pointes, ortostatisk hypotensjon, postural ortostatisk takykardisyndrom, hjerteinfarkt, koronar trombose, myokardiskemi, koronarsykdom
- **Cerebrovaskulære:** hjerneslag, cerebrovaskulær sykdom, hjerneinfarkt
- **Blod:** nøytropeni (inkludert alvorlig medfødt og syklisk), agranulocytose, leukopeni, hemoglobinopati
- **Metabolske:** diabetes mellitus, hyperglykemi, diabetisk ketoacidose, fedme (inkludert monogen), kaliummangel
- **Nevrologiske:** epilepsi, multisystematrofi, malignt nevroleptikasyndrom
- **Lever:** leversvikt

**Legemiddelinteraksjoner:** Datagrunnlaget inneholder kun farmakologiske målproteiner (5-HT1A, 5-HT1B, 5-HT1D, 5-HT1E, 5-HT2A, D2 og H1), ikke konkrete interaksjoner med andre legemidler.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for retinal dystrofi bygger utelukkende på modellscoren (evidensnivå L5), uten kliniske studier, litteratur eller plausibel mekanisme. Kunnskapsgrafen viser et omfattende sett av potensielle kontraindikasjoner.

<!-- review:begin no-lic-20261106-asenapine-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «I tillegg er den eneste norske tillatelsen trukket tilbake, og kunnskapsgrafen viser et omfattende sett av potensielle kontraindikasjoner.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-asenapine-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale fra DMP (advarsler og kontraindikasjoner) for sikkerhetsscreening
- Prekliniske eller mekanistiske studier som kan knytte asenapins reseptorprofil til retinal patologi
- Avklaring av markedsstatus i Norge
- Vurdering av ruteforenlighet og likhet mellom opprinnelig og ny indikasjon
- Dersom en indikasjon innen affektive lidelser skal følges opp, må det avklares om den utgjør en reell ny bruk, og ikke bare den eksisterende bipolar-indikasjonen

<!-- review:begin no-lic-20261106-asenapine-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus i Norge, siden tillatelsen er trukket tilbake» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-asenapine-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste norske tillatelsen trukket tilbake, og k» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden tillatelsen er trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Saphris (asenapine maleate) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5429f134-839f-4ffc-9944-55f51238def8) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Sycrest lagt inn som sitat | Avsnitt med kilder lagt til | [Sycrest — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/sycrest-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

