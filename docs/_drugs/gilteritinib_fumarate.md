---
layout: default
title: Gilteritinib Fumarate
parent: Kun modellprediksjon (L5)
nav_order: 223
evidence_level: L5
indication_count: 1
drugbank_id: DB12141
monitor_inn: "Gilteritinib"
predicted_indications: ["bulbar polio"]
last_modified_at: 2026-12-22
description: "Gilteritinib Fumarate: predikert ny indikasjon Bulbær poliomyelitt (bulbar polio) (evidensnivå L5). Opprinnelig indikasjon: Leukemia, Myeloid, Acute"
---

# Gilteritinib Fumarate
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

## Gilteritinib Fumarate: Bulbær poliomyelitt (bulbar polio)
{: .text-alpha }

## Oppsummering i én setning

Gilteritinibfumarat er en tyrosinkinasehemmer som i Norge er registrert med en leukemirelatert indikasjon. TxGNN-modellen predikerer at legemidlet kan ha effekt ved **bulbær poliomyelitt (bulbar polio)**, men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen. Prediksjonen bygger kun på modellens skåre.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Leukemia, Myeloid, Acute |
| Predikert ny indikasjon | Bulbær poliomyelitt (bulbar polio) |
| TxGNN-prediksjonsskåre | 0,9910 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Gilteritinib Fumarate (uoffisiell oversettelse): «Gilteritinib er et småmolekyl som hemmer flere reseptortyrosinkinaser, inkludert FMS-lignende tyrosinkinase 3 (FLT3). Gilteritinib viste evne til å hemme FLT3-reseptorsignalering og proliferasjon i celler som eksogent uttrykker FLT3, inkludert FLT3-ITD og mutasjonene i tyrosinkinasedomenet (TKD) FLT3-D835Y og FLT3-ITD-D835Y, og det induserte apoptose i leukemiceller som uttrykker FLT3-ITD.» Engelsk originaltekst: "Gilteritinib is a small molecule that inhibits multiple receptor tyrosine kinases, including FMS-like tyrosine kinase 3 (FLT3). Gilteritinib demonstrated the ability to inhibit FLT3 receptor signaling and proliferation in cells exogenously expressing FLT3 including FLT3-ITD, tyrosine kinase domain mutations (TKD) FLT3-D835Y and FLT3-ITD-D835Y, and it induced apoptosis in leukemic cells expressing FLT3-ITD." ([DailyMed: Xospata (gilteritinib) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5ff59aa-9c0d-49a8-9053-1f179b482383), versjon av 2026-10-01; hentet 2026-12-21). Gilteritinib er kjent som en dobbel hemmer av tyrosinkinasene FLT3 og AXL.

Bulbær poliomyelitt skyldes poliovirusinfeksjon i motoriske nerveceller i hjernestammen. Poliovirus bruker reseptoren CD155, og det er ikke vist noen kobling til FLT3- eller AXL-signalering i de tilgjengelige dataene. En mulig hypotese er at AXL-hemming kan påvirke TAM-reseptorformidlet virusinntrenging eller modulering av det medfødte immunforsvaret, men dette er spekulativt og ikke understøttet av data. Prediksjonen kan være en artefakt i modellens grunnlag.

I tillegg kan gilteritinibs myelosuppressive og immundempende profil være skadelig ved en akutt virusinfeksjon i nervesystemet.

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert.

## Litteraturevidens

Det er for øyeblikket ingen relatert litteratur tilgjengelig.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004752 | Xospata | gilteritinib fumarate | Leukemia, Myeloid, Acute | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisk klassifisering | Målrettet behandling (tyrosinkinasehemmer) |
| Risiko for myelosuppresjon | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Emetogent potensial | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Håndteringsbeskyttelse | Se pakningsvedlegget for advarsler og forsiktighetsregler |

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen støttes bare av en høy modellskåre (0,9910), uten kliniske studier, publikasjoner eller en forklarbar mekanisme. Sikkerhetsprofilen, med mulig immundempende effekt, gir i tillegg bekymring ved akutt virusinfeksjon.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Advarsler og kontraindikasjoner fra pakningsvedlegget
- Prekliniske data som viser en biologisk kobling mellom FLT3/AXL-hemming og poliovirusinfeksjon
- Vurdering av sikkerhet ved bruk under akutt virusinfeksjon

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Xospata (gilteritinib) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5ff59aa-9c0d-49a8-9053-1f179b482383) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Xospata (gilteritinib) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5ff59aa-9c0d-49a8-9053-1f179b482383) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

