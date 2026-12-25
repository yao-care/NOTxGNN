---
layout: default
title: Nepafenac
parent: Høy evidens (L1-L2)
nav_order: 280
evidence_level: L1
indication_count: 10
last_modified_at: 2026-12-25
description: "Nepafenac: predikert ny indikasjon Øyesykdom (eye disease) (evidensnivå L1). Opprinnelig indikasjon: Postoperativ smerte"
monitor_inn: "NEPAFENAC"
predicted_indications: ["eye disease", "optic papillitis", "hypotrichosis simplex of the scalp", "seborrheic keratosis", "von Hippel anomaly", "congenital hypotrichosis milia", "mcpherson robertson cammarano syndrome", "lagophthalmos", "vulvar inverted follicular keratosis", "vitreous detachment"]
---

# Nepafenac
{: .fs-9 }

Evidensnivå: **L1** | Predikerte indikasjoner: **10** stk.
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

## Nepafenac: Fra postoperativ smerte ved øyekirurgi til øyesykdom
{: .text-alpha }

## Oppsummering i én setning

Nepafenac er et NSAID-legemiddel i form av øyedråper, opprinnelig brukt mot smerte og betennelse etter øyekirurgi.
TxGNN-modellen forutsier at det kan være effektivt ved **øyesykdom (eye disease)**, med særlig fokus på netthinnetilstander som makulaødem.
Foreløpig støttes denne retningen av **40 kliniske studier** og **20 publikasjoner** i de samlede dataene. Det meste av evidensen gjelder imidlertid den opprinnelige bruken, ikke en ny indikasjon.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Postoperativ smerte; oftalmologiske kirurgiske inngrep |
| Predikert ny indikasjon | Øyesykdom (eye disease) |
| TxGNN-prediksjonsscore | 0,9985 |
| Evidensnivå | L1 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Proceed with Guardrails (fortsett med forbehold) |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Nepafenac (uoffisiell oversettelse): «Etter topikal okulær dosering penetrerer nepafenak hornhinnen og omdannes av hydrolaser i øyevevet til amfenak, et NSAID. Nepafenak og amfenak antas å hemme virkningen av prostaglandin H-syntase (cyklooksygenase), et enzym som er nødvendig for prostaglandinproduksjon.» Engelsk originaltekst: "After topical ocular dosing, nepafenac penetrates the cornea and is converted by ocular tissue hydrolases to amfenac, a NSAID. Nepafenac and amfenac are thought to inhibit the action of prostaglandin H synthase (cyclooxygenase), an enzyme required for prostaglandin production." ([DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547), versjon av 2026-04-01; hentet 2026-11-19). Ut fra kjent informasjon er nepafenac et prodrug som omdannes av hydrolaser i øyevev til amfenac, en hemmer av COX-1 og COX-2. Dette gir redusert prostaglandinsyntese, som igjen demper betennelse, smerte og sammenbrudd i blod-netthinne-barrieren.

Mekanismen stemmer godt med den godkjente bruken ved betennelse og smerte etter operasjon. Den passer også med studert bruk ved cystoid makulaødem og netthinnetilstander. Fordeling av amfenac til bakre øyesegment er støttet av publikasjonen PMID 26474497.

Det er viktig å merke seg at «øyesykdom» er en bred kategori. Den sterkeste evidensen gjelder betennelse, smerte og forebygging av makulaødem etter kataraktkirurgi, altså i stor grad den opprinnelige indikasjonen og ikke en reell ny bruk. Utvidelsen til netthinneindikasjoner (kirurgi for epiretinal membran, diabetisk makulaødem, sentral serøs korioretinopati) er et smalere og mer reelt signal for ny bruk.

### Andre predikerte indikasjoner

| Predikert indikasjon | Score | Evidensnivå | Vurdering |
|------|------|------|------|
| Optikuspapillitt | 0,9984 | L5 | Hold. Kun dyremodell (kanin) for netthinneødem; ingen direkte evidens ved optisk nevritt |
| Vitreøs løsning | 0,9981 | L5 | Forskningsspørsmål. Indirekte evidens fra studie ved retinal løsning |
| Hypotrikose simplex i hodebunnen | 0,9984 | L5 | Hold. Ingen identifiserbar mekanistisk kobling |
| Seboreisk keratose | 0,9983 | L5 | Hold. Ingen støtte i studier eller litteratur |
| Von Hippel-anomali | 0,9982 | L5 | Hold. Kun beregningsmessig prediksjon |
| Medfødt hypotrikose med milia | 0,9982 | L5 | Hold. Ingen plausibel kobling |
| McPherson-Robertson-Cammarano-syndrom | 0,9982 | L5 | Hold. Kun prediksjon |
| Lagoftalmus | 0,9981 | L5 | Hold. Risiko for hornhinnesmelting ved NSAID |
| Vulvar invertert follikulær keratose | 0,9981 | L5 | Hold. Ingen evidens |

---

## Evidens fra kliniske studier

Under vises et utvalg av de mest relevante studiene for hovedprediksjonen (øyesykdom). Totalt 40 studier er identifisert.

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT01872611](https://clinicaltrials.gov/study/NCT01872611) | Fase 3 | Fullført | 819 | Nepafenac 0,3 % mot vehikkel hos diabetikere etter kataraktkirurgi |
| [NCT01853072](https://clinicaltrials.gov/study/NCT01853072) | Fase 3 | Fullført | 881 | Samme design som over; bedre kliniske utfall hos diabetikere etter kataraktkirurgi |
| [NCT00939276](https://clinicaltrials.gov/study/NCT00939276) | Fase 3 | Avsluttet tidlig | 175 | Nevanac ved makulaødem etter kataraktkirurgi hos pasienter med diabetisk retinopati |
| [NCT00780780](https://clinicaltrials.gov/study/NCT00780780) | Fase 3 | Fullført | 40 | Triamcinolon kombinert med nepafenac mot intravitreal triamcinolon ved diabetisk makulaødem |
| [NCT00782717](https://clinicaltrials.gov/study/NCT00782717) | Fase 2 | Fullført | 263 | Nevanac 0,1 % mot vehikkel for å redusere makulaødem etter kataraktkirurgi ved diabetisk retinopati |
| [NCT01331005](https://clinicaltrials.gov/study/NCT01331005) | Fase 2 | Fullført | 125 | Topikale NSAID mot placebo ved diabetisk makulaødem utenfor sentrum |
| [NCT00900887](https://clinicaltrials.gov/study/NCT00900887) | Fase 2 | Fullført | 84 | Topikal antiinflammatorisk behandling (nepafenac eller ketorolak) for sentral netthinnetykkelse ved diabetisk makulaødem |
| [NCT00818844](https://clinicaltrials.gov/study/NCT00818844) | Fase 4 | Fullført | 40 | Nepafenac for å redusere makulavolum etter kirurgi for epiretinal membran |
| [NCT07736690](https://clinicaltrials.gov/study/NCT07736690) | Fase 4 | Fullført | 60 | Perioperativ nepafenac og tidlig anatomisk og funksjonell bedring etter kirurgi for epiretinal membran |
| [NCT07162818](https://clinicaltrials.gov/study/NCT07162818) | Fase 4 | Fullført | 61 | Effekt av nepafenac på inflammatoriske biomarkører i glasslegemet ved retinal løsning og proliferativ vitreoretinopati |

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [39095467](https://pubmed.ncbi.nlm.nih.gov/39095467/) | 2024 | Systematisk oversikt med nettverksmetaanalyse | Eye | Sammenligning av topikale NSAID for makulaødem og synsutfall etter fakoemulsifisering |
| [41039316](https://pubmed.ncbi.nlm.nih.gov/41039316/) | 2025 | Nettverksmetaanalyse/sammenlignende | BMC Ophthalmology | Smertestillende effekt av 7 topikale NSAID ved smerte etter panretinal fotokoagulasjon |
| [34120417](https://pubmed.ncbi.nlm.nih.gov/34120417/) | 2021 | RCT | Korean J Ophthalmol | Nepafenac 0,1 % mot prednisolon 1 % for kontroll av betennelse etter mikroinsisjonell kataraktkirurgi |
| [32672612](https://pubmed.ncbi.nlm.nih.gov/32672612/) | 2020 | RCT | Ophthalmology Glaucoma | Nepafenac mot prednisolonacetat etter laser-iridotomi |
| [25686158](https://pubmed.ncbi.nlm.nih.gov/25686158/) | 2015 | Cochrane-oversikt | Cochrane Database Syst Rev | Topikale NSAID ved diabetisk cystoid makulaødem |
| [34210237](https://pubmed.ncbi.nlm.nih.gov/34210237/) | 2022 | Oversikt | Clin Exp Optom | Nepafenac ved kataraktkirurgi: høy øyepenetrasjon og lav bivirkningsprofil |
| [26502088](https://pubmed.ncbi.nlm.nih.gov/26502088/) | 2016 | Oversikt | Dev Ophthalmol | NSAID ved netthinnesykdommer |
| [26474497](https://pubmed.ncbi.nlm.nih.gov/26474497/) | 2016 | Prekliniske farmakokinetikkdata | Exp Eye Res | Fordeling av nepafenac og amfenac til bakre øyesegment |
| [17259381](https://pubmed.ncbi.nlm.nih.gov/17259381/) | 2007 | Preklinisk (rotte) | Diabetes | Topikal nepafenac hemmet diabetesindusert netthinnemikrovaskulær sykdom |
| [17964407](https://pubmed.ncbi.nlm.nih.gov/17964407/) | 2007 | Kasuistikk | J Cataract Refract Surg | Nepafenac-assosiert hornhinnesmelting hos pasient med graft-versus-host-sykdom |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000818 | Nevanac | nepafenac | Pain, Postoperative; Ophthalmologic Surgical Procedures | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-nepafenac-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Nevanac (EMA-produktnummer EMEA/H/C/000818), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> NEVANAC 1 mg/ml er indisert til voksne til:
> - Forebygging og behandling av postoperativ smerte og betennelse assosiert med kataraktkirurgi
> - Reduksjon av risikoen for postoperativ makulaødem relatert til kataraktkirurgi hos pasienter med diabetes (se pkt. 5.1).

Kilde: [Nevanac — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/nevanac-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000818; preparatomtale oppdatert 23/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-nepafenac-1 -->

## Sikkerhetsvurderinger

Pakningsvedlegget er ikke tilgjengelig i de samlede dataene. Se pakningsvedlegget for fullstendig sikkerhetsinformasjon.

Følgende er likevel verdt å merke seg:

- **Mulige kontraindikasjoner (fra kunnskapsgraf, ikke fra preparatomtale)**: revmatoid artritt, diabetes mellitus, diabetisk ketoacidose, blodkoagulasjonssykdom, keratitt, keratokonjunktivitt, tørre øyne (tørrøyesyndrom), xeroftalmi og hornhinnesår. Disse er avledet fra TxGNN-kunnskapsgrafen (PrimeKG) og må verifiseres mot offisiell preparatomtale.
- **Hornhinnerisiko**: Litteraturen beskriver hornhinnesmelting (corneal melt) ved bruk av nepafenac hos pasienter med fra før skadet hornhinne (PMID 17964407).
- **Legemiddelinteraksjoner**: Ingen interaksjonsdata ble funnet.

---

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (fortsett med forbehold)**

**Begrunnelse:**
Flere fase 3-studier med store utvalg (blant annet NCT01872611 og NCT01853072) støtter nepafenac ved postoperativ betennelse og forebygging av makulaødem. Evidensen gjelder imidlertid i hovedsak den opprinnelige indikasjonen. Den reelle nye bruken (netthinneindikasjoner) har kun mindre studier. De øvrige predikerte indikasjonene har svak eller ingen støtte og bør holdes tilbake.

**For å gå videre kreves følgende:**
- Hente og analysere pakningsvedlegget for advarsler og kontraindikasjoner (kritisk datamangel som i dag blokkerer sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme fra DrugBank
- Avklare regulatorisk status og tilgjengelighet i Norge
- Større, kontrollerte studier som spesifikt tester netthinneindikasjoner (epiretinal membran, diabetisk makulaødem, sentral serøs korioretinopati)
- Plan for sikkerhetsovervåking hos pasienter med hornhinneskade, tørre øyne og diabetes

<!-- review:begin no-lic-20261106-nepafenac-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklare regulatorisk status og tilgjengelighet i Norge, siden den eneste tillatelsen er trukket tilbake» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-nepafenac-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden den eneste tillatelsen er trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Nevanac lagt inn som sitat | Avsnitt med kilder lagt til | [Nevanac — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/nevanac-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

