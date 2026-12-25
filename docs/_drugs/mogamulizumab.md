---
layout: default
title: Mogamulizumab
parent: Kun modellprediksjon (L5)
nav_order: 274
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Mogamulizumab: predikert ny indikasjon Urotelkarsinom i prostatisk uretra (evidensnivå L5). Opprinnelig indikasjon: Sézarys syndrom"
monitor_inn: "MOGAMULIZUMAB"
predicted_indications: ["prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant", "renal pelvis papillary urothelial carcinoma", "human herpesvirus 8-related tumor", "ectomesenchymoma", "malignant cutaneous granular cell skin tumor"]
---

# Mogamulizumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **7** stk.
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

## Mogamulizumab: Fra Sézarys syndrom og mycosis fungoides til urotelkarsinom i prostatisk uretra
{: .text-alpha }

## Oppsummering i én setning

Mogamulizumab er et anti-CCR4 monoklonalt antistoff som opprinnelig brukes mot **Sézarys syndrom** og **mycosis fungoides** (kutane T-cellelymfomer).
TxGNN-modellen predikerer at det kan ha effekt mot **urotelkarsinom i prostatisk uretra** (score 0,9944), men for denne prediksjonen finnes det **ingen kliniske studier og ingen publikasjoner** i de innsamlede dataene. Prediksjonen er ren modellprediksjon.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Sézarys syndrom; mycosis fungoides |
| Predikert ny indikasjon | Urotelkarsinom i prostatisk uretra |
| TxGNN-prediksjonsscore | 0,9944 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Mogamulizumab (uoffisiell oversettelse): «Mogamulizumab-kpkc er et defukosylert, humanisert monoklonalt IgG1 kappa-antistoff som bindes til CCR4, en G-proteinkoblet reseptor for CC-kjemokiner som er involvert i transporten av lymfocytter til ulike organer. Ikke-kliniske in vitro-studier viser at binding av mogamulizumab-kpkc gjør en celle til mål for antistoffavhengig cellulær cytotoksisitet (ADCC), noe som fører til deplesjon av målcellene.» Engelsk originaltekst: "Mogamulizumab-kpkc is a defucosylated, humanized IgG1 kappa monoclonal antibody that binds to CCR4, a G protein-coupled receptor for CC chemokines that is involved in the trafficking of lymphocytes to various organs. Non-clinical in vitro studies demonstrate mogamulizumab-kpkc binding targets a cell for antibody-dependent cellular cytotoxicity (ADCC) resulting in depletion of the target cells." ([DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f), versjon av 2026-03-02; hentet 2026-11-19). Basert på kjent informasjon er mogamulizumab et humanisert monoklonalt antistoff rettet mot kjemokinreseptoren CCR4. Det fjerner CCR4-positive celler, inkludert effektor-regulatoriske T-celler (Treg), gjennom antistoffavhengig cellemediert cytotoksisitet (ADCC). Effekten er dokumentert ved Sézarys syndrom og mycosis fungoides.

Den foreslåtte koblingen til urotelkarsinom er hypotetisk: Treg-depletering i tumormikromiljøet kan teoretisk lette immunsuppresjon. Det finnes ingen direkte evidens for dette i urotelkreft, og CCR4-uttrykk i denne tumortypen er ikke etablert i dataene. Scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens, og den er ikke en validert CCR4-avhengighet.

### Andre predikerte indikasjoner (alle uten kliniske studier eller litteratur)

| Rang | Predikert indikasjon | TxGNN-score | Evidensnivå | Vurdering |
|------|------|------|------|------|
| 2 | Sarkomatoid overgangscellekarsinom i nyrebekkenet | 0,9942 | L5 | Hold |
| 3 | Infiltrerende urotelkarsinom i blæren, sarkomatoid variant | 0,9940 | L5 | Hold |
| 4 | Papillært urotelkarsinom i nyrebekkenet | 0,9937 | L5 | Hold |
| 5 | Humant herpesvirus 8-relatert tumor | 0,9924 | L5 | Forskningsspørsmål |
| 6 | Ektomesenkymom | 0,9915 | L5 | Hold |
| 7 | Malign kutan granulærcelletumor | 0,9915 | L5 | Hold |

Av disse er HHV-8-relaterte tumorer (f.eks. Kaposis sarkom og primært effusjonslymfom) biologisk mest plausible, siden CCR4-positive Treg-celler kan bidra til immunsuppresjon. Dette er fortsatt hypotetisk og bør formuleres som et forskningsspørsmål. For ektomesenkymom og granulærcelletumor finnes ingen kjent CCR4-relatert mekanisme.

---

## Kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er det ingen relevant litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004232 | Poteligeo | mogamulizumab | Sezary Syndrome; Mycosis Fungoides | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-mogamulizumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-mogamulizumab-1 -->

---

<!-- review:begin no-lsmpc-20261225-mogamulizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Poteligeo (EMA-produktnummer EMEA/H/C/004232), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> POTELIGEO er indisert til behandling av voksne med mycosis fungoides (MF) eller Sézarys syndrom (SS) som tidligere har fått minst én systemisk behandling.

Kilde: [Poteligeo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/poteligeo-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004232; preparatomtale oppdatert 20/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-mogamulizumab-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet terapi (monoklonalt antistoff, anti-CCR4); ikke konvensjonelt cytotoksisk middel |
| Myelosuppresjonsrisiko | Se preparatomtalen for advarsler og forsiktighetsregler |
| Emetogenisitet | Se preparatomtalen for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Se preparatomtalen for advarsler og forsiktighetsregler |
| Håndtering og vern | Se preparatomtalen for advarsler og forsiktighetsregler |

---

## Sikkerhetsvurderinger

Advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelige i de innsamlede dataene. Se preparatomtalen for sikkerhetsinformasjon.

**Legemiddelinteraksjoner:** Totalt er 83 interaksjoner identifisert (de første 20 er gjennomgått her). Utvalg:

| Nivå | Interagerende legemidler |
|------|------|
| Alvorlig (Major) | Deferipron, samarium (153Sm) lexidronam, adalimumab, baricitinib |
| Moderat | Strontiumklorid Sr-89, roflumilast, kloramfenikol, zidovudin, tetanustoksoid, alefacept, alemtuzumab, anakinra, miltbrannvaksine, azatioprin, kanakinumab |
| Mindre (Minor) | Sinksulfat, sinkacetat, sinkglukonat, sinkklorid |

Mange av de alvorlige og moderate interaksjonene gjelder immunsuppressive legemidler og vaksiner, noe som er relevant ved kombinasjonsbehandling.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Alle predikerte indikasjoner bygger kun på modellprediksjon (L5), uten kliniske studier eller litteratur. Sikkerhetsdata fra preparatomtalen mangler.

<!-- review:begin no-lic-20261106-mogamulizumab-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Det eneste norske markedsføringstillatelsen er avregistrert, og sikkerhetsdata fra preparatomtalen mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-mogamulizumab-1 -->

**For å gå videre kreves:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel)
- Detaljerte data om virkningsmekanisme (MOA) fra DrugBank
- Prekliniske data, f.eks. CCR4- og Treg-infiltrasjon i prøver fra urotelkarsinom
- For HHV-8-relaterte tumorer: forskningsspørsmål for å teste CCR4-uttrykk og Treg-involvering før klinisk vurdering
- Avklaring av markedsstatus og tilgjengelighet i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Det eneste norske markedsføringstillatelsen er avregistrert, og s» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Poteligeo lagt inn som sitat | Avsnitt med kilder lagt til | [Poteligeo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/poteligeo-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

