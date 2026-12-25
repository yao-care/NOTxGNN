---
layout: default
title: Palivizumab
parent: Kun modellprediksjon (L5)
nav_order: 307
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Palivizumab: predikert ny indikasjon Godartet svulst i tungen (evidensnivå L5). Opprinnelig indikasjon: Infeksjoner med respiratorisk syncytialvirus"
monitor_inn: "PALIVIZUMAB"
predicted_indications: ["benign neoplasm of tongue", "epiglottis neoplasm", "cervical neuroblastoma", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "tumor of testis and paratestis", "cystic neoplasm", "schwannoma of jugular foramen", "mesenchymoma", "thyroglossal duct cyst"]
---

# Palivizumab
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

## Palivizumab: Fra respiratorisk syncytialvirus-infeksjon til godartet svulst i tungen
{: .text-alpha }

## Ettsetningssammendrag

Palivizumab er et humanisert monoklonalt antistoff som opprinnelig brukes mot infeksjon med respiratorisk syncytialvirus (RSV).
TxGNN-modellen forutsier at legemidlet kan ha effekt mot **godartet svulst i tungen (benign neoplasm of tongue)**,
men det finnes **0 kliniske studier** og **0 publikasjoner** som støtter denne retningen. Prediksjonen er rent modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Infeksjoner med respiratorisk syncytialvirus |
| Foreslått ny indikasjon | Godartet svulst i tungen |
| TxGNN-prediksjonsscore | 0,9994 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Det foreligger for øyeblikket ingen detaljerte data om virkningsmekanisme i de samlede dataene. Palivizumab er et humanisert monoklonalt antistoff som binder F-proteinet til RSV og nøytraliserer viruset. Effekten er godt etablert ved forebygging av alvorlig RSV-sykdom hos risikopasienter.

Det er ikke identifisert noen mekanistisk kobling til godartede svulster i tungen. Slike svulster er ikke knyttet til RSV, og det er ingen kjent antigenisk målstruktur som palivizumab kan angripe. Den høye modellscoren (0,9994) er en beregnet prediksjon uten støtte i biologisk eller klinisk evidens.

Det samme gjelder de øvrige topp-10-prediksjonene, som alle er svulster eller cyster i ulike organer (epiglottis, hypofarynks, munngulv, testikkel, jugularforamen m.fl.), blant annet cervikalt nevroblastom, der antistoffterapi normalt retter seg mot GD2 og ikke virale fusjonsproteiner. Ingen av dem har kliniske studier eller litteratur. Scorene kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

---

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er for øyeblikket ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000257 | Synagis | palivizumab | Respiratory Syncytial Virus Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-palivizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Synagis (EMA-produktnummer EMEA/H/C/000257), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Synagis er indisert til forebygging av alvorlige nedre luftveisinfeksjoner som krever sykehusinnleggelse, forårsaket av respiratorisk syncytialt virus (RS-virus) hos barn med stor risiko for RS-virussykdom:
> • Barn født i 35 svangerskapsuke eller tidligere som var yngre enn 6 måneder i begynnelsen av RS-virussesongen.
> • Barn under 2 år som har hatt behov for behandling for bronkopulmonal dysplasi de siste 6 månedene.
> • Barn under 2 år med medfødt hjertesykdom som er av hemodynamisk betydning.

Kilde: [Synagis — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/synagis-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000257; preparatomtale oppdatert 15/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-palivizumab-1 -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Ingen interaksjoner er funnet i de samlede dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er utelukkende modellbasert (L5), uten kliniske studier, litteratur eller plausibel mekanisme.

<!-- review:begin no-lic-20261106-palivizumab-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen er utelukkende modellbasert (L5), uten kliniske studier, litteratur eller plausibel mekanisme. Den eneste norske godkjenningen er avregistrert, og sikkerhetsdata mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-palivizumab-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Advarsler og kontraindikasjoner fra pakningsvedlegget
- Et biologisk rasjonale for hvorfor et RSV-F-protein-antistoff skulle ha effekt på godartede svulster i tungen, for eksempel prekliniske data
- Vurdering av administrasjonsvei og formulering (ikke vurdert ennå)

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Den eneste norske godkjenningen er avregistrert, og sikkerhetsdata mangler» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Synagis lagt inn som sitat | Avsnitt med kilder lagt til | [Synagis — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/synagis-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

