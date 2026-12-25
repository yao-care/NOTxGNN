---
layout: default
title: Fentanyl
parent: Kun modellprediksjon (L5)
nav_order: 174
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
last_modified_at: 2026-12-25
description: "Fentanyl: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (evidensnivå L5). Opprinnelig indikasjon: Smerte"
monitor_inn: "FENTANYL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Fentanyl
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **2** stk.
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

## Fentanyl: Fra smerte og kreft til nefrogent syndrom med uhensiktsmessig antidiurese
{: .text-alpha }

## Oppsummering

Fentanyl er en potent mu-opioidagonist som opprinnelig brukes til behandling av smerte, særlig kreftrelatert smerte.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD)**,
men **ingen kliniske studier** og **ingen publikasjoner** støtter denne retningen i dataene som er sammenstilt for denne rapporten.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Smerte; kreft |
| Predikert ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese |
| TxGNN-prediksjonsscore | 0.9946 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 3 av 3) |
| Antall godkjenninger | 3 (gyldige: 3) |
| Anbefalt beslutning | Hold |

Merk: Godkjenningene i dataene er europeiske sentrale godkjenninger (EMEA/H/C-nummer), og det er ikke dokumentert noen gyldig nasjonal godkjenning.

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Fentanyl (uoffisiell oversettelse): «Fentanylsitrat injeksjonsvæske er en opioidagonist, hvis viktigste virkninger av terapeutisk verdi er analgesi og sedasjon.» Engelsk originaltekst: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), versjon av 2026-10-23; hentet 2026-11-19). Fentanyl er kjent som en mu-opioidagonist, og effekten ved smerte, inkludert gjennombruddssmerte hos kreftpasienter, er veletablert.

NSIAD skyldes gain-of-function-mutasjoner i vasopressin V2-reseptoren (AVPR2), som gir vannretensjon uavhengig av vasopressin. Fentanyl har ingen kjent direkte virkning på V2-reseptoren eller nyrenes vannhåndtering. Opioider kan dessuten påvirke vasopressinfrisetting sentralt og gi SIADH-lignende effekter, noe som ville forverret snarere enn behandlet antidiurese.

Den høye TxGNN-scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Vurderingen er at det ikke finnes en klar mekanistisk kobling mellom fentanyls opprinnelige bruk og den predikerte indikasjonen.

### Alternativ prediksjon: Tourettes syndrom (rang 2)

Modellen predikerer også **Tourettes syndrom** (score 0,9905). Koblingen er svak og spekulativ: Det endogene opioidsystemet samspiller med dopaminerge baner i striatum, og noen få små studier har undersøkt andre opioidmodulatorer (f.eks. naltrekson, buprenorfin) mot tics. Dette er ikke evidens for fentanyl, som har høy misbruks- og avhengighetsrisiko, risiko for respirasjonsdepresjon og dårlig sikkerhetsprofil for en kronisk, ofte pediatrisk, nevroutviklingsrelatert tilstand. Heller ikke her er det identifisert kliniske studier eller litteratur.

---

## Evidens fra kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000833 | Effentora | fentanyl | Pain; Cancer | Gyldig |
| EMEA/H/C/000959 | Instanyl | Fentanyl citrate | Pain; Cancer | Gyldig |
| EMEA/H/C/001164 | PecFent | fentanyl | Pain; Cancer | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-fentanyl-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Effentora (EMA-produktnummer EMEA/H/C/000833), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Effentora er indisert til behandling av gjennombruddssmerter hos voksne med kreft, som allerede får vedlikeholdsbehandling med opioider for kroniske cancersmerter.
> Gjennombruddssmerte er en forbigående eksaserbasjon av smerte som oppstår på bakgrunn av vedvarende smerte som kontrolleres på annen måte.

Kilde: [Effentora — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/effentora-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000833; preparatomtale oppdatert 19/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-fentanyl-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (ikke preparatomtale):** TxGNN-kunnskapsgrafen (PrimeKG) knytter fentanyl til en rekke kontraindikasjonsrelasjoner, blant annet:
  - Hjerte- og sirkulasjon: hypertensjon, ortostatisk hypotensjon, postural ortostatisk takykardisyndrom, lavt blodtrykk, langt QT-syndrom (inkl. familiært) og torsades de pointes
  - Lunge: kols og astma (inkl. allergisk og intrinsikk astma)
  - Lever, nyre og mage-tarm: leversvikt, leversykdom, nyresykdom, pyoureter, pankreatitt, galleblæresykdom og inflammatorisk tarmsykdom
  - Nevrologi og psykiatri: multisystematrofi, sykdom i basalgangliene, fokal håndtrekk (dystoni), blefarospasme, angstlidelse, nevrotisk lidelse, dystymi og rusmiddelmisbruk/-avhengighet
  - Andre: kaliummangel og benign prostatahyperplasi
- **Legemiddelinteraksjoner:** 100 interaksjoner er registrert. Viktige eksempler med alvorlighetsgrad **Major**: alvimopan, aprepitant, bupropion, klaritromycin, klotrimazol, deksametason, deksfenfluramin, dolasetron, fenfluramin, granisetron og lorkaserin. Eksempler med **Moderat** alvorlighetsgrad: atropin, cimetidin, klidinium, dicyklomin, dronabinol, eluxadolin, glyserolfenylbutyrat, glykopyrronium og hyoscyamin.

Det er ikke innhentet informasjon om advarsler og kontraindikasjoner fra preparatomtalen. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på en modellscore (evidensnivå L5), uten kliniske studier, litteratur eller plausibel mekanistisk kobling.

<!-- review:begin no-lic-20261031-fentanyl-1 -->

> **Kontrollrettelse (2026-10-31)**: Opprinnelig sto det: «Prediksjonen bygger kun på en modellscore (evidensnivå L5), uten kliniske studier, litteratur eller plausibel mekanistisk kobling. Fentanyl har dessuten betydelige sikkerhetsrisikoer, mange interaksjoner, og kun avregistrerte godkjenninger i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-10-31). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261031-fentanyl-1 -->

**For å gå videre kreves følgende:**
- Innhente preparatomtale med advarsler og kontraindikasjoner (blokkerende datagap for sikkerhetsscreening)
- Innhente data om virkningsmekanisme (MOA) fra DrugBank
- Påvise en biologisk begrunnelse for effekt ved NSIAD (eller Tourettes syndrom), for eksempel gjennom prekliniske studier
- Vurdere om administrasjonsvei og formulering er forenlige med den nye indikasjonen
- Gjennomgå risiko–nytte, særlig knyttet til avhengighet, respirasjonsdepresjon og interaksjoner

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-10-31 | Fjernet: «Fentanyl har dessuten betydelige sikkerhetsrisikoer, mange interaksjoner, og kun avregistrerte godkjenninger i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Effentora lagt inn som sitat | Avsnitt med kilder lagt til | [Effentora — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/effentora-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

