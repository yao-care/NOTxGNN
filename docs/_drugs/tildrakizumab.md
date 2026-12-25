---
layout: default
title: Tildrakizumab
parent: Kun modellprediksjon (L5)
nav_order: 418
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Tildrakizumab: predikert ny indikasjon Alvorlig ikke-proliferativ diabetisk retinopati (evidensnivå L5). Opprinnelig indikasjon: Psoriasis"
monitor_inn: "TILDRAKIZUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract", "drug-induced osteoporosis"]
---

# Tildrakizumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Tildrakizumab: Fra psoriasis til alvorlig ikke-proliferativ diabetisk retinopati
{: .text-alpha }

## Oppsummering i én setning

Tildrakizumab er et monoklonalt antistoff mot IL-23 p19, opprinnelig brukt til behandling av psoriasis.
TxGNN-modellen predikerer at det kan ha effekt ved **alvorlig ikke-proliferativ diabetisk retinopati**,
men det finnes foreløpig **0 kliniske studier** og **0 publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Psoriasis |
| Predikert ny indikasjon | Alvorlig ikke-proliferativ diabetisk retinopati |
| TxGNN-prediksjonsscore | 0,9963 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Tildrakizumab (uoffisiell oversettelse): «Tildrakizumab er et humanisert monoklonalt IgG1/k-antistoff som bindes selektivt til p19-subenheten av IL-23 og hemmer interaksjonen med IL-23-reseptoren. IL-23 er et naturlig forekommende cytokin som er involvert i inflammatoriske responser og immunresponser.» Engelsk originaltekst: "Tildrakizumab is a humanized IgG1/k monoclonal antibody that selectively binds to the p19 subunit of IL-23 and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses." ([DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde), versjon av 2026-11-02; hentet 2026-11-19). Tildrakizumab er et anti-IL-23 p19-antistoff, og effekten ved psoriasis er etablert. Mekanistisk kan IL-23/IL-17-aksen tenkes å bidra til lavgradig kronisk betennelse og mikrovaskulær skade i netthinnen ved diabetes. Denne koblingen er hypotetisk og ikke påvist.

Scoren på 0,9963 er en ren beregningsmessig prediksjon. Intravitreal anti-VEGF og kortikosteroidbehandling er fortsatt etablert standard, og systemisk IL-23-blokade har ingen dokumentert rolle her.

**Andre predikerte indikasjoner (alle evidensnivå L5, anbefaling Hold):**

| Rang | Sykdom | TxGNN-score | Kommentar |
|------|------|------|------|
| 2 | Diabetisk retinopati | 0,9953 | Samme spekulative begrunnelse som over |
| 3 | Diabetisk katarakt | 0,9921 | Ingen sannsynlig mekanistisk kobling; høy score gjenspeiler trolig nærhet i nettverket via diabetesrelaterte noder |
| 4 | Legemiddelindusert osteoporose | 0,9920 | IL-23/IL-17 påvirker beinomsetning via RANKL og osteoklastdannelse. Mest plausible mekanisme av de fire, men indirekte og prekliniske resonnementer |

---

## Evidens fra kliniske studier

Foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004514 | Ilumetri | tildrakizumab | Psoriasis | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-tildrakizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ilumetri (EMA-produktnummer EMEA/H/C/004514), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Ilumetri er indisert til behandling av moderat til alvorlig plakkpsoriasis hos voksne som er aktuelle for systemisk behandling.

Kilde: [Ilumetri — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ilumetri-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004514; preparatomtale oppdatert 17/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-tildrakizumab-1 -->

## Sikkerhetsvurderinger

Data fra pakningsvedlegget (advarsler og kontraindikasjoner) mangler, så det henvises til pakningsvedlegget for sikkerhetsinformasjon.

**Legemiddelinteraksjoner:** Det er registrert 78 interaksjoner. Et utvalg av de viktigste:

- **Alvorlig (Major):** adalimumab, baricitinib, certolizumab pegol, kladribin
- **Moderat:** roflumilast, takrolimus, azatioprin, ciklosporin, anakinra, alemtuzumab, kanakinumab, denosumab, alefacept, samt visse vaksiner (tetanustoksoid, miltbrannvaksine, levende kolera-vaksine)
- **Mild (Minor):** sinksalter (sulfat, acetat, glukonat, klorid)

Mange av interaksjonene gjelder additiv immunsuppresjon, og kombinasjon med andre immunmodulerende midler eller levende vaksiner krever særlig vurdering.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på en modellscore uten støtte fra kliniske studier eller litteratur (evidensnivå L5). Den mekanistiske koblingen er spekulativ.

<!-- review:begin no-lic-20261124b-tildrakizumab-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Den mekanistiske koblingen er spekulativ, og legemidlet har dessuten kun en kansellert godkjenning i Norge.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-tildrakizumab-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Advarsler og kontraindikasjoner fra pakningsvedlegget (blokkerende datagap før sikkerhetsscreening)
- Prekliniske data eller observasjonsstudier som knytter IL-23-hemming til diabetisk retinopati
- Avklaring av administrasjonsvei og forenlighet (systemisk versus intravitreal)
- Vurdering av alternativet legemiddelindusert osteoporose, som har mest plausibel mekanisme, gjennom en målrettet litteraturgjennomgang

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde) |
| 2026-11-24 | Rettet: «Den mekanistiske koblingen er spekulativ, og legemidlet har dessuten kun en kansellert godkjenning i Norge.» → «Den mekanistiske koblingen er spekulativ.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ilumetri lagt inn som sitat | Avsnitt med kilder lagt til | [Ilumetri — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ilumetri-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

