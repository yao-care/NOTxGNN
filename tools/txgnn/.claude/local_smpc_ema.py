"""在地仿單 adapter：`ema`（EMA EPAR Product Information，25 種語言；2026-12-25 建）。

共用流程、切段、節錄、區塊產生、gate 都在 `.claude/local_smpc_lib.py`，本檔只實作兩件事：
  (1) 怎麼從 EMA product number 拿到「該語言」的 EPAR 產品資訊 PDF 的純文字；
  (2) 語言檢查（EMA 的同一份文件有 25 個語言版，取錯語言就不是在地文字了）。
放成獨立檔（不寫進 local_smpc_lib.py 的 adapter 區塊）是因為母 repo 同時有好幾條線在改那支共用程式。

一支 adapter 吃四站（語言由薄殼的 CFG["lang"] 決定）：
  FITxGNN fi（芬蘭文）｜NOTxGNN no（挪威文）｜DETxGNN de（德文）｜EuTxGNN en（英文）

索引：`medicines-output-medicines-report_en.xlsx`（EMA 自己每天產的清單，2026-12-25 實測 200、910 KB）。
  欄位用到：Category（只取 Human）、Name of medicine、EMA product number、Medicine status、
  INN、Active substance、ATC code (human)、Medicine URL（最後一段就是 slug）、Last updated date。

文件網址：`https://www.ema.europa.eu/<lang>/documents/product-information/<slug>-epar-product-information_<lang>.pdf`

**路徑的語言前綴一定要跟檔名的 `_<lang>` 一致**（2026-12-25 實測）：
  `/en/documents/.../ziagen-epar-product-information_de.pdf` 回 200，但**內容是英文版**
  （pdftotext 第一頁就是「ANNEX I / SUMMARY OF PRODUCT CHARACTERISTICS」）。
  也就是說「檔名寫了語言」不代表拿到的是那個語言，所以 fetch_text 一律再驗一次文件語言
  （`doc_lang_re`，各語言 SmPC 第一頁的固定字樣），不符就不給文字、列進待查並寫明原因。

節流與 429（2026-12-25 實測）：EMA 前面有 WAF，連續請求會回 429（HTML「Sorry - …」頁，不是 PDF）。
  實測：預設 curl UA、間隔 10 秒 → 10 次只有 4 次 200；間隔 20 秒 → 6/6 200；
  帶一個有名字的 UA（`txgnn-research-bot/1.0`）、間隔 4～5 秒 → 8/8、4/4 都是 200。
  本檔因此固定帶 UA、全域節流（預設每 4.5 秒 1 次，CFG["ema_min_gap"] 可調），
  遇到 429／503 退避 30／60／120 秒重試最多 3 次；四站共用同一個 `--cache` 目錄，
  同一份 (slug, 語言) 只會下載一次（不同語言是不同檔案，沒辦法共用）。
"""
import hashlib
import re
import subprocess
import threading
import time
from pathlib import Path

from local_smpc_lib import Adapter, _pdf_text, moieties, register

INDEX_URL = "https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx"
DOC_URL = "https://www.ema.europa.eu/{lang}/documents/product-information/{slug}-epar-product-information_{lang}.pdf"
UA = "txgnn-research-bot/1.0"

_LOCK = threading.Lock()
_LAST = [0.0]


def _pace(gap):
    """全域節流：距離上一次請求不足 gap 秒就等（EMA 的 WAF 會對連續請求回 429）。"""
    with _LOCK:
        wait = gap - (time.monotonic() - _LAST[0])
        if wait > 0:
            time.sleep(wait)
        _LAST[0] = time.monotonic()


def _get(url, out, gap, tries=9):
    """下載一個檔，回傳 HTTP 狀態碼字串。429／503 重試。

    2026-12-25 實測：EMA 的 429 不是「這個 IP 這段時間不准再抓」，而是單次請求被 WAF 擋下——
    同一個網址隔 3 秒再試常常就 200（10 個檔、每次最多試 4 回：25 次請求、8 個成功、83 秒）。
    所以前幾回只等 3 秒（比等 30 秒快 3 倍），連續失敗才拉長到 20／40／60 秒。"""
    code = ""
    for i in range(tries):
        _pace(gap)
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "180", "-A", UA,
                            "-w", "%{http_code}", "-o", str(out), url],
                           capture_output=True, text=True)
        code = (r.stdout or "").strip() or f"curl-exit-{r.returncode}"
        if code not in ("429", "503", "500"):
            return code
        time.sleep(3 if i < 5 else 20 * (i - 4))
    return code


# EMA 的 PDF 用 Wingdings／Symbol 當項目符號，pdftotext 取出來是私用區字元（U+F0A7、U+F0B7…）。
# 原樣放進頁面會變成瀏覽器的「豆腐」方塊，所以在取得純文字時就換成普通連字號（符號的呈現正規化，
# 不改任何文字；切段、節錄、sha256、gate 重算、--verify 全部都用正規化後的同一份文字，所以仍然逐字一致）。
PUA_BULLET = {"\uf0a7": "-", "\uf0b7": "-", "\uf0fc": "-", "\uf02d": "-", "\uf076": "-",
              "\uf0d8": "-", "\uf0a8": "-", "\uf0e0": "-", "\uf06c": "-"}
PUA_RE = re.compile(r"[\uE000-\uF8FF]")


def _clean_pua(text):
    for k, v in PUA_BULLET.items():
        text = text.replace(k, v)
    return PUA_RE.sub("-", text)


@register
class EMA(Adapter):
    name = "ema"
    regulator = "European Medicines Agency (EPAR product information)"
    short = "EMA"
    MIN_ROWS = 1500          # 讀不到資料就停，不要當成「沒有仿單」
    DEFAULT_GAP = 2.0

    # ---------------------------------------------------------------- 索引

    def gap(self):
        return float(self.cfg.get("ema_min_gap") or self.DEFAULT_GAP)

    def load_index(self, cache):
        cache = Path(cache)
        cache.mkdir(parents=True, exist_ok=True)
        p = cache / "ema_medicines.xlsx"
        if not p.exists():
            code = _get(INDEX_URL, p, self.gap())
            if code != "200":
                raise RuntimeError(f"EMA medicines report 下載失敗（HTTP {code}）")
        import openpyxl
        ws = openpyxl.load_workbook(p, read_only=True).active
        rows = list(ws.iter_rows(values_only=True))
        hdr = next((r for r in rows[:40] if r and r[0] == "Category"), None)
        if hdr is None:
            raise RuntimeError("EMA medicines report 找不到標題列（Category …），不判定")
        ix = {h: i for i, h in enumerate(hdr[:40]) if h}
        need = ["EMA product number", "Medicine URL", "Medicine status", "Active substance"]
        miss = [c for c in need if c not in ix]
        if miss:
            raise RuntimeError(f"EMA medicines report 缺欄位 {miss}，不判定")
        self.idx, n = {}, 0
        for r in rows[rows.index(hdr) + 1:]:
            if not r or r[0] != "Human":
                continue
            num = str(r[ix["EMA product number"]] or "").strip()
            url = str(r[ix["Medicine URL"]] or "").strip()
            if not num or not url or url.lower() == "none":
                continue
            n += 1
            self.idx.setdefault(num.upper(), []).append({
                "num": num,
                "product": str(r[ix["Name of medicine"]] or "").strip(),
                "status": str(r[ix["Medicine status"]] or "").strip(),
                "inn": str(r[ix["International non-proprietary name (INN) / common name"]] or "").strip(),
                "substances": str(r[ix["Active substance"]] or "").strip(),
                "atc": str(r[ix["ATC code (human)"]] or "").strip(),
                "holder": str(r[ix["Marketing authorisation developer / applicant / holder"]] or "").strip(),
                "doc_date": str(r[ix["Last updated date"]] or "").strip(),
                "slug": url.rstrip("/").rsplit("/", 1)[-1],
            })
        if n < self.MIN_ROWS:
            raise RuntimeError(f"EMA medicines report 只有 {n} 列人用藥（少於 {self.MIN_ROWS}），不判定")
        self.n_rows = n
        return n

    # ---------------------------------------------------------------- 候選

    def candidates(self, licence_ids, status_by_id):
        """鍵一律是許可證快照裡的 EMA product number（Eu 站存小寫，統一成大寫比對），
        沒有名稱比對的退路。只收 Medicine status＝Authorised 且**單一活性主體**的產品
        （複方的 4.1 講的是複方的適應症，不是本藥的；同 CBG adapter 的道理）。"""
        lang = self.cfg["lang"]
        out = []
        for lid in licence_ids:
            for r in self.idx.get(str(lid).upper(), []):
                if r["status"] != "Authorised":
                    continue
                if len(moieties(r["substances"].split(";"))) != 1:
                    continue
                c = dict(r)
                c["licence_id"] = lid
                c["url"] = DOC_URL.format(lang=lang, slug=r["slug"])
                c["valid"] = status_by_id.get(lid) == "valid"
                out.append(c)
        seen, uniq = set(), []
        for c in sorted(out, key=lambda c: (0 if c["valid"] else 1, c["slug"])):
            if c["url"] in seen:
                continue
            seen.add(c["url"])
            uniq.append(c)
        return uniq

    # ---------------------------------------------------------------- 文件

    def fetch_text(self, cand, cache):
        cache = Path(cache) / "docs"
        cache.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha1(cand["url"].encode("utf-8")).hexdigest()[:16]
        pdf, txt = cache / f"{h}.pdf", cache / f"{h}.txt"
        if not txt.exists():
            if not pdf.exists() or pdf.stat().st_size == 0:
                code = _get(cand["url"], pdf, self.gap())
                if code != "200":
                    pdf.unlink(missing_ok=True)
                    return "", f"HTTP {code}"
            _pdf_text(pdf, txt)
        t = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else ""
        if not t.strip():
            for f in (pdf, txt):
                f.unlink(missing_ok=True)
            return "", "pdftotext: no text layer (file removed from cache)"
        t = _clean_pua(t)
        lr = self.cfg.get("doc_lang_re")
        if lr and not lr.search(t):
            # EMA 的 `_<lang>.pdf` 有時實際送出別的語言版（路徑前綴不符時一定是英文版）
            return "", f"document is not in {self.cfg['lang']} (EMA served another language version)"
        return t, hashlib.sha256(t.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- 語言 gate（第 5 項）

# 各語言 SmPC 4.1 常見的字樣：只用來判斷「這段原文是不是這個語言」，不判斷內容。
LANG_WORDS = {
    "fi": re.compile(r"\b(?:hoitoon|hoidossa|hoitamiseen|aikuisille|aikuisten|potilaille|potilaiden|"
                     r"lapsille|käytetään|tarkoitettu|indisoitu|ehkäisyyn|oireiden|vuotiaille|"
                     r"ja|sekä|joilla|kun)\b", re.I),
    "no": re.compile(r"\b(?:behandling|behandlingen|voksne|pasienter|barn|indisert|indikasjon|"
                     r"forebygging|bruk|hos|som|ved|til|og)\b", re.I),
    "de": re.compile(r"\b(?:Behandlung|Erwachsenen|Erwachsene|Patienten|Kindern|Kinder|angewendet|"
                     r"Anwendung|angezeigt|Vorbeugung|zur|bei|und|von|die|des)\b"),
    "en": re.compile(r"\b(?:treatment|indicated|adults|patients|children|prevention|therapy|"
                     r"the|of|in|for|with)\b", re.I),
}
# 「這段其實是英文」的強字樣（非英文站用）：兩個以上才算，單一個字可能只是商品名或學名
EN_MARKERS = re.compile(r"\b(?:is indicated|are indicated|indicated for|treatment of|in adults|"
                        r"in combination with|patients with|in children|the treatment|should be used)\b", re.I)
# 「這段其實不是英文」的強字樣（Eu 站用）
NONEN_MARKERS = re.compile(r"\b(?:Behandlung|Erwachsenen|angewendet|Anwendungsgebiete|"
                           r"behandling|voksne|indisert|Indikasjon|"
                           r"hoitoon|aikuisille|Käyttöaiheet|potilaille)\b", re.I)


def lang_gate_errors(cfg):
    """gate 第 5 項：已套用的在地仿單紀錄，存起來的段落原文必須是本站語言。

    只用「強字樣」判，不用正面字數門檻：4.1 常常只有一句病名（德文「Hypertonie.」），
    正面門檻會誤擋。判法——
      非英文站：段落裡出現 2 個以上英文 SmPC 強字樣、而且完全沒有本站語言的字 → 擋。
      Eu（英文站）：段落裡出現任何 fi／no／de 的強字樣 → 擋。
    另外紀錄 sources[0].lang 一定要等於 CFG 的語言（紀錄被改寫也擋得住）。
    """
    import local_smpc_lib as L
    lang = cfg["lang"]
    store = L.sections_store(cfg)
    bad = []
    for r in L.live_records(cfg):
        src = r["sources"][0]
        if (src.get("lang") or "") != lang:
            bad.append(f"{r['id']}（紀錄的語言是 {src.get('lang') or '（空）'}，不是 {lang}）")
            continue
        text = (store["sections"].get(r["id"]) or {}).get("text", "")
        if not text:
            continue       # 段落原文不見由 gate 第 2 項擋
        if lang == "en":
            m = NONEN_MARKERS.search(text)
            if m:
                bad.append(f"{r['id']}（段落原文不是英文：「{m.group(0)}」）")
        else:
            hits = len(set(x.lower() for x in EN_MARKERS.findall(text)))
            own = LANG_WORDS[lang].search(text)
            if hits >= 2 and not own:
                bad.append(f"{r['id']}（段落原文看起來是英文、沒有{lang}的字）")
    if not bad:
        return []
    return [f"{cfg['label']}：節錄的文件語言不是本站語言 {len(bad)} 筆：{'、'.join(bad[:8])}"
            "（EMA 的同一份 EPAR 有 25 個語言版，取錯語言就不是在地文字；重跑 scripts/build_local_smpc_reviews.py）"]
