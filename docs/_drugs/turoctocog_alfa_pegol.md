---
layout: default
title: Turoctocog Alfa Pegol
parent: Kun modellprediksjon (L5)
nav_order: 439
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Turoctocog Alfa Pegol: predikert ny indikasjon Primær frigjøringsforstyrrelse i blodplater (evidensnivå L5). Opprinnelig indikasjon: Hemofili A"
monitor_inn: "TUROCTOCOG ALFA PEGOL"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency", "hereditary thrombocytosis with transverse limb defect", "fetal and neonatal alloimmune thrombocytopenia"]
---

# Turoctocog Alfa Pegol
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

## Turoctocog alfa pegol: Fra hemofili A til primær frigjøringsforstyrrelse i blodplater
{: .text-alpha }

## Oppsummering

Turoctocog alfa pegol er et PEGylert rekombinant koagulasjonsfaktor VIII-preparat (i EMAs data som Esperoct), opprinnelig brukt til behandling av **hemofili A**.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **primær frigjøringsforstyrrelse i blodplater** (primary release disorder of platelets), men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen.
Prediksjonen er derfor kun en modellberegning (evidensnivå L5).

<!-- review:begin no-lic-20261201s-turoctocog_alfa_pegol-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «(markedsført som Esperoct)» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-turoctocog_alfa_pegol-1 -->

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemofili A |
| Predikert ny indikasjon | Primær frigjøringsforstyrrelse i blodplater |
| TxGNN-prediksjonsscore | 1,0000 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall autorisasjoner | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (avvent) |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Det foreligger for tiden ikke detaljerte data om virkningsmekanisme for dette legemidlet. Turoctocog alfa pegol er et PEGylert rekombinant faktor VIII-produkt. Det erstatter manglende faktor VIII hos pasienter med hemofili A, og effekten er etablert for denne indikasjonen.

Primær frigjøringsforstyrrelse i blodplater skyldes imidlertid en defekt i blodplatefunksjonen (sekresjon fra granula), ikke mangel på faktor VIII. Det er derfor ingen tydelig mekanistisk begrunnelse for å bruke et faktor VIII-preparat. Den høye scoren (0,99997) er trolig drevet av nærhet i nettverket innenfor gruppen av blødningsforstyrrelser, og er ikke et uttrykk for klinisk støtte.

### Andre predikerte indikasjoner

Modellen foreslår også andre tilstander. Ingen av dem har kliniske studier eller litteratur i datagrunnlaget, og alle er vurdert til L5 og Hold:

| Rang | Sykdom | Score | Mekanistisk vurdering |
|------|------|------|------|
| 2 | Pseudo-von Willebrands sykdom | 1,0000 | Plausibel kun på signalveinivå (VWF bærer og stabiliserer FVIII), men faktor VIII korrigerer ikke reseptordefekten i blodplatene |
| 3 | Glanzmanns trombasteni | 1,0000 | Defekt i integrin αIIbβ3; faktor VIII adresserer ikke dette. Standardbehandling er blodplatetransfusjon eller rekombinant FVIIa |
| 4 | Ervervet koagulasjonsfaktormangel | 0,9997 | Mekanistisk mest sammenhengende (f.eks. ervervet hemofili A), men hemmende autoantistoffer gjør ofte erstatning lite effektiv. Kategorien er bred og uensartet |
| 5 | Scott syndrom | 0,9997 | Defekt fosfatidylserin-eksponering (TMEM16F/ANO6); mer FVIII gjenoppretter ikke overflaten som kreves. Spekulativ kobling |
| 6 | Blødningstendens ved kollagenreseptordefekt | 0,9995 | Defekt i GPVI eller α2β1, uten sammenheng med FVIII |
| 7 | Hemoragisk forstyrrelse ved konstitusjonell trombocytopeni | 0,9995 | Blødning skyldes blodplatemangel, ikke FVIII-mangel |
| 8 | «Flood factor deficiency» | 0,9975 | Sykdomsnavnet virker ikke-standard eller et ontologi-artefakt og bør verifiseres |
| 9 | Hereditær trombocytose med transversal lemdefekt | 0,9969 | Ikke en FVIII-mangeltilstand; FVIII kan være uønsket pga. tromboserisiko. Trolig grafartefakt |
| 10 | Føtal og neonatal alloimmun trombocytopeni | 0,9969 | Immunmediert blodplateødeleggelse; behandles med IVIG, kortikosteroider og kompatible blodplater |

---

## Klinisk evidens

Det er for tiden ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det foreligger for tiden ingen relevant litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004883 | Esperoct | turoctocog alfa pegol | Hemophilia A | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-turoctocog_alfa_pegol-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, og 1 av 1 autorisasjoner er gyldig (produsent: Novo Nordisk A/S).» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-turoctocog_alfa_pegol-2 -->

---

<!-- review:begin no-lsmpc-20261225-turoctocog_alfa_pegol-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Esperoct (EMA-produktnummer EMEA/H/C/004883), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling og profylakse av blødning hos pasienter med hemofili A (medfødt faktor VIII-mangel).
> Esperoct kan brukes til alle aldersgrupper.

Kilde: [Esperoct — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/esperoct-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004883; preparatomtale oppdatert 05/12/2024; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-turoctocog_alfa_pegol-1 -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene bygger kun på modellberegning (L5) uten kliniske studier eller litteratur, og for de fleste tilstandene mangler en plausibel mekanisme fordi sykdommene skyldes blodplatedefekter og ikke FVIII-mangel.

<!-- review:begin no-lic-20261201s-turoctocog_alfa_pegol-3 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «I tillegg er produktet ikke lenger gyldig autorisert på markedet.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-turoctocog_alfa_pegol-3 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Advarsler og kontraindikasjoner fra pakningsvedlegget, som er nødvendig for sikkerhetsscreening
- Verifisering av sykdomsnavn som «flood factor deficiency» mot en sykdomsdatabase
- Systematisk litteratur- og studiesøk for den mest sammenhengende kandidaten (ervervet koagulasjonsfaktormangel, f.eks. ervervet hemofili A)
- Avklaring av markedsstatus og tilgjengelighet i Norge dersom videre utredning er aktuelt

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | «markedsført som Esperoct» → i EMAs data som Esperoct | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «ikke lenger gyldig autorisert» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Esperoct lagt inn som sitat | Avsnitt med kilder lagt til | [Esperoct — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/esperoct-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

