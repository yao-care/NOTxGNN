---
layout: default
title: Galcanezumab
parent: Kun modellprediksjon (L5)
nav_order: 184
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Galcanezumab: predikert ny indikasjon Heparinkofaktor 2-mangel (evidensnivå L5). Opprinnelig indikasjon: Migrene (Migraine Disorders)"
monitor_inn: "GALCANEZUMAB"
predicted_indications: ["heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
---

# Galcanezumab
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

## Galcanezumab: Fra migrene til heparinkofaktor 2-mangel
{: .text-alpha }

## Sammendrag i én setning

Galcanezumab er et monoklonalt antistoff som opprinnelig brukes til å behandle migrene.
TxGNN-modellen forutsier at det kan være effektivt mot **heparinkofaktor 2-mangel**,
men de data som er sammenstilt for denne rapporten inneholder **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Migrene (Migraine Disorders) |
| Predikert ny indikasjon | Heparinkofaktor 2-mangel |
| TxGNN-prediksjonsscore | 0,9950 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall markedsføringstillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Galcanezumab (uoffisiell oversettelse): «Galkanezumab er et humanisert monoklonalt antistoff som bindes til liganden kalsitoningenrelatert peptid (CGRP) og blokkerer bindingen av denne til reseptoren.» Engelsk originaltekst: "Galcanezumab-gnlm is a humanized monoclonal antibody that binds to calcitonin gene-related peptide (CGRP) ligand and blocks its binding to the receptor." ([DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0), versjon av 2026-06-05; hentet 2026-11-19). Galcanezumab er imidlertid kjent som et monoklonalt antistoff som nøytraliserer liganden CGRP (calcitonin gene-related peptide), og effekten ved migrene er knyttet til blokkering av denne signalveien.

Heparinkofaktor 2-mangel skyldes en defekt i et serinproteasehemmende protein (SERPIND1) i koagulasjonssystemet. Det er ikke identifisert noen plausibel biologisk kobling mellom CGRP-blokkade og denne tilstanden. Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Den har ingen støtte i mekanistiske, kliniske eller litteraturbaserte data.

**Andre predikerte indikasjoner med tilsvarende svak støtte** (alle L5, anbefaling Hold, ingen studier eller publikasjoner):

| Rangering | Predikert indikasjon | TxGNN-score | Kommentar |
|------|------|------|------|
| 2 | Antitrombinmangel type 2 | 0,9941 | Ingen mekanistisk sammenheng mellom CGRP-blokkade og SERPINC1-defekter. Å behandle en trombofil tilstand med et legemiddel uten kjent antikoagulerende effekt vekker sikkerhetsbekymringer. |
| 3 | Faktor 5-overskudd med spontan trombose | 0,9941 | Ingen kjent kobling. CGRP er en vasodilatator, så vaskulære effekter av CGRP-hemming må vurderes før et slikt forslag kan gå videre. |

---

## Klinisk studieevidens

Det finnes for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det finnes for øyeblikket ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004648 | Emgality | Galcanezumab | Migraine Disorders | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-galcanezumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Tillatelsen er gyldig. Legemidlet er markedsført i Norge, og 1 av 1 tillatelse er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-galcanezumab-1 -->

---

<!-- review:begin no-lsmpc-20261225-galcanezumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Emgality (EMA-produktnummer EMEA/H/C/004648), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Emgality er indisert for profylakse mot migrene hos voksne som har minst 4 migrenedager hver måned.

Kilde: [Emgality — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/emgality-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004648; preparatomtale oppdatert 11/09/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-galcanezumab-1 -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

Merk likevel følgende fra den mekanistiske vurderingen: de predikerte indikasjonene gjelder trombotiske eller koagulasjonsrelaterte tilstander, og kardiovaskulær og trombotisk risiko ved CGRP-hemming (CGRP er en vasodilatator) er ikke adressert i dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene bygger utelukkende på en score fra TxGNN-modellen (deep learning) (evidensnivå L5), som kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens, uten kliniske studier, litteratur eller plausibel mekanistisk kobling. Relevante sikkerhetsdata mangler imidlertid.

<!-- review:begin no-lic-20261201s-galcanezumab-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge med 1 gyldig tillatelse av 1, men relevante sikkerhetsdata mangler.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-galcanezumab-2 -->

**For å gå videre kreves følgende:**
- Pakningsvedlegg med advarsler og kontraindikasjoner (hindrer for øyeblikket sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme (MOA) fra DrugBank
- Mekanistisk eller prekliniske data som kan knytte CGRP-blokkade til koagulasjonsveiene
- Sikkerhetsvurdering av vaskulære og trombotiske effekter ved CGRP-hemming i pasientgrupper med trombofili
- Avklaring av markedsstatus og tilgjengelige administrasjonsveier

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført 1 av 1; sikkerhetsdata mangler» → sikkerhetsdata mangler | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Emgality lagt inn som sitat | Avsnitt med kilder lagt til | [Emgality — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/emgality-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

