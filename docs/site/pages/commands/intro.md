> 摘要：这是一份面向公开 dotfiles 用户的 Linux 命令手册，区分通用命令、Zsh 包装器和平台差异。

# Linux 命令手册

这份手册面向克隆公开 dotfiles 后使用的人，不把某台机器的发行版、硬件、服务或远程入口当成默认前提。

- Shell 可能是 Zsh；公开 `zshrc` 会加载通用别名和可选工具。
- `l`、`f`、`find`、`grep` 等可能由别名或包装函数提供；脚本和 CI 仍应使用明确的原生命令。
- `eza`、`fd`、`ripgrep`、`bat`、`zoxide`、`btop` 等是可选工具，缺少时公开配置应保留回退路径。
- 系统包由当前操作系统负责；公开 `init.sh` 在非 NixOS 平台安装通用依赖，NixOS 依赖应由系统配置声明。

| 需求 | 页面 |
|---|---|
| 文件、目录和文本 | [文件与目录](files.html)、[文本处理](text.html) |
| 搜索内容和路径 | [查找](search.html) |
| 进程和后台作业 | [进程与作业](process.html) |
| 权限与 sudo | [权限与提权](permissions.html) |
| 磁盘与挂载 | [磁盘与挂载](disk.html) |
| 网络、端口和传输 | [网络与传输](network.html) |
| 系统状态和日志 | [系统信息与日志](system.html) |
| 包管理 | [软件包管理](packages.html) |
| tmux、GitHub CLI 和配置链接 | [终端环境实战](our-environment.html) |

## 三条习惯

1. `command --help` 和 `man command` 先于复制命令；
2. 破坏性操作前确认路径、挂载点和备份；
3. 公开配置中的包装器只在交互 Shell 中存在，脚本中使用 `command -v` 和明确的工具路径。

```bash
rg -l 'TODO' . | head -5
find . -maxdepth 2 -type f -name '*.md' -print
```

<!-- lang:en -->

> Summary: A Linux command manual for public dotfiles users, separating general commands, Zsh wrappers and platform-specific behavior.

# Linux Command Manual

This manual is for people cloning the public dotfiles repository. It does not assume a particular machine's distribution, hardware, services or remote access path.

- The shell may be Zsh; the public `zshrc` loads common aliases and optional tools.
- `l`, `f`, `find` and `grep` may be aliases or wrapper functions; scripts and CI should still call native commands explicitly.
- `eza`, `fd`, `ripgrep`, `bat`, `zoxide` and `btop` are optional tools. Public configuration keeps fallbacks when they are absent.
- The operating system owns system packages. Public `init.sh` installs common dependencies on non-NixOS systems; NixOS dependencies belong in the system configuration.

| Need | Page |
|---|---|
| Files, directories and text | [Files and directories](files.html), [Text](text.html) |
| Search paths and content | [Search](search.html) |
| Processes and jobs | [Processes and jobs](process.html) |
| Permissions and sudo | [Permissions](permissions.html) |
| Disks and mounts | [Disks and mounts](disk.html) |
| Network, ports and transfer | [Network and transfer](network.html) |
| System state and logs | [System information and logs](system.html) |
| Package management | [Package management](packages.html) |
| tmux, GitHub CLI and config links | [Terminal environment](our-environment.html) |

## Three habits

1. Read `command --help` and `man command` before copying a command.
2. Confirm paths, mount points and backups before destructive operations.
3. Public wrappers exist in interactive shells only; scripts should use `command -v` and explicit native tools.

```bash
rg -l 'TODO' . | head -5
find . -maxdepth 2 -type f -name '*.md' -print
```

<!-- lang:ja -->

> 要約：公開 dotfiles 利用者向けの Linux コマンド手引きです。一般コマンド、Zsh ラッパー、OS ごとの差を分けて説明します。

# Linux コマンド手引き

公開 dotfiles をクローンして使う人向けの手引きです。特定のマシンのディストリビューション、ハードウェア、サービス、リモート経路を前提にしません。

- Shell は Zsh の場合があり、公開 `zshrc` は共通エイリアスと任意ツールを読み込みます。
- `l`、`f`、`find`、`grep` はエイリアスやラッパーの場合があります。スクリプトや CI では明示的なネイティブコマンドを使います。
- `eza`、`fd`、`ripgrep`、`bat`、`zoxide`、`btop` は任意ツールで、未導入でも公開設定のフォールバックは動作します。
- システムパッケージは OS が管理します。公開 `init.sh` は NixOS 以外で共通依存を導入し、NixOS の依存はシステム設定で宣言します。

| 目的 | ページ |
|---|---|
| ファイル、ディレクトリ、テキスト | [ファイルとディレクトリ](files.html)、[テキスト](text.html) |
| パスと内容の検索 | [検索](search.html) |
| プロセスとジョブ | [プロセスとジョブ](process.html) |
| 権限と sudo | [権限](permissions.html) |
| ディスクとマウント | [ディスクとマウント](disk.html) |
| ネットワーク、ポート、転送 | [ネットワークと転送](network.html) |
| システム状態とログ | [システム情報とログ](system.html) |
| パッケージ管理 | [パッケージ管理](packages.html) |
| tmux、GitHub CLI、設定リンク | [ターミナル環境](our-environment.html) |

## 3 つの習慣

1. コマンドをコピーする前に `command --help` と `man command` を読む。
2. 破壊的な操作の前にパス、マウントポイント、バックアップを確認する。
3. 公開ラッパーは対話 Shell にだけ存在します。スクリプトでは `command -v` と明示的なネイティブツールを使います。

```bash
rg -l 'TODO' . | head -5
find . -maxdepth 2 -type f -name '*.md' -print
```
