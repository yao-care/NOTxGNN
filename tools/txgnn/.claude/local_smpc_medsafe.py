"""在地仿單 adapter：`medsafe`（紐西蘭 Medsafe Data Sheet，2026-12-25 建）。

共用流程、切段、節錄、gate 都在 `.claude/local_smpc_lib.py`，本檔只實作「怎麼從本站的許可證快照
拿到 Medsafe 資料表的純文字」。放成獨立檔是因為母 repo 同時有好幾條線在改那支共用程式。

**本站是 30 站裡唯一沒有主管機關編號當鍵的站**（用戶 2026-12-25 裁定）：
  Medsafe 的資料表索引 `https://www.medsafe.govt.nz/profs/Datasheet/datasheet.htm`（實測 200、
  2,318 個 PDF 連結）每一列是「<商品名>, <劑型>」，**沒有登記號**；本站快照 `own` 存的是
  Pharmac 給付清單的品項代碼（例 2628031），不是 Medsafe 的編號，兩邊沒有共同的編號。
  所以這一站只能用**商品名**對照，這會破壞其他 29 站「鍵一律用主管機關編號」的原則。

用戶 2026-12-25 的裁定與本檔照做的規則（**不准放寬**）：
  1. 只做**正規化後的完全相符**：去重音、全部轉小寫、只留英數字（空白、標點、大小寫不計）。
     不做模糊比對、不做子字串、不做相似度。
  2. 必須**唯一對到一筆**索引列。同一個正規化商品名對到兩筆以上（例「3TC」有錠劑與口服液兩份
     資料表）就**不用那個商品名**，換下一個商品名；整頁沒有任何商品名唯一對到就列待查。
  3. 每一筆紀錄都記下兩邊的原文（Pharmac 品名 `pharmac_product` 與 Medsafe 索引品名
     `medsafe_product`、索引整列文字 `medsafe_listing`）與 `match`＝"brand name (exact)"，
     頁面上也寫明「以商品名對照」這件事。
  4. gate 用同一支 `index_match()` 重算：紀錄的 Pharmac 品名正規化後必須仍然唯一對到紀錄裡的那個網址，
     對不到或對到多筆就擋（`local_smpc_medsafe.gate_match_errors`，由薄殼接進 check_seo_docs.py）。
     重算要用的索引（商品名 → 資料表連結）在建置時存進 `config/medsafe_index.json`（連同索引網頁的 sha256
     與下載日期），gate 不連網也能重算；`--verify` 會重新下載索引頁，確認存起來的對照沒有跟來源脫鉤。
  命中率會比別站低，照實回報，不為了提高命中率放寬規則。

只用單方品項：Pharmac 快照 rows 的第 3 欄是化學成分，複方一律寫成「X with Y」（550 個相異值裡
75 個有「 with 」，23 個有「 and 」的同時也有「 with 」），所以「 with 」就是複方、不用
（同 CBG adapter 只收單一活性主體的道理）。
"""
import datetime as dt
import gzip
import hashlib
import json
import re
import time
import unicodedata
from pathlib import Path

from local_smpc_lib import Adapter, _curl, _pdf_text, register

INDEX_URL = "https://www.medsafe.govt.nz/profs/Datasheet/datasheet.htm"
BASE = "https://www.medsafe.govt.nz/profs/datasheet/"
LINK_RE = re.compile(r'<a[^>]+href="([^"]+\.pdf)"[^>]*>(.*?)</a>', re.I | re.S)


def norm_brand(s):
    """商品名正規化：去重音、只留英數字、不分大小寫。**只有這一種寫法**，沒有別的放寬。"""
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("&amp;", "&")
    return re.sub(r"[^a-z0-9]", "", s.lower())


def parse_index(html):
    """索引 HTML → {正規化商品名: [{url, product, listing}…]}（同名多筆就留多筆，之後判定為不唯一）。"""
    idx = {}
    for href, label in LINK_RE.findall(html):
        label = re.sub(r"<[^>]+>", "", label)
        label = label.replace("&amp;", "&").replace("&nbsp;", " ").strip()
        if not label:
            continue
        product = label.split(",")[0].strip()
        key = norm_brand(product)
        if not key:
            continue
        url = href if href.lower().startswith("http") else BASE + href.lstrip("/")
        idx.setdefault(key, []).append({"url": url, "product": product, "listing": label})
    return idx


def index_match(idx, product):
    """唯一完全相符才回傳那一筆；對不到或對到多筆回 (None, 筆數)。"""
    rows = idx.get(norm_brand(product)) or []
    return (rows[0] if len(rows) == 1 else None), len(rows)


def load_index_html(cache):
    cache = Path(cache)
    cache.mkdir(parents=True, exist_ok=True)
    p = cache / "medsafe_datasheet_index.htm"
    if not p.exists() or p.stat().st_size == 0:
        code = _curl(INDEX_URL, p)
        if code != "200":
            p.unlink(missing_ok=True)
            raise RuntimeError(f"Medsafe 資料表索引下載失敗（HTTP {code}）")
    return p.read_text(encoding="utf-8", errors="replace")


def snapshot_products(snapshot):
    """快照 rows → {品項代碼: (Pharmac 品名, 化學成分)}。rows 的欄位順序由 build_license_snapshot.py 決定：
    | 代碼 | 品名 | 化學成分 | 劑型與規格 | 是否…|"""
    d = json.loads(gzip.open(Path(snapshot), "rt", encoding="utf-8").read())["drugs"]
    out = {}
    for v in d.values():
        for row in v.get("rows") or []:
            c = [x.strip() for x in row.strip().strip("|").split("|")]
            if len(c) >= 3 and c[0]:
                out.setdefault(c[0], (c[1], c[2]))
    return out


@register
class Medsafe(Adapter):
    name = "medsafe"
    regulator = "Medsafe (New Zealand Medicines and Medical Devices Safety Authority)"
    short = "Medsafe"
    MIN_ROWS = 1500

    def load_index(self, cache):
        html = load_index_html(cache)
        self.idx = parse_index(html)
        n = sum(len(v) for v in self.idx.values())
        if n < self.MIN_ROWS:      # 讀不到資料就停，不要當成「沒有資料表」
            raise RuntimeError(f"Medsafe 索引只有 {n} 個資料表連結（少於 {self.MIN_ROWS}），不判定")
        self.products = snapshot_products(self.cfg["snapshot"])
        f = self.cfg.get("index_file")
        if f:                      # gate 不連網也要能用同一份索引重算商品名比對
            store = {"source": INDEX_URL, "fetched": dt.date.today().isoformat(),
                     "sha256": hashlib.sha256(html.encode("utf-8", "replace")).hexdigest(),
                     "data_sheets": n, "brands": self.idx}
            Path(f).write_text(json.dumps(store, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                               encoding="utf-8")
        self.n_rows = n
        return n

    def _detail(self, licence_ids):
        """每個品項代碼的比對結果（給候選與待查說明用）。"""
        out = []
        for lid in licence_ids:
            prod, chem = self.products.get(lid, ("", ""))
            if not prod:
                out.append((lid, prod, chem, None, 0, "no product name in the licence snapshot"))
                continue
            if " with " in (chem or "").lower():
                out.append((lid, prod, chem, None, 0, "combination product (Pharmac chemical lists more than one substance)"))
                continue
            row, n = index_match(self.idx, prod)
            why = "" if row else ("brand name not in the Medsafe data sheet index"
                                  if n == 0 else f"brand name matches {n} Medsafe data sheets (not unique)")
            out.append((lid, prod, chem, row, n, why))
        return out

    def candidates(self, licence_ids, status_by_id):
        out, seen = [], set()
        for lid, prod, chem, row, _n, _why in self._detail(licence_ids):
            if not row or row["url"] in seen:
                continue
            seen.add(row["url"])
            out.append({
                "licence_id": lid,
                "url": row["url"],
                "product": row["product"],
                "src_extra": {"pharmac_product": prod, "medsafe_product": row["product"],
                              "medsafe_listing": row["listing"], "match": "brand name (exact, unique)"},
                "holder": "",
                "doc_date": "",
                "substances": chem,
                "atc": "",
                "valid": status_by_id.get(lid) == "valid",
            })
        return sorted(out, key=lambda c: (0 if c["valid"] else 1, c["licence_id"]))

    def no_candidate_detail(self, licence_ids):
        """沒有候選時，逐個品項代碼寫明為什麼（共用程式的選用掛鉤）。"""
        tried, amb = [], 0
        for lid, prod, _chem, row, n, why in self._detail(licence_ids):
            if row:
                continue
            if n > 1:
                amb += 1
            tried.append(f"{lid} “{prod or '—'}” → {why}")
        reason = ("no Medsafe data sheet uniquely matched by brand name for this drug "
                  f"({len(licence_ids)} Pharmac item(s); {amb} brand name(s) matched more than one data sheet). "
                  "Medsafe's index lists brand names, not licence numbers, so only an exact and unique "
                  "brand-name match is accepted; nothing is matched approximately.")
        return tried[:20], reason

    def fetch_text(self, cand, cache):
        url = cand["url"]
        d = Path(cache) / "docs"
        d.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        pdf, txt = d / f"{h}.pdf", d / f"{h}.txt"
        if not txt.exists():
            if not pdf.exists() or pdf.stat().st_size == 0:
                code = _curl(url, pdf)
                if code != "200":
                    return "", f"HTTP {code}"
                time.sleep(0.3)
            _pdf_text(pdf, txt)
        if not txt.exists() or not txt.read_text(encoding="utf-8", errors="replace").strip():
            for x in (pdf, txt):
                x.unlink(missing_ok=True)
            return "", "pdftotext: no text layer (file removed from the cache)"
        t = txt.read_text(encoding="utf-8", errors="replace")
        return t, hashlib.sha256(t.encode("utf-8")).hexdigest()


def gate_match_errors(cfg, records):
    """gate：每一筆紀錄的 Pharmac 品名，用同一支 index_match 重算，必須仍唯一對到紀錄裡的那個網址。
    索引（config/medsafe_index.json）讀不到就回報、不要當成通過（讀不到資料就停）。"""
    errs = []
    f = Path(cfg.get("index_file") or "")
    if not f.exists():
        return [f"{cfg['label']}：找不到 Medsafe 索引對照檔（{f}），無法重算商品名比對"] if records else []
    store = json.loads(f.read_text(encoding="utf-8"))
    idx = store.get("brands") or {}
    if len(idx) < 1000:
        return [f"{cfg['label']}：Medsafe 索引對照檔只有 {len(idx)} 個商品名，不判定（{f}）"]
    prods = snapshot_products(cfg["snapshot"])
    for r in records:
        s = r["sources"][0]
        pharmac = s.get("pharmac_product") or ""
        row, n = index_match(idx, pharmac)
        if not row:
            errs.append(f"{r['id']}：商品名「{pharmac}」現在對到 {n} 筆 Medsafe 資料表（必須唯一完全相符）")
        elif row["url"] != s.get("url"):
            errs.append(f"{r['id']}：商品名「{pharmac}」現在對到 {row['url']}，跟紀錄的 {s.get('url')} 不同")
        elif prods.get(s.get("licence_id"), ("", ""))[0] != pharmac:
            errs.append(f"{r['id']}：快照裡 {s.get('licence_id')} 的品名已不是「{pharmac}」")
    return errs
