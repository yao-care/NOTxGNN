---
layout: default
title: Efmoroctocog Alfa
parent: Kun modellprediksjon (L5)
nav_order: 141
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Efmoroctocog Alfa: predikert ny indikasjon Pseudo-von Willebrands sykdom (evidensnivå L5). Opprinnelig indikasjon: Hemofili A"
monitor_inn: "EFMOROCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Efmoroctocog Alfa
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

## Efmoroctocog alfa: Fra hemofili A til pseudo-von Willebrands sykdom
{: .text-alpha }

## Oppsummering i én setning

Efmoroctocog alfa er et rekombinant FVIII-Fc-fusjonsprotein (Elocta) som opprinnelig ble brukt til behandling av **hemofili A**. TxGNN-modellen forutsier at det kan ha effekt ved **pseudo-von Willebrands sykdom**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen bygger kun på modellen (evidensnivå L5).

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemofili A |
| Predikert ny indikasjon | Pseudo-von Willebrands sykdom |
| TxGNN-prediksjonsscore | 1,0000 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall autorisasjoner | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig (eller ikke)?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Efmoroctocog Alfa (uoffisiell oversettelse): «Eksogent koagulasjonsfaktor VIII-protein». Engelsk originaltekst: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945), CC BY-SA 3.0; hentet 2026-11-19). Basert på kjent informasjon er efmoroctocog alfa et rekombinant FVIII som er koblet til en Fc-del for lengre halveringstid. Effekten ved hemofili A er godt dokumentert, fordi legemidlet erstatter manglende faktor VIII.

Pseudo-von Willebrands sykdom er en blodplatesykdom som skyldes en gain-of-function-mutasjon i GP1BA, noe som øker blodplatenes affinitet for VWF. FVIII-erstatning korrigerer ikke denne blodplatedefekten. Koblingen hviler derfor kun på TxGNN-grafprediksjonen og har ingen klar mekanistisk begrunnelse.

Heller ikke de øvrige topp-10-prediksjonene har klinisk støtte. De fleste gjelder blodplate- eller VWF-relaterte forstyrrelser der FVIII-erstatning ikke gir noen åpenbar farmakologisk effekt:

| Rang | Predikert sykdom | TxGNN-score | Vurdering |
|---|---|---|---|
| 1 | Pseudo-von Willebrands sykdom | 1,0000 | Ingen klar mekanistisk kobling |
| 2 | Primær frisettingsforstyrrelse i blodplater | 1,0000 | Scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens |
| 3 | Glanzmanns trombasteni | 1,0000 | Aggregasjonsdefekt, FVIII løser den ikke |
| 4 | Scotts syndrom | 0,9997 | Kun indirekte og spekulativ kobling |
| 5 | Ervervet koagulasjonsfaktormangel | 0,9995 | Biologisk mest plausibel, men hemmende autoantistoffer kan nøytralisere FVIII |
| 6 | Blødningsdiatese ved kollagenreseptordefekt | 0,9992 | Ingen mekanistisk basis |
| 7 | Hemorragisk forstyrrelse ved konstitusjonell trombocytopeni | 0,9992 | Ingen klar farmakologisk begrunnelse |
| 8 | Føtal og neonatal alloimmun trombocytopeni | 0,9984 | Immunmediert, FVIII virker ikke |
| 10 | Trombotisk trombocytopenisk purpura | 0,9972 | Kan være protrombotisk, sikkerhetsbekymring |

---

## Klinisk studiedokumentasjon

Det er for tiden ingen relaterte kliniske studier registrert.

---

## Litteraturdokumentasjon

Det er for tiden ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003964 | Elocta | efmoroctocog alfa | Hemophilia A | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-efmoroctocog_alfa-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Den ene autorisasjonen (1 av 1) er gyldig, og legemidlet er markedsført.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-efmoroctocog_alfa-1 -->

---

<!-- review:begin no-lsmpc-20261225-efmoroctocog_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Elocta (EMA-produktnummer EMEA/H/C/003964), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling og profylakse av blødning hos pasienter med hemofili A (medfødt faktor VIII-mangel).
> ELOCTA kan brukes i alle aldersgrupper.

Kilde: [Elocta — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/elocta-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003964; preparatomtale oppdatert 16/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-efmoroctocog_alfa-1 -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

Det finnes ingen registrerte legemiddelinteraksjoner i de innsamlede dataene. Det er likevel verdt å merke seg at for trombotisk trombocytopenisk purpura (TTP) kan FVIII-tilførsel teoretisk være protrombotisk.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene støttes kun av TxGNN-modellen (L5), uten kliniske studier eller litteratur, og de fleste mangler en plausibel mekanistisk kobling til FVIII-erstatning. I tillegg har produktet kun avsluttede autorisasjoner i Norge.

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme (MOA)
- Pakningsvedlegg med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Systematisk litteratur- og studiesøk for «ervervet koagulasjonsfaktormangel», som er den biologisk mest plausible kandidaten
- Avklaring av tilgjengelighet, siden markedsstatus er «Cancelled only»

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Elocta lagt inn som sitat | Avsnitt med kilder lagt til | [Elocta — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/elocta-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

