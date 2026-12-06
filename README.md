# 怪誕深淵放置錄：手機版

- **Android App 下載**：https://github.com/meor-ui/oddabyss/releases/latest （下載 `oddabyss.apk`）
- **網頁版（iPhone／Android 都能用）**：https://meor-ui.github.io/oddabyss/
- 兩邊連同一個多人伺服器（Firebase），可以一起加公會、打世界首領、聊天、互贈。

單機、離線可玩的放置型地城 RPG。這個 repo 每次推送到 `main` 會自動：

1. **打包 Android App（APK）**，放到右側的 **Releases**。
2. **發佈可安裝網頁（PWA）** 到 GitHub Pages，iPhone 和 Android 都能「加入主畫面」離線玩（需要公開 repo）。

## Android 安裝 APK

1. 手機打開這個 repo 的 **Releases**，點最新一版，下載 `oddabyss.apk`。
2. 點下載好的檔案安裝。第一次會要求允許「安裝未知來源的應用程式」，允許瀏覽器或檔案管理員就好。
3. 之後有新版時，重複一樣的步驟直接覆蓋安裝，存檔會保留（所有版本用同一把簽章）。

## iPhone（或 Android）安裝網頁版

1. 用 Safari 打開 `https://<帳號>.github.io/<repo 名稱>/`（Android 用 Chrome）。
2. iPhone：分享按鈕 →「加入主畫面」。Android：右上角選單 →「安裝應用程式」。
3. 打開一次後就會快取起來，之後沒網路也能玩。

## 存檔

存檔在手機裡，App 版、網頁版、電腦版彼此不互通。要搬移進度，到「轉生」頁「匯出存檔」，複製那串文字，再到另一邊「匯入存檔」貼上。
**移除 App 會一起刪掉存檔，移除前請先匯出。**

## 檔案結構

| 路徑 | 內容 |
|---|---|
| `www/index.html` | 遊戲本體（單一 HTML） |
| `www/manifest.webmanifest`、`www/sw.js` | 可安裝網頁設定與離線快取 |
| `www/icons/`、`assets/` | App 圖示與啟動畫面 |
| `capacitor.config.json` | Android App 設定（套件名稱 `com.meorui.oddabyss`） |
| `signing/debug.keystore` | App 簽章。換掉的話，手機上舊版必須移除重裝（存檔會消失） |
| `.github/workflows/build.yml` | 自動打包流程 |

## 更新遊戲

把新版遊戲 HTML 存成 `www/index.html`，並把 `www/sw.js` 裡的 `CACHE` 版本號加一（例如 `oddabyss-v7`），推送到 `main` 即可。

## App 版的玩家互動

### 不需要伺服器：好友卡、禮物碼
遊戲「🤝 公會」分頁的「📮 分享碼」：
- **好友卡**：按「分享我的好友卡」，用 LINE 或任何聊天軟體把那串文字傳給朋友。朋友貼到「兌換」欄，就能把你設成援軍，在試煉、迴廊和世界首領裡幫他打。
- **禮物碼**：每天可以產生 3 個，朋友兌換後拿到寶石和化石；每人每天最多兌換 3 個，同一個碼只能兌換一次。

App 版、網頁版、離線都能用。

### 即時多人：Firebase（已設定好）
目前的設定：Firebase 專案 `oddabyss`（Google 帳號 canyanlin@gmail.com，Spark 免費方案），Firestore 位置在 asia-east1（台灣），已開啟匿名登入，安全規則已發布，`www/firebase-config.js` 也已經填好。下面是當初的設定步驟，換專案時可以參考。

#### 設定步驟
想讓 App 也有公會、世界首領排行、聊天、互贈，可以免費開一個 Google Firebase 專案當伺服器：

1. 到 https://console.firebase.google.com 建立專案（不需要 Google Analytics）。
2. 左側「建構」→ **Authentication** →「開始使用」→「登入方式」啟用 **匿名**。
3. 左側「建構」→ **Firestore Database** →「建立資料庫」，選離你近的地區（例如 asia-east1），用「正式版模式」。
4. Firestore 的「規則」分頁：把 repo 裡的 `firestore.rules` 內容整段貼上並發布。這份規則讓每個人只能改自己的資料。
5. 專案設定（齒輪）→「一般」→ 下方「你的應用程式」新增 **網頁應用程式**，複製 `firebaseConfig` 裡的 `apiKey`、`authDomain`、`projectId`、`appId`。
6. 打開 `www/firebase-config.js`，把 `window.OA_FIREBASE = null;` 改成範例那樣填入你的設定，推送到 `main`。

注意：
- 設定好後，App 版和 GitHub Pages 網頁版的玩家會在同一個伺服器互動。Claude 網頁版的玩家是另一個世界，兩邊不互通。
- 免費方案每天有讀寫上限（目前是讀 5 萬次、寫 2 萬次），幾十個朋友一起玩通常夠用。
- 匿名帳號綁定在裝置上；移除 App 或清除資料後會變成新玩家，公會要重新加入（遊戲存檔仍然用「匯出／匯入」搬移）。
- `apiKey` 本來就會出現在網頁裡，不是密碼；真正保護資料的是第 4 步的規則。
