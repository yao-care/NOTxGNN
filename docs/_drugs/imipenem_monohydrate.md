---
layout: default
title: Imipenem Monohydrate
parent: Kun modellprediksjon (L5)
nav_order: 250
evidence_level: L5
indication_count: 9
drugbank_id: DB01598
monitor_inn: "Imipenem"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "sinusitis", "chronic rhinosinusitis", "typhoid fever", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "eosinophilia-myalgia syndrome"]
last_modified_at: 2026-12-22
description: "Imipenem Monohydrate: predikert ny indikasjon Diffus sklerodermi (diffuse scleroderma) (evidensnivå L5). Sentrale EU-godkjenninger (EMA): 1 (gyldige: 1)"
---

# Imipenem Monohydrate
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

## Imipenem Monohydrate: Diffus sklerodermi (diffuse scleroderma)
{: .text-alpha }

## Oppsummering

Imipenem er et karbapenem-antibiotikum som virker mot bakterier. TxGNN-modellen predikerer at det kan ha effekt ved **diffus sklerodermi (diffuse scleroderma)**. Det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne prediksjonen. Den bør derfor regnes som et rent modellsignal uten dokumentasjon.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke registrert i de lokale dataene |
| Predikert ny indikasjon | Diffus sklerodermi (diffuse scleroderma) |
| TxGNN-prediksjonsscore | 0.9999 |
| Evidensnivå | L5 |
| Status i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (avvent) |

## Hvorfor kan prediksjonen virke rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Imipenem Monohydrate (uoffisiell oversettelse): «Hemmer av bakterielt penicillinbindende protein». Engelsk originaltekst: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708), CC BY-SA 3.0; hentet 2026-12-21). Imipenem tilhører karbapenemene, som binder seg til penicillinbindende proteiner og hemmer syntesen av bakteriecelleveggen. Dette gir bred aktivitet mot gramnegative bakterier.

Diffus sklerodermi er en autoimmun sykdom med fibrose i hud og indre organer. Den er ikke en bakteriell infeksjon. Det er ingen kjent biologisk kobling mellom hemming av bakteriell celleveggsyntese og de immunologiske og fibrotiske prosessene ved sykdommen. Den høye modellscoren skyldes trolig et artefakt i modellens nettverksstruktur og ikke en reell farmakologisk sammenheng. Vurderingen i dataene er den samme: det finnes ingen plausibel mekanistisk kobling.

## Klinisk studiedokumentasjon

Det er for øyeblikket ingen relaterte kliniske studier registrert.

## Litteraturdokumentasjon

Det er for øyeblikket ingen relatert litteratur tilgjengelig.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004808 | Recarbrio | imipenem monohydrate; cilastatin sodium; relebactam monohydrate | Gram-Negative Bacterial Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

## Andre prediksjoner i dataene (til orientering)

Dataene inneholder flere andre prediksjoner. De er ikke hovedprediksjon, og rangeringen er ikke endret av evidensen. Flere av dem gjelder bakterielle infeksjoner der imipenem allerede er et kjent antibiotikum, og evidensen består i hovedsak av resistens- og følsomhetsundersøkelser. Det finnes ingen kliniske studier med utfallsdata for noen av dem.

| Sykdom | TxGNN-score | Evidensnivå | Merknad |
|------|------|------|------|
| Paratyfoidfeber (paratyphoid fever) | 0,9999 | L5 | Følsomhetsstudier, ingen kliniske utfallsdata |
| Salmonellose (salmonellosis) | 0,9999 | L5 | Overvåking og in vitro-data |
| Sinusitt (sinusitis) | 0,9999 | L5 | Mest bakteriologiske kartlegginger |
| Kronisk rinosinusitt (chronic rhinosinusitis) | 0,9998 | L4 | Kultur- og følsomhetsdata, prekliniske arbeider |
| Tyfoidfeber (typhoid fever) | 0,9998 | L4 | Resistensovervåking, in vitro-MIC-data |
| Kronisk etmoidal sinusitt (chronic ethmoidal sinusitis) | 0,9998 | L5 | Én bakteriologisk studie |
| Svulst i paranasale bihuler (paranasal sinus neoplasm) | 0,9998 | L5 | Ingen plausibel mekanisme |
| Eosinofili-myalgi-syndrom (eosinophilia-myalgia syndrome) | 0,9985 | L5 | Ingen plausibel mekanisme |

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
- Ingen kliniske studier eller publikasjoner undersøker imipenem ved diffus sklerodermi, så evidensnivået er L5.
- Det finnes ingen plausibel mekanistisk kobling mellom et antibakterielt middel og en autoimmun, fibrotisk sykdom.

**For å gå videre kreves:**
- Data om virkningsmekanismen (MOA) fra en legemiddeldatabase.
- Pakningsvedleggets advarsler og kontraindikasjoner fra norske kilder, slik at sikkerhetsvurderingen kan gjøres.
- Prekliniske eller mekanistiske holdepunkter for en effekt på immunologiske eller fibrotiske prosesser, før videre vurdering av indikasjonen.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

