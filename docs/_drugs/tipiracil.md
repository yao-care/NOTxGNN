---
layout: default
title: Tipiracil
parent: Kun modellprediksjon (L5)
nav_order: 419
drugbank_id: DB09343
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Tipiracil"
predicted_indications: ["cecum villous adenoma", "lipoma of colon", "cecum neuroendocrine tumor G1", "colonic lymphangioma", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "cavernous hemangioma of colon", "colorectal gastrointestinal stromal tumor"]
description: "Tipiracil: predikert ny indikasjon Cecum villøst adenom (cecum villous adenoma) (evidensnivå L5). Sentrale EU-godkjenninger (EMA): 1 (gyldige: 1)"
---

# Tipiracil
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

## Tipiracil: Cecum villøst adenom (cecum villous adenoma)
{: .text-alpha }

## Kort oppsummering

Tipiracil er en tymidinfosforylasehemmer som brukes i kombinasjon med trifluridin ved kolorektal kreft. TxGNN-modellen forutsier at tipiracil kan ha effekt ved **cecum villøst adenom (cecum villous adenoma)**. Det finnes **ingen kliniske studier** og **ingen publikasjoner** som direkte støtter denne prediksjonen, så den hviler kun på modellens beregning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke registrert i de lokale dataene |
| Predikert ny indikasjon | Cecum villøst adenom (cecum villous adenoma) |
| TxGNN-prediksjonsscore | 0.9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for trifluridine and tipiracil (kombinasjonspreparat med Tipiracil) (uoffisiell oversettelse): «LONSURF består av en tymidinbasert nukleosidanalog, trifluridin, og tymidinfosforylasehemmeren tipiracil i molforholdet 1:0,5 (vektforhold 1:0,471). Tilsetning av tipiracil øker eksponeringen for trifluridin ved å hemme metabolismen av trifluridin via tymidinfosforylase.» Engelsk originaltekst: "LONSURF consists of a thymidine-based nucleoside analog, trifluridine, and the thymidine phosphorylase inhibitor, tipiracil, at a molar ratio 1:0.5 (weight ratio, 1:0.471). Inclusion of tipiracil increases trifluridine exposure by inhibiting its metabolism by thymidine phosphorylase." ([DailyMed: Lonsurf (trifluridine and tipiracil) prescribing information, Taiho Pharmaceutical Co., Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f5beed22-d71d-4c0d-8dca-2c7317d65d85), versjon av 2025-11-05; hentet 2026-11-19). Tipiracil hemmer tymidinfosforylase og brukes sammen med trifluridin, en cytotoksisk nukleosidanalog. Tipiracil hindrer at trifluridin raskt brytes ned, slik at eksponeringen øker.

Villøst adenom er en premalign forandring i tykktarmen, og er dermed biologisk nær kolorektal kreft. Det kan forklare at modellen gir høy score. Selve scoren er likevel kun en beregnet prediksjon. Cytotoksisk behandling passer dårlig for en godartet forandring som vanligvis fjernes endoskopisk, og ingen studier knytter legemidlet til denne tilstanden.

---

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er for øyeblikket ingen relatert litteratur tilgjengelig for denne prediksjonen.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003897 | Lonsurf | trifluridine; tipiracil hydrochloride | Colorectal Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

Én interaksjonsoppføring er registrert i de innsamlede dataene. Den gjelder en farmakologisk binding til et koronavirusprotein (CoV Non-structural protein 15), og har ingen kjent klinisk betydning for denne vurderingen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen har svært høy modellscore, men ingen kliniske studier eller litteratur som direkte omhandler cecum villøst adenom. Evidensnivået er L5. Cytotoksisk behandling er lite sannsynlig å passe for en godartet forandring som vanligvis fjernes endoskopisk.

**For å komme videre trengs følgende:**
- Data om virkningsmekanisme (MOA) for tipiracil
- Informasjon fra preparatomtale om advarsler og kontraindikasjoner
- Prekliniske eller kliniske data som direkte omhandler villøst adenom i cecum
- Vurdering av nytte og risiko opp mot standard endoskopisk behandling

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Lonsurf (trifluridine and tipiracil) prescribing information, Taiho Pharmaceutical Co., Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f5beed22-d71d-4c0d-8dca-2c7317d65d85) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

