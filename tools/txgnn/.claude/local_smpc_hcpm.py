"""在地仿單 adapter：`hc-pm`（加拿大 Health Canada Product Monograph，2026-12-25 建）。

共用流程、切段、節錄、gate 都在 `.claude/local_smpc_lib.py`，本檔只實作「怎麼從 DIN 拿到產品專論的純文字」。
放成獨立檔（不寫進 local_smpc_lib.py 的 adapter 區塊）是因為母 repo 同時有好幾條線在改那支共用程式。

為什麼要兩跳（LOCAL_SOURCES_20261225.md B 表已量測）：
  (1) DPD API `drugproduct`（一次抓完，58,615 筆）給 DIN → drug_code、brand_name、company_name、
      class_name（Human／Veterinary）、number_of_ais（活性成分數）。
      canada.ca 的萃取檔 zip 在雲端容器連不上（HTTP/2 stream INTERNAL_ERROR、HTTP/1.1 empty reply），
      所以索引一律走 API（跟 CaTxGNN/scripts/license_adapter.py 的 _fetch_api 同一個資料庫）。
  (2) DPD 產品頁 `dpd-bdpp/info?code=<drug_code>&lang=eng|fra` 的 HTML 裡才有產品專論 PDF 的網址
      （`https://pdf.hres.ca/dpd_pm/<id>.PDF`）與它的日期；API 沒有這個欄位。
  (3) PDF 有文字層，`pdftotext -layout` 可讀。

英文與法文是**兩份不同的 PDF**（同一個 drug_code，info 頁的 lang 不同；例 drug_code 17826 →
eng 00047998.PDF、fra 00048743.PDF）。語言由薄殼的 `CFG["pm_lang"]`（"eng"／"fra"）決定，
一個站跑兩次（兩份 CFG、兩個 prefix、兩個標題），頁面上各自標明是哪一份。

鍵：許可證快照的 own（DIN，8 碼）→ DPD API 的 drug_identification_number **完全比對**，
    沒有名稱比對的退路（母 CLAUDE.md「讀不到資料就停」）。
只用 class_name=Human 且 number_of_ais=1 的 DIN：複方的「INDICATIONS」講的是複方的適應症，不是本藥的
（同 CBG adapter 只收單一活性主體的道理）。
"""
import hashlib
import json
import re
import time
from pathlib import Path

from local_smpc_lib import Adapter, _curl, _pdf_text, register

PM_RE = re.compile(r"https://pdf\.hres\.ca/[A-Za-z0-9_/.\-]+\.PDF", re.I)
# 產品專論那一列：<strong>Date:</strong> <span>2018-10-24</span> … <a href="https://pdf.hres.ca/…">
DATE_RE = re.compile(r"Date\s*:?\s*</strong>\s*<span>\s*([0-9]{4}-[0-9]{2}-[0-9]{2})\s*</span>", re.I)


@register
class HCPM(Adapter):
    name = "hc-pm"
    regulator = "Health Canada (Drug Product Database)"
    short = "Health Canada"
    API_URL = "https://health-products.canada.ca/api/drug/drugproduct/?lang=en&type=json"
    INFO_URL = "https://health-products.canada.ca/dpd-bdpp/info?code={code}&lang={lang}"
    MIN_ROWS = 20000

    def lang(self):
        return (self.cfg.get("pm_lang") or "eng").lower()

    def load_index(self, cache):
        cache = Path(cache)
        cache.mkdir(parents=True, exist_ok=True)
        p = cache / "dpd_drugproduct.json"
        if not p.exists():
            code = _curl(self.API_URL, p)
            if code != "200":
                raise RuntimeError(f"DPD drugproduct API 下載失敗（HTTP {code}）")
        rows = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        if len(rows) < self.MIN_ROWS:   # 讀不到資料就停，不要當成「沒有產品專論」
            raise RuntimeError(f"DPD drugproduct 只有 {len(rows)} 筆（少於 {self.MIN_ROWS}），不判定")
        self.idx = {}
        for r in rows:
            din = str(r.get("drug_identification_number") or "").strip()
            if din:
                self.idx.setdefault(din, []).append(r)
        # 兩種語言盡量引用同一個產品（法文版跑在英文版之後）：cfg["prefer_prefix"] 指定的既有紀錄
        # 用過的 DIN 排在候選最前面，那個 DIN 沒有法文專論時再往下試。
        self.prefer = set()
        pref = self.cfg.get("prefer_prefix")
        if pref:
            d = json.loads(Path(self.cfg["reviews_file"]).read_text(encoding="utf-8")) \
                if Path(self.cfg["reviews_file"]).exists() else {"records": []}
            for r in (d["records"] if isinstance(d, dict) else d):
                if r.get("action") == "section" and str(r.get("id", "")).startswith(pref) \
                        and r.get("status") not in ("withdrawn", "superseded"):
                    lid = (r.get("sources") or [{}])[0].get("licence_id")
                    if lid:
                        self.prefer.add(lid)
        self.n_rows = len(rows)
        return self.n_rows

    def candidates(self, licence_ids, status_by_id):
        out, seen = [], set()
        for lid in licence_ids:
            for r in self.idx.get(lid, []):
                if (r.get("class_name") or "").strip().lower() != "human":
                    continue
                if str(r.get("number_of_ais") or "").strip() != "1":
                    continue            # 複方不用
                code = str(r.get("drug_code") or "").strip()
                if not code or code in seen:
                    continue
                seen.add(code)
                out.append({
                    "licence_id": lid,
                    "drug_code": code,
                    "url": self.INFO_URL.format(code=code, lang=self.lang()),
                    "product": (r.get("brand_name") or "").strip(),
                    "holder": (r.get("company_name") or "").strip(),
                    "doc_date": "",
                    "substances": "",
                    "atc": "",
                    "valid": status_by_id.get(lid) == "valid",
                })
        return sorted(out, key=lambda c: (0 if c["licence_id"] in getattr(self, "prefer", ()) else 1,
                                          0 if c["valid"] else 1, c["licence_id"]))

    def _pm_url(self, cand, cache):
        """DPD 產品頁 → 產品專論 PDF 網址與日期（快取 HTML；同一個 drug_code 兩種語言各一份）。"""
        cache = Path(cache) / "dpd_info"
        cache.mkdir(parents=True, exist_ok=True)
        f = cache / f"{cand['drug_code']}_{self.lang()}.html"
        if not f.exists() or f.stat().st_size == 0:
            code = _curl(self.INFO_URL.format(code=cand["drug_code"], lang=self.lang()), f)
            if code != "200":
                f.unlink(missing_ok=True)
                return "", "", f"HTTP {code}"
            time.sleep(0.3)
        html = f.read_text(encoding="utf-8", errors="replace")
        m = PM_RE.search(html)
        if not m:
            return "", "", "no product monograph on the DPD product page"
        d = DATE_RE.search(html[:m.start()])
        return m.group(0), (d.group(1) if d else ""), ""

    def fetch_text(self, cand, cache):
        url = cand.get("url", "")
        if cand.get("drug_code") and "pdf.hres.ca" not in url:
            url, date, why = self._pm_url(cand, cache)
            if not url:
                return "", why
            cand["url"] = url
            if date:
                cand["doc_date"] = date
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
            for x in (pdf, txt):      # 下載到的不是 PDF：刪掉壞檔，下次重跑重新下載
                x.unlink(missing_ok=True)
            return "", "pdftotext: no text layer (file removed from the cache)"
        t = txt.read_text(encoding="utf-8", errors="replace")
        return t, hashlib.sha256(t.encode("utf-8")).hexdigest()
