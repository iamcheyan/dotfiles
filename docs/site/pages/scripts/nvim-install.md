> 摘要：区分 init.sh 实际使用的 Neovim 安装入口与仓库里的独立辅助脚本。

# Neovim 安装器

## 随 dotfiles 安装

完整的 `bash init.sh` 初始化 `config/nvim` 子模块，调用其中的 `init.sh --skip-plugins`（如检测到匹配的独立 `~/nvim` 工作树，则调用那里的安装入口）。`--skip-plugins` 保留依赖检查和配置部署，插件交给首次启动时的 lazy.nvim。当前配置要求 Neovim 0.12+ 和 Tree-sitter CLI 0.26.1+。NixOS 用户应在自己的系统配置里满足依赖。

只想安装 Neovim 配置时，可以直接使用独立仓库：

```bash
git clone https://github.com/iamcheyan/nvim.git "$HOME/nvim"
bash "$HOME/nvim/init.sh"
```

## 独立二进制辅助脚本

`scripts/install/install_nvim.sh` **不是** dotfiles `init.sh` 直接调用的入口。它从 Neovim GitHub releases 获取 Linux / macOS 的 x86_64 或 arm64 压缩包：默认查询最新稳定版；`--version <版本>` / `-v` 选择版本号（不带 `v`），`--force` / `-f` 强制重新安装。它自身的旧版检测阈值为 0.11，**不是**当前配置的最低要求。

Linux 上会替换 `~/.local/nvim`；macOS 使用 `~/.local/bin`，并在 `~/.cache/nvim` 解压。不要在未确认路径归属时运行。它与使用版本化安装目录、校验 SHA-256 并保护已有命令的 [nvim-update](nvim-update.html) 不同。安装后用 `command -v nvim` 和 `nvim --version` 核对实际使用的版本。

<!-- lang:en -->

> Summary: Distinguish the installer that dotfiles init actually calls from the separate binary helper.

# Neovim Installer

## Install with dotfiles

A full `bash init.sh` initializes the `config/nvim` submodule and calls its `init.sh --skip-plugins` (or the installer in a matching standalone `~/nvim` worktree, if detected). `--skip-plugins` leaves dependency checks and config setup in place but defers plugin installation to lazy.nvim on first launch. The current config requires Neovim 0.12+ and Tree-sitter CLI 0.26.1+. On NixOS, provide these dependencies in your own system configuration.

To install only the Neovim setup, use its standalone repository:

```bash
git clone https://github.com/iamcheyan/nvim.git "$HOME/nvim"
bash "$HOME/nvim/init.sh"
```

## Separate binary helper

`scripts/install/install_nvim.sh` is **not** the entry point called directly by dotfiles init. It fetches Neovim GitHub release archives for Linux/macOS on x86_64 or arm64. It queries the latest stable release by default; `--version <version>` / `-v` selects a version without the `v` prefix, and `--force` / `-f` forces reinstallation. The helper's older 0.11 version check is **not** the minimum for the current config.

On Linux it replaces `~/.local/nvim`; on macOS it uses `~/.local/bin` and extracts under `~/.cache/nvim`. Check ownership of those paths before running it. This differs from [nvim-update](nvim-update.html), which uses versioned installs, verifies SHA-256, and protects existing unmanaged commands. Check the active binary with `command -v nvim` and `nvim --version` afterward.

<!-- lang:ja -->

> 要約：dotfiles の init が実際に呼ぶインストーラーと、別のバイナリ導入スクリプトの違い。

# Neovim インストーラー

## dotfiles と一緒に導入する

通常の `bash init.sh` は `config/nvim` サブモジュールを初期化し、その `init.sh --skip-plugins` を呼びます。条件を満たす独立した `~/nvim` があれば、そちらを呼びます。`--skip-plugins` でも依存関係の確認と設定の配置を行い、プラグインは初回起動時に lazy.nvim が導入します。現在の設定には Neovim 0.12 以降と Tree-sitter CLI 0.26.1 以降が必要です。NixOS では自分のシステム設定で依存関係を用意します。

Neovim の設定だけを導入する場合は独立リポジトリを使います。

```bash
git clone https://github.com/iamcheyan/nvim.git "$HOME/nvim"
bash "$HOME/nvim/init.sh"
```

## 実行ファイル用の補助スクリプト

`scripts/install/install_nvim.sh` は、dotfiles の init が直接呼ぶ入口**ではありません**。Linux/macOS の x86_64 または arm64 向けに Neovim の GitHub リリースを取得します。既定では最新の安定版を問い合わせます。`--version <バージョン>` / `-v` で `v` を付けずに版を指定し、`--force` / `-f` で再インストールします。この補助スクリプトが確認する古い下限 0.11 は、現在の設定の最低要件**ではありません**。

Linux では `~/.local/nvim` を置き換え、macOS では `~/.local/bin` を使い、`~/.cache/nvim` 以下に展開します。実行前にこれらのパスの管理元を確認してください。版ごとの配置、SHA-256 の照合、管理外のコマンドの保護を行う [nvim-update](nvim-update.html) とは別です。導入後は `command -v nvim` と `nvim --version` で実際に使う実行ファイルを確認します。
