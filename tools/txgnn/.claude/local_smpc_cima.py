"""在地仿單 adapter：`cima`（西班牙 AEMPS CIMA）—— ESTxGNN 用（2026-12-25）。

為什麼單獨一個檔：共用流程在 `.claude/local_smpc_lib.py`，adapter 各寫一支、用 `@L.register` 掛進去，
這樣各條線（ES／FR、Ca／NZ、EMA）同時加 adapter 不會互相改到同一個檔。

來源與鍵：
  索引   https://cima.aemps.es/cima/rest/medicamentos?pagina=N（公開 REST、免金鑰，每頁 200 筆、約 129 頁）
         欄位用到：nregistro、nombre、labtitular、comerc、vtm（虛擬治療成分，複方寫成「a + b」）、
         formaFarmaceutica、docs[]（tipo 1＝Ficha técnica，secc＝True 代表有分節版、fecha＝毫秒時間戳）。
  內文   https://cima.aemps.es/cima/rest/docSegmentado/contenido/1?nregistro=<號>&seccion=4.1
         回傳 JSON 陣列 [{seccion, titulo, contenido(HTML), orden}]。**不用切段、不用 pdftotext**，
         所以薄殼的 head_re 只是「從頭開始」、next_re 永遠不比中（共用流程一個字都不用改）。
  鍵     snapshots/es_licenses.json.gz 的 own（nregistro，例「81012」「1221706001」）→ 索引完全比對。
         對不到就列待查，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

只用單一活性主體的產品：vtm.nombre 以「+」分隔（「abacavir + lamivudina」＝複方），
去重音後以前綴相含收斂（共用程式的 moieties()），> 1 就是複方、不用——複方的 4.1 講的是複方的適應症。
"""
import hashlib
import html as _html
import json
import re
import subprocess
import time
from pathlib import Path

import local_smpc_lib as L

_TAG = re.compile(r"<[^>]+>")
_BLOCK_END = re.compile(r"</(?:p|div|li|tr|h[1-6]|td|th)\s*>", re.I)
_BR = re.compile(r"<br\s*/?>", re.I)
_LI = re.compile(r"<li[^>]*>", re.I)


def html_to_text(raw):
    """CIMA 的 contenido（HTML）→ 純文字：每個段落（<p>／<div>／<li>）各自成段，不另外加項目符號、段間空一行。
    共用程式的 unwrap() 看到空行就不把兩段接起來，所以一段＝一個邏輯行（原文一字不改）。"""
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    s = _LI.sub("\n\n", s)
    s = _BR.sub("\n", s)
    s = _BLOCK_END.sub("\n\n", s)
    s = _TAG.sub("", s)
    s = _html.unescape(s).replace("\u00a0", " ").replace("\u200b", "")
    out = []
    for para in s.split("\n\n"):
        t = re.sub(r"[ \t]+", " ", para.replace("\n", " ")).strip()
        if t:
            out.append(t)
    return "\n\n".join(out)


@L.register
class CIMA(L.Adapter):
    name = "cima"
    regulator = "AEMPS (CIMA)"
    short = "AEMPS CIMA"
    LIST_URL = "https://cima.aemps.es/cima/rest/medicamentos?pagina={page}"
    SEC_URL = "https://cima.aemps.es/cima/rest/docSegmentado/contenido/1?nregistro={nr}&seccion={sec}"
    FT_URL = "https://cima.aemps.es/cima/dochtml/ft/{nr}/FT_{nr}.html"
    MIN_ROWS = 20000

    def load_index(self, cache):
        cache = Path(cache)
        cache.mkdir(parents=True, exist_ok=True)
        p = cache / "cima_medicamentos.json"
        if not p.exists():
            rows, page, total = [], 1, None
            while True:
                tmp = cache / "_cima_page.json"
                code = L._curl(self.LIST_URL.format(page=page), tmp)
                if code != "200":
                    raise RuntimeError(f"CIMA /medicamentos 第 {page} 頁下載失敗（HTTP {code}）")
                d = json.loads(tmp.read_text(encoding="utf-8"))
                got = d.get("resultados") or []
                total = d.get("totalFilas", total)
                rows += got
                if not got or len(rows) >= (total or 0):
                    break
                page += 1
                time.sleep(0.2)
            if total is None or len(rows) < total:
                raise RuntimeError(f"CIMA 清單只拿到 {len(rows)}／{total} 筆，不判定")
            p.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        rows = json.loads(p.read_text(encoding="utf-8"))
        if len(rows) < self.MIN_ROWS:   # 讀不到資料就停，不要當成「沒有仿單」
            raise RuntimeError(f"CIMA 清單只有 {len(rows)} 筆（少於 {self.MIN_ROWS}），不判定")
        self.idx = {str(r.get("nregistro") or "").strip(): r for r in rows if r.get("nregistro")}
        return len(rows)

    def candidates(self, licence_ids, status_by_id):
        sec = self.cfg["section"].split()[0]
        out = []
        for lid in licence_ids:
            r = self.idx.get(str(lid).strip())
            if not r:
                continue
            vtm = ((r.get("vtm") or {}).get("nombre") or "").strip()
            if not vtm or len(L.moieties(re.split(r"\s*\+\s*", vtm))) != 1:
                continue                      # 沒有 vtm 或複方：4.1 講的不是本藥
            ft = next((d for d in (r.get("docs") or []) if d.get("tipo") == 1 and d.get("secc")), None)
            if not ft:
                continue                      # 沒有分節版的 ficha técnica
            fecha = ft.get("fecha") or 0
            out.append({
                "licence_id": str(lid).strip(),
                "url": self.SEC_URL.format(nr=lid, sec=sec),
                "doc_url": self.FT_URL.format(nr=lid),
                "product": (r.get("nombre") or "").strip(),
                "holder": (r.get("labtitular") or "").strip(),
                "doc_date": time.strftime("%Y-%m-%d", time.gmtime(fecha / 1000)) if fecha else "",
                "substances": vtm,
                "atc": "",
                "form": ((r.get("formaFarmaceutica") or {}).get("nombre") or "").strip(),
                "marketed": bool(r.get("comerc")),
                "fecha": fecha,
                "valid": status_by_id.get(str(lid).strip()) == "valid",
            })
        # 有效在前 → 已上市在前 → 仿單新的在前 → 登記號（確定性的排序，gate 重算才會一致）
        return sorted(out, key=lambda c: (0 if c["valid"] else 1, 0 if c["marketed"] else 1, -c["fecha"], c["licence_id"]))

    def fetch_text(self, cand, cache):
        cache = Path(cache) / "docs"
        cache.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha1(cand["url"].encode("utf-8")).hexdigest()[:16]
        raw = cache / f"{h}.json"
        if not raw.exists():
            code = L._curl(cand["url"], raw)
            if code != "200":
                raw.unlink(missing_ok=True)
                return "", f"HTTP {code}"
            time.sleep(0.2)
        try:
            d = json.loads(raw.read_text(encoding="utf-8"))
        except Exception:
            raw.unlink(missing_ok=True)
            return "", "respuesta no es JSON (archivo borrado de la caché)"
        if not isinstance(d, list) or not d:
            return "", "la sección no está en la ficha técnica de CIMA"
        t = html_to_text(d[0].get("contenido") or "")
        if not t.strip():
            return "", "sección vacía en CIMA"
        return t, hashlib.sha256(t.encode("utf-8")).hexdigest()
