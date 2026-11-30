# Procoo, Level 1 — 初級指南

## Before using Procoo — 開始使用 Procoo 前

### Download Procoo — 下載 Procoo

Click `install_procoo_qt.bat` to install the dependencies Procoo needs automatically.

點擊 `install_procoo_qt.bat` 即可自動安裝 Procoo 所需的依賴。

Before first use, set the base URL of the LLM service in `config/config.yaml` to use the LLM features.

第一次使用前需在 `config/config.yaml` 設定 LLM 服務的 base URL 方能使用 LLM 功能。

### Open Procoo — 開啟 Procoo

Click `start_procoo_qt.bat` to open Procoo.

點擊 `start_procoo_qt.bat` 即可開啟 Procoo。

### Update Procoo — 更新 Procoo

Click `update_procoo_qt.bat` to update Procoo.

點擊 `update_procoo_qt.bat` 即可更新 Procoo。

Note that a software update may change Procoo's dependencies or API and break existing skills or automations, so unless there is an obvious software problem, updating is not recommended.

請注意，軟體更新可能會更改 Procoo 的依賴或 API，使現有 skill 或 automation 失效，因此除非有明顯軟體問題，並不建議更新軟體。

## Your first chat — 你的第一次對話

### What you see on screen — 你看到的畫面

![001.png](sources/1-1_procoo_nagivation_basic/img/001.png)

When you first open Procoo, you land in an empty panel. From top to bottom, its parts are:

1. Function bar
2. Chat tab bar
3. Transcript area
4. Skill dock
5. Chat status bar
6. Input row

當你第一次開啟 Procoo 後，你會見到一個空白的面板，其各部份為：

1. 功能列

2. 對話標籤列

3. 對話記錄區

4. 技能側欄

5. 對話狀態條

6. 輸入列

### Start a new chat — 開始新對話

If the panel has no chat tabs yet, click `+` in the chat tab bar to create one. Type your message in the input row, then press Enter or click Send.

若面板尚未建立對話標籤，點選對話標籤列上的「+」新增一個。接著在輸入列輸入文字，按 Enter 或點選 Send，即可開始對話。

The LLM you selected starts working. As the return progresses, cards appear in the transcript area: the LLM thinks, calls a tool, reads the result, and writes its answer. The return runs until the LLM decides the task is done.

隨著 LLM 開始運作，對話記錄區會陸續出現卡片：LLM 進行思考、呼叫工具、讀取結果、最後給出回答。LLM 會持續運行，直到它判定任務完成為止。

### Chat cards — 對話卡片

Each part of a return becomes a card in the transcript, in the order it happened. The card type tells you which part of the work it holds.

LLM 回應中的每個環節會在對話記錄區中形成一張卡片，並依發生的順序排列。卡片類型如下：

| Card | Color | What it holds |
|---|---|---|
| User | green | what you sent |
| Thinking | blue | the LLM's reasoning |
| Response | amber | the formal answer |
| Tool Call | magenta | a tool call: the tool name, permission, and arguments |
| Tool Result | magenta | the tool's output |
| Context banner | grey / orange | the content of the Skill in the chat; the initial Skill is a pinned grey card, and if you change the Skill midway, the update is shown as an orange card |

| 卡片 | 顏色 | 內容 |
|---|---|---|
| User | 綠色 | 你所發送的內容 |
| Thinking | 藍色 | LLM 的思考過程 |
| Response | 橙色 | 正式的回答內容 |
| Tool Call | 紫色 | 呼叫工具 |
| Tool Result | 紫色 | 工具的輸出結果 |
| Context banner | 灰色／橙色 | 對話中 Skill 的內容；初始 Skill 為置頂灰色卡片，若中途變更 Skill，更新內容以橙色卡片顯示 |

Every card header shows an icon, a title, the card's token count, and a collapse arrow. While a return is running, only the last twelve cards are expanded. Older cards stay collapsed until you click them.

每張卡片的標題列顯示圖示、標題、該卡的 token 數量與摺疊箭頭。回應執行期間，只有最近 12 張卡片保持展開；更早的卡片會摺疊，點擊後才展開。

The trash icon on a card header deletes the return that the card belongs to. The reload icon on a user card regenerates from that message and discards everything after it.

卡片標題上的垃圾桶圖示會刪除該卡片所屬的整個回應；User 卡片上的重新載入圖示則會從該則訊息重新生成，並捨棄其後的所有內容。

### Chat tab — 對話標籤

![008.png](sources/1-1_procoo_nagivation_basic/img/008.png)

The colored dot on each chat tab shows the current status of that chat:

每個對話標籤上的顏色小點顯示該對話目前的狀態：

| Dot | Status | Meaning |
|---|---|---|
| grey | `EMPTY` | created, no messages yet |
| blue, blinking | `RUNNING` | generating |
| amber, blinking | `WAITING` | generating, paused for a tool approval |
| green | `FINISHED` | has messages, idle |
| red | `ERROR` | last return failed or you stopped it |

| 圓點 | 狀態 | 含義 |
|---|---|---|
| 灰色 | 空白 | 已建立，尚無訊息 |
| 藍色（閃爍） | 執行中 | 正在生成 |
| 橙色（閃爍） | 等待審批 | 生成中，因等待工具審批列而暫停 |
| 綠色 | 已完成 | 已有訊息，目前閒置 |
| 紅色 | 錯誤 | 上一回應失敗，或由你手動停止 |

`+` in the chat tab bar opens a new chat in the same panel. The new chat copies the skills, tool permissions, and LLM of the chat you are on. `×` deletes the chat, and its file cannot be recovered.

對話標籤列上的「+」會在同一面板內開啟新對話，並沿用目前對話的技能、工具權限與 LLM 設定。「×」會刪除該對話，其檔案無法復原。

### Input row — 輸入列

![004.png](sources/1-1_procoo_nagivation_basic/img/004.png)

The input row sits at the bottom of the panel. Type in the box, then press Enter or click Send. While a chat is generating, the Send button becomes Stop.

輸入列位於面板底部。在輸入框輸入文字後，按 Enter 或點選 Send 即可送出訊息。對話生成期間，Send 按鈕會變為 Stop。

When the pointer moves to the bottom-right corner of the input row, hidden controls appear; ticking the checkbox locks the Enter key, so you can type a multi-line message without sending it by mistake. Moving the pointer to the bottom-right corner of the conversation column shows the hidden auto-scroll control; clicking it scrolls the conversation to the bottom. When you manually scroll the conversation column to the bottom, auto-scroll turns on by itself, and clicking it again or scrolling up exits it.

滑鼠指標移至輸入列右下角時，會顯示隱藏的控制項，勾選可鎖定 Enter 鍵，方便輸入多行文字而不致誤送出。滑鼠指標移至對話列右下角會顯示隱藏的自動捲動控制，點選時對話會自動捲動到底部。當使用者手動將對話列捲動到底時會自動開啟自動捲動，再次點選或向上捲動對話時會退出。

Stopping a return keeps the partial transcript and marks the chat as stopped.

停止回應後，已產出的內容會保留，對話標記為已停止。

### Approval bar — 工具審批列

![003.png](sources/1-1_procoo_nagivation_basic/img/003.png)

The approval bar appears above the input row. When the LLM calls a tool set to Ask, generation pauses and the bar names the tool and the arguments it wants to pass.

工具審批列顯示在輸入列上方。當 LLM 呼叫設為 Ask 權限的工具時，生成會暫停，工具審批列會列出工具名稱與其擬輸入的參數。

Approve runs the tool and the return continues. Deny skips the call and tells the LLM that execution was denied.

批准執行工具後，回應會繼續。拒絕執行工具則跳過該次呼叫，並告知 LLM 執行已被拒絕。

Only Ask raises the bar. Allow runs the call straight through, and Block refuses it before the LLM sees anything.

只有 Ask 權限會觸發審批。Allow 權限會直接執行；Block 權限則在 LLM 看到任何內容之前就拒絕。

Approvals belong to a single chat. The chat tab of a chat waiting for one shows an orange dot, so you can find it again after switching chat tabs.

審批只屬於單一對話。正在等待審批的對話標籤會顯示橙色小點，方便你切換對話標籤後找回。

### Chat status bar — 對話狀態條

![002.png](sources/1-1_procoo_nagivation_basic/img/002.png)

The chat status bar sits above the input row. It shows four values for the active chat:

對話狀態條位於輸入列上方，顯示目前對話的四個數值：

| Item | Meaning |
|---|---|
| Activated skill (blue) | number of loaded skills |
| Allow / Ask / Block (green/orange/red) | tool counts in each tool permission |
| LLM | the LLM name this chat uses |
| Tokens | what the chat has produced over all its returns |

| 項目 | 含義 |
|---|---|
| 已啟動（藍） | 已載入的技能數量 |
| Allow／Ask／Block（綠／橙／紅） | 各工具權限下的工具數量 |
| LLM | 該對話使用的 LLM 名稱 |
| Token | 該對話在所有回應累計產出的 token 數量 |

The input token count climbs as the conversation grows, approaching the LLM's context window limit. Once it crosses the configured limit, Procoo asks the LLM to summarise the conversation and starts a new chat from that summary, so the work so far becomes the new chat's opening context.

輸入 token 數量會隨對話增長而上升，逐漸逼近 LLM 的上下文視窗上限。一旦超過設定的上限，Procoo 會請 LLM 摘要對話，並以該摘要開啟新對話，把先前的工作濃縮為新對話的開場上下文。

### Multiple split window — 多分屏視窗

![005.png](sources/1-1_procoo_nagivation_basic/img/005.png)

Procoo supports up to 4 side-by-side split windows. Drag a chat tab to either half of a window to enable split view.

Procoo 支援最多至 4 個並排的分屏視窗。拖曳對話標籤至視窗任何半邊即可啟用分屏。

The chat in each split works independently, which makes parallel multitasking convenient.

每個分屏的對話都是獨立運作，以便利並行的多任務工作。

When the last chat tab in a split is closed, the split closes with it.

當關閉分屏中最後的對話標籤時，分屏會跟隨自動關閉。

---

## Skills — 技能

### Navigating the skill panel — 操作技能側欄

![006.png](sources/1-1_procoo_nagivation_basic/img/006.png)

Each panel has a narrow rail on its right edge. Click the rail to expand the skill dock over the transcript. While the dock is open, drag its left edge to resize it, or click anywhere outside it to close it. Below are its parts:

每個面板的右緣有一條窄軌，點擊後會展開技能側欄。側欄展開時，可拖曳其左邊緣調整寬度，或點擊側欄以外的任意位置關閉。 以下為其各部份：

**Choosing the LLM.** The dropdown lists every LLM and marks the one this chat uses. You can switch the LLM here; the new choice is used on your next input.

1. 選擇 LLM。 此下拉選單列出所有 LLM，並標記目前對話使用的 LLM。你可在此切換 LLM。新選擇的 LLM 會在下一次輸入時使用。

**Preset.** Select a Preset to apply a saved combination of skills and tools quickly. To save the current combination under a name, type a name in the field and click Save. Delete removes the currently selected Preset.

2. Preset。 選取 Preset 即可快速套用已儲存的技能組合和工具設定。 在輸入框中輸入名字後按 Save 可將目前的技能組合與工具設定儲存作 Preset。按 Delete 可刪除目前選擇的 Preset。

**Search.** The search field filters skills by name. Click `×` to clear the search.

3. 搜尋。 搜尋欄可依名稱過濾技能。點擊「×」可清除搜尋。

**Skill list.** Tick and enable skills here; their content and tools are added to the system prompt.

4. 技能列表。 在此可勾選並啟用技能，其內容及工具會加入系統提示詞。

**Tool list.** Choose the permission of each tool here. Allow runs the call directly; Ask pauses at the approval bar before it runs; Block refuses it before the LLM sees anything. Set each tool to the permission that matches how much you trust it.

5. 工具列表。 在此可選擇各工具的權限。Allow 會直接執行；Ask 會在執行前於工具審批列暫停；Block 會在 LLM 看到任何內容之前就拒絕。請依你對工具的信任程度設定對應權限。

**Editor.** The editor gives you a quick window to view and modify the content of a skill.

6. 編輯器。 編輯器提供快速視窗檢視及修改技能內容。

### What a skill is and how it works — 技能是什麼、如何運作

A skill is a package of knowledge you give the LLM so it can do a specific job: the steps to follow, the conventions to respect, and the tools to call. Without it, you would type that context into every conversation. A skill delivers a completed task in concrete form: a file, a database, a document, or an action on your machine. The LLM does the work by following the instructions in `SKILL.md` and calling the tools the skill registers.

什麼是一個「技能」？你可以將技能當作一份事前打包好交付給 LLM 的知識，讓它能完成某項工作：關於該工作，它應遵循的步驟、應遵守的規範、應呼叫的工具等等。沒有技能，你就得在每次對話中重新輸入這些內容，或是要 LLM 每次從頭摸索。

技能是知識與具體文件的融合。它的本體是一個資料夾，內含 `SKILL.md` 檔案，當中寫著你要交代 LLM 的知識或資訊，再配以文件、工具或資料庫等完成工作必要的東西。

In Procoo, skills live under the `capabilities/skills/` directory and are used by ticking them in the skill list in the skill dock.

在 Procoo 此程式中，技能被放在 `capabilities/skills/` 目錄，並在技能側欄的技能列表中勾選使用。

When you tick a skill in the dock, two things happen on every return from then on:

在技能側欄勾選一個技能後，每個回應都會發生兩件事：

1. The skill's full instructions are added to the system prompt that the LLM reads.
2. Each script in the skill's `scripts/` folder is registered as a tool the LLM may call. The LLM reads the script's docstring to learn what the tool does, what arguments it takes, and when to call it.

1. 技能的完整指令會加入系統提示詞，供 LLM 每個回應讀取。
2. 技能 `scripts/` 目錄中的每個腳本，都會註冊為 LLM 可呼叫的工具。LLM 透過 docstring 了解工具的功能、參數與適用時機。

### Two built-in skills — 兩個內建技能

Every Procoo chat loads two skills by default: `basic-ops` and `agent-principle`. Together they turn a raw LLM into an agent that can do work for you.

在 Procoo 中，有兩個預先安裝的技能：`basic-ops` 與 `agent-principle`。這兩個技能共同把原始 LLM 從聊天機械人變成能實際執行工作的代理人。

**basic-ops: basic operations**

**basic-ops：基本操作**

`basic-ops` gives the agent the tools to act on your machine. It registers a set of file tools for reading files and documents, creating and editing files, searching directories, running code or shell commands, and managing a records database.

`basic-ops` 賦予代理人操作本機檔案的能力。它給予代理人一組工具，用於讀取檔案與文件、建立與編輯檔案、搜尋目錄、執行程式碼或 shell 指令，以及管理記錄資料庫。

Without `basic-ops`, the LLM can talk but cannot touch anything on disk. With it, the agent can read your code, edit your files, search your project, run your tests, and store records. That is the difference between a conversation and a worker.

少了 `basic-ops`，LLM 只能對話，無法觸及電腦上的任何內容。有了它，代理人便能讀取程式碼、編輯檔案、搜尋專案、執行測試並儲存記錄。這正是「對話」與「實際執行」的差別。

**agent-principle: the method**

**agent-principle：代理人法則**

`agent-principle` gives the agent a method for approaching work. It describes four phases:

`agent-principle` 賦予代理人一套工作法則，涵蓋四個階段：

| Phase | What it does |
|---|---|
| Align | Before the first step: read the skill and references, confirm the goal, deliverable, checking items, and assumptions. Wait for the user's go-ahead. |
| Proceed | Work to completion on the agreed method. Ask when something is ambiguous; decide when the material settles the question; record the decision. Keep momentum. |
| Check | Verify the work against the checking items agreed in Align. If it falls short, go back to Proceed. |
| Close and learn | Report the outcome and any deviations. Ask what missed the mark. Extract lessons from user corrections and write them into the skill or references after confirmation. |

| 階段 | 內容 |
|---|---|
| 對齊 | 動工前：閱讀技能說明與參考資料，確認目標、產出形式、檢查項目與假設。待使用者確認後再開始。 |
| 推進 | 依約定的方法執行至完成。遇有歧義時提問，材料足以判斷時做出決定並記錄，保持推進。 |
| 檢查 | 以對齊階段約定的檢查項目驗證成果；未達標則回到推進階段。 |
| 結束與學習 | 報告成果與偏離之處，詢問哪些方面未達標。從使用者的回饋中提煉教訓，經確認後寫入技能或參考資料。 |

You trust a worker who confirms what you want before starting, checks their own work before handing it over, and tells you when something goes wrong. The 4 phases do that for the agent: Align confirms the goal with you before any work begins; Proceed asks you only when the stakes are high and moves forward when it can undo the choice; Check runs the output against the criteria you set at the start; Close tells you where it went off track and what it learned, so the same mistake does not happen twice.

你信任一個工作者，是因為他會先確認你要什麼、交付前自己檢視成果、出問題時如實告知。上面四個階段的代理人法則做的就是這些：它要求代理人在動工前跟你確認目標；在推進工作期間，如有風險就提問、答案明確時自行判斷；在交付前用事先設定的標準檢視產出；完結時告知與事前資訊有偏離之處與能改進的部份，使同一錯誤不再重演。

Without `agent-principle`, the LLM charges ahead and reports success regardless. With it, the LLM can become something you can trust.

少了 `agent-principle`，LLM 便會隨意前進，無論輸出了什麼都回報成功。有了它，LLM 才能成為可以信任的存在。

**Together: hands + method = an agent**

**執行能力＋工作方法＝代理人**

`basic-ops` is the capability layer, defining what the agent can do. `agent-principle` is the method layer, defining how the agent approaches work. The LLM alone is a stateless, purely numeric model: you input data, it outputs text. Give it the tools and the method, and it becomes an agent. You hand it a task once, and it runs step after step on its own.

`basic-ops` 給予代理人基本能力，`agent-principle` 給予代理人工作的基本法則。LLM 本身是無狀態的純數字模型：你輸入資料、它輸出文字。賦予它工具與方法，它才能成為一個能自行操作電腦、讀取資料、逐步推進的工作代理人。

### Three things you can put in a skill — 技能可以放的三種東西

A skill is useful because it moves knowledge you would otherwise retype into every conversation into a file the LLM reads once and applies every time. A skill can hold three kinds of content:

技能把原本每次對話都得重新輸入的內容，變成 LLM 日後每次需要時即可套用的常駐知識。技能可容納的內容有三類：

| Type | What it is | Shape |
|---|---|---|
| Procedure | steps for doing a task | "When the user asks to X: step 1, step 2, step 3" |
| Information | context the LLM does not have | "Our deploy pipeline works like this: ..." |
| Script | a program the LLM runs | SKILL.md says "call `collect.py` when the user asks for data"; `collect.py` does the actual work |

| 類型 | 說明 | 形式 |
|---|---|---|
| 程序 | 執行某項任務的步驟 | 「當使用者要求 X 時：步驟一、步驟二、步驟三」 |
| 資訊 | LLM 不具備但應知的背景知識 | 「我們的部署管線運作方式如下：……」 |
| 腳本 | 供 LLM 執行的程式 | SKILL.md 中寫明「使用者要求資料時呼叫 `collect.py`」，由 `collect.py` 執行實際工作 |

A procedure is the set of steps you want the LLM to follow. Information is background knowledge you give the LLM: your naming conventions, your database schema, your company policy. A script is a program you write for the LLM to run. SKILL.md says when to call it and with what arguments, and the code does the actual work.

程序是你希望 LLM 依循的步驟。資訊是你提供給 LLM 的背景知識，例如命名規範、資料庫結構、公司政策。腳本是你撰寫好供 LLM 執行的程式；SKILL.md 只說明呼叫時機與參數，實際工作由程式碼完成。

The point of all three is the same: a skill moves knowledge out of your keyboard and into files on disk, where the LLM reads it and applies it without you retyping it.

三者的共同點是：技能把知識從鍵盤移到磁碟上的檔案中，讓 LLM 讀取後即可套用，不必再由你重複輸入。

### Why skills make the agent better over time — 技能為什麼讓代理人越來越強

"Learning" with skills does not mean retraining the LLM. The weights do not change. When we say the agent learned from a skill, we mean a durable change was made to the skill files on disk, so the next similar task goes better.

在技能的語境中，「學習」不是重新訓練 LLM，LLM 的權重並未改變。當我們說代理人從技能中學到東西時，指的是磁碟上的技能檔案被實質地修改，讓下一次類似的任務執行得更順。

Improving a skill happens through three edit operations. **Append** adds new content, such as a step that came up, an edge case, or a worked example. **Refine** rewrites existing content, such as fixing a wrong step or sharpening a description. **Remove** deletes what is obsolete or harmful, such as dead scripts or outdated steps. A skill that only grows becomes bloated and contradictory, so all three operations are needed.

改進技能有三種編輯操作。**新增**用於補入新出現的步驟、邊界情況或範例；**修正**用於改寫錯誤的步驟，或把描述寫得更清楚；**移除**用於刪除過時或有害的內容，例如失效的腳本或過時的步驟。只增不刪會使技能臃腫且自相矛盾，因此三種操作缺一不可。

These edits follow a loop: act (run the task using the skill), observe (did it succeed, and where did it stumble), diagnose (missing knowledge means append, wrong knowledge means refine, stale knowledge means remove), apply (make the edit), and verify (re-run the task to confirm the change helps and breaks nothing else).

這些編輯構成一個循環：執行（用技能執行任務）、觀察（是否成功、在哪裡卡住）、診斷（知識不足則新增，知識有誤則修正，知識過時則移除）、套用（進行編輯）、驗證（重新執行任務，確認修改有效且未破壞其他部分）。

Over time, a maintained skill set compounds: each task is slightly easier than the last, the skills sharpen, and the agent improves while the weights stay the same.

長遠來看，持續改進的技能集會產生複利效果：每項任務都比前一次略為輕鬆，技能日益精確，代理人持續進步，而 LLM 的權重絲毫未變。

---

## The mindset for building your skill set — 建立技能集的心法

### Why and when to build a skill — 為什麼、何時建技能

The signal is simple: you find yourself pasting the same instructions or context into every conversation. When that happens, ask whether the LLM needs it every time it does this work, and whether writing it down would make the work easier.

什麼時候該建立新技能？非常簡單：當你發現自己每次對話都在輸入相同的指令或背景知識，就該自問：這些內容是不是 LLM 每次做這工作時都需要？把它寫下來是不是會讓工作更加輕鬆？

If the answer is yes, it belongs in a skill as standing knowledge the LLM can read again and again.

若答案是「對」，就該納入技能，成為 LLM 可反覆讀取的常駐知識。

The purpose of a skill is to move knowledge out of your keyboard and into files on disk, where the LLM reads it and applies it on every relevant return without you retyping it.

技能的本質，就是把知識從鍵盤移到磁碟上的檔案中，讓 LLM 在每個相關回應都能讀取並套用，不必再由你重複輸入，讓每一次的工作都更加輕鬆。

### Direct skill — 直接技能

A direct process is a skill whose job is to produce an action or a reading. It either does something, or observes something and reports back.

直接技能的職責很明確：直接去進行一些行為。例如執行某項操作，或是觀測某項狀態並回報結果。

Examples include a script that formats a file, a script that queries a database and returns a summary, and a procedure for cleaning a dataset. The boundary is clear: clear input, one job, clear output. You can test it in isolation without thinking about the rest of your skill set.

程序化批次輸出檔案、查閱文件庫並總結摘要、或整理資料夾，都是直接技能的典型範例。它們的共同特徵是邊界清晰：輸入明確、職責單一、輸出明確，因此可以獨立測試，無須顧慮技能集中的其他部分。

This is the obvious kind, and the first thing most people write. You notice a task you repeat, write down the steps or the script, and you have a direct process.

這也是最好理解的類型，通常是多數人撰寫的第一個技能。當你注意到一項反覆進行的工作，只要寫下步驟或腳本，一個直接技能便成形了。

### Indirect process — 間接技能

An indirect process is a skill whose job is to make other skills work better. It does not produce an action on its own. It holds the context, conventions, templates, and reference data that direct skills need to do their job correctly.

間接技能的職責，與直接技能不同：它本身不明確產出動作，而是讓其他技能運作得更好。它保存的是讓直接技能能正確執行工作所需的背景知識、規範、模板與參考資料。

The signal that you need one is that two direct skills reach for the same piece of context. Instead of copying that context into both, pull it out into a shared indirect skill. Both direct skills then point to it, and when the context changes you change it in one place.

什麼時候需要它？當多個技能都需要同一塊背景知識時，與其把該背景複製到全部技能之中，不如抽離出來，建立一個共用的間接技能。其他技能都指向它，日後背景變更時只需修改一處。

### Grouping skills — 技能整合

As you use it longer and your workload grows, you will find your skill set piling up. For example, you have a workflow that reads a spreadsheet, cleans the data, and writes a summary; you wrote a skill for each step, but you had to tick them one by one every time. Grouping means rewriting these three skills into one pipeline: you start it once, and the three steps run in sequence without ticking each one.

隨著使用時間和工作量的增長，你會發現技能集越積越多。例如，你有一個流程要讀取試算表、清理資料、再寫出摘要，為此你先後為每個步驟寫了技能，但每次都得把它們一一勾選。整合就是把這三個技能重寫在一起，串成一條流程，只要啟動一次，三個步驟便依次跑完，不必每次逐一勾選。

---

## The rest of Procoo — Procoo 的其他部分

### Sessions — 工作階段

![007.png](sources/1-1_procoo_nagivation_basic/img/007.png)

A session is a named group of chats, each with its own panel layout. Sessions live in the title bar. Click the session name to open the session list, where you can switch, create with `+`, or delete.

工作階段是可儲存你對話及其面板配置、可命名的群組。點擊功能列的工作階段名稱即可開啟清單，從中切換、以「+」建立，或刪除既有工作階段。刪除工作階段會同時刪除其下的所有對話。

Use sessions to separate your work contexts: one for coding, one for writing, one for research. Each keeps its own skills, tools, and panel arrangement.

工作階段可用來區隔不同的工作脈絡：一個用於寫程式，一個用於寫作，一個用於研究。每個工作階段各自保有獨立的技能、工具與面板配置。

### Multi-window — 多視窗

`+ Win` in the session list creates a second window that runs a different session, with its own panels, chat tabs, and docks. Both windows read the same session list, so a session created in one appears in the other without a refresh.

清單中的「+ Win」會開啟第二個視窗，執行另一個工作階段；該視窗有自己的面板、對話標籤與技能側欄。兩個視窗共用同一份工作階段清單，因此任一個視窗建立的工作階段，都會立即出現在另一個視窗，不須重新整理。

### Editor — 編輯器

The editor is a separate window with a file tree and a code pane. It opens from three places: Open Editor in the skill dock, Debug on an error notification, and Edit on an automation card. The last two also load the file they refer to.

編輯器是一個獨立視窗，包含檔案樹與程式碼區。開啟途徑有三：技能側欄中的 Open Editor、錯誤通知上的 Debug，以及自動程序卡片上的 Edit。

Files open read-only. Click Edit to unlock the buffer, make your changes, then click Save to write them to disk or Cancel to discard them.

檔案開啟時為唯讀。點選 Edit 可解鎖緩衝區，修改完成後按 Save 寫入磁碟，或按 Cancel 捨棄變更。

### Automation — 自動程序

An automation is a script that runs on a cron schedule or when an HTTP event arrives. It lives under `capabilities/automations/` as a directory containing an `AUTOMATION.py` file.

自動程序是一個依 cron 排程或 HTTP 事件觸發而執行的腳本，存放於 `capabilities/automations/` 目錄下，以一個內含 `AUTOMATION.py` 的資料夾為單位。

The Automation page lists every automation Procoo finds, one card each. A card shows the name, description, activation type, schedule or event, and the result of the last run. The toggle enables or disables the automation. Run now starts it immediately, and the result arrives as a notification. Edit opens its `AUTOMATION.py` in the editor.

Automation 頁面列出 Procoo 找到的所有自動程序項目，各以一張卡片呈現。每張卡片顯示名稱、描述、觸發類型、排程或事件，以及最近一次執行的結果。卡片上的開關用於啟用或停用該自動程序；Run now 會立刻啟動，結果以通知形式呈現；Edit 則在編輯器中開啟其 `AUTOMATION.py`。

Notifications appear on the Notification page with three badges: grey for logs, amber for info, and red for errors. An error card offers a Debug button that opens the failing automation in the editor.

通知顯示於 Notification 頁面，附有三種徽章：灰色代表 Log、橙色代表 Info、紅色代表 Error。錯誤卡片提供 Debug 按鈕，可在編輯器中開啟失敗的自動程序項目。

### Obsidian plugin — Obsidian 外掛

A local control server on port 12841 lets Obsidian open Procoo sessions. A marked span in a note stores a session ID. The context menu can open that session, or start one from the selected text.

本機控制伺服器（連接埠 12841）讓 Obsidian 能開啟 Procoo 工作階段。筆記中標記的文字片段會儲存一個工作階段 ID；透過右鍵選單，可以開啟該工作階段，或從選取的文字建立新的工作階段。

Use it to link your notes to your agent work: write a note, mark the relevant span, and open the session that has been working on it.

這個功能把筆記與代理人的工作串接起來：寫一篇筆記、標記相關片段，然後開啟一直在處理該內容的工作階段。

---

## The config file — 設定檔

All settings live in `config/config.yaml`. To get started, copy the version-controlled template `config/config_template.yaml`.

所有設定都集中在 `config/config.yaml`。開始使用時，請複製版本庫中的範本 `config/config_template.yaml`。

| Section | What it sets |
|---|---|
| `llm` | LLM entries for the dropdown; one has `default: true` |
| `paths` | where skills, automations, and chat data live |
| `limits` | byte / token ceiling that triggers auto-summarisation |
| `agent` | base system prompt + summary prompt |
| `server` / `control_server` / `subagent` | local HTTP server ports and API keys |
| `basic_ops` | service URLs called by `read_file` and `access_db` (OCR, semantic search) |

| 區段 | 用途 |
|---|---|
| `llm` | 下拉選單中的 LLM 清單；其中一個設為 `default: true` |
| `paths` | 技能、自動程序與對話資料的存放路徑 |
| `limits` | 觸發自動摘要的位元組／token 上限 |
| `agent` | 基礎系統提示詞與摘要提示詞 |
| `server` / `control_server` / `subagent` | 本機 HTTP 伺服器連接埠與 API 金鑰 |
| `basic_ops` | `read_file` 與 `access_db` 所呼叫的外部服務網址（OCR、語意搜尋） |
