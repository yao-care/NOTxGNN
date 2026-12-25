---
layout: default
title: Ivabradine
parent: Kun modellprediksjon (L5)
nav_order: 225
evidence_level: L5
indication_count: 6
drugbank_id: DB09083
monitor_inn: "IVABRADINE"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-25
description: "Ivabradine: predikert ny indikasjon Hypertrikose (hypertrichosis (disease)) (evidensnivå L5). Opprinnelig indikasjon: Angina Pectoris"
---

# Ivabradine
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **6** stk.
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

## Ivabradin: HCN-kanalhemmer (hjertefrekvenssenkende) → Hypertrikose (hypertrichosis (disease))
{: .text-alpha }

## Oppsummering i én setning

Ivabradin er en hjertefrekvenssenkende legemiddelsubstans som hemmer HCN-kanalen (If, «funny current») i sinusknuten.
TxGNN-modellen forutsier at den kan ha effekt ved **hypertrikose (hypertrichosis (disease))**,
men det finnes **ingen kliniske studier** og **ingen publikasjoner** i dataene som er samlet inn for denne rapporten. Prediksjonen er rent beregningsbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Angina Pectoris;Heart Failure |
| Predikert ny indikasjon | Hypertrikose (hypertrichosis (disease)) |
| TxGNN-prediksjonsscore | 0,9979 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 5 av 5) |
| Antall godkjenninger | 5 (gyldige: 5) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ivabradin hemmer HCN-kanalen (If) i sinusknuten og senker dermed hjertefrekvensen. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ivabradine (uoffisiell oversettelse): «Corlanor blokkerer den hyperpolarisasjonsaktiverte, sykliske nukleotidstyrte (HCN) kanalen som er ansvarlig for kardial pacemakerstrøm I f, som regulerer hjertefrekvensen. I kliniske elektrofysiologiske studier var de kardiale effektene mest uttalt i sinusknuten (SA-knuten), men forlengelse av AH-intervallet har forekommet, i likhet med forlengelse av PR-intervallet.» Engelsk originaltekst: "Corlanor blocks the hyperpolarization-activated cyclic nucleotide-gated (HCN) channel responsible for the cardiac pacemaker I f current, which regulates heart rate. In clinical electrophysiology studies, the cardiac effects were most pronounced in the sinoatrial (SA) node, but prolongation of the AH interval has occurred as has PR interval prolongation." ([DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d), versjon av 2026-11-09; hentet 2026-11-19).

Det er ikke dokumentert noen etablert mekanistisk sammenheng mellom HCN-hemming og regulering av hårvekst. Den høye scoren (0,9979) gjenspeiler trolig nærhet i et nettverk av relasjoner snarere enn en biologisk begrunnelse. Prediksjonen bør derfor regnes som en hypotese som krever grunnleggende mekanistisk avklaring før noe videre arbeid.

---

## Evidens fra kliniske studier

Foreløpig er ingen relevante kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relevant litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000597 | Procoralan | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/000598 | Corlentor | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/004117 | Ivabradine Zentiva | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/004187 | Ivabradine Anpharm | ivabradine | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/004241 | Ivabradine Accord | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-ivabradine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Corlentor (EMA-produktnummer EMEA/H/C/000598), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Symptomatisk behandling av kronisk stabil angina pectoris
> Ivabradin er indisert til symptomatisk behandling av kronisk stabil angina pectoris hos voksne med koronarsykdom og normal sinusrytme og puls ≥70 slag/minutt. Ivabradin er indisert:
> - hos voksne som har en kontraindikasjon eller intoleranse overfor betablokkere
> - eller i kombinasjon med betablokkere hos pasienter som ikke kan kontrolleres tilfredsstillende med optimal dose betablokkere.

Kilde: [Corlentor — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/corlentor-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000598; preparatomtale oppdatert 17/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ivabradine-1 -->

## Sikkerhetshensyn

**Legemiddelinteraksjoner:** Interaksjonsdata viser 100 registrerte interaksjoner. Blant de oppførte er følgende klassifisert som alvorlige (Major):
- Aprepitant, klaritromycin, dolasetron, palonosetron, cisaprid, klotrimazol, granisetron, levofloksacin, ondansetron, papaverin og kobicistat.

Moderate interaksjoner omfatter blant annet famotidin, ranitidin, deksametason, cimetidin, metreleptin, mikonazol, nizatidin og troglitazon.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for hypertrikose er kun modellbasert (evidensnivå L5), uten kliniske studier eller litteratur og uten dokumentert mekanistisk sammenheng mellom HCN-hemming og hårvekst.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) for ivabradin
- Mekanistisk og prekliniske data som kobler HCN-kanaler til hårfollikkelbiologi
- Gjennomgang av preparatomtalens advarsler og kontraindikasjoner
- Vurdering av nytte–risiko, siden ivabradin er et systemisk hjertemiddel og tilstanden er kosmetisk/sjelden

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Corlentor lagt inn som sitat | Avsnitt med kilder lagt til | [Corlentor — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/corlentor-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

