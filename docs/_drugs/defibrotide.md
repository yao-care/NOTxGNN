---
layout: default
title: Defibrotide
parent: Kun modellprediksjon (L5)
nav_order: 120
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Defibrotide: predikert ny indikasjon Pseudo-von Willebrands sykdom (evidensnivå L5). Opprinnelig indikasjon: Hepatisk veno-okklusiv sykdom"
monitor_inn: "DEFIBROTIDE"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "thrombotic thrombocytopenic purpura", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "congenital factor V deficiency", "fetal and neonatal alloimmune thrombocytopenia", "thrombocytopenic purpura"]
---

# Defibrotide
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

## Defibrotid: Fra hepatisk veno-okklusiv sykdom til pseudo-von Willebrands sykdom
{: .text-alpha }

## Oppsummering i én setning

Defibrotid er et legemiddel som opprinnelig brukes til behandling av hepatisk veno-okklusiv sykdom.
TxGNN-modellen forutsier at det kan ha effekt ved **pseudo-von Willebrands sykdom**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne spesifikke prediksjonen.
Den mest rimelige alternative retningen i de innsamlede dataene er trombotisk trombocytopenisk purpura (TTP) og transplantasjonsassosiert trombotisk mikroangiopati, som har **8 publikasjoner** (hovedsakelig kasuistikker, oversikter og én in vitro-studie).

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hepatisk veno-okklusiv sykdom |
| Foreslått ny indikasjon | Pseudo-von Willebrands sykdom |
| TxGNN-prediksjonsscore | 0,9991 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Defibrotide (uoffisiell oversettelse): «Virkningsmekanismen til defibrotidnatrium er ikke fullstendig klarlagt. In vitro forsterker defibrotidnatrium plasmins enzymatiske aktivitet for hydrolyse av fibrinkoagler. Studier som evaluerte de farmakologiske effektene av defibrotidnatrium på endotelceller (EC-er) ble hovedsakelig utført i den humane mikrovaskulære endotelcellelinjen.» Engelsk originaltekst: "The mechanism of action of defibrotide sodium has not been fully elucidated. In vitro, defibrotide sodium enhances the enzymatic activity of plasmin to hydrolyze fibrin clots. Studies evaluating the pharmacological effects of defibrotide sodium on endothelial cells (ECs) were conducted primarily in the human microvascular endothelial cell line." ([DailyMed: Defitelio (defibrotide sodium) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c3db989-d7ad-41ed-9ebf-698dcf6c24ec), versjon av 2025-07-01; hentet 2026-11-19). Basert på kjent informasjon er defibrotid en antitrombotisk og profibrinolytisk oligonukleotidblanding med beskyttende effekt på endotelceller. Den er godkjent mot hepatisk veno-okklusiv sykdom, et endotelskadesyndrom etter stamcelletransplantasjon.

Pseudo-von Willebrands sykdom er en blødningslidelse hos blodplatene, forårsaket av «gain-of-function» i GP1BA. Et antitrombotisk middel er mekanistisk lite egnet og kan forverre blødningsrisikoen. Prediksjonen er derfor ikke støttet av noen plausibel mekanistisk begrunnelse, til tross for den svært høye modellscoren.

Det samme gjelder de fleste andre prediksjonene i listen (primær frigjøringsdefekt i blodplater, Glanzmanns trombasteni, Scotts syndrom, kollagenreseptordefekt, konstitusjonell trombocytopeni, medfødt faktor V-mangel og føtal/neonatal alloimmun trombocytopeni). Alle er blødningslidelser uten kliniske data, og defibrotid kan potensielt gjøre dem verre.

**Unntaket** er trombotisk trombocytopenisk purpura (TTP) og den bredere kategorien trombocytopenisk purpura. Her er det biologisk plausibelt at defibrotid kan hjelpe, fordi det beskytter endotelet, reduserer endotelaktivering og fremmer fibrinolyse. Den sterkeste relevansen gjelder transplantasjonsassosiert trombotisk mikroangiopati (TA-TMA), ikke klassisk ADAMTS13-mangel-TTP, der det finnes etablert behandling (plasmautskifting, caplacizumab, rituximab).

---

## Kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Pseudo-von Willebrands sykdom har ingen tilgjengelig litteratur. Tabellen nedenfor viser litteraturen for den mest støttede alternative prediksjonen, TTP (rangert 4, score 0,9971). Den samme litteraturen gjelder også den bredere kategorien trombocytopenisk purpura og utgjør dermed ikke uavhengig evidens.

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [11960280](https://pubmed.ncbi.nlm.nih.gov/11960280/) | 2002 | Kasusserie | Bone Marrow Transplant | Defibrotid som lovende behandling av TTP hos pasienter som gjennomgår benmargstransplantasjon |
| [10775024](https://pubmed.ncbi.nlm.nih.gov/10775024/) | 2000 | Kasuistikk/kasusserie | Clin Appl Thromb Hemost | Defibrotid ved residiverende TTP, en tilstand der gjentatte tilbakefall er en utfordring |
| [19228075](https://pubmed.ncbi.nlm.nih.gov/19228075/) | 2009 | Oversikt | Drugs | Diagnostikk og behandling av trombotisk mikroangiopati ved stamcelletransplantasjon; mortalitet 60–90 % til tross for behandling |
| [17603513](https://pubmed.ncbi.nlm.nih.gov/17603513/) | 2007 | Oversikt | Bone Marrow Transplant | Diagnostikk og behandling av transplantasjonsassosiert TMA; manglende konsensusdefinisjon |
| [30305540](https://pubmed.ncbi.nlm.nih.gov/30305540/) | 2018 | Oversikt | Rinsho Ketsueki | Håndtering av transplantasjonsassosiert TMA, med vekt på endotelskade som patogenese |
| [37001283](https://pubmed.ncbi.nlm.nih.gov/37001283/) | 2023 | In vitro-studie | Thromb Res | Defibrotid reduserte endotelcelleskade forårsaket av plasma fra pasienter med COVID-19 og relaterte vaskulopatier |
| [3754836](https://pubmed.ncbi.nlm.nih.gov/3754836/) | 1986 | Kasusserie/klinisk studie | Haemostasis | Effekter av defibrotid ved akutt nyresvikt som skyldes trombotisk mikroangiopati |
| [7896218](https://pubmed.ncbi.nlm.nih.gov/7896218/) | 1994 | Kasuistikk | Haematologica | TTP som oppsto etter defibrotidbehandling (sikkerhetssignal) |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002393 | Defitelio | defibrotide | Hepatic Veno-Occlusive Disease | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-defibrotide-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Defitelio (EMA-produktnummer EMEA/H/C/002393), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Defitelio er indisert for behandling av alvorlig venookklusiv leversykdom (VOD), også kjent som sinusoidalt obstruksjonssyndrom (SOS) i forbindelse med behandling med hematopoetisk stamcelletransplantasjon (HSCT).
> Defitelio er indisert til voksne og ungdom, samt barn og spedbarn over 1 måneds alder.

Kilde: [Defitelio — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/defitelio-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002393; preparatomtale oppdatert 20/12/2023; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-defibrotide-1 -->

## Sikkerhetsvurderinger

Data om advarsler og kontraindikasjoner er ikke tilgjengelige. Se preparatomtalen (pakningsvedlegget) for sikkerhetsinformasjon.

**Legemiddelinteraksjoner** (100 interaksjoner funnet; et utvalg vises):
- **Alvorlige (Major):** acetylsalisylsyre, deferasirox, ibritumomab tiuxetan, tositumomab (inkl. I-131), abciximab, acalabrutinib, fondaparinuks, alteplase, anagrelid
- **Moderate:** deksfenfluramin, fenfluramin, sibutramin, ketorolak (inkl. oftalmisk), ibuprofen, fluvoksamin, diklofenak (topisk), celecoxib, omega-3-fettsyrer

De fleste alvorlige interaksjonene gjelder legemidler som påvirker blodplater eller koagulasjon, og dette gir økt blødningsrisiko.

**Andre sikkerhetssignaler:** Én kasuistikk (PMID 7896218) beskriver TTP etter defibrotidbehandling. For blødningslidelsene i prediksjonslisten kan defibrotids antitrombotiske profil forverre blødningsrisikoen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen om pseudo-von Willebrands sykdom bygger kun på modellscore (L5), uten kliniske studier eller litteratur, og mekanismen tyder på mulig skade. Den eneste retningen med noe støtte er TTP/transplantasjonsassosiert TMA (L4, kun kasuistikker, oversikter og in vitro-data), som egner seg som et forskningsspørsmål, ikke som grunnlag for klinisk bruk.

<!-- review:begin no-lic-20261106-defibrotide-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Preparatet er dessuten avregistrert i Norge. Den eneste retningen med noe støtte er TTP/transplantasjonsassosiert TMA (L4, kun kasuistikker, oversikter og in vitro-data), som egner seg som et forskningsspørsmål, ikke som grunnlag for klinisk bruk.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-defibrotide-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (kritisk datamangel, hindrer sikkerhetsscreening)
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- For TA-TMA/TTP: prospektive kliniske studier eller RCT-er, og en sikkerhetsvurdering i lys av TTP-rapporten etter defibrotid
- Avklaring av regulatorisk status i Norge

<!-- review:begin no-lic-20261106-defibrotide-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status i Norge, siden den eneste godkjenningen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-defibrotide-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Preparatet er dessuten avregistrert i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden den eneste godkjenningen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Defitelio (defibrotide sodium) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c3db989-d7ad-41ed-9ebf-698dcf6c24ec) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Defitelio lagt inn som sitat | Avsnitt med kilder lagt til | [Defitelio — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/defitelio-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

