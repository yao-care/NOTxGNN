---
layout: default
title: Linaclotide
parent: Kun modellprediksjon (L5)
nav_order: 246
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Linaclotide: predikert ny indikasjon Cauda equina-syndrom (evidensnivå L5). Opprinnelig indikasjon: Irritabelt tarmsyndrom"
monitor_inn: "LINACLOTIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "insomnia (disease)"]
---

# Linaclotide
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

## Linaclotide: Fra irritabelt tarmsyndrom til cauda equina-syndrom
{: .text-alpha }

## Oppsummering

Linaclotide er et legemiddel som opprinnelig ble godkjent for behandling av **irritabelt tarmsyndrom (IBS)**.
TxGNN-modellen predikerer at det kan ha effekt ved **cauda equina-syndrom**, men prediksjonen støttes foreløpig kun av modellscore: **ingen kliniske studier** og **ingen publikasjoner** er registrert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Irritabelt tarmsyndrom |
| Predikert ny indikasjon | Cauda equina-syndrom |
| TxGNN-prediksjonsscore | 0,9996 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor kan denne prediksjonen være rimelig?

Det foreligger for øyeblikket ingen detaljerte data om virkningsmekanisme i de innsamlede dataene. Linaclotide er kjent som en guanylatsyklase-C-agonist som virker lokalt i tarmen og har minimal systemisk absorpsjon. Effekten ved IBS med forstoppelse er godt kjent.

Koblingen til cauda equina-syndrom er svak. Det eneste støttepunktet er den høye modellscoren (0,9996). En mulig, men spekulativ forklaring er indirekte lindring av nevrogen tarmdysfunksjon (forstoppelse) som kan forekomme ved syndromet. Dette ville ikke behandle den underliggende nervekompresjonen, og er en slutning, ikke dokumentert evidens.

For fullstendighet predikerer modellen også andre indikasjoner, alle med evidensnivå L5 og beslutning Hold:

| Rang | Predikert indikasjon | TxGNN-score | Merknad |
|------|------|------|------|
| 2 | Nevrogen blære (term merket som foreldet i ontologien) | 0,9989 | Begrepet bør kartlegges på nytt før videre vurdering. Tarmrestriktiv virkning gjør effekt på blærefunksjon lite sannsynlig. |
| 3 | Søvnløshet | 0,9951 | Systemisk eksponering er minimal, så en direkte effekt på sentralnervesystemet er lite plausibel. En eventuell bedring ville være indirekte via lindring av tarmsymptomer. |

---

## Klinisk studiedokumentasjon

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002490 | Constella | linaclotide | Irritable Bowel Syndrome | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-linaclotide-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, med 1 gyldig godkjenning av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-linaclotide-1 -->

---

<!-- review:begin no-lsmpc-20261225-linaclotide-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Constella (EMA-produktnummer EMEA/H/C/002490), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Constella er indisert for symptomatisk behandling av moderat til alvorlig irritabel tarm-syndrom med obstipasjon (IBS-C) hos voksne.

Kilde: [Constella — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/constella-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002490; preparatomtale oppdatert 18/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-linaclotide-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner:** Det er registrert 56 interaksjoner. Blant de 20 som er vist i de innsamlede dataene er de fleste av mindre alvorlighetsgrad (Minor). Interaksjoner med moderat alvorlighetsgrad:

- Levonorgestrel
- Etinyløstradiol
- Noretisteron
- Levotyroksin
- Tyreoideaekstrakt (svin)

Blant de mindre alvorlige finnes blant annet protonpumpehemmere (rabeprazol, esomeprazol, deksansoprazol), NSAIDs (ibuprofen, ketorolak, diklofenak, oksaprozin, bromfenak) og andre avføringsmidler (bisakodyl, dokusat, natriumpikosulfat, ricinusolje, polyetylenglykol).

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner), se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen støttes kun av en høy modellscore. Det finnes ingen kliniske studier eller litteratur, ingen dokumentert mekanisme, og linaclotides tarmrestriktive virkning gjør en direkte effekt på cauda equina-syndrom lite plausibel.

<!-- review:begin no-lic-20261106-linaclotide-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Det finnes ingen kliniske studier eller litteratur, ingen dokumentert mekanisme, og linaclotides tarmrestriktive virkning gjør en direkte effekt på cauda equina-syndrom lite plausibel. Den eneste godkjenningen i Norge er avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-linaclotide-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Systematisk litteratur- og studiesøk for cauda equina-syndrom, inkludert nevrogen tarmdysfunksjon
- Ny kartlegging av den foreldede sykdomstermen «nevrogen blære» før eventuell videre vurdering
- Avklaring av administrasjonsvei og formuleringskompatibilitet
- Avklaring av dagens regulatoriske status i Norge

<!-- review:begin no-lic-20261106-linaclotide-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av dagens regulatoriske status i Norge, siden preparatet er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-linaclotide-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Den eneste godkjenningen i Norge er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden preparatet er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Constella lagt inn som sitat | Avsnitt med kilder lagt til | [Constella — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/constella-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

