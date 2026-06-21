# Codex Discord Image Bot

這是一個簡單的 Discord bot。

## 指令

- `!癌末`：從一般圖片和大獎格裡隨機抽。
- `!癌末大獎`：直接從大獎圖片資料夾隨機發一張。

## 抽獎機率

`!癌末` 的大獎不是 50%。

抽池規則是：

- `images/` 裡的每一張一般圖片各算 1 格。
- `jackpot_images/` 整個大獎池合起來算 1 格。

例如 `images/` 有 9 張一般圖，大獎機率就是：

```text
1 / (9 + 1) = 10%
```

如果抽到大獎格，bot 會再從 `jackpot_images/` 裡隨機挑一張，並傳送 `恭喜中大獎`。

## 資料夾

- `images/`：一般圖片放這裡。
- `jackpot_images/`：大獎圖片放這裡。

支援格式：

- `.png`
- `.jpg`
- `.jpeg`
- `.gif`
- `.webp`

## .env 設定

`.env` 裡請保留你的 Bot Token，並確認其他設定像這樣：

```env
DISCORD_TOKEN=你的BotToken
TRIGGER_COMMAND=!癌末
JACKPOT_COMMAND=!癌末大獎
IMAGE_DIR=images
JACKPOT_IMAGE_DIR=jackpot_images
JACKPOT_MESSAGE=恭喜中大獎
```

`DISCORD_TOKEN` 要貼 Discord Developer Portal 裡 Bot 頁面的 Token，不是應用程式 ID、公開金鑰或 URL。

## 安裝與啟動

用 Python 3.13 建立虛擬環境：

```powershell
cd C:\claude_projects\codex-discord-image-bot
py -3.13 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

啟動 bot：

```powershell
cd C:\claude_projects\codex-discord-image-bot
.\.venv\Scripts\python bot.py
```

看到類似這樣代表成功：

```text
Logged in as 你的Bot名稱
Trigger command: !癌末
Jackpot command: !癌末大獎
Image folder: ...
Jackpot image folder: ...
```

## Discord Developer Portal 設定

因為這個 bot 要讀取使用者輸入的文字，所以要開啟 Message Content Intent：

1. 打開 Discord Developer Portal。
2. 進入你的 Application。
3. 左邊點 `Bot`。
4. 找到 `Privileged Gateway Intents`。
5. 開啟 `Message Content Intent`。
6. 儲存設定。

邀請 bot 到伺服器時，至少需要這些權限：

- `View Channels`
- `Send Messages`
- `Attach Files`
- `Read Message History`

## 常見問題

### 出現 `Improper token has been passed`

代表 `.env` 裡的 `DISCORD_TOKEN` 不正確。請到 Developer Portal 的 `Bot` 頁面重新 `Reset Token`，複製新的 Bot Token。

### 出現 `ModuleNotFoundError: No module named 'audioop'`

請重新安裝需求套件：

```powershell
cd C:\claude_projects\codex-discord-image-bot
.\.venv\Scripts\python -m pip install -r requirements.txt
```

`requirements.txt` 已經包含 Python 3.13 需要的 `audioop-lts`。

### `!癌末` 沒反應

請確認 `.env` 裡的 `TRIGGER_COMMAND` 是：

```env
TRIGGER_COMMAND=!癌末
```

如果終端機或檔案看起來變成亂碼，請用記事本重新打一次這行。
