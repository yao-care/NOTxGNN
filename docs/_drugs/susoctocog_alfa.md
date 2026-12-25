---
layout: default
title: Susoctocog Alfa
parent: Kun modellprediksjon (L5)
nav_order: 394
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "SUSOCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "congenital factor XIII deficiency", "adenosine deaminase deficiency"]
description: "Susoctocog Alfa: predikert ny indikasjon Primary release disorder of platelets (evidensnivå L5). Opprinnelig indikasjon: Hemophilia A"
---

# Susoctocog Alfa
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **8** stk.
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

## Susoctocog Alfa: Primary release disorder of platelets
{: .text-alpha }

## Oppsummering i én setning

Susoctocog alfa er en rekombinant faktor VIII-erstatning med svinesekvens og uten B-domene, opprinnelig brukt til behandling av **hemofili A**. TxGNN-modellen predikerer at legemidlet kan ha effekt ved **hemofili** (rangert som nr. 4 av de predikerte indikasjonene), men dette er i hovedsak en utvidelse av den opprinnelige indikasjonen, ikke en reell ny bruk. Dataene som er sammenstilt for denne rapporten viser **1 klinisk studie** (overvåkingsstudie etter markedsføring) og **19 publikasjoner**, hovedsakelig kasuistikker, kohortstudier og oversiktsartikler.

> Merk: De tre øverste prediksjonene (blodplatesykdommer) har høy modellscore, men ingen støtte fra studier eller litteratur. Rapporten vurderer derfor prediksjonen med faktisk evidens, «hemofili», som hovedkandidat.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemophilia A |
| Predikert ny indikasjon | Primary release disorder of platelets |
| TxGNN-prediksjonsscore | 0.9994 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall markedsføringstillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Proceed with Guardrails (fortsett med forbehold) |

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Susoctocog Alfa (uoffisiell oversettelse): «Eksogent koagulasjonsfaktor VIII-protein». Engelsk originaltekst: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL5315075 (susoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315075), CC BY-SA 3.0; hentet 2026-11-19). Susoctocog alfa er et rekombinant faktor VIII-produkt (B-domene-deletert, svinesekvens). Det erstatter manglende FVIII-aktivitet og kan, på grunn av svinesekvensen, i liten grad nøytraliseres av hemmende autoantistoffer mot humant FVIII.

Prediksjonen «hemofili» ligger svært nær den opprinnelige indikasjonen. Legemidlet er godkjent for behandling av blødningsepisoder ved ervervet hemofili A, en tilstand der autoantistoffer hemmer FVIII. Dette er i praksis den opprinnelige indikasjonen og dens ervervede variant, ikke en reell reposisjonering. Den høye scoren er dermed godt forenlig med kjent biologi.

Øvrige prediksjoner (Glanzmanns trombasteni, pseudo-von Willebrands sykdom, Scotts syndrom, kollagenreseptordefekt, konstitusjonell trombocytopeni, faktor XIII-mangel og adenosindeaminasemangel) har ingen plausibel mekanistisk kobling til FVIII-erstatning. Disse defektene ligger i blodplatefunksjon, fibrinstabilisering eller purinmetabolisme.

## Evidens fra kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT06461533](https://clinicaltrials.gov/study/NCT06461533) | Ikke aktuelt | Rekrutterer | 25 | Generell overvåkingsstudie (alle tilfeller) i Japan av susoctocog alfa ved blødningsepisoder ved ervervet hemofili A. Hovedformålet er å kartlegge bivirkninger og effekt. Observasjonsstudie uten randomisert effektevidens. |

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [27098420](https://pubmed.ncbi.nlm.nih.gov/27098420/) | 2016 | Oversikt | Drugs | Effektiv og generelt godt tolerert behandling av alvorlige blødninger ved ervervet hemofili A i en multinasjonal fase II/III-studie (n = 28 evaluerbare) |
| [39158833](https://pubmed.ncbi.nlm.nih.gov/39158833/) | 2024 | Fase II/III, åpen studie | Int J Hematol | Effekt og sikkerhet hos japanske voksne med ervervet hemofili A og alvorlige blødninger (NCT04580407); startdose 200 E/kg |
| [37584309](https://pubmed.ncbi.nlm.nih.gov/37584309/) | 2023 | Kohort (virkelige data) | Haemophilia | Ikke-intervensjonell sikkerhetsstudie etter godkjenning; sikkerhet og effekt ved ervervet hemofili A |
| [32698943](https://pubmed.ncbi.nlm.nih.gov/32698943/) | 2020 | Kohort (retrospektiv) | Blood Transfus | Italiensk multisenter-erfaring med ni eldre pasienter med ervervet hemofili A |
| [38317504](https://pubmed.ncbi.nlm.nih.gov/38317504/) | 2024 | Fase 3, enarmet, åpen | Haemophilia | Rekombinant svine-FVIII hos pasienter med medfødt hemofili A med hemmere som gjennomgår kirurgi |
| [40812597](https://pubmed.ncbi.nlm.nih.gov/40812597/) | 2025 | Farmakokinetikkstudie | J Thromb Haemost | Farmakokinetiske strategier for presis FVIII-kontroll; stor variasjon i PK-parametere og doseringsbehov |
| [35765670](https://pubmed.ncbi.nlm.nih.gov/35765670/) | 2022 | Laboratoriestudie | Res Pract Thromb Haemost | Korrigerer trombindannelse in vitro i plasma fra pasienter med medfødt hemofili A og hemmere |
| [37510704](https://pubmed.ncbi.nlm.nih.gov/37510704/) | 2023 | Kasuistikkserie og oversikt | J Clin Med | Kirurgi og profylakse med susoctocog alfa ved ervervet hemofili |
| [29051804](https://pubmed.ncbi.nlm.nih.gov/29051804/) | 2017 | Oversikt | Ther Adv Hematol | Oversikt over rekombinant svinesekvens-FVIII hos voksne med ervervet hemofili A |
| [31448877](https://pubmed.ncbi.nlm.nih.gov/31448877/) | 2020 | Studiedata | J Thromb Haemost | Kryssreagerende hemmere mot rekombinant svine-FVIII ved ervervet hemofili A (GTH-AH 01/2010) |

I tillegg inngår flere kasuistikker (f.eks. PMID 41436689, 34011555, 36648881), laboratoriestudier om analysemetoder (PMID 37799011, 36010349) og generelle oversikter. Det er ikke identifisert noen fase 3 RCT i dataene.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002792 | Obizur | susoctocog alfa | Hemophilia A | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lsmpc-20261225-susoctocog_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Obizur (EMA-produktnummer EMEA/H/C/002792), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling av blødningsepisoder hos pasienter med ervervet hemofili forårsaket av antistoffer mot faktor VIII.
> OBIZUR er indisert til voksne.

Kilde: [Obizur — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/obizur-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002792; preparatomtale oppdatert 21/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-susoctocog_alfa-1 -->

## Cytotoksisitet

Ikke aktuelt. Susoctocog alfa er ikke et kreftlegemiddel, og denne delen er utelatt.

## Sikkerhetsvurderinger

Ingen sikkerhetsdata (advarsler, kontraindikasjoner eller legemiddelinteraksjoner) ble funnet i datagrunnlaget. Se preparatomtalen for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (fortsett med forbehold) for «hemofili» og «ervervet koagulasjonsfaktormangel». Hold for alle øvrige prediksjoner.**

**Begrunnelse:**
- Evidensen for hemofili/ervervet hemofili A (L3) består av observasjonsstudier, kohorter, kasuistikker, PK-studier og oversikter, samt en fase II/III-studie omtalt i litteraturen. Dette er i hovedsak den opprinnelige indikasjonen og ikke en ny bruk.
- De åtte andre prediksjonene (L5) mangler både studier, litteratur og plausibel mekanisme, og bør ikke forfølges.

<!-- review:begin no-lic-20261031-susoctocog_alfa-1 -->

> **Kontrollrettelse (2026-10-31)**: Opprinnelig sto det: «Produktet står oppført som kun avregistrert i Norge. / De åtte andre prediksjonene (L5) mangler både studier, litteratur og plausibel mekanisme, og bør ikke forfølges.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-10-31). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261031-susoctocog_alfa-1 -->

**For å gå videre kreves følgende:**
- Verifisere tilgjengelighet og regulatorisk status for produktet i Norge og i andre jurisdiksjoner
- Hente preparatomtale med advarsler og kontraindikasjoner (sikkerhetsscreening kan ikke gjennomføres uten disse)
- Detaljerte data om virkningsmekanisme (MOA) fra DrugBank
- Vurdere om «ervervet hemofili A» og «hemofili» skal behandles som én indikasjon, siden de overlapper sterkt
- Overvåke hemmere (kryssreagerende antistoffer mot svine-FVIII) og FVIII-aktivitet ved behandling

<!-- review:begin no-lic-20261106-susoctocog_alfa-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Verifisere tilgjengelighet og regulatorisk status for produktet i Norge (avregistrert) og i andre jurisdiksjoner» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-susoctocog_alfa-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-10-31 | Fjernet: «Produktet står oppført som kun avregistrert i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «(avregistrert)» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL5315075 (susoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315075) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Obizur lagt inn som sitat | Avsnitt med kilder lagt til | [Obizur — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/obizur-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

