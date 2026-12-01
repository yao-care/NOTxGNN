---
layout: default
title: Zidovudine
parent: Kun modellprediksjon (L5)
nav_order: 460
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
monitor_inn: "ZIDOVUDINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
description: "Zidovudine: predikert ny indikasjon Feline acquired immunodeficiency syndrome (evidensnivå L5). Opprinnelig indikasjon: HIV Infections"
---

# Zidovudine
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Zidovudine: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## Sammendrag i én setning

Zidovudin (AZT) er en nukleosid revers transkriptase-hemmer som opprinnelig brukes til behandling av HIV-infeksjon.
TxGNN-modellen predikerer at legemidlet kan være effektivt ved **AIDS-relatert kompleks**, med **40 kliniske studier** og **20 publikasjoner** i dataene som er samlet inn for denne rapporten.
Dette er i realiteten en historisk, innenfor-indikasjon bruk av HIV-behandling, og ikke ekte ny bruk av legemidlet.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | HIV Infections |
| Predikert ny indikasjon | Feline acquired immunodeficiency syndrome |
| TxGNN-prediksjonsscore | 0.9996 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 2) |
| Antall godkjenninger | 2 (gyldige: 1) |
| Antall tillatelser | 2 (gyldige: 1) |
| Anbefalt beslutning | Proceed with Guardrails (Fortsett med sikkerhetsrammer) |

Merk: Rangering etter TxGNN-score har to dyreindikasjoner øverst (felin immunsviktsykdom og SIV-infeksjon, begge score 0,9996). Disse har kun dyrestudier (L4, anbefaling «Hold») og er ikke relevante for humant legemiddelomprioriteringsarbeid.

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Zidovudine (uoffisiell oversettelse): «Zidovudin er et antiretroviralt middel. […] Zidovudin er en syntetisk nukleosidanalog. Intracellulært fosforyleres zidovudin til sin aktive 5′-trifosfatmetabolitt, zidovudintrifosfat (ZDV-TP). Den viktigste virkningsmåten til ZDV-TP er hemming av revers transkriptase (RT) via DNA-kjedeterminering etter inkorporering av nukleotidanalogen.» Engelsk originaltekst: "Zidovudine is an antiretroviral agent. […] Zidovudine is a synthetic nucleoside analogue. Intracellularly, zidovudine is phosphorylated to its active 5′-triphosphate metabolite, zidovudine triphosphate (ZDV-TP). The principal mode of action of ZDV-TP is inhibition of reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue." ([DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84), versjon av 2024-11-13; hentet 2026-11-19). Basert på kjent informasjon er zidovudin en nukleosid revers transkriptase-hemmer (NRTI): det er et prodrug som fosforyleres i lymfocytter og hemmer HIVs reverse transkriptase. Effekten ved HIV-infeksjon er veletablert.

AIDS-relatert kompleks (ARC) er et symptomatisk, tidlig stadium av HIV-infeksjon. Indikasjonen ligger dermed svært nær zidovudins opprinnelige bruksområde, og prediksjonen er mekanistisk høyst plausibel. De store fase 3-studiene fra 1980- og 1990-tallet testet nettopp zidovudin hos pasienter med ARC og AIDS.

Begrepet ARC er i dag foreldet. Moderne praksis bruker kombinasjonsbehandling mot HIV (ART), og zidovudin som monoterapi anbefales ikke lenger. Prediksjonen bekrefter derfor primært en eksisterende indikasjon, ikke en ny.

---

## Kliniske studier

Dataene inneholder 40 registrerte studier. De mest relevante er listet under.

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT00001011](https://clinicaltrials.gov/study/NCT00001011) | Fase 3 | Fullført | 538 | Sikkerhet og nytte av zidovudin ved tidlig ARC; direkte relevant |
| [NCT00000736](https://clinicaltrials.gov/study/NCT00000736) | Fase 3 | Fullført | 3200 | Zidovudin hos asymptomatiske HIV-infiserte for å utsette AIDS/ARC; lav vs. høy dose |
| [NCT00001022](https://clinicaltrials.gov/study/NCT00001022) | Fase 3 | Fullført | 1200 | AZT alene vs. AZT + ddI vs. AZT + ddC for å utsette AIDS-relaterte tilstander |
| [NCT00002124](https://clinicaltrials.gov/study/NCT00002124) | Fase 3 | Fullført | 1250 | Tre doser delavirdin + zidovudin vs. zidovudin alene |
| [NCT00002436](https://clinicaltrials.gov/study/NCT00002436) | Fase 3 | Fullført | 325 | Lamivudin (lav/høy dose) eller ddC kombinert med AZT |
| [NCT00002238](https://clinicaltrials.gov/study/NCT00002238) | Fase 3 | Fullført | Ikke oppgitt | Interferon beta (Betaseron) ved AIDS/avansert ARC med redusert AZT-dose; zidovudin-koblingen er indirekte |
| [NCT00000803](https://clinicaltrials.gov/study/NCT00000803) | Fase 2 | Fullført | 471 | Delavirdin i kombinasjon med AZT og/eller ddI vs. AZT/ddI |
| [NCT00000625](https://clinicaltrials.gov/study/NCT00000625) | Fase 2 | Fullført | 2100 | Monoterapi vs. kombinasjon av nukleosidanaloger (AZT, ddI, ddC) |
| [NCT00002322](https://clinicaltrials.gov/study/NCT00002322) | Fase 2 | Fullført | Ikke oppgitt | To doser atevirdin sammen med AZT |
| [NCT00000960](https://clinicaltrials.gov/study/NCT00000960) | Fase 3 | Fullført | 1496 | Oralt AZT hos gravide og nyfødte for å redusere overføring fra mor til barn |

Øvrige studier omfatter farmakokinetiske interaksjonsstudier (f.eks. probenecid, kinin, paracetamol, trimetoprim/sulfametoksazol) og tidlige fase 1/2-studier av kombinasjoner.

<!-- review:begin no-lic-20261106-zidovudine-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «De to registrerte tillatelsene er trukket tilbake.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-zidovudine-1 -->

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [2677429](https://pubmed.ncbi.nlm.nih.gov/2677429/) | 1989 | Klinisk studie | JAMA | Langtidsbehandling med zidovudin hos 229 pasienter med AIDS/ARC; overlevelsesdata over 21 måneder |
| [1777174](https://pubmed.ncbi.nlm.nih.gov/1777174/) | 1991 | Dobbeltblind kontrollert studie | AIDS | Zidovudin med eller uten aciklovir ved ARC (n=199) |
| [2661194](https://pubmed.ncbi.nlm.nih.gov/2661194/) | 1989 | Oversikt | Drugs | Færre opportunistiske infeksjoner, bedre overlevelse og livskvalitet; alvorlige hematologiske bivirkninger |
| [7693435](https://pubmed.ncbi.nlm.nih.gov/7693435/) | 1993 | Oversikt | Drugs | Zidovudin forsinker sykdomsprogresjon til AIDS/ARC og øker overlevelse |
| [2191113](https://pubmed.ncbi.nlm.nih.gov/2191113/) | 1990 | Placebokontrollert studie | J Acquir Immune Defic Syndr | Livskvalitet; ett dødsfall i zidovudingruppen mot ti i placebogruppen ved ett år |
| [2201071](https://pubmed.ncbi.nlm.nih.gov/2201071/) | 1990 | Klinisk rapport | Rev Infect Dis | Zidovudinintoleranse; dose- og tidsavhengig anemi og leukopeni |
| [2159707](https://pubmed.ncbi.nlm.nih.gov/2159707/) | 1990 | Fase I/II | Am J Med | Kombinasjon ddC + zidovudin ved AIDS og avansert ARC |
| [2159705](https://pubmed.ncbi.nlm.nih.gov/2159705/) | 1990 | Klinisk studie | Am J Med | Alternerende og intermitterende regimer av zidovudin og ddC |
| [1894937](https://pubmed.ncbi.nlm.nih.gov/1894937/) | 1991 | Klinisk studie | J Infect Dis | Bedre vaksinerespons mot pneumokokker hos AIDS/ARC-pasienter på zidovudin |
| [2224694](https://pubmed.ncbi.nlm.nih.gov/2224694/) | 1990 | Oversikt | CMAJ | Oppdatering om zidovudinbehandling ved HIV, AIDS og ARC |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000190 | Combivir | lamivudine; zidovudine | HIV Infections | Gyldig |
| EMEA/H/C/000338 | Trizivir | abacavir (as sulfate); lamivudine; zidovudine | HIV Infections | Trukket tilbake |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

## Sikkerhetsvurderinger

**Kontraindikasjoner og risikotilstander (fra kunnskapsgrafen, ikke preparatomtale):** Kunnskapsgrafen knytter zidovudin til blant annet leversvikt, leversykdom, fettlever, nyresykdom, pankreatitt, gallblæresykdom, myopati og myositt, nøytropeni, agranulocytose, anemi (inkludert makrocytær), laktacidose, hypertriglyseridemi og fedme. Dette er relasjoner fra en modell og ikke fra godkjent preparatomtale.

**Legemiddelinteraksjoner:** Totalt 100 interaksjoner er registrert. Eksempler på moderat alvorlighetsgrad:
- Amfotericin B (inkludert kolesterylsulfat- og lipidkompleksformuleringer)
- Kortikosteroider: betametason, budesonid, deksametason, hydrokortison, prednisolon, prednison, triamcinolon
- Statiner: rosuvastatin, simvastatin
- Naltrekson, orlistat

Mindre alvorlige: cimetidin, klaritromycin. Ukjent nivå: pantoprazol, morfin, metformin, omeprazol.

**Hematologisk toksisitet:** Litteraturen beskriver dose- og tidsavhengig anemi og leukopeni som hyppigste årsak til intoleranse.

Opplysninger om advarsler og kontraindikasjoner fra preparatomtalen mangler i datagrunnlaget. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (Fortsett med sikkerhetsrammer)**

**Begrunnelse:**
- Flere fase 3-studier (blant annet NCT00001011, n=538) støtter zidovudin ved ARC, men dette er en etablert og historisk indikasjon innenfor HIV-behandling, ikke ny bruk.

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (mangler i datagrunnlaget)
- Data om virkningsmekanisme (MOA)
- Bruk kun innenfor kombinasjonsbehandling (ART), ikke som monoterapi
- Plan for overvåkning av hematologisk toksisitet (anemi, nøytropeni), lever- og nyrefunksjon
- Gjennomgang av den store interaksjonsbyrden (100 registrerte interaksjoner)

**Øvrige prediksjoner (kort):**
- Felin immunsviktsykdom og SIV-infeksjon: kun dyrestudier (L4), Hold; ikke relevant for human bruk.
- Nevroutviklingsforstyrrelse og «obsolete familial combined hyperlipidemia»: kun modellprediksjon (L5), Hold. Ingen plausibel mekanisme, og zidovudin kan gi mitokondriell toksisitet og lipidforstyrrelser.
- Kongenital HIV: L1, Proceed with Guardrails. Støttet av fase 3-studier (NCT00001104, NCT00102960) og retningslinjer for å redusere overføring fra mor til barn (PMID 7913986). Dette er også en etablert bruk innenfor HIV-indikasjonen.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «De to registrerte tillatelsene er trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

