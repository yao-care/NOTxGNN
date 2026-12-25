---
layout: default
title: Chenodeoxycholic Acid
parent: Kun modellprediksjon (L5)
nav_order: 96
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Chenodeoxycholic Acid: predikert ny indikasjon Homozygot familiær hyperkolesterolemi (evidensnivå L5). Opprinnelig indikasjon: Cerebrotendinøs xantomatose"
monitor_inn: "CHENODEOXYCHOLIC ACID"
predicted_indications: ["homozygous familial hypercholesterolemia", "brain small vessel disease 1 with or without ocular anomalies", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "obsolete familial combined hyperlipidemia", "obsolete hyperuricemia (disease)"]
---

# Chenodeoxycholic Acid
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

## Kenodeoksykolsyre: Fra cerebrotendinøs xantomatose til homozygot familiær hyperkolesterolemi
{: .text-alpha }

## Oppsummering

Kenodeoksykolsyre (CDCA) er en primær gallesyre som opprinnelig brukes til å behandle cerebrotendinøs xantomatose (CTX) og medfødte stoffskiftefeil.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **homozygot familiær hyperkolesterolemi**, men det finnes **ingen kliniske studier** og **ingen litteratur som direkte omhandler denne indikasjonen**. Den eneste tilknyttede publikasjonen er en oversikt om CTX, altså den allerede godkjente indikasjonen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Cerebrotendinøs xantomatose; medfødte stoffskiftefeil |
| Predikert ny indikasjon | Homozygot familiær hyperkolesterolemi |
| TxGNN-prediksjonsscore | 0,9957 |
| Evidensnivå | L5 (kun indirekte mekanistisk grunnlag, ingen studier på den nye indikasjonen) |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig (eller ikke)?

CDCA er en primær gallesyre som undertrykker leverens syntese av kolesterol og gallesyrer via FXR-aktivering og negativ tilbakekobling på CYP7A1 og CYP27A1. Ved CTX, som skyldes mangel på enzymet sterol-27-hydroksylase, reduserer dette opphopningen av kolesterol og kolestanol i vev. Data om detaljert virkningsmekanisme fra legemiddeldatabasen er ikke tilgjengelig i de sammenstilte dataene, så beskrivelsen over bygger på en mekanistisk vurdering.

Koblingen til homozygot familiær hyperkolesterolemi (HoFH) er indirekte. HoFH skyldes dysfunksjon i LDL-reseptoren, og i prinsippet kan modulering av gallesyresyntesen påvirke kolesterolhomeostasen. CDCA er imidlertid historisk rapportert å kunne øke LDL-kolesterol i enkelte situasjoner, så nytte ved HoFH er ikke støttet. Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens eller dokumentert klinisk effekt.

De fire neste prediksjonene (småkarsykdom i hjernen type 1, familiært hematuri-retinal arteriolær tortuositet-kontrakturer-syndrom, foreldet familiær kombinert hyperlipidemi og foreldet hyperurikemi) har ingen identifisert mekanistisk sammenheng eller klinisk evidens. De ser ut til å være beregningsmessige artefakter og får anbefalingen «Hold».

## Evidens fra kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert.

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [25424010](https://pubmed.ncbi.nlm.nih.gov/25424010/) | 2014 | Oversiktsartikkel | Orphanet J Rare Dis | Omfattende gjennomgang av patogenese, klinikk, diagnostikk og behandling av CTX. Gjelder den godkjente indikasjonen, ikke HoFH. |

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004061 | Chenodeoxycholic acid Leadiant (previously Chenodeoxycholic… | chenodeoxycholic acid | Xanthomatosis, Cerebrotendinous; Metabolism, Inborn Errors | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lsmpc-20261225-chenodeoxycholic_acid-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Chenodeoxycholic acid Leadiant (previously Chenodeoxycholic acid sigma-tau) (EMA-produktnummer EMEA/H/C/004061), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Kenodeoksykolsyre er indisert til behandling av medfødte feil i den primære gallesyresyntesen på grunn av mangel på sterol-27-hydroksylase (i form av cerebrotendinøs xantomatose, CTX) hos spedbarn, barn og ungdom i alderen 1 måned til 18 år samt voksne.

Kilde: [Chenodeoxycholic acid Leadiant (previously Chenodeoxycholic acid sigma-tau) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/chenodeoxycholic-acid-leadiant-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004061; preparatomtale oppdatert 24/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-chenodeoxycholic_acid-1 -->

## Sikkerhetsvurderinger

Pakningsvedlegg med advarsler og kontraindikasjoner er ikke tilgjengelig i de sammenstilte dataene. Se pakningsvedlegget for fullstendig sikkerhetsinformasjon.

- **Mulige kontraindikasjoner (fra kunnskapsgraf, ikke preparatomtale)**: leversykdom, gallblæresykdom, diarésykdom, kolestase, godartet tilbakevendende intrahepatisk kolestase, familiær intrahepatisk kolestase, sklerosende kolangitt, primær biliær kolangitt og Reynolds syndrom.
- **Legemiddelinteraksjoner**: Totalt 56 interaksjoner er registrert. Blant de 20 som er listet, er alle av moderat alvorlighetsgrad. De viktigste gruppene er:
  - Østrogener: etinylestradiol, østradiol, konjugerte østrogener
  - Fibrater og kolesterolsenkende midler: gemfibrozil, fenofibrat, klofibrat, ezetimib
  - Gallesyrebindere: kolestyramin, kolesevelam, kolestipol
  - Antacida: aluminiumhydroksid
  - Asparaginaser og kreftlegemidler: asparaginase (E. coli og Erwinia), kalaspargase pegol, brentuksimab vedotin, klofarabin
  - Andre: cannabidiol, bedakvilin, anisindion

Merk at gallesyrebindere kan binde CDCA og redusere opptaket, og at kombinasjon med lipidsenkende midler krever vurdering i en eventuell HoFH-setting.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Det finnes ingen kliniske studier eller direkte litteratur som støtter bruk ved HoFH, og CDCA kan tvert imot øke LDL-kolesterol. Den høye prediksjonsscoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

<!-- review:begin no-lic-20261201s-chenodeoxycholic_acid-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «I tillegg er legemidlet markedsført i Norge, og den eneste godkjenningen (1 av 1) er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-chenodeoxycholic_acid-1 -->

**For å komme videre trengs følgende:**
- Pakningsvedlegg med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme fra legemiddeldatabasen
- Prekliniske eller kliniske data som viser effekt og sikkerhet på LDL-kolesterol hos HoFH-pasienter
- Vurdering av udekket behov i forhold til eksisterende HoFH-behandlinger
- Avklaring av doseringsform og administrasjonsvei

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Chenodeoxycholic acid Leadiant (previously Chenodeoxycholic acid sigma-tau) lagt inn som sitat | Avsnitt med kilder lagt til | [Chenodeoxycholic acid Leadiant (previously Chenodeoxycholic acid sigma-tau) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/chenodeoxycholic-acid-leadiant-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

