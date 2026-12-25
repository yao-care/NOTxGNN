---
layout: default
title: Rufinamide
parent: Kun modellprediksjon (L5)
nav_order: 371
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "RUFINAMIDE"
predicted_indications: ["perioral myoclonia with absences"]
description: "Rufinamide: predikert ny indikasjon Perioral myoclonia with absences (evidensnivå L5). Opprinnelig indikasjon: Epilepsy"
---

# Rufinamide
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

## Rufinamide: Perioral myoclonia with absences
{: .text-alpha }

## Oppsummering

Rufinamid er et legemiddel som opprinnelig brukes mot **epilepsi**. Etter det som er kjent fra generell farmakologi, er det godkjent for anfall ved Lennox-Gastaut-syndrom.
TxGNN-modellen predikerer at det kan være effektivt mot **febril infeksjonsrelatert epilepsisyndrom (FIRES)**.
Det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** i de innsamlede dataene som støtter denne retningen, så prediksjonen er rent modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Epilepsy |
| Predikert ny indikasjon | Perioral myoclonia with absences |
| TxGNN-prediksjonsscore | 0.9951 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Rufinamide (uoffisiell oversettelse): «Den/de nøyaktige mekanismen(e) som rufinamid utøver sin antiepileptiske effekt gjennom, er ukjent. Resultatene fra in vitro-studier tyder på at den viktigste virkningsmekanismen til rufinamid er modulering av aktiviteten til natriumkanaler, og spesielt forlengelse av kanalens inaktive tilstand.» Engelsk originaltekst: "The precise mechanism(s) by which rufinamide exerts its antiepileptic effect is unknown. The results of in vitro studies suggest that the principal mechanism of action of rufinamide is modulation of the activity of sodium channels and, in particular, prolongation of the inactive state of the channel." ([DailyMed: Banzel (rufinamide) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a3fa925-1abd-458a-bd57-4ae780a1ef2d), versjon av 2022-12-15; hentet 2026-11-19). Ut fra generell farmakologi antas rufinamid å forlenge den inaktive tilstanden til spenningsstyrte natriumkanaler, noe som kan dempe anfallsaktivitet. Legemidlet har dokumentert effekt ved epilepsi, og mekanistisk kan det tenkes å være relevant for andre epilepsiformer.

FIRES er en behandlingsresistent epileptisk encefalopati som oppstår etter feber, og har en tydelig nevroinflammatorisk komponent. Natriumkanalmodulering kan derfor trolig gi bare symptomatisk anfallsdemping, ikke behandling av selve inflammasjonen.

Modellen predikerer også fire andre epilepsisyndromer, alle med evidensnivå L5 og ingen studier eller litteratur:

| Rang | Predikert indikasjon | TxGNN-score | Merknad |
|------|------|------|------|
| 2 | Perioral myoklonus med absenser | 0,9951 | Natriumkanalblokkere kan forverre enkelte generaliserte absenser og myoklone anfall |

---

## Klinisk studieevidens

Foreløpig er det ingen registrerte kliniske studier knyttet til denne indikasjonen.

---

## Litteraturevidens

Foreløpig er det ingen relevant litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000660 | Inovelon | rufinamide | Epilepsy | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-rufinamide-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Inovelon (EMA-produktnummer EMEA/H/C/000660), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Inovelon er indisert som tilleggsbehandling ved epileptiske anfall forbundet med Lennox-Gastaut syndrom hos pasienter fra 1 år.

Kilde: [Inovelon — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/inovelon-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000660; preparatomtale oppdatert 15/04/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-rufinamide-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf (ikke fra preparatomtale):** TxGNN-kunnskapsgrafen (PrimeKG) knytter rufinamid til følgende sykdommer: leversvikt, leversykdom, sykdom i galleblæren, leukopeni, angstlidelse, nevrotisk lidelse og dystymi. Disse bør verifiseres mot preparatomtalen.
- **Legemiddelinteraksjoner:** Det er registrert 100 interaksjoner, og de 20 første som er vist har alle alvorlighetsgrad moderat. Eksempler er:
  - Kortikosteroider: hydrokortison, prednison, triamcinolon, betametason
  - Vitamin D-forbindelser: kolekalsiferol, kalsifediol, kalsitriol
  - Opioider og beslektede: morfin, difenoksin, difenoksylat
  - Cannabinoider: dronabinol, nabilon
  - Kvalmehemmere: ondansetron, metoklopramid, rolapitant
  - Andre: pioglitazon, bupropion, eliglustat, naloksegol, nitisinon

Advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelige i dataene. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på en modellscore uten støtte fra kliniske studier eller litteratur (evidensnivå L5). Sikkerhetsdata fra preparatomtalen mangler.

<!-- review:begin no-lic-20261106-rufinamide-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «I tillegg er den eneste norske tillatelsen avregistrert, og sikkerhetsdata fra preparatomtalen mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-rufinamide-1 -->

**For å gå videre kreves følgende:**
- Hente og analysere advarsler og kontraindikasjoner fra preparatomtalen (blokkerende datamangel)
- Innhente data om virkningsmekanisme fra DrugBank
- Litteratursøk og søk etter kliniske studier om rufinamid ved FIRES og de andre predikerte syndromene
- Avklare rutekompatibilitet og likhet med den opprinnelige indikasjonen
- Avklare mulig markedsstatus i Norge

<!-- review:begin no-lic-20261106-rufinamide-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklare mulig markedsstatus i Norge, siden Inovelon er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-rufinamide-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste norske tillatelsen avregistrert, og s» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden Inovelon er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Banzel (rufinamide) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a3fa925-1abd-458a-bd57-4ae780a1ef2d) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Inovelon lagt inn som sitat | Avsnitt med kilder lagt til | [Inovelon — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/inovelon-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

