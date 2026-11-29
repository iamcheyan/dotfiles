> 摘要：init.sh 的执行顺序、平台分支、Atuin 修复和覆盖风险。

# init.sh

在 `$HOME/dotfiles` 中运行 `bash init.sh`。`--minimal` 和 `--repair` 可组合；两者都不是预览，未知参数会被忽略。详情见[选项](../start/options.html)。

## 执行顺序

| 步骤 | 动作 |
|---|---|
| 1 | 优先定位 `$HOME/dotfiles`，其次检查当前目录。找不到会退出；dotlink 仍固定使用默认目录 |
| 2–3 | 检查 Zsh、安装基础工具；Debian 分支按配置的软件源筛选可用包 |
| 3.5 | 配置 Git 递归更新并初始化子模块，跳过 `config/ranger/` 下的子模块 |
| 4 | 准备 `$HOME/.zinit/bin`，尝试更新 Atuin；`--repair` 会追加修复 |
| 5–6 | 检查 fnm 和 fzf；已找到 fzf 就不升级 |
| 7 | 执行 `dotlink link`，然后在 Git 和 tmux 可用时安装 TPM 与声明的插件 |
| 8 | 单独检查/创建 `~/.zshrc` 链接 |
| 9–10 | 调用 Neovim 的 `init.sh --skip-plugins`，再装字体；轻量模式跳过这两步 |
| 11 | 处理额外工具，包括 Linux 上的 Docker 安装流程，以及 gh-dash、pay-respects 等；不安装 Zellij |

最后，如果找到 Zsh 且 `$SHELL` 不是其路径，脚本询问是否切换并更改登录 shell；接受后可能修改 `/etc/shells` 并调用 `chsh`。多数步骤由 `run_step` 执行，报告失败时通常只警告后继续；完成提示不是成功证明。参照[安装后核对](../start/verify.html)。

### 平台

Linux 依次探测 NixOS、apt（Debian/Ubuntu）、dnf/yum（Fedora/RHEL 系）、pacman（Arch 系）和 xbps（Void）。macOS 的软件包分支用 Homebrew。NixOS 跳过基础包、fnm、fzf、字体和额外工具安装，继续处理用户配置、链接和插件；在自己的 NixOS 配置中提供依赖。完整模式仍调用 Neovim 的安装入口，由它检查 NixOS 依赖。Ranger 配置会链接，但 Ranger 不自动安装。

## Atuin 更新与修复

检测到 Atuin 才尝试更新。已有 `$HOME/.atuin/bin/atuin` 时优先使用它；dpkg 管理的版本会尝试用 apt 升级，版本仍低于 `18.13.6` 或无法识别时尝试官方用户级安装器；其他情况尝试 `atuin update`。

`--repair` 还检查 Atuin、broot 的已知 Zinit 插件损坏，以及 Atuin 迁移 `20260224000100` 的特定错误。命中该错误时只会移动默认的 `$HOME/.local/share/atuin/history.db`，不处理自定义 `db_path`。旧库留在时间戳备份中，新库会在下次使用时建立。先升级到 Atuin `18.13.6` 或更新并核对 `type -a atuin`，再考虑恢复旧历史。

## 覆盖与回滚

脚本可能在参数解析和启动警告之前修正现有的 Docker apt 源配置。启动警告和三秒倒计时不会等待同意。`init.sh` 为 dotlink 启用 `~/dotfiles_backup_YYYYMMDD_HHMMSS`，空备份目录会删除；它不是快照，不保存旧链接，也不覆盖单独的 `.zshrc` 处理或系统改动。运行前先核对[映射与备份](dotlink.html)，独立保存现有配置。完整回滚需要[安装前检查点](cleanup.html)。日常更新参照[更新流程](../maintenance/update.html)，无需重跑安装器。

<!-- lang:en -->

> Summary: The init.sh execution order, platform branches, Atuin repair, and replacement risks.

# init.sh

Run `bash init.sh` from `$HOME/dotfiles`. `--minimal` and `--repair` can be combined. Neither is a preview, and unknown arguments are ignored. See [options](../start/options.html).

## Execution order

| Step | Action |
|---|---|
| 1 | Prefer `$HOME/dotfiles`, then check the current directory. Exit if neither is a checkout; dotlink still uses the default path |
| 2–3 | Check Zsh and install base tools; the Debian branch filters packages by availability in configured repositories |
| 3.5 | Configure recursive Git updates and initialize submodules, skipping those under `config/ranger/` |
| 4 | Set up `$HOME/.zinit/bin` and try updating Atuin; `--repair` adds repair checks |
| 5–6 | Check fnm and fzf; if fzf is found, do not upgrade it |
| 7 | Run `dotlink link`, then install TPM and declared plugins if Git and tmux are available |
| 8 | Check/create the `~/.zshrc` link separately |
| 9–10 | Call Neovim's `init.sh --skip-plugins`, then install fonts; minimal mode skips both |
| 11 | Handle extras, including the Docker installation step on Linux, gh-dash, and pay-respects; does not install Zellij |

At the end, if Zsh is found and `$SHELL` differs from its path, init asks whether to switch to Zsh and change the login shell. Accepting can modify `/etc/shells` and invoke `chsh`. Most steps use `run_step`, which warns and continues when a step reports failure. The completion message does not prove success; follow [post-install verification](../start/verify.html).

### Platforms

On Linux, detection checks NixOS first, then apt (Debian/Ubuntu), dnf/yum (Fedora/RHEL family), pacman (Arch family), and xbps (Void). macOS uses Homebrew for packages. On NixOS the base package, fnm, fzf, font, and extra-tool installers are skipped, while user configuration, links, and plugins are still handled. Supply dependencies in your own NixOS configuration. Full mode still calls the Neovim installer, which checks its NixOS dependencies. Ranger config is linked but Ranger itself is not automatically installed.

## Atuin update and repair

Init only tries to update Atuin if it finds the command. It prefers an existing `$HOME/.atuin/bin/atuin`. For a dpkg-managed version, it tries an apt upgrade and then the upstream user installer if the version is below `18.13.6` or unrecognized. Otherwise it tries `atuin update`.

`--repair` also checks for known broken Atuin/broot Zinit plugins and the specific Atuin `20260224000100` migration error. On a match it moves only the default `$HOME/.local/share/atuin/history.db`, not a custom `db_path`. The old database remains in a timestamped backup; the next Atuin use creates a fresh one. Upgrade to Atuin `18.13.6` or later and check `type -a atuin` before restoring old history.

## Replacement and rollback

The script can rewrite an existing Docker apt source before it parses arguments or displays the startup warning. The warning and three-second countdown do not wait for consent. Init enables `~/dotfiles_backup_YYYYMMDD_HHMMSS` for dotlink and removes the directory if empty. This is not a snapshot: it does not save old symlinks or cover the separate `.zshrc` step or system changes. Review the [mapping and backup rules](dotlink.html) and back up existing configs independently. Full rollback requires a [pre-install checkpoint](cleanup.html). For routine updates, see the [update process](../maintenance/update.html) rather than rerunning init.

<!-- lang:ja -->

> 要約：init.sh の実行順序、OS 別の処理、Atuin の修復と置き換えのリスク。

# init.sh

`$HOME/dotfiles` から `bash init.sh` を実行します。`--minimal` と `--repair` は併用できますが、どちらもプレビューではありません。未知の引数は無視されます。詳細は[オプション](../start/options.html)を参照してください。

## 実行順序

| ステップ | 処理 |
|---|---|
| 1 | `$HOME/dotfiles` を優先し、次にカレントディレクトリを確認。どちらもリポジトリでなければ終了。dotlink は常に既定のパスを使用 |
| 2–3 | Zsh を確認し、基本ツールをインストール。Debian 系では設定済みのリポジトリで入手できるパッケージを選択 |
| 3.5 | Git の再帰更新を設定し、`config/ranger/` 以下を除くサブモジュールを初期化 |
| 4 | `$HOME/.zinit/bin` を用意し、Atuin の更新を試行。`--repair` で修復処理を追加 |
| 5–6 | fnm と fzf を確認。すでにある fzf は更新しない |
| 7 | `dotlink link` を実行し、Git と tmux があれば TPM と設定済みプラグインを導入 |
| 8 | `~/.zshrc` のリンクを別途確認・作成 |
| 9–10 | Neovim の `init.sh --skip-plugins` を呼び、続いてフォントを導入。軽量モードでは両方を省略 |
| 11 | Linux での Docker 導入処理や gh-dash、pay-respects など。Zellij は導入しない |

最後に、Zsh があり `$SHELL` がそのパスと異なる場合、Zsh への切り替えとログインシェルの変更を確認します。同意すると `/etc/shells` を変更し、`chsh` を呼ぶことがあります。多くのステップは `run_step` で実行され、失敗しても警告を出して続行します。完了表示だけで判断せず、[インストール後の確認](../start/verify.html)を行います。

### 対応 OS

Linux では NixOS、apt（Debian/Ubuntu）、dnf/yum（Fedora/RHEL 系）、pacman（Arch 系）、xbps（Void）の順に判定します。macOS では Homebrew を使います。NixOS では基本パッケージ、fnm、fzf、フォント、追加ツールの導入は省略し、ユーザー設定、リンク、プラグインの処理は続行します。依存パッケージは自分の NixOS 設定で用意します。通常モードでは Neovim のインストーラーも呼び、そこで NixOS の依存関係を確認します。Ranger の設定はリンクされますが、本体は自動導入されません。

## Atuin の更新と修復

Atuin が見つかった場合だけ更新を試みます。`$HOME/.atuin/bin/atuin` があれば優先します。dpkg 管理の場合は apt での更新を試し、バージョンが `18.13.6` 未満または不明なら公式のユーザー向けインストーラーを試します。それ以外は `atuin update` を試します。

`--repair` は Atuin、broot の既知の Zinit プラグイン破損と、Atuin 移行 `20260224000100` の特定のエラーも確認します。該当する場合は既定の `$HOME/.local/share/atuin/history.db` のみを日時付きバックアップに移動し、カスタム `db_path` は触りません。次回利用時に新しい DB が作られます。履歴を復元する前に Atuin を `18.13.6` 以降に更新し、`type -a atuin` で使用する実行ファイルを確認してください。

## 置き換えとロールバック

引数の解析や起動時の警告より前に、既存の Docker 用 apt ソースを書き換える場合があります。警告と 3 秒のカウントダウンは同意を待ちません。dotlink 用に `~/dotfiles_backup_YYYYMMDD_HHMMSS` を用意し、空なら削除します。これはスナップショットではなく、古いリンク、別処理の `.zshrc`、システム変更は対象外です。[マッピングとバックアップ](dotlink.html)を確認し、既存設定は別途保存してください。完全なロールバックには[インストール前チェックポイント](cleanup.html)が必要です。日常の更新は init を再実行せず、[更新手順](../maintenance/update.html)を参照してください。
