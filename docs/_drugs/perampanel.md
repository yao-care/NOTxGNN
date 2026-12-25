---
layout: default
title: Perampanel
parent: Kun modellprediksjon (L5)
nav_order: 322
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "PERAMPANEL"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Perampanel: predikert ny indikasjon Beta-ketothiolase deficiency (evidensnivå L5). Opprinnelig indikasjon: Epilepsies, Partial"
---

# Perampanel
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

## Perampanel: Beta-ketothiolase deficiency
{: .text-alpha }

## Oppsummering i korte trekk

Perampanel (handelsnavn Fycompa) er et antiepileptikum som opprinnelig brukes mot partielle (fokale) anfall. TxGNN-modellen forutsier at legemidlet kan ha effekt ved **visuell epilepsi** (fotosensitiv refleksepilepsi). Det finnes **ingen kliniske studier** og **19 publikasjoner** om perampanel og epilepsi generelt, men ingen av dem omhandler visuell epilepsi spesifikt. Prediksjonen hviler dermed hovedsakelig på modellen og et mekanistisk resonnement.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Epilepsies, Partial |
| Predikert ny indikasjon | Beta-ketothiolase deficiency |
| TxGNN-prediksjonsscore | 0.9979 |
| Evidensnivå | L5 (kun mekanistisk begrunnelse, ingen studier spesifikke for indikasjonen) |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Perampanel er en selektiv, ikke-kompetitiv antagonist av AMPA-reseptoren. Den reduserer glutamatmediert eksitatorisk nevrotransmisjon. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Perampanel (uoffisiell oversettelse): «Perampanel er en ikke-kompetitiv antagonist av den ionotrope α-amino-3-hydroksy-5-metyl-4-isoksazolpropionsyre (AMPA)-glutamatreseptoren på postsynaptiske nevroner. Glutamat er den primære eksitatoriske nevrotransmitteren i sentralnervesystemet og er implisert i en rekke nevrologiske lidelser forårsaket av nevronal overeksitasjon.» Engelsk originaltekst: "Perampanel is a non-competitive antagonist of the ionotropic α-amino-3-hydroxy-5-methyl-4-isoxazolepropionic acid (AMPA) glutamate receptor on post-synaptic neurons. Glutamate is the primary excitatory neurotransmitter in the central nervous system and is implicated in a number of neurological disorders caused by neuronal over excitation." ([DailyMed: Fycompa (perampanel) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71cf3309-e182-473c-8b0b-280cabd0e122), versjon av 2022-12-28; hentet 2026-11-19).

Visuell (fotosensitiv) epilepsi er en refleksepilepsi med kortikal hypereksitabilitet, og er nær beslektet med den godkjente indikasjonen, fokal epilepsi. Siden AMPA-reseptorer er sentrale for synkronisering og spredning av epileptisk aktivitet, er det mekanistisk plausibelt at perampanel kan dempe synsutløste anfall.

Den svært høye modellscoren skyldes trolig i stor grad den nære slektskapen med den godkjente indikasjonen. Litteraturen som er funnet, dekker epilepsi generelt (graviditet, retningslinjer, nettverksmetaanalyser, farmakologi) og inneholder ingen data om visuell eller fotosensitiv epilepsi. Prediksjonen er derfor mekanistisk rimelig, men ikke klinisk dokumentert.

---

## Kliniske studier

Det er for øyeblikket ingen registrerte kliniske studier av perampanel ved visuell epilepsi.

---

## Litteraturevidens

Ingen av publikasjonene nedenfor undersøker visuell epilepsi spesifikt. De gir generell støtte for perampanel ved epilepsi.

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [37059702](https://pubmed.ncbi.nlm.nih.gov/37059702/) | 2023 | Cochrane-oversikt | Cochrane Database Syst Rev | Perampanel som tilleggsbehandling ved legemiddelresistent fokal epilepsi |
| [35061214](https://pubmed.ncbi.nlm.nih.gov/35061214/) | 2022 | Systematisk oversikt / nettverksmetaanalyse | Drugs | Sammenligning av tredjegenerasjons antiepileptika (inkl. perampanel) som tilleggsbehandling ved fokale anfall hos voksne |
| [37378757](https://pubmed.ncbi.nlm.nih.gov/37378757/) | 2023 | Systematisk oversikt / nettverksmetaanalyse | J Neurol | Effekt og sikkerhet av antiepileptika ved idiopatiske generaliserte epilepsier |
| [36150304](https://pubmed.ncbi.nlm.nih.gov/36150304/) | 2022 | Klinisk studie / data fra klinisk praksis | Epilepsy Behav | Perampanel som monoterapi ved epilepsi |
| [29898971](https://pubmed.ncbi.nlm.nih.gov/29898971/) | 2018 | Retningslinje | Neurology | Oppdatert AAN/AES-retningslinje om nyere antiepileptika ved nydiagnostisert epilepsi |
| [29953584](https://pubmed.ncbi.nlm.nih.gov/29953584/) | 2019 | Oversikt | Epilepsia | Perampanels potensial som bredspektret antiepileptikum |
| [24559052](https://pubmed.ncbi.nlm.nih.gov/24559052/) | 2014 | Oversikt | Expert Opin Drug Discov | Utvikling av perampanel som AMPA-antagonist ved partielle anfall |
| [26111428](https://pubmed.ncbi.nlm.nih.gov/26111428/) | 2015 | Oversikt | Expert Opin Drug Metab Toxicol | Farmakokinetikk og farmakodynamikk for perampanel |
| [36734057](https://pubmed.ncbi.nlm.nih.gov/36734057/) | 2023 | Kohortdata | Epilepsia | Perampanel som presisjonsbehandling ved sjeldne genetiske epilepsier |
| [36034267](https://pubmed.ncbi.nlm.nih.gov/36034267/) | 2022 | Kasuistisk serie | Front Neurol | Erfaringer med perampanel ved absensepilepsi hos barn |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002434 | Fycompa | perampanel | Epilepsies, Partial | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-perampanel-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Fycompa (EMA-produktnummer EMEA/H/C/002434), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Fycompa (perampanel) er indisert for tilleggsbehandling av:
> - partielle anfall (POS) med eller uten sekundære, generaliserte anfall hos pasienter fra 4 års alder og oppover.
> - primære, generaliserte tonisk-kloniske anfall (PGTK) hos voksne og ungdom fra 7 års alder og oppover med idiopatisk generalisert epilepsi (IGE).

Kilde: [Fycompa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/fycompa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002434; preparatomtale oppdatert 10/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-perampanel-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner**: Det er registrert 56 interaksjoner. De fleste er av moderat alvorlighetsgrad, og mange gjelder legemidler med sentralnervøs dempende effekt. Viktige eksempler:

- **Opioider**: morfin (inkl. liposomal), kodein, hydrokodon, opium, difenoksin og difenoksylat
- **Cannabinoider**: dronabinol og nabilon
- **Antihistaminer og antiemetika**: prometazin, klorfeniramin, azelastin (nasal) og metoklopramid
- **Andre**: etanol, deksametason, klorokin, hydroksyklorokin, dekstrometorfan og sibutramin (alle moderate)
- **Lav alvorlighetsgrad**: klaritromycin

For øvrig sikkerhetsinformasjon, inkludert advarsler og kontraindikasjoner, vises det til preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
- Det finnes ingen kliniske studier og ingen litteratur spesifikk for visuell epilepsi. Den høye modellscoren skyldes i stor grad slektskapet med den godkjente indikasjonen, og evidensen er på mekanismenivå (L4).

<!-- review:begin no-lic-20261201s-perampanel-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Det eneste norske markedsføringsgrunnlaget er opphevet.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-perampanel-1 -->

**For å gå videre trengs følgende:**
- Litteratursøk og dokumentasjon rettet mot fotosensitiv epilepsi, for eksempel fotoparoksysmal respons i EEG (fotosensitivitetsmodeller)
- Detaljerte data om virkningsmekanisme
- Sikkerhetsinformasjon fra preparatomtalen (advarsler og kontraindikasjoner) samt avklaring av gjeldende markedsstatus i Norge
- Eventuelt en pilotstudie dersom det kliniske behovet bekreftes

Der pågår en fase 2-studie (NCT06401707) om forebygging av status epilepticus etter hjertestans.*

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Fycompa (perampanel) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71cf3309-e182-473c-8b0b-280cabd0e122) |
| 2026-12-01 | «det eneste norske markedsføringsgrunnlaget er opphevet» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Fycompa lagt inn som sitat | Avsnitt med kilder lagt til | [Fycompa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/fycompa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

