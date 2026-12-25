#!/usr/bin/env python3
"""藥物頁的「在地仿單（SmPC）」區塊 —— NOTxGNN 薄殼（2026-12-25 建）。

共用程式在母 repo `.claude/local_smpc_lib.py`，adapter 在 `.claude/local_smpc_ema.py`，
兩份都由 .claude/sync_site_tools.py 同步到 `tools/txgnn/.claude/`；本檔只給一份設定
（adapter 名、語言、段落的在地字樣、從許可證快照取哪個欄位當鍵、頁面文字），
不重複實作抓取、切段、節錄、gate。做法與理由同 NlTxGNN 試點（2026-12-25）。

為什麼取 4.1（Indikasjoner）：頁面上原本沒有任何地方寫「這個藥核准治什麼」（快速總覽的原適應症格
是許可證快照的品項數句子，沒有適應症文字）；5.1 講的是藥效學／作用機轉，跟頁面既有的作用機轉區塊
（取自美國 FDA 仿單）重複。核准適應症各國不同，是最不會跨站重複的一段文字。
**不翻譯**：原文本來就是挪威文（本站語言），所以 2026-11-19 的「當地語言摘要＋英文原文」與
auto_translate、譯文 gate 一律不跑，也不相依 claude CLI。

鍵：`snapshots/no_licenses.json.gz` 的 own（EMA product number「EMEA/H/C/000252」）
  → EMA medicines report 完全比對。對不到就列待查，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

用法：見 FITxGNN／NlTxGNN 同名檔（--cache／--list／--check／--verify）。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_ema as EMA  # noqa: E402,F401

DOCS = ROOT / "docs"

CFG = {
    "site": "NOTxGNN",
    "label": "在地仿單（SmPC）區塊",
    "adapter": "ema",
    "lang": "no",
    "prefix": "no-lsmpc",
    "key_name": "EMA-produktnummer",
    "heading": "## Godkjente indikasjoner (EMA, norsk preparatomtale)",
    "before": [r"^## Cytotoksisitet\b", r"^## Sikkerhets\S*\b", r"^## Konklusjon\b",
               r"^<!-- review:begin log -->", r"^## Kontrollogg\b", r"^## Ansvarsfraskrivelse\b"],
    "section": "4.1 Indikasjon(er)",
    "head_re": re.compile(r"^[ \t\x0c]*4[.,]?1[.)]?[ \t]*\n?\s*Indikasjon(?:\(er\)|er|)[ \t]*:?[ \t]*$", re.M),
    "next_re": re.compile(r"^[ \t\x0c]*4[.,]?2[.)]?(?:[ \t]|\n)", re.M),
    "excerpt_opts": {"min_len": 60, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8},
    "junk_re": re.compile(r"^(?:Side\s*\d|EMA/|EMEA/)", re.I),
    "indication_words": re.compile(
        r"indisert|indikasjon|behandling|behandlingen|forebygging|profylakse|lindring|brukes|"
        r"benyttes|beregnet|diagnost|vaksin|substitusjon|anestesi|voksne|pasienter|barn", re.I),
    # 原條件不動，另加一組：4.1 有時只是一串病名，沒有任何適應症動詞
    "not_indication": re.compile(r"^\s*(?:Dosering|Kontraindikasjon|Overfølsomhet|Advarsler|"
                                 r"Anbefalt dose|Administrasjonsmåte)", re.I),
    "snapshot": ROOT / "snapshots" / "no_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "Fant ingen norskspråklig preparatomtale punkt 4.1 for denne siden",
    "doc_lang_re": re.compile(r"PREPARATOMTALE|Indikasjon|Dosering og administrasjonsmåte"),
    # 找不到來源時寫進待查清單的原因（共用程式的預設值是試點站的荷蘭文，這裡改成本站語言）
    "why_wrong_lang": "ikke et norskspråklig dokument (EMA leverte en annen språkversjon)",
    "why_no_section": "ingen punkt {section}",
    "why_unusable": "(punkt {section} uten brukbar tekst)",
    "why_no_key": "ingen {key} for dette legemidlet i {snap}",
    "max_candidates": 4,
    "via": "EMA, medicines report (xlsx) + EPAR-preparatomtale (PDF)",
    "lead": ("Teksten nedenfor er sitert ordrett fra punkt {section} i den norske preparatomtalen (SPC) "
             "for {product} (EMA-produktnummer {licence_id}), slik {regulator} har publisert den. "
             "Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. "
             "Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon."),
    "tail": ("Kilde: [{title}]({url}), punkt {section}; EMA-produktnummer {licence_id}; "
             "preparatomtale oppdatert {doc_date}; lest {accessed}."),
    "source_title": "{product} — preparatomtale ({regulator})",
    "summary": "Punkt {section} i den norske preparatomtalen for {product} lagt inn som sitat",
    "finding": ("頁面原本沒有挪威文核准適應症的原文（快速總覽只有許可證品項數，沒有適應症文字）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 EMA 的挪威文 EPAR preparatomtale 4.1 原文節錄補上一個區塊，"
                "附可點的出處、EMA 產品編號、更新日與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("Den godkjente indikasjonen sto ikke i dataene som er samlet for denne rapporten; "
             "dette punktet siterer punkt {section} i den norske preparatomtalen ({regulator})."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py、local_smpc_ema.py）",
    "reason_no_candidate": ("ingen godkjent enkeltvirkestoff-preparat blant de {n} EMA-produktnumrene for "
                            "dette legemidlet (kombinasjonspreparater brukes ikke)"),
    "reason_no_section": "de norske preparatomtalene som ble funnet har ingen brukbar {section}",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用：共用四項＋本 adapter 的語言檢查（第五項）。"""
    return L.gate_errors(CFG) + EMA.lang_gate_errors(CFG)


if __name__ == "__main__":
    # --check 走本檔的 gate_errors（共用四項＋語言那一項）；共用程式的 main 只跑共用四項，
    # 兩邊要一樣，不然命令列看起來過了、check_seo_docs.py 卻擋。
    if "--check" in sys.argv[1:]:
        _errs = gate_errors()
        for _e in _errs:
            print("  -", _e)
        print(f"{CFG['label']}守門：{'✗ ' + str(len(_errs)) + ' 項' if _errs else '✓'}")
        sys.exit(1 if _errs else 0)
    sys.exit(L.main(CFG))
