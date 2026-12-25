---
layout: default
title: Lipegfilgrastim
parent: Kun modellprediksjon (L5)
nav_order: 247
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Lipegfilgrastim: predikert ny indikasjon Primær frigjøringsforstyrrelse i blodplater (evidensnivå L5). Opprinnelig indikasjon: Ikke tilgjengelig i dataene"
monitor_inn: "LIPEGFILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "severe nonproliferative diabetic retinopathy", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "diabetic retinopathy"]
---

# Lipegfilgrastim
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

## Lipegfilgrastim: Fra et ikke-angitt opprinnelig bruksområde til primær frigjøringsforstyrrelse i blodplater
{: .text-alpha }

## Oppsummering i én setning

Lipegfilgrastim er en pegylert G-CSF-analog (vekstfaktor for hvite blodceller). Data som er samlet inn for denne rapporten oppgir ikke noe opprinnelig godkjent bruksområde.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **primær frigjøringsforstyrrelse i blodplater**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter prediksjonen. Den er kun en modellbasert beregning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke tilgjengelig i dataene |
| Predikert ny indikasjon | Primær frigjøringsforstyrrelse i blodplater |
| TxGNN-prediksjonsscore | 0,9993 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Lipegfilgrastim (uoffisiell oversettelse): «Granulocyttkolonistimulerende faktor-reseptoragonist». Engelsk originaltekst: "Granulocyte colony stimulating factor receptor agonist" ([ChEMBL CHEMBL4594230 (lipegfilgrastim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594230), CC BY-SA 3.0; hentet 2026-11-19). Lipegfilgrastim er en pegylert G-CSF-analog som virker på nøytrofil-linjen via G-CSF-reseptoren.

Primær frigjøringsforstyrrelse i blodplater er en kvalitativ funksjonsdefekt i blodplatene. Det er ikke påvist noen etablert mekanistisk sammenheng mellom G-CSF-signalering og denne tilstanden. Den høye TxGNN-scoren (0,9993) er en prediksjon fra TxGNN-modellen (dyp læring), uten støtte fra studier eller litteratur. Prediksjonen bør derfor tolkes med stor forsiktighet.

### Andre predikerte indikasjoner (alle L5, Hold)

| Rang | Predikert indikasjon | TxGNN-score | Vurdering |
|------|------|------|------|
| 2 | Alvorlig ikke-proliferativ diabetisk retinopati | 0,9991 | Ingen etablert kobling. Mulig spekulativ sammenheng via stamcellebiologi (endotelprogenitorceller), men G-CSF-indusert inflammasjon eller nydannelse av kar kan potensielt være skadelig i netthinnen. |
| 3 | Pseudo-von Willebrands sykdom | 0,9991 | Skyldes en «gain-of-function»-defekt i platereseptoren GPIbα. Ingen plausibel mekanisme fra G-CSF-reseptoragonisme. Høy score gjenspeiler trolig nærhet i nettverket mellom blødnings- og blodplatesykdommer. |
| 4 | Glanzmanns trombasteni | 0,9991 | Skyldes mangel på eller dysfunksjon av integrin αIIbβ3. Lipegfilgrastim har ingen kjent effekt på dette integrinet eller på blodplateaggregasjon. Relevans kan høyst være indirekte (støttebehandling ved stamcelletransplantasjon). |
| 5 | Diabetisk retinopati | 0,9975 | Samme resonnement som for alvorlig ikke-proliferativ diabetisk retinopati. Kun spekulativ kobling og mulige sikkerhetsproblemer i netthinnen. |

---

## Klinisk evidens

Foreløpig er det ikke registrert relaterte kliniske studier.

---

## Litteraturevidens

Foreløpig finnes det ingen relatert litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002556 | Lonquex | lipegfilgrastim | – | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-lipegfilgrastim-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Lonquex (EMA-produktnummer EMEA/H/C/002556), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Lonquex er indisert til voksne og barn i alderen 2 år og eldre for reduksjon i varighet av nøytropeni og forekomst av febril nøytropeni hos pasienter behandlet med cytotoksisk kjemoterapi mot malignitet (med unntak av kronisk myelogen leukemi og myelodysplastiske syndromer).

Kilde: [Lonquex — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/lonquex-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002556; preparatomtale oppdatert 15/06/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-lipegfilgrastim-1 -->

## Sikkerhetsvurderinger

Se preparatomtalen (pakningsvedlegget) for sikkerhetsinformasjon. Dataene som er samlet inn for denne rapporten inneholder ingen opplysninger om advarsler, kontraindikasjoner eller legemiddelinteraksjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger utelukkende på en modellscore (evidensnivå L5), uten kliniske studier, litteratur eller en plausibel mekanistisk forklaring.

<!-- review:begin no-lic-20261106-lipegfilgrastim-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen bygger utelukkende på en modellscore (evidensnivå L5), uten kliniske studier, litteratur eller en plausibel mekanistisk forklaring. I tillegg er den eneste kjente tillatelsen avregistrert, og sikkerhetsdata mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-lipegfilgrastim-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Opplysninger om opprinnelig godkjent indikasjon og doseringsform
- Prekliniske eller mekanistiske studier som kan underbygge en kobling mellom G-CSF-signalering og blodplatefunksjon
- Vurdering av administrasjonsvei og tilgjengelighet i Norge

<!-- review:begin no-lic-20261201s-lipegfilgrastim-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Vurdering av administrasjonsvei og tilgjengelighet i Norge, siden det ikke finnes noen gyldig tillatelse» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-lipegfilgrastim-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste kjente tillatelsen avregistrert, og sikkerhetsdata mangler» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL4594230 (lipegfilgrastim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594230) |
| 2026-12-01 | «siden det ikke finnes noen gyldig tillatelse» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Lonquex lagt inn som sitat | Avsnitt med kilder lagt til | [Lonquex — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/lonquex-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

