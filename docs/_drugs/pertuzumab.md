---
layout: default
title: Pertuzumab
parent: Kun modellprediksjon (L5)
nav_order: 323
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "PERTUZUMAB"
predicted_indications: ["ectomesenchymoma", "malignant cutaneous granular cell skin tumor", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma"]
description: "Pertuzumab: predikert ny indikasjon Ectomesenchymoma (evidensnivå L5). Opprinnelig indikasjon: Breast Neoplasms"
---

# Pertuzumab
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

## Pertuzumab: Ectomesenchymoma
{: .text-alpha }

## Oppsummering i én setning

Pertuzumab er et HER2-rettet monoklonalt antistoff som opprinnelig brukes til behandling av brystkreft.
TxGNN-modellen predikerer at det kan være effektivt for **progesteronreseptor-positiv brystkreft**,
og denne retningen støttes for øyeblikket av **1 fase 3-studie** og **rundt 20 publikasjoner**.
Dette er i realiteten en undergruppe av den opprinnelige indikasjonen, ikke en reell ny sykdom.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Breast Neoplasms |
| Predikert ny indikasjon | Ectomesenchymoma |
| TxGNN-prediksjonsscore | 0.9971 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 4 av 4) |
| Antall godkjenninger | 4 (gyldige: 4) |
| Anbefalt beslutning | Proceed with Guardrails (fortsett med forbehold) |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pertuzumab (uoffisiell oversettelse): «Pertuzumab retter seg mot det ekstracellulære dimeriseringsdomenet (subdomene II) av humant epidermal vekstfaktorreseptor 2-protein (HER2) og blokkerer dermed ligandavhengig heterodimerisering av HER2 med andre medlemmer av HER-familien, inkludert EGFR, HER3 og HER4. Som et resultat hemmer pertuzumab ligandinitiert intracellulær signalering via to hovedsignalveier, mitogenaktivert protein (MAP)-kinase og fosfoinositid-3-kinase (PI3K).» Engelsk originaltekst: "Pertuzumab targets the extracellular dimerization domain (Subdomain II) of the human epidermal growth factor receptor 2 protein (HER2) and, thereby, blocks ligand-dependent heterodimerization of HER2 with other HER family members, including EGFR, HER3, and HER4. As a result, pertuzumab inhibits ligand-initiated intracellular signaling through two major signal pathways, mitogen-activated protein (MAP) kinase, and phosphoinositide 3-kinase (PI3K)." ([DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff), versjon av 2026-04-30; hentet 2026-11-19). Ut fra kjent informasjon er pertuzumab en HER2-dimeriseringshemmer. Den binder HER2 (ERBB2) og hindrer dimerisering med andre HER-reseptorer. Effekten i HER2-positiv brystkreft er dokumentert, ofte i kombinasjon med trastuzumab og docetaksel.

Brystkreft med positiv progesteronreseptor (PR+) er en undergruppe av brystkreft. Rundt halvparten av HER2-positive svulster har samtidig uttrykk for østrogen- og/eller progesteronreseptor (HR+/HER2+). Pertuzumabs HER2-blokade er derfor mekanistisk relevant også her. Prediksjonen bør dermed forstås som en presisering av subtype, ikke som reell repurposing.

Studiene WSG-ADAPT og WSG TP-II støtter bruk av pertuzumab + trastuzumab, med eller uten endokrin behandling, ved HR+/HER2+ sykdom. Merk at PR-status alene ikke avgjør effekten. HER2-status er avgjørende.

---

## Dokumentasjon fra kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Fase 3 | Fullført | 517 | Randomisert, dobbeltblind ekvivalensstudie: pertuzumab-biosimilar (QL1209) mot referansepertuzumab, begge med trastuzumab + docetaksel, ved neoadjuvant behandling av HER2-positiv, ER/PR-negativ brystkreft. Bekrefter effekten av referanselegemidlet i stedet for å teste en ny indikasjon. |

---

## Litteraturdokumentasjon

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT (fase 2) | Lancet Oncol | NeoSphere, 5-årsanalyse: neoadjuvant pertuzumab + trastuzumab + docetaksel ved HER2-positiv brystkreft; progresjonsfri og sykdomsfri overlevelse samt sikkerhet |
| [42150145](https://pubmed.ncbi.nlm.nih.gov/42150145/) | 2026 | RCT | J Clin Oncol | WSG TP-II, overlevelsesanalyse: neoadjuvant trastuzumab + pertuzumab + endokrin behandling mot kjemoterapi ved HR+/HER2+ tidlig brystkreft |
| [37166817](https://pubmed.ncbi.nlm.nih.gov/37166817/) | 2023 | RCT | JAMA Oncol | WSG-TP-II: endokrin behandling + dobbel HER2-blokade sammenlignet med de-eskalert kjemoterapi ved HR+/HER2+ tidlig brystkreft |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT (fase 2) | Ann Oncol | WSG-ADAPT HER2+/HR-: 12 ukers neoadjuvant dobbel blokade med trastuzumab og pertuzumab ± ukentlig paklitaksel |
| [38906970](https://pubmed.ncbi.nlm.nih.gov/38906970/) | 2024 | RCT (fase 3) | Br J Cancer | Pertuzumab-biosimilaren QL1209 mot referansepertuzumab ved HER2-positiv, ER/PR-negativ brystkreft |
| [41401771](https://pubmed.ncbi.nlm.nih.gov/41401771/) | 2026 | RCT (fase 3) | ESMO Open | Biosimilaren TQB2440 mot referansepertuzumab ved HER2-positiv, ER/PgR-negativ brystkreft |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Retningslinje | J Clin Oncol | Oppdatert ASCO-retningslinje for systemisk behandling av avansert HER2-positiv brystkreft |
| [28259011](https://pubmed.ncbi.nlm.nih.gov/28259011/) | 2017 | Retningslinje | Eur J Cancer | EGTM-retningslinje om biomarkører: ER og PR bør måles ved all ny invasiv brystkreft, og HER2 må bestemmes for anti-HER2-behandling |
| [27057657](https://pubmed.ncbi.nlm.nih.gov/27057657/) | 2016 | Oversikt | Cancer Treat Rev | HR/HER2-positiv brystkreft: status og fremtid, med omtale av samspill mellom signalveiene |
| [40983817](https://pubmed.ncbi.nlm.nih.gov/40983817/) | 2025 | Oversikt | Breast Cancer | Signalveier og klinisk oversettelse ved HR+/HER2+ brystkreft |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002547 | Perjeta | pertuzumab | Breast Neoplasms | Gyldig |
| EMEA/H/C/005386 | Phesgo | pertuzumab; trastuzumab | Breast Neoplasms | Gyldig |
| EMEA/H/C/006583 | Poherdy | pertuzumab | Breast Neoplasms | Gyldig |
| EMEA/H/C/006844 | Pebrilzo | pertuzumab | Breast Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

Dette bør kontrolleres mot gjeldende regional merking for referanseproduktet og biosimilarer.

<!-- review:begin no-lic-20261106-pertuzumab-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Begge godkjenningene er registrert som avregistrert. Dette bør kontrolleres mot gjeldende regional merking for referanseproduktet og biosimilarer.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pertuzumab-1 -->

---

<!-- review:begin no-lsmpc-20261225-pertuzumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Pebrilzo (EMA-produktnummer EMEA/H/C/006844), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Tidlig brystkreft
> Pebrilzo er indisert til bruk i kombinasjon med trastuzumab og kjemoterapi ved

Kilde: [Pebrilzo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/pebrilzo-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/006844; preparatomtale oppdatert 26/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pertuzumab-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Målrettet behandling (monoklonalt antistoff mot HER2); ikke et konvensjonelt cytotoksisk middel |
| Myelosuppresjonsrisiko | Lav som enkeltstoff. Risikoen styres i hovedsak av kjemoterapi gitt samtidig (f.eks. docetaksel) |
| Emetogenisitet | Lav |
| Overvåkingspunkter | Hjertefunksjon (LVEF), blodstatus (særlig ved kombinasjon med kjemoterapi), lever- og nyrefunksjon |
| Håndteringsvern | Se preparatomtalen for gjeldende krav til håndtering |

Kardiale sikkerhetsstudier (TRYPHAENA og BERENICE) er omtalt i litteraturen og viser at hjerteovervåking er viktig.

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**:
  - Idelalisib: moderat interaksjonsnivå (kilde: DDInter).
  - Farmakologisk mål: pertuzumab binder HER2 (ERBB2), og er brukt ved HER2-overuttrykkende brystkreft i kombinasjon med trastuzumab og docetaksel.

Se preparatomtalen for informasjon om advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (fortsett med forbehold)**

**Begrunnelse:**
Pertuzumab har etablert effekt ved HER2-positiv brystkreft, og PR+-sykdom er en undergruppe av dette. Evidensen omfatter en fullført fase 3-studie og flere randomiserte studier (NeoSphere, WSG-ADAPT, WSG TP-II). Fase 3-studien er imidlertid en biosimilarstudie som bekrefter referanselegemidlet, og den ble gjennomført i ER/PR-negativ populasjon. Direkte evidens for PR+-gruppen kommer derfor fra fase 2-studier.

**For å gå videre trengs følgende:**
- Detaljerte data om virkningsmekanisme (MOA)
- Advarsler og kontraindikasjoner fra preparatomtalen, som er en blokkerende datamangel for sikkerhetsvurderingen
- Avklaring av markedsstatus i Norge
- Bekreftelse av HER2-status hos pasientene og et program for hjerteovervåking (LVEF)
- Oppfølging av at fase 2-studien DECRESCENDO ble avsluttet tidlig, noe som begrenser konklusjoner om kjemoterapi-de-eskalering

<!-- review:begin no-lic-20261106-pertuzumab-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus i Norge, siden begge godkjenningene står som avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pertuzumab-2 -->

---

## Andre predikerte indikasjoner (kort)

| Rangering | Predikert indikasjon | Evidensnivå | Anbefaling |
|------|------|------|------|
| 3 | Progesteronreseptor-negativ brystkreft | L1 | Proceed with Guardrails |
| 4 | Luminal A- eller B-brysttumor | L2 | Forskningsspørsmål (gjelder kun HER2+ luminal B) |
| 2, 5–10 | Normal-like brystkreftsubtype, ektomesenkymom, malign kutan granulær celletumor, HHV-8-relatert svulst, nevroendokrin svulst i mellomøret, urotelkarsinom i prostatisk uretra, sarkomatoid overgangscellekarsinom i nyrebekken | L5 | Hold (kun modellprediksjon, ingen studier eller litteratur) |

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Begge godkjenningene er registrert som avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden begge godkjenningene står som avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Pebrilzo lagt inn som sitat | Avsnitt med kilder lagt til | [Pebrilzo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/pebrilzo-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

