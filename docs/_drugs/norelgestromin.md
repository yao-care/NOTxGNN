---
layout: default
title: Norelgestromin
parent: Kun modellprediksjon (L5)
nav_order: 289
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Norelgestromin: predikert ny indikasjon Amenoré (evidensnivå L5). Opprinnelig indikasjon: Prevensjon"
monitor_inn: "NORELGESTROMIN"
predicted_indications: ["amenorrhea (disease)"]
---

# Norelgestromin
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

## Norelgestromin: Fra prevensjon til amenoré
{: .text-alpha }

## Oppsummering

Norelgestromin er et gestagen som opprinnelig brukes til **prevensjon**. Det gis som transdermal plaster sammen med etinyløstradiol. TxGNN-modellen predikerer at legemidlet kan ha effekt ved **amenoré**. Det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen, så prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Prevensjon |
| Predikert ny indikasjon | Amenoré |
| TxGNN-prediksjonsscore | 0,9951 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Norelgestromin er den aktive gestagenmetabolitten av norgestimat. Gestagener kan fremkalle bortfallsblødning og regulere livmorslimhinnen. Det finnes derfor en plausibel kobling til sekundær amenoré, for eksempel ved gestagentest eller syklusregulering.

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for norelgestromin and ethinyl estradiol (kombinasjonspreparat med Norelgestromin) (uoffisiell oversettelse): «NGMN er det aktive gestagenet som i stor grad er ansvarlig for den gestagene aktiviteten som oppstår hos kvinner etter påføring av depotplaster med norelgestromin og etinyløstradiol.» Engelsk originaltekst: "NGMN is the active progestin largely responsible for the progestational activity that occurs in women following application of norelgestromin and ethinyl estradiol transdermal system." ([DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02), versjon av 2026-04-16; hentet 2026-11-19). Ut fra kjent informasjon er norelgestromin en del av et kombinasjonsprodukt for hormonell prevensjon. Effekten ved prevensjon er dokumentert, og mekanistisk kan den være relevant for forstyrrelser i menstruasjonssyklusen.

Det er likevel viktig å tolke prediksjonen med forsiktighet. Hormonelle prevensjonsmidler forårsaker ofte amenoré som en virkning. Koblingen kan derfor gjenspeile en bivirkning eller en tilfeldig sammenheng snarere enn en terapeutisk bruk. Markedsstatusen (kun opphevede godkjenninger) begrenser dessuten praktisk overføring ytterligere.

---

## Klinisk studieevidens

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig finnes det ingen relatert litteratur.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000410 | Evra | norelgestromin; Ethinyl estradiol | Contraception | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-norelgestromin-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og 1 av 1 godkjenninger er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-norelgestromin-1 -->

---

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf (ikke preparatomtale):** TxGNN-kunnskapsgrafen (PrimeKG) knytter legemidlet til følgende sykdommer som kontraindikasjoner. Dette er modellbaserte koblinger og må verifiseres mot preparatomtalen:
  - Kardiovaskulære og metabolske: hypertensjon, koronarsykdom, hyperlipidemi (inkl. familiær), hypertriglyseridemi, hyperglykemi, diabetes mellitus, diabetisk ketoacidose, tromboflebitt
  - Lever og galle: leversykdom, gallblæresykdom
  - Nyre og urinveier: nyresykdom, pyoureter
  - Nevrologiske og psykiske: epilepsi, migrene (inkl. migrene med eller uten aura), angstlidelse, nevrotisk lidelse, dystymi
  - Metabolske/arvelige: arvelig porfyri, porfyrisykdommer, porfyri
  - Autoimmune og luftveier: systemisk lupus erythematosus (inkl. pediatrisk form), astma (inkl. indre og allergisk astma)
  - Kreft: kvinnelig brystkreft
  - Øye: funksjonelt synstap
- **Legemiddelinteraksjoner:** Én interaksjon er registrert, med **sugammadeks** (alvorlighetsgrad: Major).

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellen (evidensnivå L5), uten kliniske studier eller litteratur. Amenoré er dessuten en kjent virkning av hormonell prevensjon.

<!-- review:begin no-lic-20261106-norelgestromin-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Amenoré er dessuten en kjent virkning av hormonell prevensjon, og den eneste godkjenningen i Norge er opphevet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-norelgestromin-1 -->

**For å gå videre kreves følgende:**
- Gjennomgang av preparatomtalens advarsler og kontraindikasjoner (mangler foreløpig og er et blokkerende datagap)
- Data om virkningsmekanisme (MOA)
- Litteratur- og studiesøk for å avklare om koblingen er terapeutisk eller en bivirkning
- Vurdering av administrasjonsvei og formulering (kompatibilitet er ikke avklart)
- Vurdering av likhet mellom opprinnelig og ny indikasjon

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «og den eneste godkjenningen i Norge er opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

