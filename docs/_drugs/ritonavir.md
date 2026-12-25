---
layout: default
title: Ritonavir
parent: Kun modellprediksjon (L5)
nav_order: 364
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "RITONAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Ritonavir: predikert ny indikasjon Feline acquired immunodeficiency syndrome (evidensnivå L5). Opprinnelig indikasjon: HIV Infections"
---

# Ritonavir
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

## Ritonavir: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## Oppsummering i én setning

Ritonavir er en HIV-proteasehemmer som også brukes som farmakokinetisk forsterker (CYP3A4-hemmer), og som opprinnelig er godkjent for behandling av HIV-infeksjon og COVID-19 (som del av Paxlovid).
TxGNN-modellen forutsier at legemidlet kan være effektivt mot **simian immunsviktvirus-infeksjon (SIV)**.
Støtten er begrenset til **11 publikasjoner** (hovedsakelig dyre- og in vitro-studier) og **ingen kliniske studier**, og dette er i praksis en gjentakelse av den eksisterende HIV-indikasjonen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | HIV Infections; COVID-19 virus infection |
| Predikert ny indikasjon | Feline acquired immunodeficiency syndrome |
| TxGNN-prediksjonsscore | 0.9992 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 5 av 5) |
| Antall godkjenninger | 5 (gyldige: 5) |
| Anbefalt beslutning | Hold |

Merk: Godkjenningsnumrene i dataene er EMA-numre (EMEA/H/C/...).

<!-- review:begin no-lic-20261124b-ritonavir-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Merk: Godkjenningsnumrene i dataene er EMA-numre (EMEA/H/C/...), og alle fem er kansellert.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ritonavir-1 -->

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ritonavir (uoffisiell oversettelse): «Ritonavir er et antiretroviralt legemiddel. […] Ritonavir er en peptidomimetisk hemmer av HIV-1-protease. Hemming av HIV-protease gjør enzymet ute av stand til å prosessere Gag-Pol-polyproteinforløperen, noe som fører til produksjon av ikke-infeksiøse, umodne HIV-partikler.» Engelsk originaltekst: "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), versjon av 2026-07-23; hentet 2026-11-19). Ut fra kjent informasjon er ritonavir en HIV-1-proteasehemmer og en CYP3A4-hemmer som brukes til farmakokinetisk forsterkning av andre legemidler. Effekten mot HIV er etablert, og mekanistisk kan den være overførbar til nært beslektede lentivirus.

SIV er et primat-lentivirus som er nært beslektet med HIV, og proteasen er følsom for enkelte HIV-1-proteasehemmere. Et in vitro-studie (PMID 12709355) viste at SIVmac239 ble hemmet av ritonavir med en EC50 på ca. 13 nM, mot ca. 25 nM for HIV-1. Det gir et direkte, om enn prekliniskt, holdepunkt for aktivitet.

Det er viktig å understreke at SIV er en dyremodell for HIV. Evidensen støtter derfor preklinisk relevans, ikke en ny terapeutisk indikasjon hos mennesker. Den høye TxGNN-scoren gjenspeiler sannsynligvis nærhet til HIV-relaterte noder i nettverket, ikke direkte evidens.

**Andre predikerte indikasjoner (lavere prioritet):**
- **Felin ervervet immunsviktsyndrom (FIV):** Mekanistisk plausibelt, men FIV-protease har annen substrat- og hemmerspesifisitet, og HIV-1-proteasehemmere har vanligvis redusert aktivitet. Ingen studier er funnet (evidensnivå L5).
- **Nevroutviklingsforstyrrelse med ataksisk gange, fraværende tale og redusert kortikal hvit substans:** Ingen plausibel mekanistisk kobling. Scoren er sannsynligvis kunstig oppblåst (evidensnivå L5).

---

## Evidens fra kliniske studier

Foreløpig er det ikke registrert noen relaterte kliniske studier.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | In vitro | Antimicrob Agents Chemother | SIVmac239 hemmet av indinavir, saquinavir og ritonavir (ritonavir EC50 ca. 13 nM mot 25 nM for HIV-1) |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro | Antivir Ther | Følsomhet hos HIV-2, SIV og SHIV for 16 godkjente anti-HIV-legemidler, med relevans for behandling og postekspositusprofylakse |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Dyrestudie (makak) | J Virol Methods | Oral HAART inkl. lopinavir/ritonavir hos SHIV-infiserte makaker, effekt på CD8-undergruppen |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Dyrestudie (makak) | PLoS Pathog | Sterkt intensivert ART ga langvarig viral suppresjon og begrenset viralt reservoar i SIV-modell |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Dyrestudie (makak) | J Virol | Rask viral nedgang hos SIV-infiserte makaker på firedobbel antiretroviral behandling |
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Dyrestudie (makak) | PLoS One | Kombinasjons-ART og HDAC-hemmeren SAHA hos SIV-infiserte rhesusaper |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | Oversikt/dyrestudie | mBio | Lentivirusinfeksjon vedvarer i hjernen til tross for effektiv ART |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Modellutvikling | Microbes Infect | Nytt SHIV med HIV-1-protease som verktøy for in vivo-testing av proteasehemmere |

Merk: De fleste dyrestudiene bruker kombinasjonsregimer, og ritonavirs egen bidrag er ikke isolert. Noen innhentede artikler er utenfor tema og er utelatt (PMID 11364629, 9875393, 12186895).

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000127 | Norvir | ritonavir | HIV Infections | Gyldig |
| EMEA/H/C/000368 | Kaletra | lopinavir; ritonavir | HIV Infections | Gyldig |
| EMEA/H/C/004025 | Lopinavir/Ritonavir Viatris (previously Ritonavir Mylan) | lopinavir; ritonavir | HIV Infections | Gyldig |
| EMEA/H/C/004549 | Ritonavir Viatris (previously Ritonavir Mylan) | ritonavir | HIV Infections | Gyldig |
| EMEA/H/C/005973 | Paxlovid | nirmatrelvir; ritonavir | COVID-19 virus infection | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261124b-ritonavir-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Alle fem godkjenninger har status kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ritonavir-2 -->

---

<!-- review:begin no-lsmpc-20261225-ritonavir-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Norvir (EMA-produktnummer EMEA/H/C/000127), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Ritonavir er indisert som en farmakokinetisk forsterker av samtidig administrerte proteasehemmere som del av antiretroviral kombinasjonsbehandling hos pasienter infisert med humant immunsviktvirus-1 (hiv-1) (voksne og barn fra 2 år og eldre) (se pkt. 4.2, 4.4, 5.1, 5.2).

Kilde: [Norvir — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/norvir-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000127; preparatomtale oppdatert 07/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ritonavir-1 -->

## Sikkerhetsvurderinger

Se preparatomtalen for sikkerhetsinformasjon. Data om advarsler og kontraindikasjoner fra preparatomtale er ikke tilgjengelige i de innsamlede dataene.

**Sykdommer med kontraindikasjonskobling i kunnskapsgrafen (PrimeKG, ikke preparattekst):**
- Hjerterytme og hjerte: langt QT-syndrom (inkl. familiært), torsades de pointes, plutselig hjertestans, ledningsforstyrrelser, atrioventrikulært blokk, kardiomyopati (inkl. hypertrofisk), iskemisk hjertesykdom/koronarsykdom, endomyokardfibrose
- Lever og galle: leversykdom, skrumplever, gallblæresykdom, hyperbilirubinemi (inkl. Gilberts syndrom), kronisk hepatitt B
- Stoffskifte: diabetes, hyperglykemi, diabetisk ketoacidose, hypertriglyseridemi, familiær kombinert hyperlipidemi, kaliummangel, urinsyregikt/hyperurikemi
- Annet: pankreatitt, hemofili

**Legemiddelinteraksjoner** (100 registrert; eksempler fra DDInter):
- **Alvorlige (Major):** loperamid, triamcinolon, budesonid
- **Moderate:** acarbose, hydrokortison, albiglutid, alogliptin, metformin, alosetron, bupropion, aprepitant, deksametason, lorkaserin, betametason, metronidazol, kanagliflozin, klorpropamid, klaritromycin

Interaksjonsmønsteret er forenlig med ritonavirs kraftige CYP3A4-hemming.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
SIV er en dyremodell for HIV, og den foreslåtte indikasjonen er i praksis en gjentakelse av den eksisterende HIV-indikasjonen, uten kliniske studier. Evidensen er preklinisk (L4), og sikkerhetsdata fra preparatomtalen mangler.

<!-- review:begin no-lic-20261124b-ritonavir-3 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Evidensen er preklinisk (L4), alle norske/europeiske godkjenninger er kansellert, og sikkerhetsdata fra preparatomtalen mangler.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ritonavir-3 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme fra DrugBank
- Avklaring av om en slik prediksjon har noen reell terapeutisk verdi utover den eksisterende HIV-indikasjonen (f.eks. som forskningsmodell)
- Avklaring av gjeldende regulatorisk status

<!-- review:begin no-lic-20261124b-ritonavir-4 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av årsaken til at alle godkjenninger er kansellert og av gjeldende regulatorisk status» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ritonavir-4 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-11-24 | Rettet: «Merk: Godkjenningsnumrene i dataene er EMA-numre (EMEA/H/C/...), og alle fem er kansellert.» → «Merk: Godkjenningsnumrene i dataene er EMA-numre (EMEA/H/C/...).» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Fjernet: «Alle fem godkjenninger har status kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Evidensen er preklinisk (L4), alle norske/europeiske godkjenninger er kansellert, og sikkerhetsdata fra preparatomtalen mangler.» → «Evidensen er preklinisk (L4), og sikkerhetsdata fra preparatomtalen mangler.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Avklaring av årsaken til at alle godkjenninger er kansellert og av gjeldende regulatorisk status» → «Avklaring av gjeldende regulatorisk status» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Norvir lagt inn som sitat | Avsnitt med kilder lagt til | [Norvir — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/norvir-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

