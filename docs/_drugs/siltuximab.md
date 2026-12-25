---
layout: default
title: Siltuximab
parent: Kun modellprediksjon (L5)
nav_order: 383
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Siltuximab: predikert ny indikasjon Ekstrakutant mastocytom (evidensnivå L5). Opprinnelig indikasjon: Gigantisk lymfeknutehyperplasi (Castlemans sykdom)"
monitor_inn: "SILTUXIMAB"
predicted_indications: ["extracutaneous mastocytoma", "hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "Kaposi's sarcoma (disease)", "autosomal recessive familial Mediterranean fever", "aggressive systemic mastocytosis", "autosomal dominant familial periodic fever"]
---

# Siltuximab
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

## Siltuksimab: Fra Castlemans sykdom til ekstrakutant mastocytom
{: .text-alpha }

## Oppsummering i en setning

Siltuksimab er et monoklonalt antistoff mot interleukin-6 (IL-6), opprinnelig brukt til behandling av gigantisk lymfeknutehyperplasi (Castlemans sykdom).
TxGNN-modellen forutsier at legemidlet kan være virksomt mot **ekstrakutant mastocytom**, men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen bygger kun på modellen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Gigantisk lymfeknutehyperplasi (Castlemans sykdom) |
| Predikert ny indikasjon | Ekstrakutant mastocytom |
| TxGNN-prediksjonsscore | 0,9964 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (avvent) |

---

## Hvorfor er denne prediksjonen rimelig?

Siltuksimab blokkerer IL-6, en sentral betennelsescytokin. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Siltuximab (uoffisiell oversettelse): «Siltuksimab binder humant IL-6 og forhindrer binding av IL-6 til både løselige og membranbundne IL-6-reseptorer. IL-6 har vist seg å være involvert i ulike normale fysiologiske prosesser, som induksjon av immunglobulinsekresjon.» Engelsk originaltekst: "Siltuximab binds human IL-6 and prevents the binding of IL-6 to both soluble and membrane-bound IL-6 receptors. IL-6 has been shown to be involved in diverse normal physiologic processes such as induction of immunoglobulin secretion." ([DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b), versjon av 2024-08-27; hentet 2026-11-19). Ut fra kjent informasjon er siltuksimab et anti-IL-6-antistoff, og effekten ved Castlemans sykdom, en lymfoproliferativ lidelse drevet av IL-6, er godt etablert.

Koblingen til mastcellesvulster er foreløpig bare en grafbasert prediksjon fra TxGNN. IL-6 kan bidra til mastcellebiologi og det inflammatoriske mikromiljøet, men det er ikke levert klinisk dokumentasjon eller litteratur som støtter denne indikasjonen. Likheten mellom den opprinnelige og den nye indikasjonen er ikke vurdert.

Det bør også nevnes at flere andre predikerte indikasjoner har lignende score (blant annet hepatisk veno-okklusiv sykdom, Kaposis sarkom og familiær middelhavsfeber). Av disse har Kaposis sarkom den mest plausible, men indirekte, mekanistiske begrunnelsen: HHV-8 koder for en viral IL-6-homolog og er også en årsak til multisentrisk Castlemans sykdom.

---

## Klinisk studiedokumentasjon

Det er foreløpig ingen registrerte kliniske studier knyttet til denne indikasjonen.

---

## Litteraturdokumentasjon

Det finnes foreløpig ingen relatert litteratur for denne indikasjonen.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003708 | Sylvant | siltuximab | Giant Lymph Node Hyperplasia | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-siltuximab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Godkjenningen er gyldig. Legemidlet er markedsført i Norge, med 1 gyldig godkjenning av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-siltuximab-1 -->

---

<!-- review:begin no-lsmpc-20261225-siltuximab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Sylvant (EMA-produktnummer EMEA/H/C/003708), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> SYLVANT er indisert til behandling av voksne pasienter med multisentrisk Castlemans sykdom (MCD), som er humant immunsviktvirus (hiv)-negative og humant herpesvirus-8 (HHV-8)-negative.

Kilde: [Sylvant — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/sylvant-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003708; preparatomtale oppdatert 30/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-siltuximab-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (100 interaksjoner funnet i databasen; utvalg nedenfor):

- **Alvorlig (Major):** deferipron
- **Moderat:** simvastatin, apiksaban, warfarin, rivaroksaban, dikumarol, lidokain, hydrokodon, teofyllin, roflumilast, aminofyllin, oksytrofyllin, takrolimus, fentanyl, stivkrampetoksoid-vaksine, nifedipin
- **Mindre (Minor):** sinksulfat, sinkacetat, sinkglukonat, sinkklorid

Mange av interaksjonene gjelder legemidler som metaboliseres via CYP-enzymer, noe som er forenlig med at IL-6-blokade kan normalisere CYP-aktiviteten. Dette bør vurderes nærmere ved samtidig bruk.

Informasjon om advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelig. Se preparatomtalen for øvrig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
Prediksjonen for ekstrakutant mastocytom støttes bare av TxGNN-modellen (evidensnivå L5), uten kliniske studier eller publikasjoner. Viktige sikkerhetsdata fra preparatomtalen mangler imidlertid.

<!-- review:begin no-lic-20261201s-siltuximab-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge med 1 gyldig markedsføringstillatelse av 1, men viktige sikkerhetsdata fra preparatomtalen mangler.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-siltuximab-2 -->

**For å gå videre kreves følgende:**
- Hente og analysere preparatomtalen (advarsler og kontraindikasjoner), slik at sikkerhetsvurderingen kan gjennomføres
- Supplere data om virkningsmekanisme (MOA)
- Gjennomføre litteratursøk og prekliniske studier som undersøker IL-6s rolle i mastcellesvulster
- Avklare tilgjengelighet og status for markedsføringstillatelse i Norge
- Vurdere om Kaposis sarkom bør prioriteres som et alternativt forskningsspørsmål, siden den mekanistiske begrunnelsen der er sterkere (evidensnivå L4)

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført 1 av 1; sikkerhetsdata mangler» → sikkerhetsdata mangler | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Sylvant lagt inn som sitat | Avsnitt med kilder lagt til | [Sylvant — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/sylvant-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

