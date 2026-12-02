---
layout: default
title: Helsenyheter
nav_order: 30
permalink: /news/
has_children: true
description: "Automatisk innsamlede helsenyheter om legemidlene og de predikerte indikasjonene i NOTxGNN"
---

# Helsenyheter

<div class="key-takeaway">
Automatisk innsamlede helsenyheter om legemidlene og de predikerte indikasjonene i NOTxGNN. Hver side lenker til legemiddelrapporten og viser hvorfor nyheten ble koblet.
</div>

---

## Alle nyheter

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
Ingen relaterte nyheter ennå.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>Ansvarsfraskrivelse</strong><br>
Nyhetene på denne siden samles inn automatisk og er kun ment som forskningsreferanse; de utgjør ikke medisinsk rådgivning.
</div>
