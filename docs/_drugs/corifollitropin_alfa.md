---
layout: default
title: Corifollitropin Alfa
parent: Kun modellprediksjon (L5)
nav_order: 105
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Corifollitropin Alfa: predikert ny indikasjon Gastroduodenitt (evidensnivå L5). Opprinnelig indikasjon: Assistert reproduksjonsteknikk"
monitor_inn: "CORIFOLLITROPIN ALFA"
predicted_indications: ["gastroduodenitis", "migraine disorder", "peptic ulcer disease", "migraine with brainstem aura", "Raynaud disease", "pulmonary hypertension", "kyphoscoliotic heart disease"]
---

# Corifollitropin Alfa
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

## Corifollitropin alfa: Fra assistert reproduksjon til gastroduodenitt
{: .text-alpha }

## Oppsummering i én setning

Corifollitropin alfa er et langtidsvirkende rekombinant FSH-preparat (follikkelstimulerende hormon), opprinnelig brukt til assistert reproduksjon og ovulasjonsinduksjon.
TxGNN-modellen predikerer at legemidlet kan ha effekt på **gastroduodenitt** (høyest rangert av åtte prediksjoner), men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen.
Prediksjonen er kun modellbasert (evidensnivå L5).

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Assistert reproduksjonsteknikk; ovulasjonsinduksjon; undersøkelsesteknikker |
| Predikert ny indikasjon | Gastroduodenitt |
| TxGNN-prediksjonsscore | 0,9965 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Corifollitropin Alfa (uoffisiell oversettelse): «Follikkelstimulerende hormon-reseptoragonist». Engelsk originaltekst: "Follicle stimulating hormone receptor agonist" ([ChEMBL CHEMBL2108185 (corifollitropin alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108185), CC BY-SA 3.0; hentet 2026-11-19). Ut fra kjent informasjon er corifollitropin alfa en langtidsvirkende rekombinant FSH-agonist (FSH-beta-subenhet fusjonert med C-terminalt peptid fra hCG-beta) som virker på FSH-reseptorer i gonadene.

Det er ikke identifisert noen plausibel mekanistisk kobling mellom FSH-reseptoragonisme og betennelse i magesekk eller tolvfingertarm. Den høye TxGNN-scoren (0,9965) ser ut til å være en grafbasert prediksjon uten støttende biologisk begrunnelse.

De øvrige predikerte indikasjonene har heller ingen kliniske data:

| Rang | Predikert indikasjon | TxGNN-score | Vurdering |
|------|------|------|------|
| 2 | Migrene | 0,9963 | Kun indirekte, spekulativ kobling via kjønnshormonsvingninger |
| 3 | Magesår (peptisk ulcus) | 0,9961 | Ingen identifiserbar mekanisme |
| 4 | Migrene med hjernestammeaura | 0,9959 | Sannsynligvis score overført fra overordnet migrenenode |
| 5 | Raynauds sykdom | 0,9959 | Ingen kjent vaskulær virkning; trombolembolisk risiko taler mot nytte |
| 6 | Pulmonal hypertensjon | 0,9944 | Ingen direkte mekanisme; væskeforskyvning og tromboserisiko gir sikkerhetsbekymring |
| 7 | Kyfoskoliotisk hjertesykdom | 0,9936 | Ingen plausibel mekanisme |

---

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er for øyeblikket ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001106 | Elonva | corifollitropin alfa | Reproductive Techniques, Assisted; Ovulation Induction; Investigative Techniques | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-corifollitropin_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Elonva (EMA-produktnummer EMEA/H/C/001106), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Elonva er indisert for kontrollert ovarial stimulering \[Controlled Ovarian Stimulation (COS)\] i kombinasjon med en gonadotropinfrisettende hormon- (GnRH) antagonist for utvikling av multiple follikler hos kvinner som deltar i medisinsk assisterte fertilitetsteknikkprogrammer \[Assisted Reproductive Technology (ART) program\].
> Elonva er indisert for behandling av unge menn (14 år og eldre) med hypogonadotrop hypogonadisme, i kombinasjon med humant koriongonadotropin (hCG).

Kilde: [Elonva — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/elonva-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001106; preparatomtale oppdatert 04/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-corifollitropin_alfa-1 -->

## Sikkerhetsmomenter

- **Legemiddelinteraksjoner:** Ingen interaksjoner funnet i de innsamlede dataene.
- **Generelle sikkerhetshensyn (fra vurderingen av prediksjonene):** Ovarial stimulering kan gi væskeforskyvninger og tromboembolisk risiko, noe som er særlig relevant for Raynauds sykdom og pulmonal hypertensjon.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Alle åtte prediksjonene er rent modellbaserte (L5) uten kliniske studier, litteratur eller plausibel mekanistisk kobling. Den høye TxGNN-scoren alene er ikke tilstrekkelig grunnlag for å gå videre.

<!-- review:begin no-lic-20261106-corifollitropin_alfa-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Den eneste norske tillatelsen er trukket tilbake, og den høye TxGNN-scoren alene er ikke tilstrekkelig grunnlag for å gå videre.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-corifollitropin_alfa-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA) fra DrugBank
- Biologisk eller prekliniske holdepunkter for en kobling mellom FSH-reseptoragonisme og den predikerte sykdommen
- Vurdering av administrasjonsvei og forenlighet med den nye indikasjonen
- Avklaring av om legemidlet fortsatt er tilgjengelig i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «en eneste norske tillatelsen er trukket tilbake, og d» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL2108185 (corifollitropin alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108185) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Elonva lagt inn som sitat | Avsnitt med kilder lagt til | [Elonva — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/elonva-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

