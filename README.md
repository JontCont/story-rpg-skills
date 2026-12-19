# story-rpg-skills

[繁體中文](#繁體中文) | [English](#english)

[![Security](https://github.com/JontCont/story-rpg-skills/actions/workflows/security.yml/badge.svg)](https://github.com/JontCont/story-rpg-skills/actions/workflows/security.yml)

## 繁體中文

給俯視像素「故事場景 RPG」使用的可重用製作 skills。

這個 repo 放的是**製作方法**，不是某一部作品的內容：分鏡規則、程式手繪像素美術、地圖與角色走位、Discord Activity 嵌入方式，以及交付前檢查清單。個別作品的劇本、地圖與素材放在各自的專案 repo。

### Agent 從這裡開始

1. 先讀 `AGENTS.md`。
2. 依任務讀 `skills/` 底下對應的 skill。
3. 再讀目標專案自己的 `AGENTS.md` 與製作文件。
4. 回報完成前，實際打開成品驗證，不要只看指令或 build 是否成功。

### Skills 一覽

- `skills/story-scene/`：故事場景演出、分鏡、自動播放與點一下進下一句
- `skills/pixel-art/`：程式手繪像素角色、tileset、色票與動畫規格
- `skills/map-blocking/`：房間、電梯、走廊、鏡頭與角色走位
- `skills/discord-activity/`：Discord Activity、Embedded App SDK 與 URL mapping
- `skills/qa-checklist/`：手機版面、授權、隱私與成品驗證

### 公開 repo 規則

這個 repo 是公開的。不要 commit secret、token、password、私人連結、個人資料、私人社群資訊或本機路徑。範例請用 `YOUR_DISCORD_CLIENT_ID` 這類 placeholder，真正的值放在環境變數或 secret manager。

CI 會在每次 push 與 pull request 執行 `tools/security_scan.py`，掃描 secret、私人連結、email、本機路徑與長 ID；掃到就讓檢查失敗。

---

## English

Reusable production skills for top-down pixel story-scene RPGs.

This repository stores the **method**, not the content of one specific work:
storyboard rules, code-drawn pixel art, map blocking and character movement,
Discord Activity integration notes, and QA checklists. Individual story
projects keep their own scripts, maps, and assets in separate repositories.

### Start here for agents

1. Read `AGENTS.md`.
2. Read the skill that matches the task under `skills/`.
3. Read the target project's own `AGENTS.md` and production notes.
4. Verify the live result before reporting completion; a successful command or
   build is not proof by itself.

### Skills

- `skills/story-scene/` - performed story scenes, storyboards, autoplay, and
  click/tap to advance
- `skills/pixel-art/` - code-drawn pixel characters, tilesets, palettes, and
  animation specifications
- `skills/map-blocking/` - rooms, elevators, corridors, camera work, and
  character paths
- `skills/discord-activity/` - Discord Activities, the Embedded App SDK, and
  URL mappings
- `skills/qa-checklist/` - mobile layout, licensing, privacy, and rendered
  output verification

### Public-repository rule

Everything here is public. Never commit secrets, tokens, passwords, private
links, personal data, private community details, or local machine paths.
Use placeholders such as `YOUR_DISCORD_CLIENT_ID` and keep real values in
environment variables or a secret manager.

CI runs `tools/security_scan.py` on every push and pull request to scan for secrets, private links, email addresses, local paths, and long numeric IDs; any finding fails the check.
