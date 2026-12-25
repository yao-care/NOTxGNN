---
layout: default
title: Levodopa
parent: Kun modellprediksjon (L5)
nav_order: 243
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Levodopa: predikert ny indikasjon Rasmussens subakutte encefalitt (evidensnivå L5). Opprinnelig indikasjon: Parkinsons sykdom"
monitor_inn: "LEVODOPA"
predicted_indications: ["Rasmussen subacute encephalitis"]
---

# Levodopa
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **1** stk.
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

## Levodopa: Fra Parkinsons sykdom til Rasmussens subakutte encefalitt
{: .text-alpha }

## Oppsummering i én setning

Levodopa er en forløper for dopamin og brukes opprinnelig til behandling av Parkinsons sykdom. TxGNN-modellen forutsier at legemidlet kan ha effekt ved **Rasmussens subakutte encefalitt**, men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** i de samlede dataene som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Parkinsons sykdom |
| Predikert ny indikasjon | Rasmussens subakutte encefalitt |
| TxGNN-prediksjonsscore | 0,9906 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 6 av 6) |
| Antall godkjenninger | 6 (gyldige: 6) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Levodopa (uoffisiell oversettelse): «Levodopa, den metabolske forløperen til dopamin, krysser blod-hjerne-barrieren og omdannes antagelig til dopamin i hjernen. Dette antas å være mekanismen som gjør at levodopa lindrer symptomer på Parkinsons sykdom.» Engelsk originaltekst: "Levodopa, the metabolic precursor of dopamine, crosses the blood-brain barrier and presumably is converted to dopamine in the brain. This is thought to be the mechanism whereby levodopa relieves symptoms of Parkinson's disease." ([DailyMed: Inbrija (levodopa) prescribing information, Merz Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=077c0f39-a3a2-4b2b-a184-09131889dcfb), versjon av 2026-07-20; hentet 2026-11-19). Levodopa er kjent som en dopaminforløper, og effekten ved Parkinsons sykdom er godt dokumentert. Hvorvidt den kan overføres til Rasmussens encefalitt, er imidlertid uklart.

Rasmussens encefalitt er en sjelden, kronisk og vanligvis ensidig nevroinflammatorisk sykdom. Den er drevet av T-celle-mediert cytotoksisitet og er forbundet med vanskelig behandlbar fokal epilepsi og progressiv atrofi i en hjernehalvdel. En mulig kobling kan ligge i dopaminerg modulering av nevroinflammasjon eller motoriske symptomer, men dette er spekulativt og ikke støttet av noen studie eller publikasjon i dataene.

Levodopa er ikke kjent for å påvirke den underliggende immunpatologien eller anfallene. Dopaminerge midler kan dessuten i teorien senke anfallsterskelen hos enkelte pasienter. Dette må vurderes før en eventuell videre vurdering. Den høye modellscoren (0,9906) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens, og er ikke dokumentert klinisk nytte.

---

## Klinisk evidens

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er det ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

Dosageform er ikke oppgitt i dataene.

<!-- review:begin no-lic-20261106-levodopa-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Alle fire godkjenninger er registrert som opphevet. Dosageform er ikke oppgitt i dataene.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-levodopa-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000511 | Stalevo | levodopa; carbidopa; entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/002441 | Levodopa/Carbidopa/Entacapone Orion | levodopa; carbidopa; entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/002785 | Corbilta (previously Levodopa/Carbidopa/Entacapone Sandoz) | levodopa; carbidopa; entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/004786 | Inbrija | levodopa | Parkinson Disease | Gyldig |
| EMEA/H/C/006429 | Onerji | levodopa; carbidopa | Parkinson Disease | Gyldig |
| EMEA/H/C/006629 | Hopledo | carbidopa monohydrate; levodopa | Parkinson Disease | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-levodopa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Inbrija (EMA-produktnummer EMEA/H/C/004786), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Inbrija er indisert til periodisk behandling av episodiske motoriske svingninger (OFF-perioder) hos voksne pasienter med Parkinsons sykdom behandlet med levodopa/dopa-dekarboksylasehemmer.

Kilde: [Inbrija — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/inbrija-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004786; preparatomtale oppdatert 09/12/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-levodopa-1 -->

## Sikkerhetsvurderinger

Data om advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelige. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

**Kontraindikasjoner fra kunnskapsgrafen (PrimeKG, ikke fra preparattekst):** Følgende sykdommer er knyttet til levodopa som kontraindikasjoner i kunnskapsgrafen:
- **Nevrologiske/psykiske:** multisystematrofi, legemiddelindusert dyskinesi, epilepsi, angstlidelse, nevrotisk lidelse, dystymi, psykotisk lidelse, schizofreniform lidelse, schizoaffektiv lidelse, psykisk lidelse
- **Kardiovaskulære:** ortostatisk hypotensjon, posturalt ortostatisk takykardisyndrom (POTS), hjerteinfarkt, koronar trombose, plutselig hjertestans, hjerteledningssykdom
- **Mage-tarm/lever/galle:** magesår, ulcussykdom, lever- og galleblæresykdom, diaré
- **Øye:** åpenvinklet og trangvinklet glaukom
- **Metabolske/andre:** nyresykdom, pyoureter, diabetes mellitus, diabetisk ketoacidose, melanom, hemoglobinopati

Spesielt relevant for den predikerte indikasjonen er **epilepsi**, siden Rasmussens encefalitt kjennetegnes av vanskelig behandlbar fokal epilepsi.

**Legemiddelinteraksjoner:** Totalt 100 interaksjoner er funnet (DDInter). Et utvalg:
- **Moderat:** epinefrin, efedrin, bupropion, metronidazol, pyridoksin, metoklopramid, jern, samt antikolinergika (atropin, hyoscyamin, metskopolamin, glykopyrronium, klidinium, dicyklomin, mepenzolat)
- **Mindre:** antacida (aluminiumhydroksid, kalsiumkarbonat, magaldrat, magnesiumkarbonat, -hydroksid og -oksid)

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun modellbasert (L5) uten støtte fra kliniske studier eller litteratur. Mekanismen er spekulativ, og levodopa har potensielt uheldige egenskaper ved epilepsi, som er en sentral del av sykdomsbildet ved Rasmussens encefalitt.

<!-- review:begin no-lic-20261106-levodopa-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Mekanismen er spekulativ, og levodopa har potensielt uheldige egenskaper ved epilepsi, som er en sentral del av sykdomsbildet ved Rasmussens encefalitt. I tillegg er alle godkjenninger i Norge opphevet.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-levodopa-2 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Sikkerhetsinformasjon fra preparatomtalen (advarsler og kontraindikasjoner), som i dag er en blokkerende datamangel
- Litteratursøk og prekliniske data som kan belyse en mulig kobling mellom dopaminerg modulering og nevroinflammasjon ved Rasmussens encefalitt
- Vurdering av risiko for senket anfallsterskel hos pasienter med epilepsi
- Avklaring av tilgjengelige produkter og administrasjonsveier, siden ingen godkjenninger er aktive i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Alle fire godkjenninger er registrert som opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «I tillegg er alle godkjenninger i Norge opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Inbrija (levodopa) prescribing information, Merz Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=077c0f39-a3a2-4b2b-a184-09131889dcfb) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Inbrija lagt inn som sitat | Avsnitt med kilder lagt til | [Inbrija — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/inbrija-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

