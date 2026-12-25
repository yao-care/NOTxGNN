---
layout: default
title: Zanubrutinib
parent: Kun modellprediksjon (L5)
nav_order: 458
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Zanubrutinib: predikert ny indikasjon Myeloid leukemi (evidensnivå L5). Opprinnelig indikasjon: Waldenströms makroglobulinemi"
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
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

## Zanubrutinib: Fra Waldenströms makroglobulinemi til myeloid leukemi
{: .text-alpha }

## Oppsummering i én setning

Zanubrutinib er en selektiv BTK-hemmer (Bruton tyrosinkinase) som opprinnelig er godkjent for behandling av **Waldenströms makroglobulinemi**.
TxGNN-modellen predikerer at legemidlet kan være effektivt ved **myeloid leukemi**, men støtten er svak: det finnes **1 klinisk studie** (kun indirekte relevant) og litteratur som i hovedsak gjelder kronisk lymfatisk leukemi (KLL), ikke myeloid leukemi.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Waldenströms makroglobulinemi |
| Predikert ny indikasjon | Myeloid leukemi |
| TxGNN-prediksjonsscore | 0,9965 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall autorisasjoner | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Zanubrutinib (uoffisiell oversettelse): «Zanubrutinib er en småmolekylær hemmer av Brutons tyrosinkinase (BTK). Zanubrutinib danner en kovalent binding med en cysteinrest i det aktive setet i BTK, noe som fører til hemming av BTK-aktiviteten. BTK er et signalmolekyl i signalveiene for B-celle-antigenreseptoren (BCR) og cytokinreseptorer.» Engelsk originaltekst: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), versjon av 2026-09-04; hentet 2026-11-19). Zanubrutinib er imidlertid kjent som en selektiv nestegenerasjons BTK-hemmer. Dokumentert klinisk nytte gjelder B-cellemalignitet (KLL/SLL og Waldenströms makroglobulinemi).

Disse sykdommene er lymfoide, ikke myeloide. BTK-signalering forekommer i enkelte myeloide celler og AML-blaster, så en biologisk begrunnelse er mulig. Det foreligger likevel ingen direkte kliniske data for zanubrutinib ved myeloid leukemi.

Den høye scoren (0,9965) er en ren beregningsmessig prediksjon. Treffet skyldes sannsynligvis at mye av litteraturen omhandler KLL/SLL, slik at begrepet «leukemi» ga overlapp. Prediksjonen bør derfor tolkes med stor forsiktighet.

---

## Evidens fra kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovfunn |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Fase 1 | Fullført | 86 | Dosetrappingsstudie av PRT2527 (CDK9-hemmer) alene og i kombinasjon med zanubrutinib eller venetoklaks ved residiverende/refraktære hematologiske maligniteter. Zanubrutinib er kun kombinasjonspartner; studien gir ingen direkte evidens for myeloid leukemi. |

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovfunn |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | RCT (fase 3) | J Clin Oncol | SEQUOIA: zanubrutinib versus bendamustin + rituksimab ved ubehandlet KLL/SLL, 5 års oppfølging |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Klinisk studie (fase 2) | Lancet Haematol | Zanubrutinib ved B-cellemalignitet hos pasienter som ikke tolererte tidligere BTK-hemmere |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Klinisk studie (samlet analyse) | Blood Adv | Godt tolerert og effektivt ved KLL/SLL med intoleranse for ibrutinib/akalabrutinib |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Samlet analyse | Blood Adv | Zanubrutinib ved KLL/SLL med del(17p) og/eller TP53-mutasjon (N = 301) |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Oversikt | Leukemia | Behandling av Waldenströms makroglobulinemi med BTK-hemmere |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Oversikt | Pharmaceutics | Tyrosinkinasehemmere ved kroniske leukemier (KML og KLL) |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Kohort/oversikt (sikkerhet) | Clin Lymphoma Myeloma Leuk | Reaktivering av hepatitt B-virus hos pasienter som får BTK-hemmere |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Oversikt | Cancers | BTK-hemmere ved KLL: hypogammaglobulinemi og infeksjonsrisiko |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Kasuistikk | Front Immunol | Samtidig Waldenströms makroglobulinemi og B-celle akutt lymfoblastisk leukemi |
| [38288815](https://pubmed.ncbi.nlm.nih.gov/38288815/) | 2024 | Oversikt (syntesemetodikk) | Anticancer Agents Med Chem | Syntesemetoder for FDA-godkjente kreftlegemidler; ingen klinisk evidens |

Merk: Ingen av publikasjonene viser effekt av zanubrutinib ved myeloid leukemi. Evidensen gjelder lymfoide maligniteter.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004978 | Brukinsa | zanubrutinib | Waldenstrom Macroglobulinemia | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-zanubrutinib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Brukinsa (EMA-produktnummer EMEA/H/C/004978), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> BRUKINSA som monoterapi er indisert til behandling av voksne pasienter med Waldenströms makroglobulinemi (WM) som har fått minst én tidligere behandling, eller i førstelinjebehandling for pasienter som er uegnet for kjemoimmunterapi.
> BRUKINSA som monoterapi er indisert til behandling av voksne pasienter med marginalsonelymfom (MSL) som har mottatt minst én tidligere anti-CD20-basert behandling.

Kilde: [Brukinsa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/brukinsa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004978; preparatomtale oppdatert 09/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-zanubrutinib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet behandling (BTK-hemmer), ikke konvensjonelt cytotoksisk |
| Myelosuppresjonsrisiko | Se pakningsvedlegg for advarsler og forsiktighetsregler |
| Emetogenisitet | Se pakningsvedlegg for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Blodstatus (CBC), lever- og nyrefunksjon er vanlig praksis; se pakningsvedlegg |
| Håndteringsbeskyttelse | Se pakningsvedlegg for advarsler og forsiktighetsregler |

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner:** Det er registrert 100 interaksjoner i den innsamlede interaksjonsdatabasen. Blant de oppførte er flere klassifisert som **alvorlige (Major)**:
  - Aprepitant
  - Acetylsalisylsyre
  - Deksametason
  - Klaritromycin
  - Kobicistat
  - Deferasirox
  - Deferipron
  - Samarium (153Sm) lexidronam
  - Ibritumomab tiuxetan
  - Tositumomab (I-131)
- Blant moderate interaksjoner finnes blant annet cimetidin, mikonazol og klotrimazol.
- **Annen sikkerhetslitteratur:** Det er beskrevet risiko for reaktivering av hepatitt B-virus og økt infeksjonsrisiko (inkludert hypogammaglobulinemi) ved bruk av BTK-hemmere.

For øvrig sikkerhetsinformasjon, se pakningsvedlegget.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for myeloid leukemi bygger i hovedsak på modellscore. Den eneste studien er en fase 1-studie der zanubrutinib bare er kombinasjonspartner, og litteraturen gjelder lymfoide maligniteter. De øvrige predikerte indikasjonene (bl.a. ganglionevroblastom, Ewing-sarkom og nevroblastom) har ingen eller ingen relevant støtte (evidensnivå L5).

<!-- review:begin no-lic-20261106-zanubrutinib-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «De øvrige predikerte indikasjonene (bl.a. ganglionevroblastom, Ewing-sarkom og nevroblastom) har ingen eller ingen relevant støtte (evidensnivå L5). Dessuten er den norske autorisasjonen opphevet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-zanubrutinib-1 -->

**For å gå videre kreves følgende:**
- Prekliniske data og mekanismedata for BTK-avhengighet i myeloid leukemi/AML
- Data om virkningsmekanisme (MOA) fra DrugBank
- Hentet og analysert pakningsvedlegg (advarsler og kontraindikasjoner), som er en blokkerende mangel for sikkerhetsscreening
- Avklaring av markedsstatus i Norge
- Eventuelt målrettede kliniske studier (fase 1/2) i myeloid leukemi før videre vurdering

<!-- review:begin no-lic-20261106-zanubrutinib-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus i Norge, siden eksisterende autorisasjon er opphevet» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-zanubrutinib-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Dessuten er den norske autorisasjonen opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden eksisterende autorisasjon er opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Brukinsa lagt inn som sitat | Avsnitt med kilder lagt til | [Brukinsa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/brukinsa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

