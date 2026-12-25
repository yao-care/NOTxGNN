---
layout: default
title: Pembrolizumab
parent: Kun modellprediksjon (L5)
nav_order: 318
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pembrolizumab: predikert ny indikasjon Gingival fibromatose (evidensnivå L5). Opprinnelig indikasjon: Melanom"
monitor_inn: "PEMBROLIZUMAB"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **9** stk.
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

## Pembrolizumab: Fra melanom og andre kreftformer til gingival fibromatose
{: .text-alpha }

## Oppsummering i én setning

Pembrolizumab er et PD-1-hemmende antistoff (immunsjekkpunkthemmer) som opprinnelig brukes mot kreft, blant annet melanom, Hodgkin-lymfom, nyrecellekarsinom, ikke-småcellet lungekreft, urotelkarsinom, hode-halskreft og livmorkreft.
TxGNN-modellen forutsier at legemidlet kan være effektivt mot **gingival fibromatose** (tilvekst av tannkjøttvev), men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen.
Prediksjonen er derfor kun modellbasert og har svært svakt evidensgrunnlag.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Melanom; Hodgkin-lymfom; nyrecellekarsinom; ikke-småcellet lungekreft; urotelkarsinom; plateepitelkarsinom i hode og hals; urologiske neoplasmer; endometrieneoplasmer |
| Foreslått ny indikasjon | Gingival fibromatose |
| TxGNN-prediksjonsscore | 0.9940 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

<!-- review:begin no-lic-20261124b-pembrolizumab-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Antall tillatelser / 1 (kansellert)» Fjernet: raden gjentok antallet godkjenninger med status «kansellert», noe som ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); antall og status står i raden «Antall godkjenninger» og i lisenstabellen. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-pembrolizumab-1 -->

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pembrolizumab (uoffisiell oversettelse): «Binding av PD-1-ligandene, PD-L1 og PD-L2, til PD-1-reseptoren som finnes på T-celler, hemmer T-celleproliferasjon og cytokinproduksjon. Oppregulering av PD-1-ligander forekommer i enkelte tumorer, og signalering via denne signalveien kan bidra til hemming av aktiv T-cellemediert immunovervåking av tumorer. […] Pembrolizumab er et monoklonalt antistoff som binder seg til PD-1-reseptoren og blokkerer dens interaksjon med PD-L1 og PD-L2, og opphever dermed PD-1-signalveimediert hemming av immunresponsen, inkludert antitumor-immunresponsen.» Engelsk originaltekst: "Binding of the PD-1 ligands, PD-L1 and PD-L2, to the PD-1 receptor found on T cells, inhibits T cell proliferation and cytokine production. Upregulation of PD-1 ligands occurs in some tumors and signaling through this pathway can contribute to inhibition of active T-cell immune surveillance of tumors. […] Pembrolizumab is a monoclonal antibody that binds to the PD-1 receptor and blocks its interaction with PD-L1 and PD-L2, releasing PD-1 pathway-mediated inhibition of the immune response, including the anti-tumor immune response." ([DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287), versjon av 2026-10-16; hentet 2026-11-19). Pembrolizumab er kjent som et monoklonalt antistoff mot PD-1-reseptoren (PDCD1/CD279). Ved å blokkere PD-1 løsnes bremsen på T-cellene, slik at immunsystemet lettere angriper kreftceller.

Gingival fibromatose er en godartet, fibrotisk tilstand i tannkjøttet, ofte genetisk eller legemiddelutløst. Den har ingen opplagt kobling til PD-1-banen, og immunaktivering ventes ikke å være gunstig. Den høye prediksjonsscoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Lignende vurderinger gjelder for de andre topprangerte prediksjonene (blant annet inklusjonslegememyopati med Paget sykdom, godartede lungesvulster, ovarioleukodystrofi): ingen plausibel PD-1-mekanisme, og for enkelte kan immunaktivering være skadelig (for eksempel kan sjekkpunkthemmere gi immunrelatert myositt). Den eneste prediksjonen med reell klinisk nærhet er hilært lungekarsinom, som i praksis er en indikasjon innenfor ikke-småcellet lungekreft der pembrolizumab allerede er godkjent, og dermed en utvidelse av eksisterende bruk snarere enn ekte repurposing.

---

## Evidens fra kliniske studier

Det er for tiden ingen registrerte kliniske studier knyttet til gingival fibromatose.

---

## Litteraturevidens

Det er for tiden ingen relevant litteratur tilgjengelig for gingival fibromatose.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003820 | Keytruda | pembrolizumab | Melanoma; Hodgkin Disease; Carcinoma, Renal Cell; Carcinoma, Non-Small-Cell Lung; Carcinoma, Transitional Cel… | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-pembrolizumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Merk: Legemidlet er markedsført i Norge, og 1 av 1 tillatelser i datagrunnlaget er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-pembrolizumab-1 -->

---

<!-- review:begin no-lsmpc-20261225-pembrolizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Keytruda (EMA-produktnummer EMEA/H/C/003820), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Melanom
> KEYTRUDA som monoterapi er indisert til behandling av voksne og ungdom i alderen 12 år og eldre med avansert (inoperabelt eller metastatisk) melanom.

Kilde: [Keytruda — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/keytruda-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003820; preparatomtale oppdatert 17/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pembrolizumab-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Immunterapi (PD-1-hemmer, monoklonalt antistoff); ikke konvensjonelt cytotoksisk |
| Myelosuppresjonsrisiko | Lav; ikke et typisk myelosuppressivt legemiddel. Se pakningsvedlegget for detaljer |
| Emetogenisitet | Lav |
| Overvåkingspunkter | Blodtelling, lever- og nyrefunksjon, skjoldbruskkjertel- og binyrefunksjon (immunrelaterte bivirkninger) |
| Håndteringsbeskyttelse | Se pakningsvedleggets advarsler og forholdsregler |

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (13 registrert i datagrunnlaget):

- **Alvorlig (Major):** lenalidomid, pomalidomid, talidomid.
- **Moderat:** kortikosteroider, inkludert hydrokortison, triamcinolon, deksametason, betametason, budesonid, prednisolon, prednison, metylprednisolon og deflazakort. Kortikosteroider kan svekke effekten av immunterapi.
- Farmakologidata bekrefter at målet er PD-1 (PDCD1).

Annen sikkerhetsinformasjon: se pakningsvedlegget. Fra litteraturen er det kjent at sjekkpunkthemmere kan gi immunrelaterte bivirkninger (blant annet endokrinopatier, myositt, myokarditt og nevrologiske komplikasjoner).

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for gingival fibromatose bygger kun på modellscore (L5), uten kliniske studier eller litteratur og uten plausibel mekanisme. Risikoen ved systemisk immunterapi er ikke forsvarlig uten støttende evidens for en godartet tilstand.

**For å gå videre kreves:**
- Dokumentasjon av virkningsmekanisme (MOA) og en mekanistisk hypotese for PD-1-blokade ved gingival fibromatose
- Prekliniske data eller observasjonsdata som støtter effekt
- Gjennomgang av pakningsvedlegget (advarsler og kontraindikasjoner), som mangler i datagrunnlaget
- Avklaring av norsk markedsstatus
- Vurdering av om en annen prediksjon (for eksempel hilært lungekarsinom) er en mer realistisk kandidat, siden den ligger innenfor eksisterende godkjent bruk

<!-- review:begin no-lic-20261124b-pembrolizumab-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av norsk markedsstatus, siden den registrerte tillatelsen er kansellert» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-pembrolizumab-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287) |
| 2026-11-24 | Fjernet: «&#124; Antall tillatelser &#124; 1 (kansellert) &#124;» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Avklaring av norsk markedsstatus, siden den registrerte tillatelsen er kansellert» → «Avklaring av norsk markedsstatus» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Keytruda lagt inn som sitat | Avsnitt med kilder lagt til | [Keytruda — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/keytruda-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

