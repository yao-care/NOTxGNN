---
layout: default
title: Lefamulin
parent: Kun modellprediksjon (L5)
nav_order: 237
drugbank_id: DB12825
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Lefamulin: predikert ny indikasjon Diffus kutan leishmaniasis (evidensnivå L5). Opprinnelig indikasjon: Bakteriell lungebetennelse"
monitor_inn: "Lefamulin"
predicted_indications: ["leishmaniasis, diffuse cutaneous", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
---

# Lefamulin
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

## Lefamulin: Fra bakteriell lungebetennelse til diffus kutan leishmaniasis
{: .text-alpha }

## Oppsummering

Lefamulin er et pleuromutilin-antibiotikum som opprinnelig brukes til behandling av bakteriell samfunnervervet lungebetennelse.
TxGNN-modellen forutsier at det kan ha effekt mot **diffus kutan leishmaniasis**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne prediksjonen. Prediksjonen er kun beregningsbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Bakteriell lungebetennelse; samfunnservervede infeksjoner |
| Predikert ny indikasjon | Diffus kutan leishmaniasis |
| TxGNN-prediksjonsscore | 0,9924 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Lefamulin (uoffisiell oversettelse): «Hemmer av det bakterielle 70S-ribosomet». Engelsk originaltekst: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309), CC BY-SA 3.0; hentet 2026-12-01). Det som er kjent, er at lefamulin er et pleuromutilin-antibiotikum som hemmer bakteriell proteinsyntese ved å binde seg til peptidyltransferasesenteret i den bakterielle 50S-ribosomale underenheten.

Leishmania er en eukaryot protozo, og den bakterielle ribosommekanismen har ingen etablert kobling til parasitten. En mulig effekt på parasittens mitokondrielle ribosomer er spekulativ og støttes ikke av data. Standardbehandlingene for sykdommen (f.eks. antimonpreparater, amfotericin B og miltefosin) virker via andre mekanismer.

Den høye TxGNN-scoren (0,9924) er derfor å regne som en ren modellprediksjon uten biologisk eller klinisk støtte. Scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

### Andre predikerte indikasjoner

| Rang | Sykdom | TxGNN-score | Evidensnivå | Vurdering |
|------|------|------|------|------|
| 2 | Polyklonalt hyperviskositetssyndrom | 0,9910 | L5 | Ingen plausibel mekanistisk kobling; sannsynlig grafartefakt |
| 3 | Hyperamylasemi | 0,9910 | L5 | Laboratoriefunn, ikke en sykdom et antibiotikum forventes å behandle; relevans gjelder snarere overvåking av bivirkninger |

Ingen av disse har kliniske studier eller litteratur.

---

## Klinisk studieevidens

Foreløpig er det ingen registrerte kliniske studier knyttet til denne indikasjonen.

---

## Litteraturevidens

Foreløpig finnes det ingen relevant litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005048 | Xenleta | lefamulin acetate | Pneumonia, Bacterial; Community-Acquired Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-lefamulin-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Denne godkjenningen har status gyldig. Legemidlet er markedsført, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-lefamulin-1 -->

---

<!-- review:begin no-lsmpc-20261225-lefamulin-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Xenleta (EMA-produktnummer EMEA/H/C/005048), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Xenleta er indisert for behandling av samfunnservervet lungebetennelse (CAP) hos voksne når det vurderes uegnet å bruke antibakterielle midler som vanligvis anbefales for initial behandling av CAP eller når slike er mislykket (se pkt. 5.1).

Kilde: [Xenleta — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/xenleta-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005048; preparatomtale oppdatert 27/05/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-lefamulin-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det er registrert 100 interaksjoner i den interaksjonsdatabasen som er brukt. Blant de som er vist, er følgende klassifisert som **alvorlige (Major)**:
  - Deksametason
  - Klaritromycin
  - Dolasetron

  Mange andre er klassifisert som moderate, blant annet famotidin, rabeprazol, omeprazol, dekslansoprazol, cimetidin, hydrokortison, triamcinolon, betametason, budesonid, pioglitazon, saksagliptin, loperamid, aprepitant, bisakodyl, pikosulfat, polyetylenglykol og dronabinol.

Advarsler og kontraindikasjoner fra preparatomtalen mangler i de innsamlede dataene. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på en modellscore (L5) uten kliniske studier, litteratur eller plausibel mekanistisk kobling mellom en bakteriell ribosomhemmer og en eukaryot parasitt.

<!-- review:begin no-lic-20261106-lefamulin-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen bygger kun på en modellscore (L5) uten kliniske studier, litteratur eller plausibel mekanistisk kobling mellom en bakteriell ribosomhemmer og en eukaryot parasitt. I tillegg er produktet avregistrert i det norske markedet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-lefamulin-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) og en vurdering av mulig effekt på Leishmania
- Prekliniske data (in vitro-aktivitet mot Leishmania og dyremodeller)
- Preparatomtale med advarsler og kontraindikasjoner for å gjennomføre sikkerhetsscreening
- Avklaring av markedsstatus og tilgjengelige administrasjonsveier
- Vurdering av om prediksjonen bare gjenspeiler likheter TxGNN-modellen har lært mellom beslektede sykdommer, ikke biologisk evidens

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er produktet avregistrert i det norske markedet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Xenleta lagt inn som sitat | Avsnitt med kilder lagt til | [Xenleta — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/xenleta-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

