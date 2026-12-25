---
layout: default
title: Vismodegib
parent: Kun modellprediksjon (L5)
nav_order: 453
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Vismodegib: predikert ny indikasjon Medulloblastom med utbredt nodularitet (evidensnivå L5). Opprinnelig indikasjon: Basalcellekarsinom"
monitor_inn: "VISMODEGIB"
predicted_indications: ["medulloblastoma with extensive nodularity", "xeroderma pigmentosum", "annular epidermolytic ichthyosis", "epidermolysis bullosa simplex with mottled pigmentation", "Brenner tumor", "cutaneous adenocystic carcinoma", "prostate leiomyoma", "benign neoplasm of sweat gland"]
---

# Vismodegib
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **8** stk.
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

## Vismodegib: Fra basalcellekarsinom til medulloblastom med utbredt nodularitet
{: .text-alpha }

## Oppsummering i en setning

Vismodegib er en Hedgehog-hemmer som opprinnelig brukes mot basalcellekarsinom. TxGNN-modellen forutsier at legemidlet kan ha effekt ved **medulloblastom med utbredt nodularitet**. Per i dag finnes det **ingen kliniske studier og ingen publikasjoner** for denne spesifikke diagnosen, så prediksjonen bygger kun på modellen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Basalcellekarsinom |
| Predikert ny indikasjon | Medulloblastom med utbredt nodularitet |
| TxGNN-prediksjonsscore | 0,9993 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Vismodegib (uoffisiell oversettelse): «Vismodegib er en hemmer av Hedgehog-signalveien. Vismodegib bindes til og hemmer Smoothened, et transmembranprotein som er involvert i Hedgehog-signaltransduksjon.» Engelsk originaltekst: "Vismodegib is an inhibitor of the Hedgehog pathway. Vismodegib binds to and inhibits Smoothened, a transmembrane protein involved in Hedgehog signal transduction." ([DailyMed: Erivedge (vismodegib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eb368bb6-80e3-4df9-8a85-91df0a2ada6a), versjon av 2024-12-02; hentet 2026-11-20). Vismodegib er imidlertid kjent som en hemmer av Smoothened (SMO), en sentral komponent i Hedgehog-signalveien. Effekten ved basalcellekarsinom er påvist, og denne kreftformen drives av aktivering av Hedgehog-signalveien (PTCH1/SMO-mutasjoner).

Medulloblastom med utbredt nodularitet er en undertype av den SHH-aktiverte gruppen, der Hedgehog-signalering (endringer i PTCH1/SUFU) driver tumorutviklingen. Mekanistisk er det derfor plausibelt at en SMO-hemmer kan ha effekt.

Det er likevel viktige forbehold:
- Responsen ved SHH-medulloblastom avhenger av hvor i signalveien mutasjonen sitter. Mutasjoner i SMO eller PTCH1 gir sannsynlig respons, mens tap av SUFU nedstrøms for SMO trolig gjør en SMO-hemmer virkningsløs.
- Det finnes ingen studier eller litteratur for akkurat denne diagnosen i datagrunnlaget.
- Bruk hos barn gir bekymring for vekstsonene (for tidlig lukking av epifysene).

---

## Klinisk evidens

Foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002602 | Erivedge | vismodegib | Carcinoma, Basal Cell | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-vismodegib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Erivedge (EMA-produktnummer EMEA/H/C/002602), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Erivedge er indisert til behandling av voksne med:
> • symptomatisk metastaserende basalcellekarsinom
> • lokalavansert basalcellekarsinom som ikke er egnet for kirurgi eller strålebehandling (se
> pkt. 5.1)

Kilde: [Erivedge — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/erivedge-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002602; preparatomtale oppdatert 22/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-vismodegib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet terapi (Hedgehog-/Smoothened-hemmer), ikke konvensjonelt cytostatikum |
| Risiko for myelosuppresjon | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Emetogenisitet | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Overvåkingsparametere | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Håndtering og vern | Se pakningsvedlegget. Legemidlet er teratogent, og dette må hensyntas ved håndtering og bruk |

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Datagrunnlaget viser 56 registrerte interaksjoner.
  - Den eneste med moderat alvorlighetsgrad blant de listede er **klaritromycin**.
  - De øvrige listede interaksjonene er **milde** og gjelder hovedsakelig syrehemmende legemidler: protonpumpehemmere (omeprazol, esomeprazol, pantoprazol, lansoprazol, rabeprazol, deksansoprazol), H2-blokkere (famotidin, ranitidin, cimetidin, nizatidin) og antacida (aluminiumhydroksid, kalsiumkarbonat, magnesiumoksid/-hydroksid/-karbonat, magaldrat, natriumbikarbonat, natriumsitrat).
- **Bruk hos barn**: Risiko for for tidlig lukking av epifysene (vekstsonene) må vurderes nøye, særlig siden medulloblastom ofte rammer barn.
- **Andre kjente bivirkninger som bør overvåkes** (fra datagrunnlaget): teratogenisitet, muskelkramper, hårtap og smaksforstyrrelser.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen har høy modellscore og en plausibel mekanisme via Hedgehog-signalveien, men evidensnivået er L5 uten kliniske studier eller litteratur for denne diagnosen.

<!-- review:begin no-lic-20261031-vismodegib-1 -->

> **Kontrollrettelse (2026-10-31)**: Opprinnelig sto det: «Prediksjonen har høy modellscore og en plausibel mekanisme via Hedgehog-signalveien, men evidensnivået er L5 uten kliniske studier eller litteratur for denne diagnosen. I tillegg avhenger responsen av mutasjonsnivå i signalveien, bruk hos barn gir sikkerhetsbekymringer, og legemidlet har kun avregistrerte godkjenninger i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-10-31). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261031-vismodegib-1 -->

Til sammenligning har andre prediksjoner for vismodegib bedre støtte i datagrunnlaget:
- **Hudkreft** (evidensnivå L2): flere fase 2-studier og retningslinjer, men indikasjonen overlapper i stor grad med den opprinnelige.
- **Xeroderma pigmentosum** (evidensnivå L4): to kasuistikker om behandling av multiple basalcellekarsinomer hos pasienter med sykdommen.

**For å gå videre trengs følgende:**
- Systematisk gjennomgang av litteratur og pågående studier om SHH-medulloblastom, inkludert undertypen med utbredt nodularitet
- Molekylær karakterisering av tumorene (SMO-, PTCH1- og SUFU-status) for å identifisere hvilke pasienter som kan respondere
- Plan for sikkerhetsovervåking hos barn, særlig vekstsoner og vekst
- Avklaring av tilgjengelighet i Norge
- Fullstendig gjennomgang av pakningsvedlegget (advarsler, kontraindikasjoner) og detaljerte mekanismedata

<!-- review:begin no-lic-20261201s-vismodegib-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Avklaring av tilgjengelighet i Norge, siden legemidlet er markedsført og 1 av 1 godkjenning er gyldig» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-vismodegib-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-10-31 | Fjernet: «I tillegg avhenger responsen av mutasjonsnivå i signalveien, bruk hos barn gir sikkerhetsbekymringer, og legemidlet har kun avregistrerte go» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-12 | Tabell: Erivedge (EMEA/H/C/002602) er godkjent, ikke avregistrert | Erstattet av den programgenererte lisenstabellen (tidligere: Rettet) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Erivedge (vismodegib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eb368bb6-80e3-4df9-8a85-91df0a2ada6a) |
| 2026-12-01 | «…, siden markedsført og 1 av 1 gyldig» → bare avklaringen | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Erivedge lagt inn som sitat | Avsnitt med kilder lagt til | [Erivedge — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/erivedge-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

