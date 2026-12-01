---
layout: default
title: Caplacizumab
parent: Kun modellprediksjon (L5)
nav_order: 84
evidence_level: L5
indication_count: 9
monitor_inn: "CAPLACIZUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "hemophilia", "platelet-type bleeding disorder"]
last_modified_at: 2026-11-24
description: "Caplacizumab: predikert ny indikasjon Primær frigjøringsforstyrrelse av blodplater (primary release disorder of platelets) (evidensnivå L5). Opprinnelig indikasjon: Purpura, Thrombotic Thrombocytopen…"
---

# Caplacizumab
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

## Kaplasizumab: anti-vWF-nanokropp → primær frigjøringsforstyrrelse av blodplater (primary release disorder of platelets)
{: .text-alpha }

## Oppsummering

Kaplasizumab er et nanokropp rettet mot von Willebrand-faktor (vWF) A1-domenet, som blokkerer bindingen mellom vWF og blodplater.
TxGNN-modellen forutsier at legemidlet kan være aktuelt for **primær frigjøringsforstyrrelse av blodplater (primary release disorder of platelets)**,
men for denne diagnosen finnes **ingen kliniske studier og ingen publikasjoner** som støtter prediksjonen. Den er kun modellbasert.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Purpura, Thrombotic Thrombocytopenic |
| Predikert ny indikasjon | Primær frigjøringsforstyrrelse av blodplater (primary release disorder of platelets) |
| TxGNN-prediksjonsscore | 1,0000 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Caplacizumab (uoffisiell oversettelse): «Kaplacizumab-yhdp er rettet mot A1-domenet av vWF og hemmer interaksjonen mellom vWF og blodplater, og reduserer dermed både vWF-mediert blodplateadhesjon og blodplateforbruk.» Engelsk originaltekst: "Caplacizumab-yhdp targets the A1-domain of vWF, and inhibits the interaction between vWF and platelets, thereby reducing both vWF-mediated platelet adhesion and platelet consumption." ([DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905), versjon av 2026-04-24; hentet 2026-11-19). Ut fra kjent informasjon er kaplasizumab et humanisert nanokropp som binder vWF A1-domenet og hemmer vWF–GPIb-IX-V-mediert adhesjon av blodplater.

Frigjøringsforstyrrelser av blodplater skyldes defekter i sekresjon fra intracellulære granula. Koblingen til legemidlets virkning er kun en løs assosiasjon til blodplatefunksjon. Å blokkere blodplateadhesjon vil snarere forventes å forverre enn å bedre en blødningstilstand hos blodplatene. Den høye modellscoren er ikke understøttet av klinisk eller litterær evidens.

## Klinisk studiedokumentasjon

Foreløpig er ingen relaterte kliniske studier registrert for denne diagnosen.

## Litteraturevidens

Foreløpig finnes ingen relevant litteratur for denne diagnosen.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004426 | Cablivi | Caplacizumab | Purpura, Thrombotic Thrombocytopenic | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Legemiddelinteraksjoner (100 registrerte i interaksjonsdatabasen; de viktigste er nevnt):

- **Alvorlige (Major):** acetylsalisylsyre, deferasirox, ibritumomab tiuxetan, tositumomab, abciksimab, akalabrutinib, trastuzumab emtansin, fondaparinuks, alteplase, anagrelid
- **Moderate:** ibuprofen, ketorolak, celecoxib, diklofenak (topikal), fluvoksamin, feniluramin-lignende midler (feniluramin, deksfenfluramin, sibutramin)

Mange av de alvorlige interaksjonene gjelder midler som øker blødningsrisikoen. For øvrig henvises det til preparatomtalen for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore uten kliniske studier eller litteratur for denne diagnosen. Mekanismen (hemming av vWF-mediert blodplateadhesjon) tilsier dessuten økt snarere enn redusert blødningsrisiko.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra legemiddeldatabase
- Informasjon om advarsler og kontraindikasjoner fra preparatomtalen
- Prekliniske eller mekanistiske studier som viser et mulig terapeutisk rasjonale ved frigjøringsforstyrrelser av blodplater
- Vurdering av blødningsrisiko før eventuell videre utredning

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

