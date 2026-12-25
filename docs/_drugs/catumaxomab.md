---
layout: default
title: Catumaxomab
parent: Kun modellprediksjon (L5)
nav_order: 88
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Catumaxomab: predikert ny indikasjon Alvorlig ikke-proliferativ diabetisk retinopati (evidensnivå L5). Opprinnelig indikasjon: Ascites"
monitor_inn: "CATUMAXOMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "drug-induced osteoporosis", "diabetic retinopathy"]
---

# Catumaxomab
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

## Catumaxomab: Fra ascites til alvorlig ikke-proliferativ diabetisk retinopati
{: .text-alpha }

## Oppsummering i én setning

Catumaxomab er et bispesifikt antistoff (anti-EpCAM × anti-CD3) som opprinnelig brukes mot **ascites** (malign, kreftrelatert væskeansamling i bukhulen).
TxGNN-modellen predikerer at det kan ha effekt mot **alvorlig ikke-proliferativ diabetisk retinopati**, men dette er utelukkende en grafbasert prediksjon.
Det finnes **0 kliniske studier** og **0 publikasjoner** som støtter denne retningen, og det er ikke identifisert noen plausibel mekanistisk sammenheng.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ascites |
| Predikert ny indikasjon | Alvorlig ikke-proliferativ diabetisk retinopati |
| TxGNN-prediksjonsscore | 0,9964 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Catumaxomab er et trifunksjonelt bispesifikt antistoff rettet mot EpCAM og CD3. Det rekrutterer T-celler og tilleggsimmunceller (via Fc-regionen) til EpCAM-uttrykkende celler. Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Catumaxomab (uoffisiell oversettelse): «Kryssbindende middel for T-celleoverflateglykoprotein CD3; kryssbindende middel for epitelcelleadhesjonsmolekyl». Engelsk originaltekst: "T cell surface glycoprotein CD3 cross-linking agent; Epithelial cell adhesion molecule cross-linking agent" ([ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581), CC BY-SA 3.0; hentet 2026-11-19). Farmakologidata peker på CD3E som primært molekylært mål.

Diabetisk retinopati drives hovedsakelig av hyperglykemi-indusert mikrovaskulær skade, VEGF-mediert økt karpermeabilitet og inflammasjon, ikke av EpCAM-positive tumorceller. Det er derfor ikke identifisert noen plausibel mekanistisk kobling mellom T-celle-omdirigering mot EpCAM og sykdomsbildet ved diabetisk retinopati. Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

I tillegg kan immuncelleaktivering og cytokinfrisetting inne i øyet innebære sikkerhetsrisiko for netthinnen.

For fullstendighetens skyld: de to andre predikerte indikasjonene, **medikamentindusert osteoporose** (score 0,9958) og **diabetisk retinopati** (score 0,9947), har heller ingen kliniske studier eller litteratur, og mangler også mekanistisk begrunnelse. Ved osteoporose kan T-celle-aktivering med cytokinfrisetting i verste fall fremme benresorpsjon.

---

## Kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005697 | Korjuny | catumaxomab | Ascites | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-catumaxomab-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Godkjenningen er registrert som gyldig (1 av 1 gyldige godkjenninger), produsent: Atnahs Pharma Netherlands B.V.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-catumaxomab-2 -->

Merk at farmakologikilden opplyser at EMA trakk den tidligere godkjenningen (Removab) i 2017 av kommersielle årsaker, og at full godkjenning for malign ascites ble gitt på nytt tidlig i 2025.

---

<!-- review:begin no-lsmpc-20261225-catumaxomab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Korjuny (EMA-produktnummer EMEA/H/C/005697), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Korjuny er indisert til intraperitoneal behandling av malign ascites hos voksne med epitelcellulært adhesjonsmolekyl (EpCAM)-positive karsinomer, som ikke er kvalifisert for ytterligere systemisk kreftbehandling.

Kilde: [Korjuny — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/korjuny-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005697; preparatomtale oppdatert 06/05/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-catumaxomab-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Immunterapi (bispesifikt T-celle-engasjerende antistoff) |
| Risiko for myelosuppresjon | Ikke oppgitt. Se preparatomtalen for advarsler og forsiktighetsregler |
| Emetogenisitetsklassifisering | Ikke oppgitt. Se preparatomtalen |
| Overvåkingspunkter | Blodstatus (CBC), lever- og nyrefunksjon, samt tegn på cytokinfrisettingssyndrom ved immuncelleaktivering |
| Håndteringsbeskyttelse | Se preparatomtalen og lokale retningslinjer for håndtering av kreftlegemidler |

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det ble registrert én farmakologisk oppføring, med CD3e (målprotein for catumaxomab). Dette beskriver målbinding, ikke en klinisk interaksjon, og ingen alvorlighetsgrad er angitt.
- **Immunrelaterte risikoer (vurdering)**: Immuncelleaktivering og cytokinfrisetting kan medføre risiko for netthinnen ved intraokulær bruk, og kan potensielt forverre benresorpsjon.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore (evidensnivå L5), uten kliniske studier, litteratur eller plausibel mekanistisk kobling. Sikkerhetsdata fra preparatomtale mangler.

<!-- review:begin no-lic-20261201s-catumaxomab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge med 1 gyldig markedsføringstillatelse (av 1), men sikkerhetsdata fra preparatomtale mangler.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-catumaxomab-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme (MOA)
- Prekliniske studier som kan underbygge en biologisk sammenheng med diabetisk retinopati
- Vurdering av intraokulær sikkerhet og administrasjonsvei
- Avklaring av tilgjengelighet og markedsstatus i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581) |
| 2026-12-01 | «markedsført med 1 av 1; sikkerhetsdata mangler» → sikkerhetsdata mangler | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «registrert som gyldig (1 av 1)» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Korjuny lagt inn som sitat | Avsnitt med kilder lagt til | [Korjuny — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/korjuny-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

