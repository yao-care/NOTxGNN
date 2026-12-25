---
layout: default
title: Temoporfin
parent: Kun modellprediksjon (L5)
nav_order: 405
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Temoporfin: predikert ny indikasjon Nasofaryngealt teratom (evidensnivå L5). Opprinnelig indikasjon: Hode- og halskreft"
monitor_inn: "TEMOPORFIN"
predicted_indications: ["nasopharyngeal teratoma", "odontogenic cyst", "pre-malignant neoplasm", "epiglottis neoplasm", "tumor of testis and paratestis", "cystic neoplasm", "benign neoplasm of floor of mouth", "benign neoplasm of tongue", "benign neoplasm of hypopharynx", "cervical neuroblastoma"]
---

# Temoporfin
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **10** stk.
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

## Temoporfin: Fra hode- og halskreft til nasofaryngealt teratom
{: .text-alpha }

## Oppsummering i én setning

Temoporfin er et fotosensibiliserende middel som opprinnelig brukes i fotodynamisk terapi (PDT) ved plateepitelkarsinom i hode og hals.
TxGNN-modellen forutsier at det kan være effektivt ved **nasofaryngealt teratom**,
men det finnes **ingen registrerte kliniske studier** og **ingen publikasjoner** som støtter akkurat denne prediksjonen. Prediksjonen bygger kun på modellen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hode- og halskreft; plateepitelkarsinom |
| Predikert ny indikasjon | Nasofaryngealt teratom |
| TxGNN-prediksjonsscore | 0,9978 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er prediksjonen rimelig (eller ikke)?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Temoporfin (uoffisiell oversettelse): «Fotosensibilisator». Engelsk originaltekst: "Photosensitizer" ([ChEMBL CHEMBL500576 (temoporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL500576), CC BY-SA 3.0; hentet 2026-11-19). Temoporfin er et fotosensibiliserende middel brukt i fotodynamisk terapi mot plateepitelkarsinom i hode og hals. Det antas at stoffet hoper seg opp i uregelmessig vev og, når det aktiveres av lys, gir celleskade i proliferende vev.

Koblingen til nasofaryngealt teratom er kun en prediksjon fra TxGNN-modellen (dyp læring) (høy TxGNN-score). Teratomer er biologisk forskjellige fra plateepitelkarsinom, og det finnes verken kliniske studier eller litteratur som støtter bruken. Prediksjonen er derfor svakt underbygd.

### Øvrige prediksjoner (rangert)

Oversikten viser de ti høyest rangerte prediksjonene og en vurdering av hver.

| Rang | Predikert indikasjon | Score | Evidensnivå | Vurdering |
|---|---|---|---|---|
| 1 | Nasofaryngealt teratom | 0,9978 | L5 | Kun TxGNN-modellen (deep learning); scoren kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens; ulik biologi enn plateepitelkarsinom |
| 2 | Odontogen cyste | 0,9977 | L5 | Basert på felles anatomisk område; ingen data for godartede cystiske lesjoner |
| 3 | Premalign neoplasi | 0,9977 | L5 | Mekanistisk mest plausibel (f.eks. oral dysplasi), men trenger egen litteratursøk |
| 4 | Neoplasi i epiglottis | 0,9976 | L5 | Oftest plateepitelkarsinom, nær opprinnelig indikasjon; ingen spesifikke studier |
| 5 | Svulst i testikkel og parateste | 0,9976 | L5 | Ingen tydelig mekanistisk kobling; lyslevering er upraktisk |
| 6 | Cystisk neoplasi | 0,9976 | L5 | Kun indirekte evidens (én publikasjon) |
| 7 | Godartet neoplasi i munngulv | 0,9976 | L5 | Tilgjengelig for lys, men ingen evidens for godartede svulster |
| 8 | Godartet neoplasi i tunge | 0,9976 | L5 | Kun indirekte evidens (én publikasjon) |
| 9 | Godartet neoplasi i hypofarynx | 0,9976 | L5 | Scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens |
| 10 | Cervikalt nevroblastom | 0,9976 | L5 | Annen biologi (nevralkamcelle-avledet); ingen støtte |

---

## Kliniske studier

For den primære prediksjonen (nasofaryngealt teratom) er det for tiden ingen relaterte kliniske studier registrert. Det gjelder også for alle de øvrige ni prediksjonene.

---

## Litteraturevidens

For den primære prediksjonen finnes det for tiden ingen relatert litteratur. To av de øvrige prediksjonene har indirekte litteratur:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [26072296](https://pubmed.ncbi.nlm.nih.gov/26072296/) | 2015 | Kohortestudie | Photodiagnosis and Photodynamic Therapy | PDT som supplement til kirurgi ved tilbakevendende ondartede svulster i bihuler og fremre skallebasis; gjennomførbarhet rapportert. Knyttet til «cystisk neoplasi», men gjelder ondartede svulster generelt |
| [26179387](https://pubmed.ncbi.nlm.nih.gov/26179387/) | 2015 | Kasuistikkserie/kohorte | World Journal of Surgical Oncology | Postoperativ temoporfin-mediert PDT etter robotassistert salvage-kirurgi ved tilbakevendende plateepitelkarsinom i tungebasis. Knyttet til «godartet neoplasi i tunge», men gjelder ondartet sykdom |

Begge publikasjonene er indirekte evidens og støtter ikke de predikerte godartede eller cystiske tilstandene direkte.

---

## Informasjon om markedet i Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000318 | Foscan | temoporfin | Head and Neck Neoplasms; Carcinoma, Squamous Cell | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-temoporfin-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, med 1 gyldig tillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-temoporfin-1 -->

---

<!-- review:begin no-lsmpc-20261225-temoporfin-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Foscan (EMA-produktnummer EMEA/H/C/000318), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Foscan benyttes til palliativ behandling av pasienter med fremskredet plateepitelkreft i hode og hals der tidligere behandling har vært mislykket, og pasienten ikke er egnet for strålebehandling, kirurgi eller systemisk kjemoterapi.

Kilde: [Foscan — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/foscan-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000318; preparatomtale oppdatert 12/02/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-temoporfin-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Fotosensibilisator for fotodynamisk terapi (lysaktivert cytotoksisk effekt); ikke konvensjonell cellegift |
| Myelosuppresjonsrisiko | Se pakningsvedlegg for advarsler og forholdsregler |
| Emetogenisitet | Se pakningsvedlegg for advarsler og forholdsregler |
| Overvåkingspunkter | Se pakningsvedlegg for advarsler og forholdsregler |
| Håndteringsbeskyttelse | Se pakningsvedlegg for advarsler og forholdsregler |

---

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Det ble ikke funnet registrerte legemiddelinteraksjoner i dataene som er sammenstilt for denne rapporten, og kunnskapsgrafen oppgir ingen kontraindiserte sykdommer.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den primære prediksjonen (nasofaryngealt teratom) har kun modellstøtte (L5) uten kliniske studier eller litteratur, og biologien skiller seg fra den opprinnelige indikasjonen. Sikkerhetsdata fra pakningsvedlegget mangler.

<!-- review:begin no-lic-20261106-temoporfin-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «I tillegg er den norske tillatelsen avregistrert, og sikkerhetsdata fra pakningsvedlegget mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-temoporfin-1 -->

**For å gå videre kreves følgende:**
- Hente og analysere pakningsvedlegget (advarsler og kontraindikasjoner), som er en blokkerende datamangel for sikkerhetsscreening
- Hente data om virkningsmekanisme (MOA) fra DrugBank
- Gjennomføre et målrettet litteratursøk, særlig for **premalign neoplasi** og **neoplasi i epiglottis**, som er de mest mekanistisk plausible kandidatene
- Avklare om det finnes en gyldig markedsføringstillatelse eller alternativ tilgang til temoporfin i Norge
- Vurdere administrasjonsvei og lysleveringsmuligheter for hver aktuelle indikasjon

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den norske tillatelsen avregistrert, og s» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL500576 (temoporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL500576) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Foscan lagt inn som sitat | Avsnitt med kilder lagt til | [Foscan — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/foscan-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

