---
layout: default
title: Eftrenonacog Alfa
parent: Kun modellprediksjon (L5)
nav_order: 142
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Eftrenonacog Alfa: predikert ny indikasjon Pseudo-von Willebrands sykdom (pseudo-von Willebrand disease) (evidensnivå L5). Opprinnelig indikasjon: Hemofili B"
monitor_inn: "EFTRENONACOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia"]
---

# Eftrenonacog Alfa
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **3** stk.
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

## Eftrenonacog alfa: Fra hemofili B til pseudo-von Willebrands sykdom
{: .text-alpha }

## Oppsummering i én setning

Eftrenonacog alfa er et rekombinant faktor IX-Fc-fusjonsprotein som opprinnelig brukes til behandling av **hemofili B**.
TxGNN-modellen predikerer at det kan ha effekt ved **pseudo-von Willebrands sykdom** (score 0,9948),
men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemofili B |
| Predikert ny indikasjon | Pseudo-von Willebrands sykdom (pseudo-von Willebrand disease) |
| TxGNN-prediksjonsscore | 0,9948 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Eftrenonacog Alfa (uoffisiell oversettelse): «Koagulasjonsfaktor IX eksogent protein». Engelsk originaltekst: "Coagulation factor IX exogenous protein" ([ChEMBL CHEMBL4594598 (eftrenonacog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594598), CC BY-SA 3.0; hentet 2026-11-19). Ut fra kjent informasjon er eftrenonacog alfa et rekombinant faktor IX-Fc-fusjonsprotein (rFIXFc) som erstatter manglende faktor IX i den intrinsiske koagulasjonsveien. Effekten ved hemofili B er etablert.

Pseudo-von Willebrands sykdom (trombocytt-type VWD) skyldes en «gain-of-function»-defekt i trombocyttenes GPIbα. Denne gir økt affinitet for VWF, klarering av trombocytter og tap av høymolekylære VWF-multimerer. Defekten ligger i samspillet mellom trombocytter og VWF, ikke i mangel på faktor IX. Det finnes derfor ingen klar mekanistisk begrunnelse for faktor IX-erstatning.

Den høye TxGNN-scoren (0,9948) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

### Øvrige predikerte indikasjoner

Også de to neste prediksjonene mangler støtte:

| Rang | Predikert indikasjon | TxGNN-score | Evidensnivå | Vurdering |
|------|------|------|------|------|
| 2 | Primær frigjøringsforstyrrelse i trombocytter | 0,9942 | L5 | Defekten ligger i trombocyttenes granulasekresjon. Faktor IX virker lenger nede i koagulasjonskaskaden og korrigerer ikke dette. Enhver kobling er spekulativ. |
| 3 | Glanzmanns trombasteni | 0,9928 | L5 | Skyldes mangel på eller dysfunksjon i integrin αIIbβ3. Standardbehandling er trombocyttransfusjon, antifibrinolytika og rekombinant faktor VIIa, og faktor IX adresserer ikke aggregasjonsdefekten. |

## Klinisk studieevidens

Foreløpig ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig ingen relatert litteratur tilgjengelig.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004142 | Alprolix | eftrenonacog alfa | Hemophilia B | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lsmpc-20261225-eftrenonacog_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Alprolix (EMA-produktnummer EMEA/H/C/004142), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling og profylakse av blødning hos pasienter med hemofili B (medfødt faktor IX-mangel).
> ALPROLIX kan brukes i alle aldersgrupper.

Kilde: [Alprolix — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/alprolix-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004142; preparatomtale oppdatert 06/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-eftrenonacog_alfa-1 -->

## Sikkerhetsvurderinger

Se preparatomtalen (pakningsvedlegget) for sikkerhetsinformasjon. Data om advarsler og kontraindikasjoner er ikke tilgjengelige i de innsamlede dataene, og det er ikke funnet registrerte legemiddelinteraksjoner.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er rent modellbasert (L5) uten kliniske studier eller litteratur, og den mekanistiske sammenhengen er svak fordi defekten ligger i samspillet mellom trombocytter og VWF, ikke i faktor IX.

<!-- review:begin no-lic-20261124b-eftrenonacog_alfa-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg er den eneste godkjenningen i Norge kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-eftrenonacog_alfa-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Sikkerhetsinformasjon (advarsler og kontraindikasjoner) fra preparatomtalen
- Prekliniske eller mekanistiske data som viser et biologisk grunnlag for faktor IX ved trombocyttrelaterte blødningssykdommer
- Avklaring av markedsstatus og tilgjengelighet i Norge
- Sammenligning med etablerte alternativer, som rekombinant faktor VIIa ved Glanzmanns trombasteni

<!-- review:begin no-lic-20261124b-eftrenonacog_alfa-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av markedsstatus og tilgjengelighet i Norge, siden godkjenningen er kansellert» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-eftrenonacog_alfa-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL4594598 (eftrenonacog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594598) |
| 2026-11-24 | Fjernet: «I tillegg er den eneste godkjenningen i Norge kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Avklaring av markedsstatus og tilgjengelighet i Norge, siden godkjenningen er kansellert» → «Avklaring av markedsstatus og tilgjengelighet i Norge» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Alprolix lagt inn som sitat | Avsnitt med kilder lagt til | [Alprolix — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/alprolix-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

