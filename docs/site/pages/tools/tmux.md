> 摘要：tmux 是终端复用器，本仓库的配置管真彩色、会话恢复、pane 导航和插件。

# tmux

## 用途

tmux 在终端里创建持久会话：断开 SSH 后进程继续运行，重连后恢复；把终端分成多个 pane 和 window；多人共享同一会话。

本仓库的配置重点在：真彩色、鼠标、vi copy mode、会话恢复、pane 导航。

## 来源与安装

| 项目 | 说明 |
|---|---|
| 来源 | 系统包管理器 |
| 配置 | `config/tmux/tmux.conf` → `~/.config/tmux/tmux.conf` |
| 插件管理 | TPM（tmux plugin manager） |

```bash
# Debian / Ubuntu
sudo apt install tmux
# Arch
pacman -S tmux
# macOS
brew install tmux
```

## 基本用法

```bash
tmux                    # 新建会话
tmux new -s work        # 命名会话
tmux ls                 # 列出会话
tmux attach -t work     # 连接
tmux kill-session -t work
```

在 tmux 里，所有快捷键都要先按 **prefix**（默认 `Ctrl+B`）。

## 本仓库的配置要点

### 真彩色

```tmux
set -g default-terminal "tmux-256color"
set -as terminal-features ",*:RGB"
set -as terminal-overrides ",*:Tc"
```

三行缺一不可：声明 terminfo、告诉应用支持 RGB、覆盖终端能力检测。否则 Neovim 的配色会退化成 256 色近似。

### 鼠标

```tmux
set -g mouse on
```

可以点选 pane、拖动边框调整大小、滚轮滚动。

### vi copy mode

```tmux
setw -g mode-keys vi
```

进入 copy mode 后用 `hjkl` 移动、`v` 选择、`y` 复制。

### 编号从 1 开始

```tmux
set -g base-index 1
setw -g pane-base-index 1
set -g renumber-windows on
```

`base-index` 只影响新窗口。会话恢复后可能仍停在 0，所以配置里有个 `run-shell` 重新编号：

```tmux
run-shell 'tmux list-sessions 2>/dev/null | cut -d: -f1 | while read -r s; do tmux move-window -r -t "$s:" 2>/dev/null || true; done'
```

### 历史与焦点

```tmux
set -g history-limit 200000
set -g focus-events on
```

`focus-events on` 让 Neovim 知道窗口是否聚焦，用于自动保存、autoread 等特性。

### 新窗口继承路径

```tmux
bind c new-window -c "#{pane_current_path}"
```

默认新窗口从 home 开始，改成继承当前 pane 的目录。

### 关闭 extended-keys

```tmux
set -g extended-keys off
```

原因：Kitty 的 CSI-u 协议会把 `Ctrl+J` 编码成 `ESC [ 106 ; 5 u`，远端不认识时会在命令行显示成乱码。关掉后按键仍用兼容编码。

## 本仓库的键位

| 键 | 作用 |
|---|---|
| `Prefix + c` | 新窗口（继承当前路径） |
| `Prefix + %` / `"` | 左右 / 上下分屏（继承当前路径） |
| `Prefix + e` | 在 Neovim 中打开当前分屏全部滚屏内容（末尾定位，按 `q` 退出） |
| `Prefix + B` | 在最近使用的两个 session 之间来回切换 |
| `Prefix + g` | 弹出居中浮动 `lazygit` |
| `Prefix + Alt+t` | 弹出居中临时浮动 Shell |
| `Prefix + Ctrl+y` | 切换当前窗口所有分屏同步输入 |
| `Prefix + T` | 启动 `tmux-thumbs` 屏幕双字母提示标签复制 |
| `Prefix + Tab` | 启动 `extrakto` 用 fzf 模糊提取当前屏幕词条/路径/URL |
| `Prefix + N` / `Alt+N` | 开启 / 取消 `tmux-notify` 后台分屏任务完成提醒 |
| `Prefix + H/J/K/L` | 连续调整当前 pane 大小（每次 5 格） |
| `Prefix + h/j/k/l` | 移动当前 pane 到窗口边缘 |
| `Prefix + m` / `S` | 标记当前 pane / 与已标记的 pane 互换位置 |
| `Prefix + X` | 确认后销毁当前 session 及其持久化快照 |
| `Prefix + x` | 结束当前 pane |
| 右键 / `Alt + 右键` | 打开统一的分屏操作菜单（程序占用鼠标时用 `Alt + 右键`） |

`H/J/K/L` 用 `-r` 声明可重复，按住连续调整。

## TPM 插件

```tmux
set -g @plugin 'tmux-plugins/tpm'
set -g @plugin 'tmux-plugins/tmux-sensible'
set -g @plugin 'hyoretsu/tmux-persist'
set -g @plugin 'tmux-plugins/tmux-continuum'
set -g @plugin 'tmux-plugins/tmux-yank'
set -g @plugin 'christoomey/vim-tmux-navigator'
set -g @plugin 'sainnhe/tmux-fzf'
set -g @plugin 'fcsonline/tmux-thumbs'
set -g @plugin 'laktak/extrakto'
set -g @plugin 'rickstaa/tmux-notify'
```

| 插件 | 作用 |
|---|---|
| tpm | 插件管理器 |
| tmux-sensible | 公认合理的默认值 |
| tmux-persist | 保存/恢复会话 |
| tmux-continuum | 自动保存、自动恢复 |
| tmux-yank | 复制到系统剪贴板 |
| vim-tmux-navigator | `Ctrl+h/j/k/l` 跨 Neovim/tmux 切换 |
| tmux-fzf | fzf 选择 session/window/pane |
| tmux-thumbs | 屏幕文本/路径双字母提示标签无鼠标复制（`Prefix + T`） |
| extrakto | fzf 模糊提取当前屏幕词条并插入或复制（`Prefix + Tab`） |
| tmux-notify | 后台分屏命令完成提醒（`Prefix + N`） |

`init.sh` 会自动安装 TPM 和声明插件。手动安装或补装：`Prefix + I`；更新：`Prefix + U`。

插件路径：

```tmux
run-shell 'tmux set-environment -g TMUX_PLUGIN_MANAGER_PATH "$HOME/.config/tmux/plugins/"'
```

## 会话恢复

```tmux
set -g @persist-strategy-vim 'session'
set -g @persist-strategy-nvim 'session'
```

保存时把 vim/nvim 的运行状态也记录。恢复后有一个钩子重新编号窗口：

```tmux
set -g @persist-hook-post-restore-all 'tmux list-sessions ... tmux move-window -r ...'
```

## 私有覆盖

```tmux
if-shell '[ -f "$HOME/.config/tmux/private.conf" ]' {
  source-file "$HOME/.config/tmux/private.conf"
}
```

文件不存在时静默跳过。公开配置不含私有内容，但允许本机追加。

## 常用命令

```bash
tmux source-file ~/.config/tmux/tmux.conf   # 重载配置
tmux list-sessions                          # 列出会话
tmux list-windows -a                        # 所有窗口
tmux show -g default-terminal               # 查选项
tmux capture-pane -p > scrollback.txt       # 导出当前 pane 内容
```

## 排错

**颜色不对**：三层检查——`echo $TERM`、`tmux show -g default-terminal`、`tmux show -g terminal-features`。

**插件没装**：运行 `bash scripts/install/install_tmux_plugins.sh` 或在 tmux 中按 `Prefix + I`，再检查 `~/.config/tmux/plugins/`。

**`Ctrl+h/j/k/l` 在 Neovim 里不切换 pane**：vim-tmux-navigator 需要 Neovim 侧也有对应插件。Neovim 配置里已包含。

**会话恢复后窗口编号从 0 开始**：后置钩子没执行。检查 `@persist-hook-post-restore-all` 是否被正确设置。

**`Prefix + X` 无反应**：可能和某个插件冲突。`tmux list-keys | grep -w X` 查看实际绑定。

**中文显示宽度错乱**：`tmux-256color` 需要正确编译的 terminfo。检查 `infocmp tmux-256color` 是否可用。

## 完整会话持久化（无需 chezmoi）

`dotlink` 除主配置外，还部署 `restore.conf`、`restore-hooks.conf` 和 `scripts/`。这些文件提供 15 分钟保存、无 attached client 时的全会话保存、退出时的空快照保护、创建会话时的有效快照恢复和可选 Agent 继续会话处理。插件由 `init.sh` 自动安装；使用公开仓库即可获得完整配置。已有插件和快照不会随配置迁移删除。

`private.conf`、`private-after.conf` 只是可选覆盖，不再承载必须由 chezmoi 安装的功能。

`init.sh` 在部署配置后自动安装 TPM 和全部声明插件。缺少 tmux 或 Git 时会跳过；需要单独重试时运行 `bash scripts/install/install_tmux_plugins.sh`。

运行 `tt` 会在当前目录启动隔离的临时 tmux 服务器，使用独立 socket 和临时快照目录。分离最后一个客户端或关闭最后一个窗格后，临时服务器自动销毁，不会读写普通会话快照。完整配置说明见 [config/tmux/README.md](https://github.com/iamcheyan/dotfiles/blob/main/config/tmux/README.md)。

<!-- lang:en -->
> Summary: tmux is a terminal multiplexer; this repository's configuration handles true color, session restoration, pane navigation, and plugins.

# tmux

## Purpose

tmux creates persistent sessions in a terminal: processes keep running after an SSH disconnect and resume when you reconnect; terminals can be split into panes and windows; and multiple people can share a session.

This repository focuses on true color, mouse support, vi copy mode, session restoration, and pane navigation.

## Source and installation

| Item | Description |
|---|---|
| Source | System package manager |
| Configuration | `config/tmux/tmux.conf` → `~/.config/tmux/tmux.conf` |
| Plugin manager | TPM (tmux plugin manager) |

## Basic usage

```bash
tmux                    # 新建会话
tmux new -s work        # 命名会话
tmux ls                 # 列出会话
tmux attach -t work     # 连接
tmux kill-session -t work
```

In tmux, press **prefix** (default `Ctrl+B`) before every shortcut.

## Configuration highlights in this repository

### True color

The three lines are all required: declare terminfo, tell applications RGB is supported, and override terminal capability detection. Without them, Neovim colors fall back to an approximate 256-color palette.

### Mouse

Click to select panes, drag borders to resize them, and scroll with the wheel.

### vi copy mode

In copy mode, use `hjkl` to move, `v` to select, and `y` to copy.

### Start numbering at 1

`base-index` affects only new windows. After session restoration, numbering may still start at 0, so the configuration runs a `run-shell` command to renumber them:

### History and focus

`focus-events on` lets Neovim know whether a window has focus, for features such as automatic saving and autoread.

### New windows inherit the current path

By default, new windows start in home. This changes them to inherit the current pane's directory.

### Disable extended-keys

Reason: Kitty's CSI-u protocol encodes `Ctrl+J` as `ESC [ 106 ; 5 u`. If the remote side does not recognize it, garbled text appears on the command line. When disabled, keys still use compatible encodings.

## Key bindings in this repository

| Key | Effect |
|---|---|
| `Prefix + c` | New window (inherits current path) |
| `Prefix + %` / `"` | Horizontal / vertical split (inherits current path) |
| `Prefix + e` | Open full pane scrollback in Neovim at the bottom (`q` to close) |
| `Prefix + B` | Toggle between the two most recently used sessions |
| `Prefix + g` | Open centered floating `lazygit` popup |
| `Prefix + Alt+t` | Open centered floating shell popup |
| `Prefix + Ctrl+y` | Toggle synchronized input across all panes in the window |
| `Prefix + T` | Launch `tmux-thumbs` two-letter hint labels |
| `Prefix + Tab` | Launch `extrakto` fzf text/path/URL extractor |
| `Prefix + N` / `Alt+N` | Start / cancel `tmux-notify` background command monitoring |
| `Prefix + H/J/K/L` | Continuously resize pane by 5 cells |
| `Prefix + h/j/k/l` | Move pane to the window edge |
| `Prefix + m` / `S` | Mark pane / swap with marked pane |
| `Prefix + X` | Destroy session and its saved snapshots after confirmation |
| `Prefix + x` | End current pane |
| Right-click / `Alt + Right-click` | Open unified pane menu (`Alt + Right-click` bypasses app mouse capture) |

`H/J/K/L` are declared repeatable with `-r`, so you can hold them to resize continuously.

## TPM plugins

| Plugin | Effect |
|---|---|
| tpm | Plugin manager |
| tmux-sensible | Widely accepted sensible defaults |
| tmux-persist | Save/restore sessions |
| tmux-continuum | Automatic save and restore |
| tmux-yank | Copy to the system clipboard |
| vim-tmux-navigator | Switch between Neovim/tmux with `Ctrl+h/j/k/l` |
| tmux-fzf | Use fzf to select a session/window/pane |
| tmux-thumbs | Two-letter hint labels for mouseless copying (`Prefix + T`) |
| extrakto | Fuzzy-extract words/paths/URLs from the pane with fzf (`Prefix + Tab`) |
| tmux-notify | Alert when a background pane command finishes (`Prefix + N`) |

`init.sh` installs TPM and declared plugins automatically. Use `Prefix + I` for a manual install or retry; use `Prefix + U` to update.

## Session restoration

The saved state of vim/nvim is also recorded. A hook renumbers windows after restoration.

## Private overrides

The file is silently skipped if it does not exist. The public configuration contains no private content, but allows local additions.

## Common commands

## Troubleshooting

**Colors look wrong**: Check three layers—`echo $TERM`, `tmux show -g default-terminal`, and `tmux show -g terminal-features`.

**Plugins are missing**: Run `bash scripts/install/install_tmux_plugins.sh` or press `Prefix + I` inside tmux, then check `~/.config/tmux/plugins/`.

**`Ctrl+h/j/k/l` does not switch panes in Neovim**: vim-tmux-navigator also needs the corresponding Neovim plugin. It is included in the Neovim configuration.

**Window numbering starts at 0 after restoration**: The post-restore hook did not run. Check whether `@persist-hook-post-restore-all` was set correctly.

**`Prefix + X` does nothing**: A plugin may conflict. Check the actual binding with `tmux list-keys | grep -w X`.

**Chinese text has incorrect display width**: `tmux-256color` requires correctly compiled terminfo. Check whether `infocmp tmux-256color` works.

## Disposable workspace

Run `tt` from the current directory to launch an isolated temporary tmux server. It uses its own socket and snapshot directory; detaching the last client or closing the final pane destroys the temporary server without reading or overwriting ordinary session snapshots. See [config/tmux/README.md](https://github.com/iamcheyan/dotfiles/blob/main/config/tmux/README.md) for details.

```bash
# Debian / Ubuntu
sudo apt install tmux
# Arch
pacman -S tmux
# macOS
brew install tmux
```

```tmux
set -g default-terminal "tmux-256color"
set -as terminal-features ",*:RGB"
set -as terminal-overrides ",*:Tc"
```

```tmux
set -g mouse on
```

```tmux
setw -g mode-keys vi
```

```tmux
set -g base-index 1
setw -g pane-base-index 1
set -g renumber-windows on
```

```tmux
run-shell 'tmux list-sessions 2>/dev/null | cut -d: -f1 | while read -r s; do tmux move-window -r -t "$s:" 2>/dev/null || true; done'
```

```tmux
set -g history-limit 200000
set -g focus-events on
```

```tmux
bind c new-window -c "#{pane_current_path}"
```

```tmux
set -g extended-keys off
```

```tmux
set -g @plugin 'tmux-plugins/tpm'
set -g @plugin 'tmux-plugins/tmux-sensible'
set -g @plugin 'hyoretsu/tmux-persist'
set -g @plugin 'tmux-plugins/tmux-continuum'
set -g @plugin 'tmux-plugins/tmux-yank'
set -g @plugin 'christoomey/vim-tmux-navigator'
set -g @plugin 'sainnhe/tmux-fzf'
```

```tmux
run-shell 'tmux set-environment -g TMUX_PLUGIN_MANAGER_PATH "$HOME/.config/tmux/plugins/"'
```

```tmux
set -g @persist-strategy-vim 'session'
set -g @persist-strategy-nvim 'session'
```

```tmux
set -g @persist-hook-post-restore-all 'tmux list-sessions ... tmux move-window -r ...'
```

```tmux
if-shell '[ -f "$HOME/.config/tmux/private.conf" ]' {
  source-file "$HOME/.config/tmux/private.conf"
}
```

```bash
tmux source-file ~/.config/tmux/tmux.conf   # 重载配置
tmux list-sessions                          # 列出会话
tmux list-windows -a                        # 所有窗口
tmux show -g default-terminal               # 查选项
tmux capture-pane -p > scrollback.txt       # 导出当前 pane 内容
```

<!-- lang:ja -->
> 要約：tmux はターミナルマルチプレクサです。このリポジトリの設定では True Color、セッション復元、pane 移動、プラグインを扱います。

# tmux

## 用途

tmux はターミナル内に永続セッションを作成します。SSH が切断されてもプロセスは動作し続け、再接続後に復元できます。ターミナルを複数の pane や window に分割でき、複数人で同じセッションを共有することもできます。

このリポジトリでは True Color、マウス、vi copy mode、セッション復元、pane 移動を中心に設定しています。

## 入手元とインストール

| 項目 | 説明 |
|---|---|
| 入手元 | システムのパッケージマネージャー |
| 設定 | `config/tmux/tmux.conf` → `~/.config/tmux/tmux.conf` |
| プラグイン管理 | TPM（tmux plugin manager） |

## 基本的な使い方

```bash
tmux                    # 新建会话
tmux new -s work        # 命名会话
tmux ls                 # 列出会话
tmux attach -t work     # 连接
tmux kill-session -t work
```

tmux では、すべてのショートカットキーの前に **prefix**（既定は `Ctrl+B`）を押します。

## このリポジトリの設定の要点

### True Color

3行すべてが必要です。terminfo を宣言し、アプリケーションに RGB 対応を伝え、端末機能の検出を上書きします。設定しないと Neovim の色は 256 色相当へ劣化します。

### マウス

pane のクリック選択、境界のドラッグによるサイズ変更、ホイールでのスクロールができます。

### vi copy mode

copy mode では `hjkl` で移動し、`v` で選択し、`y` でコピーします。

### 番号を1から開始

`base-index` が適用されるのは新しい window だけです。セッション復元後は番号が0のままの場合があるため、設定では `run-shell` で再採番します。

### 履歴とフォーカス

`focus-events on` により、Neovim が window のフォーカス状態を把握できます。自動保存や autoread などの機能に使われます。

### 新しい window に現在のパスを引き継ぐ

既定では新しい window は home から始まります。この設定では現在の pane のディレクトリを引き継ぎます。

### extended-keys を無効にする

理由：Kitty の CSI-u プロトコルは `Ctrl+J` を `ESC [ 106 ; 5 u` としてエンコードします。リモート側が認識しない場合、コマンドラインに文字化けが表示されます。無効にすると、キーは互換性のある形式で送られます。

## このリポジトリのキー割り当て

| キー | 効果 |
|---|---|
| `Prefix + c` | 新しい window（現在のパスを継承） |
| `Prefix + %` / `"` | 左右 / 上下分割（現在のパスを継承） |
| `Prefix + e` | 現在の pane の全スクロールバックを Neovim で開きます（`q` で終了） |
| `Prefix + B` | 直前に使用した 2 つの session 間を切り替えます |
| `Prefix + g` | `lazygit` のフローティングポップアップを開きます |
| `Prefix + Alt+t` | 一時シェルのフローティングポップアップを開きます |
| `Prefix + Ctrl+y` | ウィンドウ内の全 pane への同時入力を切り替えます |
| `Prefix + T` | `tmux-thumbs` の 2 文字ヒントラベルを起動します |
| `Prefix + Tab` | `extrakto` で画面内の単語・パス・URL を fzf 抽出します |
| `Prefix + N` / `Alt+N` | `tmux-notify` によるバックグラウンド処理完了通知を開始 / 解除します |
| `Prefix + H/J/K/L` | pane を 5 セルずつ連続リサイズします |
| `Prefix + h/j/k/l` | pane をウィンドウ端へ移動します |
| `Prefix + m` / `S` | pane をマーク / マーク済み pane と入れ替えます |
| `Prefix + X` | 確認後に session と保存スナップショットを削除します |
| `Prefix + x` | 現在の pane を終了します |
| 右クリック / `Alt + 右クリック` | 共通の pane メニューを開きます |

`H/J/K/L` は `-r` で連続入力可能にしているため、押し続けてサイズを調整できます。

## TPM プラグイン

| プラグイン | 効果 |
|---|---|
| tpm | プラグインマネージャー |
| tmux-sensible | 広く妥当とされる既定値 |
| tmux-persist | セッションの保存／復元 |
| tmux-continuum | 自動保存と自動復元 |
| tmux-yank | システムのクリップボードへコピー |
| vim-tmux-navigator | `Ctrl+h/j/k/l` で Neovim/tmux 間を移動 |
| tmux-fzf | fzf で session/window/pane を選択 |
| tmux-thumbs | 2 文字ヒントラベルでパスやハッシュをコピー（`Prefix + T`） |
| extrakto | fzf で画面内の単語・パス・URL を抽出（`Prefix + Tab`） |
| tmux-notify | バックグラウンド pane のコマンド完了通知（`Prefix + N`） |

`init.sh` は TPM と宣言済みプラグインを自動インストールします。手動導入や再試行は `Prefix + I`、更新は `Prefix + U` です。

## セッション復元

保存時に vim/nvim の実行状態も記録します。復元後に window の番号を振り直すフックがあります。

## プライベート上書き

ファイルがない場合は何も表示せずスキップします。公開設定にプライベート情報は含めず、ローカルでの追加を許可します。

## よく使うコマンド

## トラブルシューティング

**色が正しくありません**：3段階で確認します—`echo $TERM`、`tmux show -g default-terminal`、`tmux show -g terminal-features`。

**プラグインがありません**：`bash scripts/install/install_tmux_plugins.sh` を実行するか、tmux 内で `Prefix + I` を押し、`~/.config/tmux/plugins/` を確認します。

**Neovim 内で `Ctrl+h/j/k/l` による pane 移動ができません**：vim-tmux-navigator には Neovim 側の対応プラグインも必要です。Neovim 設定には含まれています。

**復元後に window 番号が0から始まります**：復元後フックが実行されていません。`@persist-hook-post-restore-all` が正しく設定されているか確認します。

**`Prefix + X` が反応しません**：プラグインと競合している可能性があります。`tmux list-keys | grep -w X` で実際の割り当てを確認します。

**中国語の表示幅が乱れます**：`tmux-256color` には正しくコンパイルされた terminfo が必要です。`infocmp tmux-256color` が使えるか確認します。

## 使い捨てワークスペース

現在のディレクトリで `tt` を実行すると、独立した一時 tmux サーバーが起動します。専用 socket と一時スナップショット用ディレクトリを使い、最後のクライアントを detach するか最後の pane を閉じると破棄されます。通常のセッション用スナップショットには触れません。詳しくは [config/tmux/README.md](https://github.com/iamcheyan/dotfiles/blob/main/config/tmux/README.md)を参照してください。

```bash
# Debian / Ubuntu
sudo apt install tmux
# Arch
pacman -S tmux
# macOS
brew install tmux
```

```tmux
set -g default-terminal "tmux-256color"
set -as terminal-features ",*:RGB"
set -as terminal-overrides ",*:Tc"
```

```tmux
set -g mouse on
```

```tmux
setw -g mode-keys vi
```

```tmux
set -g base-index 1
setw -g pane-base-index 1
set -g renumber-windows on
```

```tmux
run-shell 'tmux list-sessions 2>/dev/null | cut -d: -f1 | while read -r s; do tmux move-window -r -t "$s:" 2>/dev/null || true; done'
```

```tmux
set -g history-limit 200000
set -g focus-events on
```

```tmux
bind c new-window -c "#{pane_current_path}"
```

```tmux
set -g extended-keys off
```

```tmux
set -g @plugin 'tmux-plugins/tpm'
set -g @plugin 'tmux-plugins/tmux-sensible'
set -g @plugin 'hyoretsu/tmux-persist'
set -g @plugin 'tmux-plugins/tmux-continuum'
set -g @plugin 'tmux-plugins/tmux-yank'
set -g @plugin 'christoomey/vim-tmux-navigator'
set -g @plugin 'sainnhe/tmux-fzf'
```

```tmux
run-shell 'tmux set-environment -g TMUX_PLUGIN_MANAGER_PATH "$HOME/.config/tmux/plugins/"'
```

```tmux
set -g @persist-strategy-vim 'session'
set -g @persist-strategy-nvim 'session'
```

```tmux
set -g @persist-hook-post-restore-all 'tmux list-sessions ... tmux move-window -r ...'
```

```tmux
if-shell '[ -f "$HOME/.config/tmux/private.conf" ]' {
  source-file "$HOME/.config/tmux/private.conf"
}
```

```bash
tmux source-file ~/.config/tmux/tmux.conf   # 重载配置
tmux list-sessions                          # 列出会话
tmux list-windows -a                        # 所有窗口
tmux show -g default-terminal               # 查选项
tmux capture-pane -p > scrollback.txt       # 导出当前 pane 内容
```
