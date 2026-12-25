---
layout: default
title: Simoctocog Alfa
parent: Kun modellprediksjon (L5)
nav_order: 384
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Simoctocog Alfa: predikert ny indikasjon Pseudo-von Willebrand sykdom (evidensnivå L5). Opprinnelig indikasjon: Hemofili A"
monitor_inn: "SIMOCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Simoctocog Alfa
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

## Simoktokog alfa: Fra hemofili A til pseudo-von Willebrand sykdom
{: .text-alpha }

## Sammendrag i én setning

Simoktokog alfa er en rekombinant human koagulasjonsfaktor VIII (B-domene-deletert), opprinnelig brukt til behandling av **hemofili A**.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **pseudo-von Willebrand sykdom**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** i de samlede dataene som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemofili A |
| Predikert ny indikasjon | Pseudo-von Willebrand sykdom |
| TxGNN-prediksjonsscore | 1,0000 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Simoctocog Alfa (uoffisiell oversettelse): «Eksogent koagulasjonsfaktor VIII-protein». Engelsk originaltekst: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319), CC BY-SA 3.0; hentet 2026-11-19). Basert på kjent informasjon er simoktokog alfa en rekombinant faktor VIII som erstatter manglende FVIII ved hemofili A, og effekten ved den opprinnelige indikasjonen er etablert.

Pseudo-von Willebrand sykdom er en blodplatelidelse forårsaket av gain-of-function-mutasjon i GP1BA. Den fører til økt binding av høymolekylære VWF-multimerer og økt klaring av blodplater. FVIII-erstatning korrigerer ikke denne defekten i blodplatenes GPIb-reseptor. Den svært høye TxGNN-scoren (0,99997) er trolig drevet av delte assosiasjoner i koagulasjonsnettverket og ikke av en påvist biologisk mekanisme.

Det samme mønsteret gjelder for de øvrige predikerte indikasjonene (rangert 2–10). De fleste er blodplatedefekter eller trombocytopenier der FVIII ikke har noen kjent rolle:

| Rang | Predikert sykdom | Score | Vurdering |
|---|---|---|---|
| 2 | Primær frigjøringsdefekt av blodplater | 1,0000 | Defekt i blodplatesekresjon; FVIII korrigerer ikke dette |
| 3 | Glanzmanns trombasteni | 1,0000 | Defekt i integrin αIIbβ3; standardbehandling er blodplatetransfusjon eller rFVIIa |
| 4 | Scotts syndrom | 0,9997 | Svak teoretisk kobling via tenase-komplekset, men ingen evidens |
| 5 | Ervervet koagulasjonsfaktormangel | 0,9995 | Mekanistisk mest plausibel, men heterogen kategori; ervervet hemofili behandles vanligvis med bypass-midler |
| 6 | Blødningstendens ved kollagenreseptordefekt | 0,9992 | FVIII adresserer ikke reseptordefekten |
| 7 | Blødningslidelse ved konstitusjonell trombocytopeni | 0,9992 | Lavt blodplatetall/-funksjon, ikke FVIII-mangel |
| 8 | Føtal og neonatal alloimmun trombocytopeni | 0,9984 | Alloimmun blodplateødeleggelse; FVIII har ingen rolle |
| 10 | Trombotisk trombocytopenisk purpura (TTP) | 0,9972 | Potensiell sikkerhetsrisiko: økt FVIII kan øke trombosefaren |

---

## Evidens fra kliniske studier

Foreløpig er det ingen registrerte kliniske studier knyttet til denne prediksjonen.

---

## Litteraturevidens

Foreløpig finnes det ingen relevant litteratur.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002813 | Nuwiq | simoctocog alfa | Hemophilia A | Gyldig |
| EMEA/H/C/004459 | Vihuma | simoctocog alfa | Hemophilia A | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-simoctocog_alfa-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, og begge markedsføringstillatelsene (2 av 2) er gyldige.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-simoctocog_alfa-1 -->

---

<!-- review:begin no-lsmpc-20261225-simoctocog_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Vihuma (EMA-produktnummer EMEA/H/C/004459), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling og profylakse av blødning hos pasienter med hemofili A (medfødt faktor VIII-mangel).
> Vihuma kan brukes i alle aldersgrupper.

Kilde: [Vihuma — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/vihuma-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004459; preparatomtale oppdatert 21/03/2023; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-simoctocog_alfa-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner:** Ingen interaksjoner ble funnet i de samlede dataene.
- **Spesiell sikkerhetsbekymring (TTP):** Ved trombotisk trombocytopenisk purpura er det en prokoagulant mikroangiopati. Tilførsel av FVIII kan potensielt forverre trombosefaren, og dette er en risiko snarere enn en fordel.

For øvrig sikkerhetsinformasjon, se pakningsvedlegget (preparatomtalen).

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun modellbasert (L5) uten kliniske studier eller litteratur, og den biologiske mekanismen støtter ikke FVIII-erstatning ved de predikerte blodplatelidelsene.

<!-- review:begin no-lic-20261106-simoctocog_alfa-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen er kun modellbasert (L5) uten kliniske studier eller litteratur, og den biologiske mekanismen støtter ikke FVIII-erstatning ved de predikerte blodplatelidelsene. I tillegg er begge produktene avregistrert i Norge, noe som begrenser praktisk gjennomførbarhet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-simoctocog_alfa-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Advarsler og kontraindikasjoner fra pakningsvedlegget (preparatomtale), nødvendig for sikkerhetsscreening
- Ved eventuell videre vurdering: avgrens til «ervervet koagulasjonsfaktormangel» (rang 5) med en målrettet litteraturgjennomgang, og utelukk TTP på sikkerhetsgrunnlag

<!-- review:begin no-lic-20261106-simoctocog_alfa-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Ved eventuell videre vurdering: avgrens til «ervervet koagulasjonsfaktormangel» (rang 5) med en målrettet litteraturgjennomgang, og utelukk TTP på sikkerhetsgrunnlag / Avklaring av produktenes tilgjengelighet siden begge godkjenningene er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-simoctocog_alfa-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er begge produktene avregistrert i Norge, noe som begrenser praktisk gjennomførbarhet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «Avklaring av produktenes tilgjengelighet siden begge godkjenningene er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Vihuma lagt inn som sitat | Avsnitt med kilder lagt til | [Vihuma — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/vihuma-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

