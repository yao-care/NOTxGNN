"""在地仿單（SmPC）節錄區塊的共用程式（2026-12-25 建，NlTxGNN 試點）。

為什麼要有這支（用戶 2026-12-25 決定）：
  藥物頁差異化改做「在地資料」。NZTxGNN 先前試做的作用機轉與藥物動力學區塊都取自**美國仿單**，
  在英文站之間是完全一樣的文字，反而加重跨站重複（英文 10 站公開藥物頁彼此重疊 28–60%）。
  在地仿單是該國語言、該國主管機關的原文，別站不會有，而且是藥品本身的事實、不是模型預測。

架構（用戶要求：母 repo 共用、各站只放薄殼，不要 30 站各複製一份）：
  母 repo  .claude/local_smpc_lib.py              ← 本檔：抓取、切段、節錄、紀錄產生、gate
  各站     scripts/build_local_smpc_reviews.py    ← 薄殼：只給一份 Config（adapter 名、語言、
                                                     段落在地字樣、從快照取哪個欄位當鍵），呼叫 main()
  由 .claude/sync_site_tools.py 同步到各站 tools/txgnn/.claude/（薄殼 import 站上複本，不連母目錄）。

adapter 註冊表：這次只實作 `cbg`（荷蘭 CBG Geneesmiddeleninformatiebank）。
  之後要加的站各寫一個 Adapter 子類別，別動共用流程：
    cima    ES  AEMPS CIMA（有分節 API，`docSegmentado/contenido/<n>?nregistro=…&seccion=4.1`，鍵＝nregistro）
    bdpm    FR  ANSM BDPM（`extrait.php?specid=<CIS>`，整份 RCP 是 server-rendered HTML，鍵＝CIS）
    ema     多語 EMA EPAR product information（`…-epar-product-information_<lang>.pdf`，鍵＝EMA product number）
    hc-pm   Ca  Health Canada Product Monograph（DIN → DPD info 頁 → pdf.hres.ca，英／法兩份）
    medsafe NZ  Medsafe Data Sheet（profs/Datasheet/datasheet.htm 索引 → PDF，鍵＝商品名）

不翻譯：節錄本來就是該站語言，所以 2026-11-19 那套「當地語言摘要＋英文原文」與 auto_translate、
  譯文 gate 一律不跑，這支也不相依 claude CLI。

「鍵對不到就停」（母 CLAUDE.md「讀不到資料就停」）：鍵一律用許可證快照裡主管機關自己的編號，
  對不到就列進待查清單，**不准退回模糊名稱比對**後靜默寫進頁面。

gate（程式擋，不靠人讀；四項）：
  1) 鍵對不到、又沒列待查 → 擋（gate 讀 config/local_smpc_sections.json 的鍵，沒有名稱比對的退路）。
  2) 頁面上的區塊必須等於「依紀錄的 url＋section 重新切出來的原文」重算的結果：
     切段結果（整段原文）在建置時連同來源文件的 sha256 存進 config/local_smpc_sections.json，
     gate 用同一支節錄程式從那段原文重切一次並重組區塊，跟紀錄與頁面逐字比；`--verify` 會重新下載
     原始文件、重切一次段，確認存起來的那段原文沒有漂移（存檔不會悄悄跟來源脫鉤）。
  3) 公開頁沒有區塊也沒列待查 → 擋；同一頁兩個同名標題 → 擋。
  4) 沒有 data/ 時只比頁面與紀錄（照既有慣例；本區塊本來就不吃 data/bundles）。
"""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import json
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

# ---------------------------------------------------------------- 小工具

def load_json(p, default):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default


def _indent_of(p, default=1):
    """沿用檔案原本的縮排，整個檔不要因為重寫而全行變動（照 NZ build_pharmacokinetics_reviews）。"""
    try:
        line = Path(p).read_text(encoding="utf-8").split("\n", 2)[1]
    except Exception:
        return default
    n = len(line) - len(line.lstrip(" "))
    return n or default


def dump_json(p, data):
    p = Path(p)
    raw = p.read_text(encoding="utf-8") if p.exists() else ""
    p.write_text(json.dumps(data, ensure_ascii=False, indent=_indent_of(p)) + ("\n" if not raw or raw.endswith("\n") else ""),
                 encoding="utf-8")


def md_safe(t):
    """原文放進 markdown：只換會被當成語法的符號，不改字。"""
    return (t.replace("<", "&lt;").replace("|", "&#124;").replace("{", "&#123;").replace("}", "&#125;")
             .replace("*", "\\*").replace("_", "\\_").replace("[", "\\[").replace("]", "\\]"))


def norm_sub(s):
    """成分名正規化：去重音與括號註記（(E 330)、(E 1520)），只留英數字大寫。"""
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\([^)]*\)", "", s)
    return re.sub(r"[^A-Z0-9]", "", s.upper())


def moieties(substances):
    """把成分清單收斂成不重複的活性主體數：同一主體的鹽與水合物（DONEPEZIL / DONEPEZILHYDROCHLORIDE 1-WATER）
    以前綴相含判定成同一個，所以只有真正的複方才會 > 1。"""
    out = []
    for p in sorted([norm_sub(x) for x in substances if norm_sub(x)], key=len):
        if not any(p.startswith(g) or g.startswith(p) for g in out):
            out.append(p)
    return out


# ---------------------------------------------------------------- 切段與節錄（各 adapter 共用）

_PAGENUM = re.compile(r"^\s*(?:\d{1,4}|[-–—]\s*\d{1,4}\s*[-–—])\s*$")


BULLET = r"[-•·–—*−▪●○§\uf0a7\uf0b7\uf0fc\uf02d]"
_ITEM = re.compile(r"^(?:" + BULLET + r"|\(?[a-z0-9]{1,3}[.)]\s|\d+\.\s)")
_LONE = re.compile(r"^(?:" + BULLET + r"+|\d{1,2}[.)]|\(?[a-z]\))$")


def unwrap(section_text, junk=None):
    """把 pdftotext 取出來的段落還原成「邏輯行」（段落或清單項）：硬換行接回去、
    頁碼與頁首頁尾（junk）丟掉、單獨一行的項目符號跟下一行併起來。原文一字不改、不重排。"""
    lines = []
    for raw in section_text.split("\n"):
        s = re.sub(r"[ \t]+", " ", raw).strip()
        if not s or _PAGENUM.match(s) or (junk and junk.match(s)):
            lines.append("")
            continue
        prev = lines[-1] if lines else ""
        # 上一行像小標（短、沒有標點、下一行以大寫開頭）時不接回去：SmPC 的 4.1 常以「Hartfalen」這種
        # 適應症小標分段，接起來會變成「Hartfalen Digoxine is …」
        prev_head = bool(prev) and len(prev) <= 80 and not re.search(r"[.!?:;,]$", prev) and bool(re.match(r"^[A-ZÄËÏÖÜ]", s))
        if (prev and not _ITEM.match(s) and not prev_head and not _LONE.match(prev)
                and not re.search(r"[.!?:;]$", prev)):
            lines[-1] = f"{prev} {s}"
        else:
            lines.append(s)
    out = []
    for x in lines:
        x = re.sub(r"\s+", " ", x).strip()
        if not x:
            continue
        if out and _LONE.match(out[-1]):
            out[-1] = x if _LONE.match(x) else f"{out[-1]} {x}"   # 連續的項目符號收斂成一個
        else:
            out.append(x)
    while out and _LONE.match(out[-1]):
        out.pop()
    return out


_ABBR = re.compile(r"(?:\b(?:bijv|resp|evt|ca|nl|o\.a|d\.w\.z|z\.g|t\.o\.v|incl|excl|max|min|etc|nr|dhr|mw|Dr|art)\.|\b[A-Z]\.)$")


def sentences(s):
    out, cur = [], ""
    for part in re.split(r"(?<=[.!?])\s+(?=[A-ZÄËÏÖÜ(\[0-9„“\"'•])", s):
        cur = f"{cur} {part}".strip() if cur else part
        if _ABBR.search(cur):
            continue
        out.append(cur)
        cur = ""
    if cur:
        out.append(cur)
    return out


def pick_excerpt(cfg, section_text):
    """節錄：照原文從段首取 1～4 句（保留邏輯行的換行），不改寫、不跳句、不重排。
    上一行以冒號結尾時（清單引言）繼續往下收，免得停在「…voor de behandeling van volwassenen met:」。
    回傳邏輯行的清單（每行都是原文的連續片段）；取不到就回空清單。
    規則是確定性的：同一段原文永遠得到同一個節錄（gate 要用同一支重算比對）。"""
    o = cfg.get("excerpt_opts") or {}
    min_len = o.get("min_len", 60); max_sent = o.get("max_sent", 4)
    max_len = o.get("max_len", 700); hard_max = o.get("hard_max", 1100); max_lines = o.get("max_lines", 8)
    min_total = o.get("min_total", 30)
    junk = cfg.get("junk_re")
    # 換頁後夾著頁首頁尾（MODULE I、rvg …、日期），接下去節錄就不再是原文的連續片段：
    # 只用段落所在的那一頁（有的檔在標題後就換頁，所以取第一個有內容的頁）
    section_text = next((c for c in section_text.split("\x0c") if len(c.strip()) >= 20), section_text.split("\x0c")[0])
    out, n_sent, total = [], 0, 0
    for line in unwrap(section_text, junk):
        if len(out) >= max_lines:
            break
        need_more = bool(out) and out[-1].endswith(":")   # 清單引言，後面的項目要一起收
        if not need_more:
            if n_sent >= max_sent or total >= max_len:
                break
            if total >= min_len and n_sent >= 2:
                break
        cap = hard_max if need_more else max_len
        taken = []
        for s in sentences(line):
            if total and total + len(s) + 1 > cap:
                break
            taken.append(s)
            n_sent += 1
            total += len(s) + 1
            if not need_more and n_sent >= max_sent:
                break
        if not taken:
            break
        out.append(" ".join(taken))
    # 清單引言（冒號）之後的項目一路收完，不要只收第一項
    lines_all = unwrap(section_text, junk)
    if out and len(out) < len(lines_all):
        in_list = any(x.endswith(":") for x in out)
        i = len(out)
        while in_list and i < len(lines_all) and len(out) < max_lines:
            nxt = lines_all[i]
            if not re.match(r"^(?:[-•·–—*−]|\(?[a-z0-9]{1,3}[.)]\s|\d+\.\s)", nxt):
                break
            if total + len(nxt) + 1 > hard_max:
                break
            out.append(nxt)
            total += len(nxt) + 1
            i += 1
    if o.get("drop_tail_fragment"):
        # 選用（2026-12-25，Ca／NZ 用；沒設這個鍵的站行為不變）：最後一個邏輯行既不是清單項、
        # 又沒有句尾標點時，它是被 unwrap 的「看起來像小標」判斷切斷的半句（例加拿大產品專論
        # 「… See WARNINGS & PRECAUTIONS: Special」後面接「Population.」），節錄不要停在半句上。
        while len(out) > 1 and not _ITEM.match(out[-1]) and not re.search(r"[.!?:;]$", out[-1]):
            out.pop()
    while len(out) > 1 and out[-1].endswith(":"):   # 不要停在清單引言上
        out.pop()
    if len(" ".join(out)) < min_total:
        return []
    return out


def normalize_section(s):
    """存進 config/local_smpc_sections.json 的段落原文（只去行尾空白與前後空行，字一個都不改）。
    建置與 gate 都從這個字串切節錄，兩邊才會逐字相同。"""
    return re.sub(r"[ \t]+\n", "\n", s).strip()


def split_section(text, head_re, next_re, max_chars=12000):
    """依在地的段落標題字樣切出一段原文（第一個出現的）。回傳字串；切不到回 ""。"""
    m = head_re.search(text)
    if not m:
        return ""
    body = text[m.end():]
    nx = next_re.search(body)
    return body[:nx.start()] if nx else body[:max_chars]


# ---------------------------------------------------------------- adapter 註冊表

ADAPTERS = {}


def register(cls):
    ADAPTERS[cls.name] = cls
    return cls


class Adapter:
    """在地仿單來源的介面。各站只在薄殼的 Config 裡指定 adapter 名，不改共用流程。

    name       adapter 代號（Config.adapter）
    regulator  主管機關（寫進紀錄 sources.regulator）
    load_index(cache)              下載／讀取索引（整份清單），建立「許可證編號 → 文件列」的對照
    candidates(licence_ids, status) 依優先序回傳候選（只用主管機關自己的編號當鍵，沒有名稱比對）
    fetch_text(cand, cache)        取得該文件的純文字與 sha256（(text, sha256)；失敗回 ("", 狀態碼字串)）
    """
    name = ""
    regulator = ""

    def __init__(self, cfg):
        self.cfg = cfg

    def load_index(self, cache):
        raise NotImplementedError

    def candidates(self, licence_ids, status_by_id):
        raise NotImplementedError

    def fetch_text(self, cand, cache):
        raise NotImplementedError


def _curl(url, out, tries=3):
    """下載；回傳 HTTP 狀態碼字串（容器用 curl，WebFetch 在本環境 ENOTFOUND）。
    429／503 退避重試（EMA 對連續請求會回 429）。"""
    code = ""
    for i in range(tries):
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "120", "-w", "%{http_code}", "-o", str(out), url],
                           capture_output=True, text=True)
        code = (r.stdout or "").strip() or f"curl-exit-{r.returncode}"
        if code not in ("429", "503", "500"):
            return code
        time.sleep(20 * (i + 1))
    return code


def _pdf_text(pdf, txt):
    r = subprocess.run(["pdftotext", "-layout", str(pdf), str(txt)], capture_output=True, text=True)
    if not Path(txt).exists():
        return ""
    return Path(txt).read_text(encoding="utf-8", errors="replace")


@register
class CBG(Adapter):
    """荷蘭 CBG-MEB Geneesmiddeleninformatiebank。

    索引：https://www.geneesmiddeleninformatiebank.nl/metadata.csv（整份下載，`|` 分隔，19,517 列）
      欄位：REGISTRATIENUMMER（RVG 號本體＋平行輸入尾碼「126327//01364」）、SOORT（RVG／RVH／空＝EU 集中許可）、
            PRODUCTNAAM、SMPC_FILENAAM（SmPC PDF 網址）、SMPC_WIJZIG_DATUM、WERKZAMESTOFFEN、HULPSTOFFEN、ATC。
    鍵：許可證快照的 own（「RVG 100915」「EU/1/04/298」）→ 「SOORT 本體」「SOORT 全碼」或 EU 號，完全比對。
    只用單一活性主體的產品（複方的 4.1 講的是複方的適應症，不能當本藥的；照作用機轉那套的同一個道理）。
    只用荷蘭文 SmPC：CBG 少數產品只放英文版（檔名 `_smpc_en.pdf`），那種跳過（本區塊的重點就是在地語言）。
    """
    name = "cbg"
    regulator = "CBG-MEB (Geneesmiddeleninformatiebank)"
    short = "CBG-MEB"
    INDEX_URL = "https://www.geneesmiddeleninformatiebank.nl/metadata.csv"
    MIN_ROWS = 10000

    def load_index(self, cache):
        cache = Path(cache)
        cache.mkdir(parents=True, exist_ok=True)
        p = cache / "cbg_metadata.csv"
        if not p.exists():
            code = _curl(self.INDEX_URL, p)
            if code != "200":
                raise RuntimeError(f"CBG metadata.csv 下載失敗（HTTP {code}）")
        rows = list(csv.DictReader(p.open(encoding="utf-8", newline=""), delimiter="|"))
        if len(rows) < self.MIN_ROWS:   # 讀不到資料就停，不要當成「沒有仿單」
            raise RuntimeError(f"CBG metadata.csv 只有 {len(rows)} 列（少於 {self.MIN_ROWS}），不判定")
        self.idx = {}
        for r in rows:
            soort = (r.get("SOORT") or "").strip()
            nr = (r.get("REGISTRATIENUMMER") or "").strip()
            keys = {f"{soort} {nr.split('//')[0]}", f"{soort} {nr}"} if soort else {nr}
            for k in keys:
                self.idx.setdefault(k, []).append(r)
        self.n_rows = len(rows)
        return self.n_rows

    def candidates(self, licence_ids, status_by_id):
        out = []
        for lid in licence_ids:
            for r in self.idx.get(lid, []):
                url = (r.get("SMPC_FILENAAM") or "").strip()
                if not url or url.lower().endswith("_en.pdf"):
                    continue                      # 只收荷蘭文 SmPC
                subs = [x for x in (r.get("WERKZAMESTOFFEN") or "").split("#") if x.strip()]
                if len(moieties(subs)) != 1:
                    continue                      # 複方不用
                out.append({
                    "licence_id": lid,
                    "url": url,
                    "product": (r.get("PRODUCTNAAM") or "").strip(),
                    "holder": (r.get("HANDELSVERGUNNINGHOUDER") or "").strip(),
                    "doc_date": (r.get("SMPC_WIJZIG_DATUM") or "").strip(),
                    "substances": "#".join(s.strip() for s in subs),
                    "atc": (r.get("ATC") or "").strip(),
                    "excipients": (r.get("HULPSTOFFEN") or "").strip(),
                    "soort": (r.get("SOORT") or "").strip(),
                    "valid": status_by_id.get(lid) == "valid",
                })
        seen, uniq = set(), []
        for c in sorted(out, key=lambda c: (0 if c["valid"] else 1, 0 if c["soort"] == "RVG" else 1,
                                            0 if "geneesmiddeleninformatiebank" in c["url"] else 1,
                                            c["licence_id"])):
            if c["url"] in seen:
                continue
            seen.add(c["url"])
            uniq.append(c)
        return uniq

    def fetch_text(self, cand, cache):
        cache = Path(cache) / "docs"
        cache.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha1(cand["url"].encode("utf-8")).hexdigest()[:16]
        pdf, txt = cache / f"{h}.pdf", cache / f"{h}.txt"
        if not txt.exists():
            if not pdf.exists() or pdf.stat().st_size == 0:
                code = _curl(cand["url"], pdf)
                if code != "200":
                    return "", f"HTTP {code}"
                time.sleep(0.3)
            _pdf_text(pdf, txt)
        if not txt.exists() or not txt.read_text(encoding="utf-8", errors="replace").strip():
            # 下載到的不是 PDF（例如 429／錯誤頁被存成 .pdf）：刪掉壞檔，下次重跑會重新下載
            for f in (pdf, txt):
                f.unlink(missing_ok=True)
            return "", "pdftotext: geen tekstlaag (bestand verwijderd uit de cache)"
        t = txt.read_text(encoding="utf-8", errors="replace")
        return t, hashlib.sha256(t.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- 區塊產生與 gate

def usable_excerpt(cfg, lines):
    """節錄是不是適應症內容（程式判定，不靠人讀）。
    原條件：有在地的適應症字樣（geïndiceerd／behandeling…）。
    2026-12-25 另加一組（原條件不動）：4.1 常常只是一串病名（「Hypertensie.」「angina pectoris」），
    沒有任何適應症動詞；那種只要不是別的段落的內容（劑量、禁忌、警告）就收。"""
    txt = " ".join(lines).strip()
    if not txt:
        return False
    if cfg["indication_words"].search(txt):
        return True
    ni = cfg.get("not_indication")
    return len(txt) >= (cfg.get("excerpt_opts") or {}).get("min_total", 15) and not (ni and ni.search(txt))


def build_block(cfg, src, lines):
    """整個區塊的 markdown（程式產生；gate 會用同一支重算比對）。"""
    quote = "\n".join("> " + md_safe(x) for x in lines)
    lead = cfg["lead"].format(product=md_safe(src["product"]), licence_id=src["licence_id"],
                              section=src["section"], regulator=src["regulator"])
    tail = cfg["tail"].format(title=md_safe(src["title"]), url=src["url"], section=src["section"],
                              licence_id=src["licence_id"],
                              doc_date=src.get("doc_date") or "—", accessed=src["accessed"])
    return f"{cfg['heading']}\n\n{lead}\n\n{quote}\n\n{tail}\n"


def sections_store(cfg):
    return load_json(cfg["sections_file"], {"sections": {}})


def regen(cfg, rec, store=None):
    """依紀錄的 url＋section 重新切出來的原文重算區塊（gate 第 2 項）。
    切段結果存在 config/local_smpc_sections.json（建置時從原始文件切出、連同 sha256），
    這裡用同一支 pick_excerpt 重切節錄並重組整個區塊。"""
    src = rec["sources"][0]
    st = (store if store is not None else sections_store(cfg))["sections"].get(rec["id"])
    if not st:
        raise KeyError(f"{rec['id']}：config/local_smpc_sections.json 沒有這筆的段落原文")
    if st.get("url") != src["url"] or st.get("section") != src["section"]:
        raise ValueError(f"{rec['id']}：紀錄的 url／section 跟存起來的段落原文不符")
    lines = pick_excerpt(cfg, st["text"])
    if not lines:
        raise ValueError(f"{rec['id']}：從存起來的段落原文切不出節錄")
    return build_block(cfg, src, lines)


def _public_pages(cfg):
    for p in sorted(Path(cfg["drugs_dir"]).glob("*.md")):
        t = p.read_text(encoding="utf-8")
        fm = t.split("---", 2)[1] if t.startswith("---") else ""
        if re.search(r"^layout:\s*id_redirect|^noindex:\s*true", fm, re.M) or 'http-equiv="refresh"' in t[:3000]:
            continue
        yield p, t, fm


def live_records(cfg):
    d = load_json(cfg["reviews_file"], {"records": []})
    recs = d["records"] if isinstance(d, dict) else d
    return [r for r in recs if r.get("action") == "section" and r.get("id", "").startswith(cfg["prefix"] + "-")
            and r.get("status") not in ("withdrawn", "superseded", "resolved_by_regeneration", "resolved_by_program")]


def uncertain_items(cfg):
    d = load_json(cfg["uncertain_file"], {"items": []})
    return d.get("items", []) if isinstance(d, dict) else d


def gate_errors(cfg):
    """四項：鍵對不到不准靜默、區塊＝重算結果、沒區塊也沒列待查、同頁兩個同名標題。"""
    errs = []
    try:
        recs = live_records(cfg)
    except Exception as e:
        return [f"{cfg['label']}：讀不到查核紀錄（{e}）"]
    store = sections_store(cfg)
    covered = {r["file"] for r in recs}
    listed = {i.get("file") for i in uncertain_items(cfg)
              if i.get("source") == cfg["uncertain_source"] and i.get("status") in ("open", "unresolvable")}
    pages = list(_public_pages(cfg))
    miss = [p.name for p, _t, _fm in pages if p.name not in covered and p.name not in listed]
    if miss:
        errs.append(f"{cfg['label']}：公開藥物頁沒有在地仿單區塊、也沒列待查 {len(miss)} 頁："
                    f"{'、'.join(miss[:8])}（跑 python3 scripts/build_local_smpc_reviews.py --cache <目錄>，"
                    "再跑 scripts/apply_drug_reviews.py）")
    # 1) 鍵：紀錄一定要帶主管機關自己的編號，而且是從快照的 own 來的（不准名稱比對的退路）
    own = snapshot_own(cfg)
    nokey = [r["id"] for r in recs
             if not (r["sources"][0].get("licence_id") or "").strip()
             or r["sources"][0]["licence_id"] not in own.get(r.get("drug", ""), set())]
    if nokey:
        errs.append(f"{cfg['label']}：紀錄的許可證編號不在本藥許可證快照的清單裡（鍵對不到就不得寫進頁面）"
                    f"{len(nokey)} 筆：{'、'.join(nokey[:8])}")
    # 2) 區塊＝依紀錄的 url＋section 重新切出來的原文
    stale, noquote = [], []
    text_by_file = {p.name: t for p, t, _fm in pages}
    for r in recs:
        try:
            want = regen(cfg, r, store)
        except Exception as e:
            stale.append(f"{r['id']}（{e}）")
            continue
        if r["markdown"].strip() != want.strip():
            stale.append(r["id"])
            continue
        t = text_by_file.get(r["file"])
        if t is not None and want.strip() not in t:
            stale.append(f"{r['id']}（頁面上的區塊跟重算結果不同）")
        st = store["sections"].get(r["id"], {})
        if not st.get("doc_sha256"):
            stale.append(f"{r['id']}（段落原文沒有來源文件的 sha256）")
        if not usable_excerpt(cfg, pick_excerpt(cfg, st.get("text", ""))):
            noquote.append(r["id"])
    if stale:
        errs.append(f"{cfg['label']}：區塊跟「依紀錄的 url＋段落重新切出來的原文」對不起來 "
                    f"{len(stale)} 筆：{'；'.join(stale[:5])}（重跑 scripts/build_local_smpc_reviews.py）")
    if noquote:
        errs.append(f"{cfg['label']}：節錄不是適應症內容 {len(noquote)} 筆：{'、'.join(noquote[:8])}")
    # 3) 同一頁兩個同名標題
    dup = [p.name for p, t, _fm in pages if t.count("\n" + cfg["heading"] + "\n") > 1]
    if dup:
        errs.append(f"{cfg['label']}：同一頁有兩個「{cfg['heading']}」標題 {len(dup)} 頁：{'、'.join(dup[:8])}")
    return errs


def snapshot_own(cfg):
    """{藥: {許可證編號…}}（鍵只能從這裡來）。讀不到就丟例外，不要當成沒有資料。"""
    p = Path(cfg["snapshot"])
    d = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    return {k: set(v.get(cfg.get("snapshot_key", "own")) or []) for k, v in d["drugs"].items()}


def snapshot_status(cfg):
    p = Path(cfg["snapshot"])
    d = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    return {k: (v.get("facts") or {}).get("licenses") or {} for k, v in d["drugs"].items()}


# ---------------------------------------------------------------- 共用 CLI

def main(cfg, argv=None):
    ap = argparse.ArgumentParser(description=cfg["label"])
    ap.add_argument("--cache", default=None, help="主管機關回應快取目錄（當不受信任資料）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", help="--dry-run 時把結果寫到這個檔")
    ap.add_argument("--list", action="store_true", help="只列公開頁有沒有區塊（不連網）")
    ap.add_argument("--check", action="store_true", help="gate：只檢查（不連網）")
    ap.add_argument("--verify", action="store_true", help="重新下載原始文件、重切一次段，確認存起來的段落原文沒有漂移")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("drugs", nargs="*")
    a = ap.parse_args(argv)

    if a.check:
        errs = gate_errors(cfg)
        for e in errs:
            print("  -", e)
        print(f"{cfg['label']}守門：{'✗ ' + str(len(errs)) + ' 項' if errs else '✓'}")
        return 1 if errs else 0

    recs = live_records(cfg)
    have = {r["file"]: r for r in recs}
    unc = load_json(cfg["uncertain_file"], {"items": []})
    items = unc["items"] if isinstance(unc, dict) else unc
    listed = {i.get("file") for i in items
              if i.get("source") == cfg["uncertain_source"] and i.get("status") in ("open", "unresolvable")}
    pages = [(p, t, fm) for p, t, fm in _public_pages(cfg) if not a.drugs or p.stem in a.drugs]

    if a.list:
        for p, _t, _fm in pages:
            print(f"{p.name}\t{'has' if p.name in have else 'uncertain' if p.name in listed else 'missing'}")
        print(f"公開頁 {len(pages)}；已有區塊 {sum(p.name in have for p, _, _ in pages)}；"
              f"列待查 {sum(p.name in listed and p.name not in have for p, _, _ in pages)}")
        return 0

    if not a.cache:
        sys.exit("要給 --cache <目錄>（主管機關回應快取；當不受信任資料）")
    ad = ADAPTERS[cfg["adapter"]](cfg)
    n_index = ad.load_index(a.cache)
    store = sections_store(cfg)

    if a.verify:
        bad = 0
        for r in recs:
            st = store["sections"].get(r["id"])
            src = r["sources"][0]
            if not st:
                print(f"  ✗ {r['id']}：沒有存段落原文")
                bad += 1
                continue
            text, sha = ad.fetch_text({"url": src["url"]}, a.cache)
            if not text:
                print(f"  ✗ {r['id']}：{src['url']} 取不到（{sha}）")
                bad += 1
                continue
            sec = normalize_section(split_section(text, cfg["head_re"], cfg["next_re"]))
            if re.sub(r"\s+", " ", sec).strip() != re.sub(r"\s+", " ", st["text"]).strip():
                print(f"  ✗ {r['id']}：重新切出來的段落跟存起來的不同（來源更新了？重跑建置）")
                bad += 1
            elif sha != st.get("doc_sha256"):
                print(f"  ! {r['id']}：文件 sha256 變了但段落文字相同（來源改了別的段落）")
        print(f"{cfg['label']}：對原始文件重新切段 {len(recs)} 筆，不符 {bad} 筆")
        return 1 if bad else 0

    own, status = snapshot_own(cfg), snapshot_status(cfg)
    added, missing = [], []
    n_hit = 0
    for p, text, fm in pages:
        if p.name in have or (p.name in listed and not a.drugs):
            continue
        n_hit += 1
        drug = p.stem
        name = re.search(r'^title:\s*"?([^"\n]+)"?', fm, re.M)
        name = name.group(1).strip() if name else drug.replace("_", " ")
        ids = sorted(own.get(drug) or [])
        if not ids:
            missing.append({"file": p.name, "drug": drug, "tried": [],
                            "reason": cfg.get("why_no_key", "geen {key} voor dit geneesmiddel in {snap}").format(
                                key=cfg["key_name"], snap=Path(cfg["snapshot"]).name)})
            continue
        cands = ad.candidates(ids, status.get(drug) or {})
        if not cands:
            # adapter 可以自己寫明「為什麼沒有候選」（選用；NZ 的 medsafe 用商品名對照，要逐個寫出
            # 對不到還是對到多筆）。沒有這個方法的 adapter 行為不變。
            detail = getattr(ad, "no_candidate_detail", None)
            tried_x, reason_x = detail(ids) if detail else (ids[:20], cfg["reason_no_candidate"].format(n=len(ids)))
            missing.append({"file": p.name, "drug": drug, "tried": tried_x, "reason": reason_x})
            continue
        chosen, sec, sha, tried = None, "", "", []
        for c in cands[:cfg.get("max_candidates", 6)]:
            t, sha2 = ad.fetch_text(c, a.cache)
            if not t:
                tried.append(f"{c['licence_id']} → {c['url']} ({sha2})")
                continue
            s = normalize_section(split_section(t, cfg["head_re"], cfg["next_re"]))
            if not s.strip():
                lr = cfg.get("doc_lang_re")
                why = (cfg.get("why_wrong_lang", "niet-Nederlandstalig document") if (lr and not lr.search(t))
                       else cfg.get("why_no_section", "geen rubriek {section}").format(section=cfg["section"]))
                tried.append(f"{c['licence_id']} → {c['url']} ({why})")
                continue
            lines = pick_excerpt(cfg, s)
            if not usable_excerpt(cfg, lines):
                tried.append(f"{c['licence_id']} → {c['url']} "
                             + cfg.get("why_unusable", "(rubriek {section} zonder bruikbare tekst)").format(section=cfg["section"]))
                continue
            chosen, sec, sha = c, s, sha2
            break
        if not chosen:
            missing.append({"file": p.name, "drug": drug, "tried": tried or [f"{c['licence_id']} → {c['url']}" for c in cands[:6]],
                            "reason": cfg["reason_no_section"].format(section=cfg["section"])})
            continue
        before = next((b for b in cfg["before"] if re.search(b, text, re.M)), None)
        if not before:
            missing.append({"file": p.name, "drug": drug, "tried": tried,
                            "reason": "geen plek om de rubriek in te voegen (geen van de verwachte kopjes op deze pagina)"})
            continue
        rid = f"{cfg['prefix']}-{a.date.replace('-', '')}-{drug}-1"
        src = {
            "title": cfg["source_title"].format(product=chosen["product"], regulator=getattr(ad, "short", ad.regulator)),
            "url": chosen["url"],
            "section": cfg["section"],
            "regulator": ad.regulator,
            "licence_id": chosen["licence_id"],
            "product": chosen["product"],
            "holder": chosen.get("holder", ""),
            "doc_date": chosen.get("doc_date", ""),
            "substances": chosen.get("substances", ""),
            "atc": chosen.get("atc", ""),
            "accessed": a.date,
            "drug_name": name,
            "lang": cfg["lang"],
            "via": cfg["via"],
        }
        # adapter 要記的額外欄位（選用；NZ 的 medsafe 要記兩邊的品名原文與「以商品名對照」這件事，
        # gate 才能重算）。沒有這個鍵的 adapter 行為不變。
        src.update(chosen.get("src_extra") or {})
        lines = pick_excerpt(cfg, sec)
        store["sections"][rid] = {"url": chosen["url"], "section": cfg["section"],
                                  "doc_sha256": sha, "text": sec}
        added.append({
            "id": rid, "drug": drug, "file": p.name, "action": "section", "before": before,
            "markdown": build_block(cfg, src, lines),
            "summary": cfg["summary"].format(section=cfg["section"], product=chosen["product"]),
            "finding": cfg["finding"],
            "note": cfg["note"].format(section=cfg["section"], regulator=ad.regulator),
            "sources": [src], "checked": a.date,
            "method": cfg["method"],
        })
    print(f"索引 {n_index} 列；命中（還沒處理的公開頁）{n_hit}；新區塊 {len(added)}；找不到來源 {len(missing)}")
    if a.dry_run:
        if a.out:
            Path(a.out).write_text(json.dumps({"added": added, "missing": missing}, ensure_ascii=False, indent=1),
                                   encoding="utf-8")
        return 0
    d = load_json(cfg["reviews_file"], {"records": []})
    (d["records"] if isinstance(d, dict) else d).extend(added)
    dump_json(cfg["reviews_file"], d)
    dump_json(cfg["sections_file"], store)
    seen = {(i.get("file"), i.get("source")) for i in items}
    for m in missing:
        if (m["file"], cfg["uncertain_source"]) in seen:
            continue
        items.append({"file": m["file"], "drug": m["drug"], "source": cfg["uncertain_source"], "status": "open",
                      "added": a.date, "issue": cfg["uncertain_issue"],
                      "searched": [f"{cfg['key_name']}: {x}" for x in (m["tried"] or [cfg.get("none_label", "（geen）")])][:20],
                      "reason": m["reason"]})
    dump_json(cfg["uncertain_file"], unc)
    return 0
