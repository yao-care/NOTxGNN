---
layout: default
title: Maraviroc
parent: Kun modellprediksjon (L5)
nav_order: 258
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Maraviroc: predikert ny indikasjon Multippel endokrin neoplasi (evidensnivå L5). Opprinnelig indikasjon: HIV-infeksjon"
monitor_inn: "MARAVIROC"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
---

# Maraviroc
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

## Maraviroc: Fra HIV-infeksjon til multippel endokrin neoplasi
{: .text-alpha }

## Oppsummering i én setning

Maraviroc er en CCR5-antagonist som opprinnelig brukes til behandling av HIV-infeksjon.
TxGNN-modellen forutsier at legemidlet kan ha effekt mot **multippel endokrin neoplasi**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne spesifikke prediksjonen. Prediksjonen er derfor kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | HIV-infeksjon |
| Predikert ny indikasjon | Multippel endokrin neoplasi |
| TxGNN-prediksjonsscore | 0,9982 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall autorisasjoner | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

For tiden foreligger det ikke detaljerte data om virkningsmekanisme i det innsamlede datagrunnlaget. Maraviroc er kjent som en CCR5-antagonist (kjemokinreseptor), og effekten ved HIV-infeksjon er etablert, ved at den blokkerer virusets inngang i celler via CCR5.

For multippel endokrin neoplasi (MEN) finnes det ingen kjent kobling mellom CCR5-signalering og sykdomsmekanismen. MEN drives typisk av endringer i MEN1, RET eller CDKN1B. Den høye scoren (0,9982) er en ren beregningsmessig prediksjon og bør ikke tolkes som tegn på klinisk effekt.

Blant de andre predikerte indikasjonene finnes mer plausible biologiske hypoteser:
- **HER2-positiv brystkreft** (rang 10): En prekliniske studie (PMID 32404410) viser at autokrin CCL5, en ligand for CCR5, medierer trastuzumabresistens via ERK-aktivering. CCR5-blokade er en mekanistisk sammenhengende hypotese, men dette er et forskningsspørsmål og ikke testet med maraviroc.
- **Kutant T-cellelymfom** (rang 3 og 5): Kjemokinreseptorer har betydning for T-cellers migrasjon og tumormikromiljø, men den eneste funnede artikkelen er en oversikt over ACKR1, som er indirekte.

---

## Klinisk studieevidens

Det er for øyeblikket ingen registrerte kliniske studier knyttet til den predikerte indikasjonen.

---

## Litteraturevidens

Det foreligger for øyeblikket ingen litteratur knyttet til multippel endokrin neoplasi.

For sammenligning er det funnet litteratur for enkelte andre predikerte indikasjoner:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [32404410](https://pubmed.ncbi.nlm.nih.gov/32404410/) | 2020 | Preklinisk | Molecular Cancer Therapeutics | Autokrin CCL5 medierer trastuzumabresistens via ERK-aktivering ved HER2-positiv brystkreft (rang 10) |
| [37006247](https://pubmed.ncbi.nlm.nih.gov/37006247/) | 2023 | Oversikt | Frontiers in Immunology | Mulighetene for å målrette ACKR1 ved kreft og andre sykdommer; indirekte relevans for kutant T-cellelymfom (rang 3 og 5) |
| [25397464](https://pubmed.ncbi.nlm.nih.gov/25397464/) | 2014 | Kohort | Journal of the International AIDS Society | Medfødt immunitet og løselige markører hos HIV-pasienter på ART; indirekte kontekst for cytomegalovirusinfeksjon (rang 9) |
| [21671545](https://pubmed.ncbi.nlm.nih.gov/21671545/) | 2011 | Oversikt | American Family Physician | Vanlige bivirkninger av antiretroviral behandling; ikke evidens for effekt ved candidiasis (rang 7) |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000811 | Celsentri | maraviroc | HIV Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-maraviroc-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Celsentri (EMA-produktnummer EMEA/H/C/000811), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> CELSENTRI filmdrasjerte tabletter, i kombinasjon med andre antiretrovirale legemidler, er indisert til behandlingserfarne voksne, ungdom og barn som veier minst 30 kg med påvist kun CCR5-tropisk HIV-1 (se pkt. 4.2 og 5.1)..

Kilde: [Celsentri — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/celsentri-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000811; preparatomtale oppdatert 12/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-maraviroc-1 -->

## Sikkerhetsvurderinger

**Kontraindikasjoner fra kunnskapsgrafen (ikke fra preparatomtale):**
Kunnskapsgrafen (PrimeKG) har kontraindikasjonskoblinger til blant annet:
- Lever- og galleblæresykdom, legemiddelindusert leverskade, kronisk hepatitt B- og hepatitt C-infeksjon
- Nyresykdom, kronisk nyresvikt og terminal nyresvikt
- Hjerte- og karsykdom: koronarsykdom, hjerteinfarkt, myokardiskemi, koronar trombose
- Ortostatisk hypotensjon, postural ortostatisk takykardisyndrom og multippel systematrofi
- Hemoglobinopati og infeksjonssykdom

**Legemiddelinteraksjoner:** Totalt 93 interaksjoner er registrert. Blant de viktigste:
- **Alvorlig (Major):** Klaritromycin
- **Moderat:** aprepitant, deksametason, cimetidin, eliglustat, naltrekson, klotrimazol, mikonazol, rolapitant, kobicistat, deferasirox, diazoksid, fentolamin, prometazin, epoprostenol, fostamatinib med flere

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for multippel endokrin neoplasi bygger kun på en beregnet modellscore uten støtte fra kliniske studier, litteratur eller kjent mekanistisk kobling.

<!-- review:begin no-lic-20261201s-maraviroc-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, med 1 gyldig autorisasjon av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-maraviroc-1 -->

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme
- Preparatomtale med advarsler og kontraindikasjoner
- Preklinisk dokumentasjon som kobler CCR5-signalering til MEN-patogenese
- Vurdering av mer lovende kandidater, særlig HER2-positiv brystkreft (CCL5/CCR5-aksen) og kutant T-cellelymfom, som forskningsspørsmål
- Avklaring av regulatorisk status

<!-- review:begin no-lic-20261106-maraviroc-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status, siden den eneste autorisasjonen er opphevet» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-maraviroc-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden den eneste autorisasjonen er opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Celsentri lagt inn som sitat | Avsnitt med kilder lagt til | [Celsentri — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/celsentri-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

