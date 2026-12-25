---
layout: default
title: Pentosan Polysulfate
parent: Kun modellprediksjon (L5)
nav_order: 321
drugbank_id: DB00686
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Pentosan Polysulfate: predikert ny indikasjon Primær frigjøringsforstyrrelse i blodplater (evidensnivå L5). Opprinnelig indikasjon: Interstitiell cystitt"
monitor_inn: "Pentosan polysulfate"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease"]
---

# Pentosan Polysulfate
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

## Pentosanpolysulfat: Fra interstitiell cystitt til primær frigjøringsforstyrrelse i blodplater
{: .text-alpha }

## Oppsummering

Pentosanpolysulfat er et sulfatert polysakkarid som opprinnelig ble godkjent for behandling av **interstitiell cystitt**. TxGNN-modellen predikerer at legemidlet kan være effektivt ved **primær frigjøringsforstyrrelse i blodplater** (primary release disorder of platelets), men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen. Prediksjonen er ren modellbasert, og mekanistiske vurderinger tyder på at effekten kan være motsatt av ønsket.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Interstitiell cystitt |
| Predikert ny indikasjon | Primær frigjøringsforstyrrelse i blodplater |
| TxGNN-prediksjonsscore | 0,9971 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Clinical Pharmacology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pentosan Polysulfate (uoffisiell oversettelse): «Virkningsmekanismen til pentosanpolysulfatnatrium ved interstitiell cystitt er ikke kjent.» Engelsk originaltekst: "The mechanism of action of pentosan polysulfate sodium in interstitial cystitis is not known." ([DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593), versjon av 2024-09-18; hentet 2026-11-19). Basert på kjent informasjon er pentosanpolysulfat et sulfatert polysakkarid med svak heparinlignende antikoagulerende og antitrombotisk aktivitet. Effekten ved interstitiell cystitt er knyttet til en annen virkning (beskyttelse av blæreslimhinnen), og denne har ingen åpenbar sammenheng med blodplatefunksjon.

En frigjøringsforstyrrelse i blodplater er en blødningsforstyrrelse. Et middel med antikoagulerende egenskaper ville teoretisk forventes å forverre blødningstendensen, ikke behandle den. Den høye TxGNN-scoren (0,9971) er en beregnet prediksjon uten klinisk støtte, og effektretningen er trolig motsatt av terapeutisk nytte.

To andre prediksjoner med lignende mønster er også identifisert:

| Rang | Predikert sykdom | TxGNN-score | Vurdering |
|------|------|------|------|
| 2 | Glanzmanns trombasteni | 0,9965 | Skyldes mangel på eller dysfunksjon av integrin αIIbβ3 (GPIIb/IIIa). Pentosanpolysulfat har ingen kjent mekanisme som gjenoppretter reseptoren, og den antikoagulerende effekten kan forverre blødning. Sikkerhetsbekymring snarere enn terapeutisk rasjonale. |
| 3 | Pseudo-von Willebrands sykdom | 0,9962 | Skyldes økt GPIbα-binding til von Willebrand-faktor. Teoretisk kan et polyanionisk stoff interagere med von Willebrand-faktor eller blodplateproteiner, men det finnes ingen evidens for korrigerende effekt, og blødningsrisikoen er økt. |

Alle tre har evidensnivå L5 og anbefalingen Hold.

---

## Klinisk studieevidens

Foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004246 | Elmiron | pentosan polysulfate sodium | Cystitis, Interstitial | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-pentosan_polysulfate-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-pentosan_polysulfate-1 -->

---

<!-- review:begin no-lsmpc-20261225-pentosan_polysulfate-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Elmiron (EMA-produktnummer EMEA/H/C/004246), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> elmiron er indisert til behandling av smertefullt blæresyndrom hos voksne, kjennetegnet av enten glomerulasjoner eller Hunners sår i urinblæren, moderate til sterke smerter, imperiøs vannlating og økt vannlatingshyppighet (se pkt. 4.4).

Kilde: [Elmiron — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/elmiron-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004246; preparatomtale oppdatert 04/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pentosan_polysulfate-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf (ikke fra preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter legemidlet til kontraindikasjon ved leversykdom, gallblæresykdom, trombocytopeni, blodkoagulasjonssykdom, hemofili og heparinindusert trombocytopeni. Flere av disse overlapper direkte med de predikerte blødnings- og blodplateforstyrrelsene.
- **Legemiddelinteraksjoner:** Totalt 58 interaksjoner er registrert. De viktigste, alle av moderat alvorlighetsgrad, er med acetylsalisylsyre, warfarin, apixaban, edoksaban, betriksaban, klopidogrel, cilostazol, dipyridamol, abciksimab, alteplase, bivalirudin, kangrelor, dalteparin, defibrotid, kaplacizumab, antitrombin III, anistreplase, ibritumomab tiuxetan og tositumomab. Mønsteret er additiv blødningsrisiko sammen med antikoagulantia, platehemmere og trombolytika.

Informasjon fra preparatomtale (advarsler og kontraindikasjoner) mangler i de innsamlede dataene og må innhentes.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene bygger kun på en grafmodell uten kliniske studier eller litteratur. Legemidlets antikoagulerende egenskaper og kontraindikasjoner ved blødnings- og blodplatesykdommer taler mot terapeutisk nytte.

<!-- review:begin no-lic-20261106-pentosan_polysulfate-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Legemidlets antikoagulerende egenskaper og kontraindikasjoner ved blødnings- og blodplatesykdommer taler mot terapeutisk nytte, og godkjenningen i Norge er avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pentosan_polysulfate-1 -->

**For å gå videre kreves følgende:**
- Sikkerhetsinformasjon fra preparatomtale (advarsler og kontraindikasjoner), som er en blokkerende datamangel
- Data om virkningsmekanisme (f.eks. fra DrugBank)
- Prekliniske eller mekanistiske data som viser en eventuell gunstig effekt på blodplatefunksjon
- Vurdering av om retningen på effekten er forenlig med behandling, gitt økt blødningsrisiko
- Avklaring av doseform og administrasjonsvei for den nye indikasjonen

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «og godkjenningen i Norge er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Elmiron lagt inn som sitat | Avsnitt med kilder lagt til | [Elmiron — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/elmiron-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

