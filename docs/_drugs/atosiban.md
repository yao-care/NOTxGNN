---
layout: default
title: Atosiban
parent: Kun modellprediksjon (L5)
nav_order: 44
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Atosiban: predikert ny indikasjon Primær arvelig glaukom (evidensnivå L5). Opprinnelig indikasjon: Prematur fødselsrier (Obstetric Labor, Premature)"
monitor_inn: "ATOSIBAN"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "congenital hypotrichosis milia", "alopecia", "hypotrichosis simplex of the scalp", "vascular disease", "diffuse alopecia areata", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "visceral calciphylaxis"]
---

# Atosiban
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

## Atosiban: Fra prematur fødselsrier til primær arvelig glaukom
{: .text-alpha }

## Oppsummering i én setning

Atosiban er en oksytocin- og vasopressinreseptorantagonist som opprinnelig brukes som tokolytikum for å utsette for tidlig fødsel (prematur fødselsrier).
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **primær arvelig glaukom**,
men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Prematur fødselsrier (Obstetric Labor, Premature) |
| Predikert ny indikasjon | Primær arvelig glaukom |
| TxGNN-prediksjonsscore | 0,9992 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold (avvent) |

---

## Hvorfor er denne prediksjonen rimelig?

For tiden foreligger det ikke detaljerte data om virkningsmekanismen i de innsamlede dataene. Ut fra kjent informasjon er atosiban en antagonist på oksytocinreseptoren (OXTR) og vasopressinreseptorene V1A, V1B og V2. Effekten ved prematur fødselsrier er etablert, og den skyldes hemming av oksytocinmediert sammentrekning av livmoren.

Koblingen til glaukom er derimot spekulativ. En eventuell sammenheng måtte gå via oksytocin-/vasopressinsignalering i øyevev, for eksempel væskedynamikk i kammervann eller funksjonen til trabekelverket. Dette støttes ikke av de foreliggende dataene. Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Det samme gjelder de øvrige toppredikerte indikasjonene (blant annet åpenvinklet glaukom, alopeci og flere sjeldne tilstander): ingen av dem har kliniske studier eller litteratur.

---

## Klinisk studiedokumentasjon

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturdokumentasjon

Foreløpig er det ingen relatert litteratur tilgjengelig for primær arvelig glaukom.

For sammenligning: For den predikerte indikasjonen «vaskulær sykdom» (rangert som nr. 6) ble det funnet litteratur, men den er nesten utelukkende prekliniske rottestudier av oksytocinmediert kardiobeskyttelse (agonist, ikke atosiban) og kan ikke regnes som støtte for atosiban ved glaukom.

<!-- review:begin no-lic-20261106-atosiban-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Begge godkjenningene har status avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-atosiban-1 -->

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000253 | Tractocile | atosiban (as acetate) | Obstetric Labor, Premature | Gyldig |
| EMEA/H/C/002329 | Atosiban SUN | atosiban (as acetate) | Obstetric Labor, Premature | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-atosiban-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Atosiban SUN (EMA-produktnummer EMEA/H/C/002329), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Atosiban er indisert for å utsette truende prematur fødsel hos gravide voksne kvinner med:
> - regelmessige uteruskontraksjoner med minst 30 sekunders varighet og en hyppighet på ≥ 4 per 30 minutter,
> - cervikal dilatasjon på 1 til 3 cm (0-3 hos nullipara) og en utflating på ≥ 50%,
> - en gestasjonsalder fra 24 til 33 fullgåtte uker,
> - en normal føtal hjertefrekvens.

Kilde: [Atosiban SUN — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/atosiban-sun-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002329; preparatomtale oppdatert 20/06/2024; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-atosiban-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner / farmakologisk målprofil**: Dataene viser bindingsprofil mot reseptorene V1A (AVPR1A), V1B (AVPR1B), V2 (AVPR2) og oksytocinreseptoren (OXTR). Dette er målreseptorer og ikke interaksjoner mellom legemidler.
- **Sikkerhetssignal i litteraturen**: En kohortestudie (PMID 30646165) rapporterer en assosiasjon mellom tokolytikaeksponering og intraventrikulær blødning og død hos premature nyfødte. Funnet er ikke spesifikt for atosiban og er ikke effektevidens.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
Prediksjonen om primær arvelig glaukom er kun modellbasert (L5), uten kliniske studier eller litteratur, og uten et støttet mekanistisk grunnlag.

<!-- review:begin no-lic-20261201s-atosiban-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Atosiban er dessuten markedsført i Norge, med 2 gyldige godkjenninger av 2.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-atosiban-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) og en undersøkelse av om oksytocin-/vasopressinreseptorer har en rolle i øyets trykkregulering
- Prekliniske studier (for eksempel i modeller for intraokulært trykk) som kan teste hypotesen
- Preparatomtale med advarsler og kontraindikasjoner for en fullstendig sikkerhetsvurdering
- Vurdering av administrasjonsvei: atosiban gis intravenøst, noe som er lite egnet ved kronisk øyesykdom, og lokal øyeformulering må avklares

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Begge godkjenningene har status avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Atosiban SUN lagt inn som sitat | Avsnitt med kilder lagt til | [Atosiban SUN — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/atosiban-sun-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

