---
layout: default
title: Anagrelide
parent: Moderat evidens (L3-L4)
nav_order: 32
drugbank_id: DB00261
evidence_level: L4
indication_count: 2
last_modified_at: 2026-12-25
description: "Anagrelide: predikert ny indikasjon Reaktiv trombocytose (evidensnivå L4). Opprinnelig indikasjon: Essensiell trombocytemi"
monitor_inn: "ANAGRELIDE"
predicted_indications: ["reactive thrombocytosis", "inverse Klippel-Trenaunay syndrome"]
---

# Anagrelide
{: .fs-9 }

Evidensnivå: **L4** | Predikerte indikasjoner: **2** stk.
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

## Anagrelid: Fra essensiell trombocytemi til reaktiv trombocytose
{: .text-alpha }

## Sammendrag i en setning

Anagrelid er et plateletsenkende legemiddel som opprinnelig brukes til behandling av essensiell trombocytemi. TxGNN-modellen forutsier at det kan ha effekt ved **reaktiv trombocytose**, men det finnes **ingen registrerte kliniske studier** og bare **10 publikasjoner** (hovedsakelig oversiktsartikler og kasuistikker, de fleste om essensiell trombocytemi og ikke direkte om reaktiv trombocytose). Evidensen for den nye indikasjonen er derfor svak.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Essensiell trombocytemi |
| Predikert ny indikasjon | Reaktiv trombocytose |
| TxGNN-prediksjonsscore | 0,9983 |
| Evidensnivå | L4 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Antall tillatelser | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Anagrelide (uoffisiell oversettelse): «Den nøyaktige mekanismen som anagrelid reduserer antall blodplater ved, er ukjent. I cellekulturstudier hemmet anagrelid uttrykket av transkripsjonsfaktorer, inkludert GATA-1 og FOG-1, som er nødvendige for megakaryocytopoesen, noe som til slutt førte til redusert blodplateproduksjon.» Engelsk originaltekst: "The precise mechanism by which anagrelide reduces blood platelet count is unknown. In cell culture studies, anagrelide suppressed expression of transcription factors including GATA-1 and FOG-1 required for megakaryocytopoiesis, ultimately leading to reduced platelet production." ([DailyMed: Agrylin (anagrelide hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb960074-99c1-4a73-941f-f0644a7ec219), versjon av 2026-04-08; hentet 2026-11-19). Basert på kjent informasjon senker anagrelid blodplatetall ved å hemme modning og differensiering av megakaryocytter, og dette er grunnlaget for bruken ved essensiell trombocytemi, en primær og klonal trombocytose.

Reaktiv (sekundær) trombocytose skyldes cytokiner som IL-6 og trombopoietin, som frigjøres ved betennelse, jernmangel, infeksjon, kreft eller etter miltfjerning. Den plateletsenkende effekten kan i prinsippet være relevant. Reaktiv trombocytose er imidlertid vanligvis godartet og selvbegrensende med lav trombose­risiko, slik at cytoreduktiv behandling sjelden er indisert.

Den høye TxGNN-scoren (0,9983) gjenspeiler trolig likheten mellom tilstanden og den godkjente indikasjonen, ikke uavhengig evidens. Siden den innhentede litteraturen hovedsakelig handler om essensiell trombocytemi, er koblingen til reaktiv trombocytose indirekte.

Prediksjon nr. 2, **invers Klippel-Trenaunay syndrom** (score 0,9959), har ingen kliniske studier og ingen litteratur (evidensnivå L5). Tilstanden er en vaskulær overvekstlidelse, ofte knyttet til somatiske PIK3CA-mutasjoner, og er ikke primært en blodplatelidelse. Det finnes ingen kjent mekanistisk kobling til anagrelid, og prediksjonen er kun beregningsbasert.

---

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert.

<!-- review:begin no-lic-20261106-anagrelide-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Begge tillatelsene er oppført som opphevet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-anagrelide-1 -->

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [15270658](https://pubmed.ncbi.nlm.nih.gov/15270658/) | 2004 | Oversikt | Expert Review of Anticancer Therapy | Oppdatering om anagrelids virkningsmekanismer og terapeutiske potensial ved klonal trombocytose |
| [16019501](https://pubmed.ncbi.nlm.nih.gov/16019501/) | 2005 | Oversikt | Leukemia & Lymphoma | Kritisk gjennomgang av anagrelid ved essensiell trombocytemi og beslektede tilstander |
| [10494240](https://pubmed.ncbi.nlm.nih.gov/10494240/) | 1999 | Oversikt | The Medical Journal of Australia | Essensiell trombocytemi: diagnose krever utelukkelse av andre myeloproliferative sykdommer og reaktiv trombocytose; plateletsenkende behandling anbefales ved tall over 1000 x 10⁹/L |
| [17171694](https://pubmed.ncbi.nlm.nih.gov/17171694/) | 2007 | Retrospektiv kohort | Pediatric Blood & Cancer | Retrospektiv analyse av 12 barn: essensiell versus reaktiv trombocytemi |
| [28380402](https://pubmed.ncbi.nlm.nih.gov/28380402/) | 2017 | Oversikt | Leukemia Research | Rollen til trombocytaferese ved ekstrem trombocytose ved myeloproliferative neoplasmer |
| [1994734](https://pubmed.ncbi.nlm.nih.gov/1994734/) | 1991 | Oversikt | The American Journal of the Medical Sciences | Klinisk spekter av trombocytose og trombocytemi |
| [7783354](https://pubmed.ncbi.nlm.nih.gov/7783354/) | 1995 | Oversikt | Rinsho Ketsueki | Diagnostikk og behandling av essensiell trombocytemi, inkludert anagrelid |
| [38455691](https://pubmed.ncbi.nlm.nih.gov/38455691/) | 2024 | Kasuistikk | European Journal of Case Reports in Internal Medicine | Akutt hjerteinfarkt hos pasient med essensiell trombocytemi behandlet med anagrelid |
| [27276864](https://pubmed.ncbi.nlm.nih.gov/27276864/) | 2016 | Kasuistikk | Srpski Arhiv za Celokupno Lekarstvo | Essensiell trombocytemi og ankyloserende spondylitt behandlet med anagrelid, DMARD og etanercept |
| [29851840](https://pubmed.ncbi.nlm.nih.gov/29851840/) | 2018 | Kasuistikk | Medicine | Vellykket replantasjon av to fingre hos pasient med trombocytose etter splenektomi |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000480 | Xagrid | anagrelide | Thrombocythemia, Essential | Gyldig |
| EMEA/H/C/004585 | Anagrelide Viatris (previously Anagrelide Mylan) | anagrelide hydrochloride | Thrombocythemia, Essential | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-anagrelide-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Anagrelide Viatris (previously Anagrelide Mylan) (EMA-produktnummer EMEA/H/C/004585), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Anagrelid er indisert til reduksjon av forhøyede blodplatetall hos risikopasienter med essensiell trombocytemi (ET) som er intolerante overfor nåværende behandling, eller som ikke har oppnådd reduksjon i blodplatetall til et akseptabelt nivå i løpet av nåværende behandling.
> En risikopasient

Kilde: [Anagrelide Viatris (previously Anagrelide Mylan) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/anagrelide-viatris-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004585; preparatomtale oppdatert 14/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-anagrelide-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (ikke fra preparatomtale):** Kunnskapsgrafen som ligger til grunn for TxGNN knytter anagrelid til følgende tilstander: leversvikt, leversykdom, nyresykdom, sykdom i galleblæren, trombocytopeni, blodkoagulasjonssykdom, hjertesykdom, kardiovaskulær sykdom, anemi (inkludert makrocytær anemi), interstitiell lungesykdom, eosinofil pneumoni, pulmonal eosinofili, høyminuttvolum hjertesvikt og pyoureter.
- **Legemiddelinteraksjoner:** Totalt 100 interaksjoner er registrert. Interaksjoner av alvorlighetsgrad **Major** omfatter cisaprid, klaritromycin, dolasetron, granisetron og levofloksacin. Flere interaksjoner av moderat alvorlighetsgrad er også registrert, blant annet famotidin, alosetron, aprepitant, acetylsalisylsyre, cimetidin, loperamid og flere laksantia (bisakodyl, laktulose, laktitol, magnesiumcitrat, magnesiumhydroksid, glyserin, ricinusolje).

Preparatomtalens advarsler og kontraindikasjoner er ikke tilgjengelige i datagrunnlaget; se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for reaktiv trombocytose bygger i hovedsak på modellens likhetsscore. Det finnes ingen kliniske studier, og litteraturen gjelder i hovedsak essensiell trombocytemi. Reaktiv trombocytose er normalt godartet og krever sjelden cytoreduktiv behandling, og preparatet har ingen gjeldende markedsføringstillatelse i Norge. Prediksjonen for invers Klippel-Trenaunay syndrom mangler helt klinisk og mekanistisk støtte.

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner for sikkerhetsscreening
- Detaljerte data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Klinisk evidens eller en klinisk begrunnelse for at reaktiv trombocytose har et udekket behandlingsbehov som rettferdiggjør plateletsenkende behandling
- Avklaring av regulatorisk status i Norge
- Vurdering av kardiovaskulær sikkerhet, gitt kunnskapsgrafens hjerte- og karrelaterte kontraindikasjoner og de store QT-relaterte interaksjonene

<!-- review:begin no-lic-20261106-anagrelide-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status i Norge, siden begge tillatelser er opphevet» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-anagrelide-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Begge tillatelsene er oppført som opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden begge tillatelser er opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Agrylin (anagrelide hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb960074-99c1-4a73-941f-f0644a7ec219) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Anagrelide Viatris (previously Anagrelide Mylan) lagt inn som sitat | Avsnitt med kilder lagt til | [Anagrelide Viatris (previously Anagrelide Mylan) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/anagrelide-viatris-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

