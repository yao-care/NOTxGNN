---
layout: default
title: Lasmiditan Succinate
parent: Kun modellprediksjon (L5)
nav_order: 281
evidence_level: L5
indication_count: 2
drugbank_id: DB11732
monitor_inn: "Lasmiditan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
last_modified_at: 2026-12-22
description: "Lasmiditan Succinate: predikert ny indikasjon Atrofoderma vermiculata (atrophoderma vermiculata) (evidensnivå L5). Opprinnelig indikasjon: Migraine Disorders"
---

# Lasmiditan Succinate
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **2** stk.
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

## Lasmiditan Succinate: Atrofoderma vermiculata (atrophoderma vermiculata)
{: .text-alpha }

## Oppsummering

Lasmiditansuksinat er en selektiv agonist for 5-HT1F-reseptoren som virker på trigeminale nervebaner uten å gi karsammentrekning. TxGNN-modellen predikerer at legemidlet kan ha effekt ved **atrofoderma vermiculata (atrophoderma vermiculata)**, en sjelden hudsykdom. Det er ingen registrerte kliniske studier og ingen publikasjoner som støtter denne retningen, så prediksjonen hviler kun på modellen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Migraine Disorders |
| Predikert ny indikasjon | Atrofoderma vermiculata (atrophoderma vermiculata) |
| TxGNN-prediksjonsscore | 0.9959 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Avvent |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Lasmiditan Succinate (uoffisiell oversettelse): «Lasmiditan bindes med høy affinitet til 5-HT 1F-reseptoren. Lasmiditan utøver antagelig sine terapeutiske effekter ved behandling av migrene gjennom agonisteffekter på 5-HT 1F-reseptoren; den nøyaktige mekanismen er imidlertid ukjent.» Engelsk originaltekst: "Lasmiditan binds with high affinity to the 5-HT 1F receptor. Lasmiditan presumably exerts its therapeutic effects in the treatment of migraine through agonist effects at the 5-HT 1F receptor; however, the precise mechanism is unknown." ([DailyMed: Reyvow (lasmiditan) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aea3358c-ff41-4490-9e6d-c7bf7b3de13f), versjon av 2026-01-08; hentet 2026-12-21). Det som er kjent, er at legemidlet binder seg selektivt til 5-HT1F-reseptoren og dermed påvirker trigeminale nevronale signalveier.

Atrofoderma vermiculata er en sjelden forhornings­forstyrrelse rundt hårsekkene, i spekteret av keratosis pilaris atrophicans. Den kjennetegnes av betennelse rundt hårsekkene og arrdannelse med atrofi, typisk på kinnene. Vi fant ingen etablert rolle for 5-HT1F-signalering i follikulær forhorning eller dermal atrofi i de tilgjengelige dataene. Det finnes derfor ingen støttet mekanistisk kobling mellom legemidlets virkemåte og sykdommen.

Den svært høye scoren på 0,9959 er en modellprediksjon og ikke et mål på klinisk effekt. Den kan skyldes nærhet i modellens nettverk eller at sykdommen er sparsomt annotert. Siden mekanismedata og opprinnelige indikasjoner mangler i de lokale dataene, kan modellens grunnlag for dette legemidlet også være ufullstendig.

## Kliniske studier

Det er for øyeblikket ingen relaterte kliniske studier registrert.

## Litteraturevidens

Det foreligger for øyeblikket ingen relatert litteratur.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005332 | Rayvow | lasmiditan succinate | Migraine Disorders | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se preparatomtalen for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Avvent**

**Begrunnelse:**
Prediksjonen er kun modellbasert (evidensnivå L5), uten kliniske studier, publikasjoner eller en støttet mekanistisk kobling til sykdommen. En høy modellscore er ikke tilstrekkelig grunnlag for å gå videre.

**For å gå videre kreves følgende:**
- Hente og gjennomgå preparatomtalen for sikkerhetsinformasjon (advarsler og kontraindikasjoner), som mangler i dataene.
- Supplere data om virkningsmekanisme for en grundigere mekanistisk analyse.
- Undersøke om det finnes biologisk grunnlag for 5-HT1F-signalering i hårsekkens forhorning og dermal atrofi, for eksempel gjennom prekliniske studier eller litteratursøk.
- Vurdere administrasjonsvei og formulering som passer for en hudsykdom, siden dette ikke er avklart.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Reyvow (lasmiditan) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aea3358c-ff41-4490-9e6d-c7bf7b3de13f) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Reyvow (lasmiditan) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aea3358c-ff41-4490-9e6d-c7bf7b3de13f) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

