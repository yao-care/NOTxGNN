---
layout: default
title: Insulin Glargine
parent: Kun modellprediksjon (L5)
nav_order: 218
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Insulin Glargine: predikert ny indikasjon Autoimmun ooforitt (evidensnivå L5). Opprinnelig indikasjon: Diabetes mellitus"
monitor_inn: "INSULIN GLARGINE"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Insulin Glargine
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **10** stk.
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

## Insulin glargin: Fra diabetes mellitus til Autoimmun oofoitt
{: .text-alpha }

## Oppsummering i én setning

Insulin glargin er et langtidsvirkende insulinanalog som opprinnelig brukes til behandling av **diabetes mellitus** (inkludert type 2-diabetes).
TxGNN-modellen rangerer **autoimmun ooforitt** øverst (score 0,9988), men den mest troverdige kandidaten er **pankreasagenesi**, som er en forlengelse av den opprinnelige indikasjonen.
Ingen av de 10 prediksjonene har kliniske studier, og for pankreasagenesi finnes bare **4 indirekte publikasjoner**.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Diabetes mellitus |
| Predikert ny indikasjon (høyest rangert) | Autoimmun ooforitt |
| TxGNN-prediksjonsscore | 0,9988 |
| Evidensnivå | L5 (kun modellprediksjon) |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 6 av 6) |
| Antall godkjenninger | 6 (gyldige: 6) |
| Antall tillatelser | 6 (gyldige: 6) |
| Anbefalt beslutning | Hold (avvent) |

Merk: Blant alle prediksjonene er pankreasagenesi (score 0,9943, evidensnivå L4) den eneste med litteratur og vurderes som «forskningsspørsmål».

---

## Hvorfor er prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Insulin Glargine (uoffisiell oversettelse): «Den primære aktiviteten til insulin, inkludert insulin glargin-produkter, er regulering av glukosemetabolismen. Insulin og dets analoger senker blodglukose ved å stimulere perifert glukoseopptak, særlig i skjelettmuskulatur og fettvev, og ved å hemme glukoseproduksjonen i leveren.» Engelsk originaltekst: "The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810), versjon av 2026-10-15; hentet 2026-11-19). Basert på kjent informasjon er insulin glargin et basalinsulin-analog, og effekten ved diabetes mellitus er godt dokumentert.

**Autoimmun ooforitt (rangert først):** Sammenhengen er sannsynligvis et utslag av at tilstanden ofte opptrer sammen med autoimmune endokrinopatier, for eksempel polyglandulære syndromer med type 1-diabetes. Insulinerstatning behandler ikke autoimmunitet i eggstokkene. Prediksjonen gjenspeiler trolig samforekomst, ikke en terapeutisk effekt.

**Pankreasagenesi (best underbygget):** Tilstanden gir insulinmangel-diabetes, så eksogent insulin er fysiologisk hensiktsmessig som erstatningsbehandling. Dette er i praksis en utvidelse av den opprinnelige diabetesindikasjonen til en medfødt årsak til insulinmangel. Insulin løser imidlertid ikke eksokrin insuffisiens og andre behandlingsutfordringer.

**Øvrige prediksjoner:**
- *Tiaminresponsivt dysfunksjonssyndrom:* Diabetes er et trekk ved sykdommen (SLC19A2-defekt). Insulin kan lindre hyperglykemi symptomatisk, men tiamin er den sykdomsrettede behandlingen.
- *Klassisk stiff person-syndrom og fokalt stiff limb-syndrom:* Signalet skyldes trolig felles anti-GAD65-autoimmunitet og hyppig samforekomst med type 1-diabetes. Koblingen er assosiativ, ikke mekanistisk.
- *Opsismodysplasi:* INPPL1 (SHIP2) er en negativ regulator av insulin/PI3K-signalering. Dette er en spekulativ forbindelse på signalveinivå og støtter ikke en terapeutisk rolle for eksogent insulin.
- *Lipodystrofier (medikamentindusert lokalisert, sentrifugal, trykkindusert lipoatrofi, idiopatisk lokalisert):* Lokalisert lipodystrofi er en kjent bivirkning av injisert insulin, så assosiasjonen gjenspeiler trolig et bivirkningsforhold. Bruk til disse tilstandene støttes ikke og kan i prinsippet være uheldig.

---

## Kliniske studier

Det er foreløpig ikke registrert noen relevante kliniske studier for noen av de predikerte indikasjonene.

---

## Litteraturevidens

Evidensen gjelder pankreasagenesi (rangert som nr. 6). For de øvrige ni prediksjonene finnes ingen litteratur i de sammenstilte dataene.

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Oversikt | J Am Pharm Assoc | Gjennomgang av økende bruk av insulinbehandling ved type 2-diabetes og praktisk oppstart |
| [19322513](https://pubmed.ncbi.nlm.nih.gov/19322513/) | 2009 | Oversikt | Acta Diabetol | Sekundær diabetes ved endokrine sykdommer (f.eks. akromegali, Cushings syndrom) og betydningen av nye behandlinger |
| [25818213](https://pubmed.ncbi.nlm.nih.gov/25818213/) | 2015 | Kohort (veterinær) | J Vet Intern Med | Pankreasenzymer og ultralydfunn hos diabetiske katter uten klinisk relevant pankreatitt |
| [32871938](https://pubmed.ncbi.nlm.nih.gov/32871938/) | 2020 | Kasuistikk | Medicine | MODY5 behandlet med GLP-1-reseptoragonist (første rapporterte tilfelle) |

Ingen av publikasjonene er en kontrollert studie av insulin glargin ved pankreasagenesi.

---

## Markedsinformasjon for Norge

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261125-insulin_glargine-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Alle fem tillatelser er gyldige (5 av 5), og legemidlet er markedsført i Norge.» Rettet: ifølge EMAs data om sentrale EU-godkjenninger (2026-11-25) er også Ondibta (EMEA/H/C/006136) godkjent, så antallet fem stemmer ikke lenger. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Oppdatert 2026-12-01: faste antall og statuser for godkjenningene er fjernet; oppdatert status står i hurtigoversikten og i lisenstabellen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261125-insulin_glargine-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000284 | Lantus | insulin glargine | Diabetes Mellitus | Gyldig |
| EMEA/H/C/000309 | Toujeo (previously Optisulin) | insulin glargine | Diabetes Mellitus | Gyldig |
| EMEA/H/C/002835 | Abasaglar (previously Abasria) | insulin glargine | Diabetes Mellitus | Gyldig |
| EMEA/H/C/004243 | Suliqua | insulin glargine; lixisenatide | Diabetes Mellitus, Type 2 | Gyldig |
| EMEA/H/C/004280 | Semglee | insulin glargine | Diabetes Mellitus | Gyldig |
| EMEA/H/C/006136 | Ondibta | insulin glargine | Diabetes Mellitus | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-insulin_glargine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Abasaglar (previously Abasria) (EMA-produktnummer EMEA/H/C/002835), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling av diabetes mellitus hos voksne, ungdom og barn fra 2 år og eldre.

Kilde: [Abasaglar (previously Abasria) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/abasaglar-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002835; preparatomtale oppdatert 13/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-insulin_glargine-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner:** Totalt 100 interaksjoner er registrert. Blant de oppførte er de fleste av moderat alvorlighetsgrad, og noen få er milde. Eksempler:
- **Moderate:** fenylefrin, acebutolol, acetazolamid, formoterol, pseudoefedrin, doksycyklin, adrenalin, etinylestradiol, hydrokortison, albiglutid, salbutamol, etanol, hydroklortiazid, alogliptin, metformin, pioglitazon, østradiol, alpelisib
- **Milde:** hydrokortison (topikal), alklometason (topikal)

Mange av disse påvirker blodsukkerkontrollen (økt eller redusert insulinbehov), så tett glukoseovervåking er viktig ved samtidig bruk.

**Lipodystrofi:** Lokalisert lipodystrofi er en kjent bivirkning av injisert insulin, noe som er relevant for vurderingen av de lipodystrofirelaterte prediksjonene.

For øvrig sikkerhetsinformasjon, se preparatomtalen (pakningsvedlegget).

---

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
- Alle prediksjonene er på evidensnivå L5, bortsett fra pankreasagenesi (L4), og ingen har kliniske studier. Høye modellscorer ser i hovedsak ut til å gjenspeile samforekomst med diabetes eller autoimmunitet, eller et bivirkningsforhold (lipodystrofi), ikke en terapeutisk effekt.
- Pankreasagenesi bør følges opp som et forskningsspørsmål, siden insulinerstatning er fysiologisk hensiktsmessig. Det er i praksis en forlengelse av den eksisterende diabetesindikasjonen, ikke ekte reposisjonering.

<!-- review:begin no-lic-20261125-insulin_glargine-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Alle fem norske tillatelser er gyldige.» Rettet: ifølge EMAs data om sentrale EU-godkjenninger (2026-11-25) er også Ondibta (EMEA/H/C/006136) godkjent, så antallet fem stemmer ikke lenger. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Oppdatert 2026-12-01: faste antall og statuser for godkjenningene er fjernet; oppdatert status står i hurtigoversikten og i lisenstabellen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261125-insulin_glargine-2 -->

**For å komme videre trengs:**
- Preparatomtale med advarsler og kontraindikasjoner (kritisk datamangel som blokkerer sikkerhetsscreening)
- Data om virkningsmekanisme (f.eks. fra DrugBank)
- Kliniske data og kasuistikker som spesifikt gjelder insulin glargin ved pankreasagenesi
- Avklaring av gjeldende markedsstatus i Norge og tilgjengelige administrasjonsveier
- Vurdering av om de høyest rangerte prediksjonene (autoimmun ooforitt, stiff person-syndrom) kun reflekterer samforekomst med diabetes

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-12-01 | Rettet: «Alle fem tillatelser … (5 av 5)» → uten antall | Rettet (revidert 2026-12-01; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Rettet: «Alle fem norske tillatelser» → uten antall | Rettet (revidert 2026-12-01; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Abasaglar (previously Abasria) lagt inn som sitat | Avsnitt med kilder lagt til | [Abasaglar (previously Abasria) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/abasaglar-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

