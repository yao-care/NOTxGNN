---
layout: default
title: Dalbavancin
parent: Kun modellprediksjon (L5)
nav_order: 110
drugbank_id: DB06219
evidence_level: L5
indication_count: 10
monitor_inn: "Dalbavancin"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "otitis externa", "ophthalmic herpes zoster", "infectious mononucleosis", "orbital cellulitis"]
last_modified_at: 2026-11-24
description: "Dalbavancin: predikert ny indikasjon postinfeksiøs vaskulitt (postinfectious vasculitis) (evidensnivå L5). Opprinnelig indikasjon: Soft Tissue Infections"
---

# Dalbavancin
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

## Dalbavancin: lipoglykopeptid-antibiotikum → postinfeksiøs vaskulitt (postinfectious vasculitis)
{: .text-alpha }

## Oppsummering i én setning

Dalbavancin er et lipoglykopeptid-antibiotikum som virker mot grampositive bakterier. TxGNN-modellen forutsier at legemidlet kan ha effekt ved **postinfeksiøs vaskulitt (postinfectious vasculitis)**, men det finnes foreløpig **ingen registrerte kliniske studier** og **ingen publikasjoner** som støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Soft Tissue Infections;Skin Diseases, Bacterial |
| Foreslått ny indikasjon | postinfeksiøs vaskulitt (postinfectious vasculitis) |
| TxGNN-prediksjonsscore | 0,9976 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Dalbavancin (uoffisiell oversettelse): «Dalbavancin er et antibakterielt legemiddel. […] Dalbavancin, et semisyntetisk lipoglykopeptid, griper inn i cellveggsyntesen ved å binde seg til D-alanyl-D-alanin-enden av stampentapeptidet i nydannet peptidoglykan i celleveggen, og forhindrer dermed kryssbinding. Dalbavancin er baktericid in vitro mot Staphylococcus aureus og Streptococcus pyogenes ved konsentrasjoner tilsvarende dem som opprettholdes gjennom hele behandlingen hos mennesker behandlet i henhold til anbefalt doseringsregime.» Engelsk originaltekst: "Dalbavancin is an antibacterial drug. […] Dalbavancin, a semisynthetic lipoglycopeptide, interferes with cell wall synthesis by binding to the D-alanyl-D-alanine terminus of the stem pentapeptide in nascent cell wall peptidoglycan, thus preventing cross-linking. Dalbavancin is bactericidal in vitro against Staphylococcus aureus and Streptococcus pyogenes at concentrations similar to those sustained throughout treatment in humans treated according to the recommended dosage regimen." ([DailyMed: Dalvance (dalbavancin) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b4674d8-4d1e-4728-8465-d42ada33fa5c), versjon av 2025-01-13; hentet 2026-11-19). Dalbavancin er et lipoglykopeptid-antibiotikum som hemmer celleveggsyntesen hos grampositive bakterier.

Postinfeksiøs vaskulitt er vanligvis immunmediert og oppstår etter at selve infeksjonen er over. Et antibakterielt middel kan i beste fall påvirke en gjenværende utløsende faktor, men har ingen direkte effekt på den immunologiske betennelsen i karveggen. Koblingen er derfor spekulativ, og den høye scoren (0,9976) er utelukkende en beregningsmessig prediksjon.

Det er heller ikke gjort noen vurdering av likhet med den opprinnelige indikasjonen eller av administrasjonsvei-kompatibilitet; begge deler gjenstår.

## Kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig er det ingen relatert litteratur tilgjengelig.

## Informasjon om markedet i Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002840 | Xydalba | dalbavancin hydrochloride | Soft Tissue Infections; Skin Diseases, Bacterial | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsmomenter

- **Legemiddelinteraksjoner** (3 registrert, alle med alvorlighetsgrad moderat):
  - Pikosulfatsyre
  - Etinylestradiol
  - Mykofenolsyre

For øvrig sikkerhetsinformasjon, se preparatomtalen (SPC/pakningsvedlegg).

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellberegning (evidensnivå L5), uten kliniske studier eller litteratur som direkte undersøker postinfeksiøs vaskulitt. Den mekanistiske koblingen er svak, siden tilstanden hovedsakelig er immunmediert og ikke en pågående bakterieinfeksjon.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) for dalbavancin
- Advarsler og kontraindikasjoner fra preparatomtalen, som i dag mangler
- Systematisk litteratursøk og vurdering av om det finnes en patogenetisk rolle for en vedvarende grampositiv utløser ved postinfeksiøs vaskulitt
- Avklaring av administrasjonsvei og likhet med den opprinnelige indikasjonen

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Dalvance (dalbavancin) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b4674d8-4d1e-4728-8465-d42ada33fa5c) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

