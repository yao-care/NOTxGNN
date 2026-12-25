---
layout: default
title: Pemetrexed
parent: Høy evidens (L1-L2)
nav_order: 319
evidence_level: L2
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: predikert ny indikasjon Pleural adenomatoid tumor (evidensnivå L2). Opprinnelig indikasjon: Carcinoma, Non-Small-Cell Lung"
---

# Pemetrexed
{: .fs-9 }

Evidensnivå: **L2** | Predikerte indikasjoner: **3** stk.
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## Oppsummering i én setning

Pemetreksed er et antifolat-cellegift som opprinnelig brukes mot **ikke-småcellet lungekreft** og **mesoteliom** (kreft i brysthinnen). TxGNN-modellen forutsier at legemidlet også kan være virksomt ved **malignt peritonealt mesoteliom** (kreft i bukhinnen). Dette støttes av **7 kliniske studier** og **21 publikasjoner** i de data som er sammenstilt for rapporten, men kun små fase 2-studier og retrospektive serier er spesifikke for bukhinnen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Carcinoma, Non-Small-Cell Lung;Mesothelioma; Mesothelioma;Carcinoma, Non-Small-Cell Lung |
| Foreslått ny indikasjon | Pleural adenomatoid tumor |
| TxGNN-prediksjonsscore | 0.9999 |
| Evidensnivå | L2 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 3 av 4) |
| Antall godkjenninger | 4 (gyldige: 3) |
| Anbefalt beslutning | Proceed with Guardrails (fortsett med forbehold) |

**Merk om øvrige prediksjoner:** Flere av de ti predikerte indikasjonene er i realiteten bekreftelser av eksisterende bruk, ikke ny bruk:
- **Pleuralt mesoteliom** (evidensnivå L1, Proceed with Guardrails): dette er en opprinnelig indikasjon. Fase 3-studien av pemetreksed pluss cisplatin (PMID 12860938) og MAPS-studien (PMID 26719230) støtter bruken.
- **Pleuralt epitelioid mesoteliom** (L1, Proceed with Guardrails).
- **Pleuralt sarkomatoid og bifasisk mesoteliom** (L2, Proceed with Guardrails): subtypespesifikk evidens er begrenset.
- **Perikardkreft** (L4, forskningsspørsmål): kun kasuistikker.
- **Godartede eller svært sjeldne tilstander** (pleural adenomatoid tumor, velutdifferensiert papillært mesoteliom, lymfohistiocytoid mesoteliom, iminoglycinuri): Hold. Høy score gjenspeiler trolig nærhet i sykdomsontologien, ikke et reelt behandlingsgrunnlag.

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pemetrexed (uoffisiell oversettelse): «Pemetreksed er en metabolsk hemmer som er en folatanalog, og som forstyrrer folatavhengige metabolske prosesser som er essensielle for cellereplikasjon. In vitro-studier viser at pemetreksed hemmer tymidylatsyntase (TS), dihydrofolatreduktase (DHFR) og glysinamidribonukleotidformyltransferase (GARFT), som er folatavhengige enzymer involvert i de novo-biosyntesen av tymidin- og purinnukleotider.» Engelsk originaltekst: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), versjon av 2026-06-18; hentet 2026-11-20). Basert på kjent informasjon hemmer pemetreksed tymidylatsyntase, DHFR og GARFT. Dermed blokkeres nukleotidsyntesen i raskt delende kreftceller.

Bukhinnemesoteliom har samme histologi og kjemosensitivitet som mesoteliom i brysthinnen, som er en godkjent indikasjon. Mekanismen kan derfor overføres direkte. I praksis brukes pemetreksed pluss platina allerede som førstelinjebehandling ved bukhinnemesoteliom, selv om spesifikke studier er få. Gjennomgangsartikler peker på at anbefalingene i stor grad er ekstrapolert fra studier av pleuralt mesoteliom (PMID 39413826).

## Klinisk studieevidens (malignt peritonealt mesoteliom)

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Fase 2 | Fullført | 48 | Pemetreksed + gemcitabin som førstelinje ved pleuralt eller peritonealt mesoteliom. Direkte relevant, inkluderer bukhinnepasienter |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Fase 2 | Rekrutterer | 66 | Randomisert: karboplatin, pemetreksed og bevacizumab med eller uten atezolizumab. Ingen resultater ennå |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Fase 2 | Suspendert | 66 | PIPAC pluss systemisk cisplatin/pemetreksed vs. systemisk kjemoterapi alene |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Fase 2 | Rekrutterer | 28 | Enarmet: sintilimab og bevacizumab pluss pemetreksed og cisplatin. Ingen resultater |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Fase 2 | Rekrutterer | 64 | ICARuS II: intraperitoneal vs. intravenøs kjemoterapi etter kirurgi og HIPEC. Pemetreksed indirekte relevant |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Fase 1/2 | Aktiv, rekrutterer ikke | 30 | TRC102 med cisplatin og pemetreksed ved avanserte solide svulster. Begrenset spesifikk informasjon |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Fase 1 | Fullført | 19 | Cisplatin, pemetreksed og imatinib ved mesoteliom. Liten sikkerhetsstudie |

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Retrospektiv studie | Jpn J Clin Oncol | Effekt og sikkerhet av pemetreksed + cisplatin som førstelinje ved avansert peritonealt mesoteliom |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Retrospektiv studie | Expert Rev Anticancer Ther | Førstelinje pemetreksed + cisplatin ved peritonealt mesoteliom |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Enkeltsenterserie | Tumori | Pemetreksed + cisplatin hos kjemonaive pasienter: effekt og sikkerhet |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Retrospektiv sammenligning | Clin Med Insights Oncol | Pemetreksed-platina vs. gemcitabin-platina som førstelinje |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Multisenterstudie | Ann Surg Oncol | Behandlingsstrategier og utfall ved peritonealt mesoteliom |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Oversikt | JNCCN | Systemisk behandling; anbefalinger ekstrapolert fra pleuralt mesoteliom |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Oversikt | Cancers | Diagnostisk og terapeutisk forløp; CRS + HIPEC gir best overlevelse |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Oversikt | J Clin Med | Behandling av malignt peritonealt mesoteliom |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Oversikt | Transl Lung Cancer Res | Gjennomgang av sjelden kreftform med dårlig prognose |
| [26941986](https://pubmed.ncbi.nlm.nih.gov/26941986/) | 2016 | Oversikt | J Gastrointest Oncol | Diagnostikk og behandling |

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000564 | Alimta | pemetrexed | Mesothelioma; Carcinoma, Non-Small-Cell Lung | Gyldig |
| EMEA/H/C/003895 | Pemetrexed Fresenius Kabi | pemetrexed | Carcinoma, Non-Small-Cell Lung; Mesothelioma | Gyldig |
| EMEA/H/C/003970 | Pemetrexed Pfizer (previously Pemetrexed Hospira) | pemetrexed disodium; pemetrexed disodium hemipentahydrate | Carcinoma, Non-Small-Cell Lung; Mesothelioma | Gyldig |
| EMEA/H/C/003905 | Pemetrexed medac | pemetrexed | Carcinoma, Non-Small-Cell Lung; Mesothelioma | Trukket tilbake |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

Legemidlet er markedsført i Norge.

<!-- review:begin no-lic-20261106-pemetrexed-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Alle fire godkjenninger er gyldige, og legemidlet er markedsført i Norge.» Fjernet: antallet eller statusen for godkjenningene stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pemetrexed-1 -->

<!-- review:begin no-lsmpc-20261225-pemetrexed-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Alimta (EMA-produktnummer EMEA/H/C/000564), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Malignt pleuralt mesoteliom
> ALIMTA i kombinasjon med cisplatin er indisert til behandling av kjemoterapi-naive pasienter med ikke-resekterbar malignt pleuralt mesoteliom.

Kilde: [Alimta — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/alimta-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000564; preparatomtale oppdatert 18/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pemetrexed-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Konvensjonelt cytotoksisk middel (antifolat) |
| Emetogenisitet | Lav til moderat (generell klasseinformasjon) |
| Monitorering | Fullt blodbilde med differensialtelling, lever- og nyrefunksjon |
| Håndtering | Følg gjeldende regler for håndtering av cytotoksiske legemidler |

Se preparatomtalen for detaljerte advarsler og forholdsregler.

## Sikkerhetsmomenter

- **Sykdomstilstander knyttet til kontraindikasjon (fra TxGNN-kunnskapsgrafen, ikke fra preparatomtale):** nyresykdom, nedsatt nyrefunksjon, pyoureter, trombocytopeni, nøytropeni, agranulocytose, anemi og makrocytær anemi.
- **Legemiddelinteraksjoner:** 100 interaksjoner er registrert. De utvalgte moderate interaksjonene inkluderer:
  - Syrehemmere: famotidin, ranitidin, cimetidin.
  - Metformin.
  - Acetylsalisylsyre.
  - Mesalazin, balsalazid, olsalazin.
  - Nefrotoksiske antibiotika: vankomycin, kanamycin, neomycin, polymyksin B.
  - Amfotericin B (flere formuleringer).
  - Levofloksacin, amoksicillin.
  - Sapropterin.
  
  Mange av disse påvirker nyrefunksjon eller utskillelse og kan øke pemetreksedeksponering og toksisitet.

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (fortsett med forbehold)**

**Begrunnelse:**
Mekanismen er biologisk plausibel, og pemetreksed pluss platina brukes allerede som standard ekstrapolert behandling. Evidensen for bukhinnen er likevel begrenset til små fase 2-studier, en blandet pleural/peritoneal fase 2-studie og retrospektive serier, derfor evidensnivå L2.

**For å gå videre trengs:**
- Gjennomgang av preparatomtale (advarsler og kontraindikasjoner), som ikke var tilgjengelig i de sammenstilte data og er en blokkerende datamangel for sikkerhetsscreening.
- Detaljerte mekanismedata (MOA) fra DrugBank.
- Resultater fra pågående randomiserte fase 2-studier (NCT05001880, NCT06057935).
- Klargjøring av regulatorisk status i Norge.
- Plan for sikkerhetsovervåking: blodbilde, nyrefunksjon og vurdering av interaksjoner (spesielt med nyretoksiske og NSAID-lignende legemidler), samt folat- og B12-tilskudd i tråd med standard praksis.

<!-- review:begin no-lic-20261106-pemetrexed-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Klargjøring av regulatorisk status i Norge; legemidlet er markedsført med 4 gyldige godkjenninger av 4.» Fjernet: antallet eller statusen for godkjenningene stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pemetrexed-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Alle fire godkjenninger er gyldige, og l» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «legemidlet er markedsført med 4 gyldige godkjenninger av 4» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-20 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Alimta lagt inn som sitat | Avsnitt med kilder lagt til | [Alimta — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/alimta-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

