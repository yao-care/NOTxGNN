---
layout: default
title: Romiplostim
parent: Kun modellprediksjon (L5)
nav_order: 367
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Romiplostim: predikert ny indikasjon Primær frigjøringsforstyrrelse av blodplater (evidensnivå L5). Opprinnelig indikasjon: Idiopatisk trombocytopenisk purpura (ITP)"
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
---

# Romiplostim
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

## Romiplostim: Fra idiopatisk trombocytopenisk purpura til primær frigjøringsforstyrrelse av blodplater
{: .text-alpha }

## Kort oppsummering

Romiplostim er en trombopoietinreseptor-agonist (TPO-reseptor-agonist) som opprinnelig brukes til behandling av idiopatisk trombocytopenisk purpura (ITP).
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **primær frigjøringsforstyrrelse av blodplater**, men det finnes **0 kliniske studier** og bare **1 publikasjon** (en mekanistisk studie om ITP, ikke direkte om den predikerte sykdommen). Prediksjonen er dermed kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Idiopatisk trombocytopenisk purpura (ITP) |
| Predikert ny indikasjon | Primær frigjøringsforstyrrelse av blodplater |
| TxGNN-prediksjonsscore | 0,9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Romiplostim binder seg til TPO-reseptoren (MPL) og øker produksjonen av blodplater. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Romiplostim (uoffisiell oversettelse): «Nplate øker blodplateproduksjonen gjennom binding til og aktivering av TPO-reseptoren, en mekanisme analog med endogent TPO.» Engelsk originaltekst: "Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO." ([DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037), versjon av 2026-06-23; hentet 2026-11-19).

Den predikerte sykdommen er en funksjonsforstyrrelse av blodplatene, ikke en mangel på antall. Å øke antallet blodplater korrigerer vanligvis ikke funksjonsdefekter, og nydannede blodplater vil bære den samme defekten. Den eneste funnede publikasjonen (PMID 25682608) gjelder autoantistoffers hemming av blodplatedannelse ved ITP, som er den allerede godkjente indikasjonen. Den mekanistiske begrunnelsen er derfor svak, og den svært høye TxGNN-scoren må tolkes som en ren prediksjon.

---

## Klinisk studiedokumentasjon

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturdokumentasjon

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | Grunnforskning/mekanistisk | Haematologica | Antiblodplate-autoantistoffer ved ITP hemmer proplatelet-dannelse i megakaryocytter og svekker blodplateproduksjon in vitro. Gjelder ITP, ikke frigjøringsforstyrrelser. |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000942 | Nplate | romiplostim | Purpura, Thrombocytopenic, Idiopathic | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-romiplostim-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Nplate (EMA-produktnummer EMEA/H/C/000942), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Voksne:
> Nplate er indisert til behandling av voksne pasienter med primær immun trombocytopeni (ITP) som er motstandsdyktige overfor annen behandling (f.eks. kortikosteroider, immunglobuliner) (se pkt. 4.2 og 5.1).

Kilde: [Nplate — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/nplate-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000942; preparatomtale oppdatert 15/10/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-romiplostim-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner:** Carfilzomib er registrert med interaksjonsnivå **alvorlig (Major)** (kilde: DDInter).

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner), se preparatomtalen.

---

## Andre predikerte indikasjoner (kort oversikt)

| Rang | Sykdom | TxGNN-score | Evidensnivå | Vurdering |
|---|---|---|---|---|
| 2 | Pseudo-von Willebrands sykdom | 0,9999 | L5 | Hold: nydannede blodplater har samme GPIbα-defekt |
| 3 | Glanzmanns trombasteni | 0,9999 | L5 | Hold: funksjonsdefekt, normalt antall blodplater |
| 4 | Føtal og neonatal alloimmun trombocytopeni | 0,9999 | L5 | Forskningsspørsmål: kun indirekte evidens (ITP hos barn, graviditet, kasuistikker) |
| 5 | Scott syndrom | 0,9997 | L5 | Hold: scramblase-defekt |
| 6 | Blødningsforstyrrelse ved konstitusjonell trombocytopeni | 0,9995 | L5 | Hold: heterogen gruppe, ingen evidens |
| 7 | Blødningsdiatese ved kollagenreseptordefekt | 0,9995 | L5 | Hold |
| 8 | Blodplatetype blødningsforstyrrelse | 0,9993 | L5 | Hold |
| 9 | Autosomal dominant makrotrombocytopeni | 0,9988 | L5 | Hold: usikker nytte ved defekter nedstrøms for TPO-signalering |
| 10 | Ehlers-Danlos syndrom, fibronektinemisk type | 0,9985 | L5 | Hold: ingen klar trombopoietisk mekanisme |

Den mest interessante kandidaten blant disse er føtal og neonatal alloimmun trombocytopeni (rang 4), hvor en trombopoietisk mekanisme er plausibel. Evidensen er likevel kun indirekte, og sikkerhet for foster og nyfødt (blant annet placentaovergang) er uavklart.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den predikerte indikasjonen mangler kliniske studier og direkte litteratur, og mekanismen er svak siden sykdommen gjelder blodplatefunksjon og ikke antall.

<!-- review:begin no-lic-20261106-romiplostim-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Den predikerte indikasjonen mangler kliniske studier og direkte litteratur, og mekanismen er svak siden sykdommen gjelder blodplatefunksjon og ikke antall. I tillegg er den eneste norske godkjenningen opphevet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-romiplostim-1 -->

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme (MOA)
- Sikkerhetsinformasjon fra preparatomtalen (advarsler og kontraindikasjoner)
- Systematisk litteraturgjennomgang for den predikerte sykdommen og eventuelt for føtal og neonatal alloimmun trombocytopeni
- Vurdering av klinisk betydning av den alvorlige interaksjonen med carfilzomib

<!-- review:begin no-lic-20261106-romiplostim-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av hvorfor den norske godkjenningen er opphevet, og av dagens reguleringsstatus / Systematisk litteraturgjennomgang for den predikerte sykdommen og eventuelt for føtal og neonatal alloimmun trombocytopeni» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-romiplostim-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste norske godkjenningen opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «Avklaring av hvorfor den norske godkjenningen er opphevet, og av dagens reguleringsstatus» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Nplate lagt inn som sitat | Avsnitt med kilder lagt til | [Nplate — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/nplate-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

