---
layout: default
title: Oxybutynin
parent: Kun modellprediksjon (L5)
nav_order: 302
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Oxybutynin: predikert ny indikasjon Restless legs-syndrom (evidensnivå L5). Opprinnelig indikasjon: Urge-inkontinens (Urinary Incontinence, Urge)"
monitor_inn: "OXYBUTYNIN"
predicted_indications: ["restless legs syndrome", "gastroduodenitis", "peptic ulcer disease"]
---

# Oxybutynin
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

## Oksybutynin: Fra urge-inkontinens til restless legs-syndrom
{: .text-alpha }

## Oppsummering i én setning

Oksybutynin er et antimuskarint legemiddel som opprinnelig brukes mot urge-inkontinens (overaktiv blære).
TxGNN-modellen predikerer at det kan ha effekt på **restless legs-syndrom** (høyest rangert), men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen.
Prediksjonen er kun modellbasert (evidensnivå L5).

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Urge-inkontinens (Urinary Incontinence, Urge) |
| Predikert ny indikasjon | Restless legs-syndrom |
| TxGNN-prediksjonsscore | 0,9974 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Oxybutynin (uoffisiell oversettelse): «Oksybutynin relakserer glatt muskulatur i blæren. Oksybutyninklorid har en direkte spasmolytisk effekt på glatt muskulatur og hemmer den muskarine virkningen av acetylkolin på glatt muskulatur. Det forekommer ingen blokkerende effekter i nevromuskulære forbindelser i skjelettmuskulatur eller i autonome ganglier (antinikotinerge effekter).» Engelsk originaltekst: "Oxybutynin relaxes bladder smooth muscle. Oxybutynin chloride exerts a direct antispasmodic effect on smooth muscle and inhibits the muscarinic action of acetylcholine on smooth muscle. No blocking effects occur at skeletal neuromuscular junctions or autonomic ganglia (antinicotinic effects)." ([DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67), versjon av 2026-11-11; hentet 2026-11-19). Oksybutynin er kjent som en muskarin antagonist med antikolinerg og direkte glattmuskelavslappende (antispasmodisk) effekt, og effekten ved urge-inkontinens er etablert.

Restless legs-syndrom (RLS) er hovedsakelig knyttet til jernmangel i hjernen og dysfunksjon i dopaminsystemet. Antikolinerg aktivitet er ikke en etablert behandlingsvei, og antikolinergika kan tvert imot forverre RLS-symptomer eller søvnkvalitet. Det finnes derfor ingen mekanistisk kobling mellom oksybutynin og RLS som støttes av dataene.

Den høye TxGNN-scoren (0,9974) er en ren modellprediksjon og bør tolkes med forsiktighet.

**Andre predikerte indikasjoner i dataene:**

| Rang | Sykdom | TxGNN-score | Evidensnivå | Vurdering |
|------|------|------|------|------|
| 2 | Gastroduodenitt | 0,9962 | L5 | Antispasmodisk lindring er mulig, men adresserer ikke underliggende årsaker (H. pylori, NSAID, syre). Ingen studier eller litteratur. |
| 3 | Magesår (peptisk ulkussykdom) | 0,9931 | L5 | Antikolinergika har historisk vært brukt, men er i stor grad erstattet av protonpumpehemmere, H2-blokkere og H. pylori-eradikering. |

---

## Klinisk studiedata

Foreløpig er ingen relevante kliniske studier registrert for restless legs-syndrom (og heller ikke for de to andre predikerte indikasjonene).

---

## Litteraturevidens

For den høyest rangerte indikasjonen (restless legs-syndrom) finnes foreløpig ingen relevant litteratur.

Følgende litteratur er knyttet til rang 3 (magesår), og er gjengitt for fullstendighetens skyld:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [2360335](https://pubmed.ncbi.nlm.nih.gov/2360335/) | 1990 | Kasuistikk | DICP: The Annals of Pharmacotherapy | Beskriver oksybutynin-indusert refluksøsofagitt, trolig på grunn av redusert tonus i nedre øsofagussfinkter. Et sikkerhetssignal mot bruk i øvre mage-tarmkanal. |
| [4380481](https://pubmed.ncbi.nlm.nih.gov/4380481/) | 1965 | Oversikt/farmakologi | Archives Internationales de Pharmacodynamie et de Thérapie | Beskriver oksybutynin som et muskulotropt antispasmodisk middel med moderat antikolinerg virkning. |
| [14173506](https://pubmed.ncbi.nlm.nih.gov/14173506/) | 1964 | Klinisk vurdering (ukontrollert, historisk) | Current Therapeutic Research | Klinisk vurdering av oksybutynin ved gastrointestinale sykdommer. Ingen kontrollerte data. |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000532 | Kentera (previously Oxybutynin Nicobrand) | oxybutynin | Urinary Incontinence, Urge | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-oxybutynin-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Kentera (previously Oxybutynin Nicobrand) (EMA-produktnummer EMEA/H/C/000532), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Symptomatisk behandling av urgeinkontinens og/eller økt urineringsfrekvens samt sterk vannlatingstrang som kan oppstå hos voksne pasienter med ustabil blære.

Kilde: [Kentera (previously Oxybutynin Nicobrand) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/kentera-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000532; preparatomtale oppdatert 08/04/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-oxybutynin-1 -->

## Sikkerhetsvurderinger

Pakningsvedlegg med advarsler og kontraindikasjoner var ikke tilgjengelig i de innsamlede dataene. Se pakningsvedlegget for fullstendig sikkerhetsinformasjon.

**Kontraindikasjoner fra kunnskapsgrafen (PrimeKG, ikke preparatomtale):**
Følgende sykdommer er koblet til oksybutynin som mulige kontraindikasjoner i kunnskapsgrafen. De bør verifiseres mot offisiell preparatomtale:
- **Øye:** trangvinklet glaukom
- **Nevromuskulært:** myasthenia gravis
- **Mage-tarm:** paralytisk ileus, tarmobstruksjon, toksisk megakolon, ulcerøs kolitt/inflammatorisk tarmsykdom, gastroøsofageal reflukssykdom, øsofagitt, hiatushernie
- **Urinveier:** blærehalsobstruksjon, godartet prostataforstørrelse
- **Hjerte og kar:** hypertensjon, koronarsykdom, hjerteledningssykdom, plutselig hjertestans
- **Andre:** nyresykdom, leversykdom, gallblæresykdom, hypertyreose/Graves sykdom

**Legemiddelinteraksjoner:** Totalt 100 interaksjoner er funnet; et utvalg av de første 20 vises her.
- **Alvorlig (Major):** kaliumsitrat, kaliumklorid
- **Moderat:** andre antikolinergika (hyoscyamin, atropin, glykopyrronium, klidinium, disyklomin, trospium, mepenzolat, metskopolamin, propantelin), opioider (morfin, opium, loperamid, eluxadolin), metoklopramid, aprepitant og pramlintid

Merk at oksybutynin som antikolinergikum kan gi additive antikolinerge effekter ved kombinasjon med andre antikolinergika, og at kalium i fast form kan gi økt risiko for skade i mage-tarmkanalen på grunn av redusert motilitet.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for restless legs-syndrom støttes kun av en datamodell (L5), uten kliniske studier eller litteratur, og den farmakologiske sammenhengen er svak, med mulig forverring av symptomer.

<!-- review:begin no-lic-20261106-oxybutynin-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen for restless legs-syndrom støttes kun av en datamodell (L5), uten kliniske studier eller litteratur, og den farmakologiske sammenhengen er svak, med mulig forverring av symptomer. I tillegg er den eneste norske/europeiske tillatelsen trukket tilbake.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-oxybutynin-1 -->

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme (MOA) fra DrugBank
- Pakningsvedlegg med advarsler og kontraindikasjoner for sikkerhetsscreening (blokkerende datagap)
- Prekliniske eller mekanistiske studier som kan underbygge en kobling til RLS
- Litteratursøk og registersøk spesifikt for oksybutynin ved RLS
- Avklaring av tilgjengelige administrasjonsveier og markedsstatus i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste norske/europeiske tillatelsen trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Kentera (previously Oxybutynin Nicobrand) lagt inn som sitat | Avsnitt med kilder lagt til | [Kentera (previously Oxybutynin Nicobrand) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/kentera-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

