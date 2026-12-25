---
layout: default
title: Polatuzumab Vedotin
parent: Kun modellprediksjon (L5)
nav_order: 331
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Polatuzumab Vedotin: predikert ny indikasjon HER2-positivt brystkarsinom (evidensnivå L5). Opprinnelig indikasjon: B-cellelymfom"
monitor_inn: "POLATUZUMAB VEDOTIN"
predicted_indications: ["HER2 positive breast carcinoma"]
---

# Polatuzumab Vedotin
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

## Polatuzumab vedotin: Fra B-cellelymfom til HER2-positivt brystkarsinom
{: .text-alpha }

## Oppsummering i én setning

Polatuzumab vedotin er et antistoff-legemiddelkonjugat som opprinnelig brukes mot B-cellelymfom.
TxGNN-modellen forutsier at det kan være effektivt mot **HER2-positivt brystkarsinom**,
men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | B-cellelymfom |
| Predikert ny indikasjon | HER2-positivt brystkarsinom |
| TxGNN-prediksjonsscore | 0,9934 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall markedsføringstillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor kan denne prediksjonen være rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Polatuzumab Vedotin (uoffisiell oversettelse): «Polatuzumab vedotin-piiq er et CD79b-rettet antistoff-legemiddelkonjugat med aktivitet mot B-celler i deling. Småmolekylet MMAE er et antimitotisk middel som er kovalent bundet til antistoffet via en spaltbar linker. Det monoklonale antistoffet bindes til CD79b, et B-cellespesifikt overflateprotein, som er en komponent av B-cellereseptoren.» Engelsk originaltekst: "Polatuzumab vedotin-piiq is a CD79b-directed antibody-drug conjugate with activity against dividing B cells. The small molecule, MMAE, is an anti-mitotic agent covalently attached to the antibody via a cleavable linker. The monoclonal antibody binds to CD79b, a B-cell specific surface protein, which is a component of the B-cell receptor." ([DailyMed: Polivy (polatuzumab vedotin) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=20a16ab2-f338-4abb-9dcd-254bd949a2bc), versjon av 2026-08-24; hentet 2026-11-19). Basert på kjent informasjon er polatuzumab vedotin et antistoff-legemiddelkonjugat rettet mot CD79b, en del av B-cellereseptoren. Det leverer MMAE, et giftstoff som forstyrrer mikrotubuli. Effekten er dokumentert ved B-cellelymfom.

Koblingen til HER2-positivt brystkarsinom er svak og indirekte. CD79b er ikke et anerkjent mål i brystkreft, og det er ikke vist at målet uttrykkes i brystkreftvev. Et tenkelig argument er den cytotoksiske MMAE-nyttelasten, som deles med andre vedotin-konjugater. Dette er imidlertid ikke validert for denne indikasjonen.

HER2-positiv brystkreft har dessuten allerede godkjente HER2-rettede antistoff-legemiddelkonjugater (trastuzumab emtansin og trastuzumab deruxtekan). Et CD79b-rettet konjugat har derfor ingen åpenbar mekanistisk fordel. Scoren er en ren beregningsmessig prediksjon og må valideres eksperimentelt, for eksempel ved å undersøke CD79b-uttrykk i brysttumorer og cytotoksisitet in vitro.

---

## Kliniske studier

Det er foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er foreløpig ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004870 | Polivy | polatuzumab vedotin | Lymphoma, B-Cell | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-polatuzumab_vedotin-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Polivy (EMA-produktnummer EMEA/H/C/004870), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Polivy, i kombinasjon med rituksimab, cyklofosfamid, doksorubicin og prednison (R-CHP), er indisert for behandling av voksne pasienter med tidligere ubehandlet diffust storcellet B-celle lymfom (DLBCL).
> Polivy, i kombinasjon med bendamustin og rituksimab, er indisert for behandling av voksne pasienter med residivert/refraktært diffust storcellet B-celle lymfom (DLBCL) som ikke er kandidater for hematopoetisk stamcelletransplantasjon.

Kilde: [Polivy — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/polivy-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004870; preparatomtale oppdatert 20/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-polatuzumab_vedotin-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering av cytotoksisitet | Målrettet terapi (antistoff-legemiddelkonjugat med MMAE-nyttelast, et mikrotubuli-hemmende middel) |
| Risiko for myelosuppresjon | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Emetogent potensial | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Håndtering og beskyttelse | Se pakningsvedlegget for advarsler og forsiktighetsregler. Cytotoksiske legemidler krever normalt egne håndteringsrutiner. |

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det er funnet 100 registrerte interaksjoner. De viktigste av dem som er oppgitt i dataene (alvorlighetsgrad «Major»):
  - Klaritromycin
  - Kobicistat
  - Deferipron
  - Samarium (153Sm) lexidronam

  Flere interaksjoner av moderat alvorlighetsgrad er også registrert, blant annet med aprepitant, cimetidin, naltrekson, metronidazol, mikonazol, rosuvastatin, simvastatin, tinidazol, klotrimazol, tikagrelor, klorokin og hydroksyklorokin.

Øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner) finnes i pakningsvedlegget.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den eneste støtten er en høy TxGNN-score. Det finnes ingen kliniske studier eller litteratur, mekanismen er svakt koblet til indikasjonen (CD79b er ikke et kjent mål i HER2-positiv brystkreft), og godkjente HER2-rettede konjugater finnes allerede.

<!-- review:begin no-lic-20261106-polatuzumab_vedotin-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Det finnes ingen kliniske studier eller litteratur, mekanismen er svakt koblet til indikasjonen (CD79b er ikke et kjent mål i HER2-positiv brystkreft), og godkjente HER2-rettede konjugater finnes allerede. I tillegg er den eneste norske tillatelsen avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-polatuzumab_vedotin-1 -->

**For å gå videre trengs følgende:**
- Pakningsvedlegg med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Eksperimentell validering: CD79b-uttrykk i HER2-positive brysttumorer og in vitro-cytotoksisitet
- Systematisk litteratur- og studiesøk for å bekrefte at det ikke finnes støttende evidens
- Avklaring av markedsstatus og tilgjengelighet i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste norske tillatelsen avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Polivy (polatuzumab vedotin) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=20a16ab2-f338-4abb-9dcd-254bd949a2bc) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Polivy lagt inn som sitat | Avsnitt med kilder lagt til | [Polivy — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/polivy-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

