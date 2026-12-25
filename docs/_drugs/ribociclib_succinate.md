---
layout: default
title: Ribociclib Succinate
parent: Kun modellprediksjon (L5)
nav_order: 426
evidence_level: L5
indication_count: 4
drugbank_id: DB11730
monitor_inn: "Ribociclib"
predicted_indications: ["myeloid leukemia", "thrombocytopenia", "marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets"]
last_modified_at: 2026-12-25
description: "Ribociclib Succinate: predikert ny indikasjon Myeloisk leukemi (myeloid leukemia) (evidensnivå L5). Opprinnelig indikasjon: Breast Neoplasms"
---

# Ribociclib Succinate
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Ribociclib Succinate: Myeloisk leukemi (myeloid leukemia)
{: .text-alpha }

## Oppsummering

Ribociclib succinat er en CDK4/6-hemmer (hemmer av syklinavhengige kinaser 4 og 6) som er registrert i Norge som legemiddelet Kisqali.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **myeloisk leukemi (myeloid leukemia)**.
Det finnes foreløpig **ingen registrerte kliniske studier** og **kun én relevant prekliniske publikasjon** for denne retningen, så støtten er svak.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Breast Neoplasms |
| Predikert ny indikasjon | Myeloisk leukemi (myeloid leukemia) |
| TxGNN-prediksjonsscore | 0.9935 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ribociclib Succinate (uoffisiell oversettelse): «Ribosiklib er en hemmer av cyklinavhengig kinase (CDK) 4 og 6. Disse kinasene aktiveres ved binding til D-cykliner og ligger nedstrøms for signalveier som fører til cellesyklusprogresjon og celleproliferasjon.» Engelsk originaltekst: "Ribociclib is an inhibitor of cyclin-dependent kinase (CDK) 4 and 6. These kinases are activated upon binding to D-cyclins and are downstream of signaling pathways which lead to cell cycle progression and cellular proliferation." ([DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8), versjon av 2026-07-01; hentet 2026-12-21). Basert på kjent informasjon hemmer ribociclib CDK4 og CDK6, som regulerer overgangen fra G1- til S-fase i cellesyklusen.

Akutt myeloid leukemi (AML)-celler er ofte avhengige av CDK6 for å dele seg og for å hindre differensiering. Det gir en biologisk plausibel kobling til en CDK4/6-hemmer.

En publikasjon fra 2020 (Cancers) antyder at CDK4/6-hemmere i tillegg kan motvirke farmakokinetisk legemiddelresistens i AML-celler, for eksempel resistens knyttet til effluks-transportørene ABCB1 og ABCG2. Dette er kun preklinisk (in vitro) støtte. Det finnes ingen kliniske data som viser nytte hos pasienter med myeloisk leukemi.

Siden ingen av de siterte studiene undersøker ribociclib hos pasienter med denne sykdommen, er evidensnivået satt til L5.

## Klinisk studieevidens

Foreløpig er ingen relaterte kliniske studier registrert.

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [32560251](https://pubmed.ncbi.nlm.nih.gov/32560251/) | 2020 | Preklinisk (in vitro) | Cancers | CDK4/6-hemmere kan motvirke farmakokinetisk legemiddelresistens (ABCB1/ABCG2-transportører) i AML-celler |

Den andre publikasjonen i dataene (PMID 41641105) er en kasuistikk om vulvakreft og er ikke relevant for myeloisk leukemi.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004213 | Kisqali | ribociclib succinate | Breast Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lsmpc-20261225-ribociclib_succinate-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Kisqali (EMA-produktnummer EMEA/H/C/004213), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Tidlig brystkreft
> Kisqali, i kombinasjon med en aromatasehemmer, er indisert til adjuvant behandling av pasienter med hormonreseptor (HR)-positiv, human epidermal vekstfaktorreseptor 2 (HER2)-negativ tidlig brystkreft med høy risiko for tilbakefall (se pkt. 5.1 for seleksjonskriterier).

Kilde: [Kisqali — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/kisqali-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004213; preparatomtale oppdatert 19/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ribociclib_succinate-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Målrettet terapi (CDK4/6-hemmer) |
| Risiko for myelosuppresjon | Middels til høy. Nøytropeni og trombocytopeni er rapportert i litteraturen om CDK4/6-hemmere |
| Emetogenisitet | Lav til middels |
| Overvåkingspunkter | Fullstendig blodstatus (CBC), lever- og nyrefunksjon |
| Håndteringsvern | Se preparatomtalen for retningslinjer om håndtering |

## Sikkerhetsvurderinger

- **Hematologisk toksisitet:** Publisert litteratur (blant annet metaanalyser og farmakovigilansstudier) beskriver leukopeni, nøytropeni og trombocytopeni som kjente bivirkninger av CDK4/6-hemmere. Dette er særlig relevant ved blodsykdommer som myeloisk leukemi, der benmargsfunksjonen allerede kan være svekket.
- **Andre rapporterte bivirkninger i kasuistikker:** pneumonitt og synshallusinasjoner.

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen har høy modellscore, men støttes bare av én preklinisk in vitro-studie og ingen kliniske studier. Ribociclibs kjente myelosuppressive effekt gir i tillegg en uklar nytte-risikoprofil ved blodkreft.

**For å gå videre trengs:**
- Preklinisk validering i AML-modeller, inkludert kombinasjon med standard induksjonsbehandling
- Mekanismedata (MOA) og en tydeligere kobling mellom CDK6-avhengighet og ribociclib
- Gjennomgang av preparatomtalen med advarsler og kontraindikasjoner
- En tidlig-fase klinisk studie (fase 1/2) med hematologisk sikkerhetsovervåking, dersom prekliniske data støtter det

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Kisqali lagt inn som sitat | Avsnitt med kilder lagt til | [Kisqali — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/kisqali-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

