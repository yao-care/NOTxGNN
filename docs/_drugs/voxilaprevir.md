---
layout: default
title: Voxilaprevir
parent: Kun modellprediksjon (L5)
nav_order: 456
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Voxilaprevir: predikert ny indikasjon Hepatitt B-virusinfeksjon (evidensnivå L5). Opprinnelig indikasjon: Kronisk hepatitt C"
monitor_inn: "voxilaprevir"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "chronic hepatitis B virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
---

# Voxilaprevir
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

## Voksilaprevir: Fra kronisk hepatitt C til hepatitt B-virusinfeksjon
{: .text-alpha }

## Oppsummering i én setning

Voksilaprevir er en HCV NS3/4A-proteasehemmer som opprinnelig brukes mot kronisk hepatitt C, som del av kombinasjonen sofosbuvir/velpatasvir/voksilaprevir (Vosevi).
TxGNN-modellen predikerer at legemidlet kan ha effekt mot **hepatitt B-virusinfeksjon**, men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen, og det er ikke funnet noen plausibel virkningsmekanisme.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Kronisk hepatitt C |
| Predikert ny indikasjon | Hepatitt B-virusinfeksjon |
| TxGNN-prediksjonsscore | 0,9984 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Voxilaprevir (uoffisiell oversettelse): «Hepatitt C-virus serinprotease, NS3/NS4A-hemmer». Engelsk originaltekst: "Hepatitis C virus serine protease, NS3/NS4A inhibitor" ([ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372), CC BY-SA 3.0; hentet 2026-11-19). Voksilaprevir er kjent som en hemmer av HCV NS3/4A-serinprotease, og effekten ved kronisk hepatitt C er godt dokumentert gjennom kombinasjonsregimet med sofosbuvir og velpatasvir.

Hepatitt B-viruset mangler imidlertid NS3/4A-proteasehomolog. Det replikerer via revers transkriptase/polymerase og har en annen replikasjonssyklus. Den høye TxGNN-scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Det finnes heller ingen kliniske studier eller litteratur som underbygger prediksjonen.

Merk også at HBV-reaktivering under DAA-behandling av hepatitt C er et sikkerhetsproblem, ikke en terapeutisk effekt.

Andre topprangerte prediksjoner (data samlet for denne rapporten) følger samme mønster:
- **Hepatitt E, hepatitt A, dyrehepatitt, HIV, SIV og FIV:** ingen mekanistisk støtte (andre proteasetyper eller manglende NS3/4A-type protease). De sju studiene knyttet til hepatitt A gjelder alle HCV og ble sannsynligvis koblet via søkeordet «hepatitt».
- **Omsk hemorragisk feber og Kyasanur-skogsykdom:** flavivirus med NS2B/NS3-protease gir en teoretisk, familiebasert begrunnelse, men uten noen form for evidens.

---

## Kliniske studier

Det finnes for tiden ingen kliniske studier registrert for hepatitt B-virusinfeksjon.

---

## Litteratur

Det finnes for tiden ingen relevant litteratur for hepatitt B-virusinfeksjon.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004350 | Vosevi | sofosbuvir; velpatasvir; voxilaprevi | Hepatitis C, Chronic | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (19 interaksjoner registrert i DDInter). Viktigste:
- **Alvorlig (Major):** rosuvastatin, edoksaban, ciklosporin
- **Moderat:** blant annet eluxadolin, obetikolsyre, kobicistat, apiksaban, eltrombopag, artesunat, afatinib, bosutinib, kobimetinib, etinylestradiol, idelalisib, lapatinib, lenvatinib, olaparib, pazopanib og teriflunomid

Se preparatomtalen for øvrig sikkerhetsinformasjon, inkludert advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore (evidensnivå L5). HBV mangler det proteasemålet voksilaprevir virker på, og det finnes verken kliniske studier eller litteratur.

<!-- review:begin no-lic-20261201s-voxilaprevir-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er dessuten markedsført i Norge, med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-voxilaprevir-1 -->

**For å gå videre kreves følgende:**
- Prekliniske data (in vitro-aktivitet mot HBV) som kan gi en mekanistisk begrunnelse
- Detaljerte data om virkningsmekanisme (MOA)
- Preparatomtale med advarsler og kontraindikasjoner for sikkerhetsvurdering
- Avklaring av regulatorisk status i Norge

<!-- review:begin no-lic-20261106-voxilaprevir-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status i Norge, siden eneste tillatelse er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-voxilaprevir-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden eneste tillatelse er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

