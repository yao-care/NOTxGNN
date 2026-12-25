

## 原適應症取自多成分配方的頁更正（2026-12-01）

用戶 2026-12-01 決定「只改確實錯的那類」：快速總覽原適應症寫的是多成分配方（胺基酸配方、維生素／礦物質複方、感冒或祛痰複方、透析液、心臟停搏液、順勢療法複方等，本藥只是其中一個成分）的適應症或類別原文的頁，逐頁對照證據包全部品項（Release data-20261130-153027）更正：本藥另有自己單方或主成分品項的改成該品項的登記原文，沒有的改成本站「本地資料未記載」寫法。
- 11 頁：threonine、methionine、glutamic_acid、aspartic_acid、glycine、alanine、serine、tryptophan、phenylalanine、histidine、tyrosine。紀錄 `no-lic-20261201y-<藥>-N`：格子 11 筆、description 11 筆（field: description）、正文以配方適應症為前提的推論句加註 11 筆（模型預測與等級不動）。
- 照留：固定複方（本藥只以該複方上市）、本藥自己品項的類別／ATC 原文、拼法不同的本藥品項。`scripts/apply_drug_reviews.py` 加 correct＋field: "description"（照 CHTxGNN）。
- 量測與判讀：母目錄分身以兩支偵測（A：原適應症文字只對得到多成分／診斷用／非本藥品項；B：本藥單方品項找不到支持）全量掃 28 站，A 命中的頁逐頁判讀；更正後同一支偵測重掃，本站剩下的命中都屬照留類。

## 作用機轉紀錄補做（2026-12-01）

- 2026-12-01 補做（用戶要求不留待決事項）：ethinylestradiol 美國只有複方仿單，原節錄的 12.1 句子講的是複方與痤瘡改善的關係、不是本藥作用機轉，`no-moa-20261201-ethinylestradiol-1` 同 id 重發改用 ChEMBL CHEMBL691（Estrogen receptor alpha agonist），前版存 history；`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，41 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 4 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：7 頁、新紀錄 7 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 12 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 的適應症關鍵字是空的（2026-03-29 起），新聞比對不到任何適應症；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 no、在地詞放在 keywords.json 的「no」鍵、Google News hl=no&gl=NO&ceid=NO:no、同義詞語言「Norwegian (Bokmål)」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「Norwegian (Bokmål)」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：854 個預測病名全部處理，收 431 個病名、686 個詞，不收 88 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- 本站原本沒有新聞總覽頁，新增 docs/news.md（標題＝新聞頁的母頁，本站語言）。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 24 則、對到 9 則；新聞頁 藥物 6、適應症 2；關鍵字 863 個（有預測藥物 856、有原適應症藥物 46；太寬的詞 11 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## 在地仿單（SmPC）區塊：EMA 的挪威文 EPAR（2026-12-25）

用戶 2026-12-25 決定：藥物頁差異化改做**在地資料**。頁面既有的作用機轉區塊取自**美國仿單**，
跨站逐字相同、反而加重跨站重複。本站沒有可程式取得的挪威國家級仿單全文庫，但 EMA 的 EPAR 產品資訊
有 25 個語言版，其中挪威文版就是本站語言的官方原文。做法照試點站 NlTxGNN（見 NlTxGNN/CLAUDE.md 同名一節）。

### 架構（母 repo 共用、本站只放薄殼）

| 層 | 檔案 | 內容 |
|----|------|------|
| 共用 | 母 repo `.claude/local_smpc_lib.py` → `tools/txgnn/.claude/`（sync_site_tools.py 同步） | 流程、切段、節錄、區塊產生、紀錄寫入、gate、CLI |
| adapter | 母 repo `.claude/local_smpc_ema.py` → 同上 | EMA 索引、各語言 EPAR PDF 取文字、語言檢查；**一支吃 FI／NO／DE／Eu 四站** |
| 薄殼 | `scripts/build_local_smpc_reviews.py` | 只有一份 `CFG`：adapter 名 `ema`、語言 `no`、段落的挪威文字樣、從快照取哪個欄位當鍵、頁面文字 |

### 取哪一節：4.1 Indikasjon(er)（不是 5.1）

頁面已有取自美國仿單的作用機轉區塊，5.1（藥效學）會重複；4.1 是「這個藥在這裡核准治什麼」，
頁面原本沒有，而且核准適應症各國不一樣。**不翻譯**：原文本來就是挪威文，所以 2026-11-19 的
「當地語言摘要＋英文原文」與 `auto_translate`、譯文 gate 一律不跑，也不相依 claude CLI。

### 來源、鍵與挑選規則

- 索引：EMA `medicines-output-medicines-report_en.xlsx`（2,376 列人用藥）。
- 文件：`https://www.ema.europa.eu/no/documents/product-information/<slug>-epar-product-information_no.pdf`；
  **路徑語言前綴要跟檔名的 `_no` 一致**，取得文字後一律再驗一次文件語言（`doc_lang_re`），不符就列待查。
- 鍵：`snapshots/no_licenses.json.gz` 的 `own`（EMA 產品編號）→ 索引的 `EMA product number` **完全比對**，
  對不到就列待查、**不做名稱比對**。
- 只用 `Medicine status = Authorised`、**單一活性主體**的產品。
- 節錄：`pdftotext -layout`，切 4.1 到 4.2 之間、只用段落所在的那一頁，照原文取 1～4 句、清單一路收完，
  **不改寫、不跳句、不重排**；同一段原文永遠得到同一個節錄。
- 待查清單的原因字串用挪威文（共用程式的預設值是試點站的荷蘭文，本站 CFG 覆寫）。

### 紀錄與 gate

- 紀錄走既有的 `action: section`，id `no-lsmpc-<日期>-<藥>-1`，由 `scripts/apply_drug_reviews.py` 套用；
  切段結果（整段原文＋來源 PDF 的 sha256）存 `config/local_smpc_sections.json`。
- gate：`scripts/check_seo_docs.py` 最後一項（`build_local_smpc_reviews.gate_errors`）五條——
  (1) 紀錄的 EMA 產品編號不在本藥快照的 `own` 裡；(2) 區塊 ≠ 依紀錄的 url＋段落重算的結果；
  (3) 公開頁沒有區塊也沒列待查、同頁兩個同名標題；(4) 沒有 data/ 時只比頁面與紀錄；
  (5) 段落原文或紀錄的語言不是 `no`。六種假資料實測都會擋（改編號、手改頁面、刪紀錄與區塊、
  插第二個標題、移走段落原文、把語言改成 en）。`--check` 走薄殼的 gate_errors，跟 check_seo_docs.py 一致。
- 查不到的進 `docs/_data/drug_reviews_uncertain.json`（source＝`local smpc`），`searched` 逐筆寫明。

### 2026-12-25 結果

公開藥物頁 459：**新區塊 394（85.8%）**、**列待查 65**（394＋65＝459）。
待查原因：63 筆是這個成分的 EMA 編號下沒有現行、單一成分的產品（只有複方，或已不是 Authorised），
2 筆是 EMA 沒有該 slug 的挪威文 PDF（HTTP 404）。
鍵命中率：459/459（100%）公開頁的快照有 EMA 編號、且都對得到索引的列；396 頁（86.3%）有可用候選。

驗證：全量跑不抽樣；另寫一支規則不同的獨立偵測全量掃（引文是否逐字在 PDF 原文裡、語言、編號是否
屬本頁、引文是否落在 4.1 段內、區塊有沒有套到頁面）五項都是 0；`--verify` 對原始 PDF 重新切段 394 筆
不符 0；抽樣讀 3 頁挪威文成品；`scripts/check_seo_docs.py` exit 0；母目錄 `full_check.sh NOTxGNN`
checker 0、skipped 0、row-status 0。
