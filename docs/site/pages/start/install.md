> 摘要：从公开仓库安装，先检查会被替换的配置，再验证实际结果。

# 安装流程

## 安装前

使用普通用户运行。需要 Bash、Git、网络；Linux 软件包安装可能调用 `sudo`，macOS 需先准备 Homebrew。WSL 按客体 Linux 发行版处理。NixOS 用户应先在自己的 NixOS 配置中声明所需系统包和字体，不需要维护者的私有仓库。

```bash
git clone https://github.com/iamcheyan/dotfiles.git "$HOME/dotfiles"
cd "$HOME/dotfiles"
less dotlink/dotlinkrc
```

使用默认目录，因为 `dotlink` 固定从 `$HOME/dotfiles` 读取规则。逐条确认源路径和目标，先备份现有配置（包括其他工具创建的链接）。`init.sh` 的三秒倒计时不是确认，也没有安装预览；默认还可能改动系统包和服务。需要完整回滚时，**先**在隔离虚拟机上建立[安装前检查点](../scripts/cleanup.html)。

## 初始化

```bash
bash init.sh
```

脚本会初始化 Neovim 子模块并执行 `dotlink link`，通常不用事先手动初始化或事后再跑一次 dotlink。完整模式还会调用 Neovim 安装入口（`--skip-plugins`），插件由 lazy.nvim 在首次启动时处理。安装顺序和失败策略见 [init.sh](../scripts/init.html)；轻量与修复选项见[选项](options.html)。

## 安装后

如果没有接受切换到 Zsh 并更换登录 shell 的提示，可以只切换当前会话，不改登录 shell：

```bash
exec zsh
```

首次启动可能需要下载插件。按[安装后核对](verify.html)检查链接、命令和版本；完成提示不证明所有步骤都成功了。仅修复链接前先读 [dotlink](../scripts/dotlink.html) 的覆盖和备份说明。

<!-- lang:en -->

> Summary: Install from the public repository, check what will be replaced, then verify what actually worked.

# Installation walkthrough

## Before installing

Run as a regular user. You need Bash, Git, and network access. Linux package installation may invoke `sudo`; on macOS, have Homebrew ready. WSL follows the guest Linux distribution. On NixOS, declare the required system packages and fonts in your own NixOS configuration; you do not need the maintainer's private repository.

```bash
git clone https://github.com/iamcheyan/dotfiles.git "$HOME/dotfiles"
cd "$HOME/dotfiles"
less dotlink/dotlinkrc
```

Use the default clone path: dotlink reads its rules from `$HOME/dotfiles`. Check each source and target, and independently back up existing configs, including links managed elsewhere. The three-second countdown is not confirmation, and there is no install preview. A default run can also change system packages and services. If you need full rollback, take a [pre-install checkpoint](../scripts/cleanup.html) of an isolated VM **before** running init.

## Initialize

```bash
bash init.sh
```

Init initializes the Neovim submodule and runs `dotlink link`; you normally do not need to initialize it manually beforehand or rerun dotlink afterward. A full run also calls the Neovim installer with `--skip-plugins`, leaving plugins to lazy.nvim on first launch. See [init.sh](../scripts/init.html) for order and failure behavior, and [options](options.html) for minimal and repair modes.

## After installing

If you did not accept the prompt to switch to Zsh and change the login shell, you can switch just this session:

```bash
exec zsh
```

First startup can download plugins. Use [post-install verification](verify.html) to check links, commands, and versions; the completion message does not prove every step worked. If you just need to repair links, read the [dotlink](../scripts/dotlink.html) replacement and backup notes first.

<!-- lang:ja -->

> 要約：公開リポジトリから導入し、置き換え対象を事前に確認して、導入結果を検証する。

# インストール手順

## インストール前

通常ユーザーで実行します。Bash、Git、ネット接続が必要です。Linux のパッケージ導入には `sudo` が使われる場合があります。macOS では先に Homebrew を用意します。WSL はゲストの Linux ディストリビューションに従います。NixOS では自分の NixOS 設定で必要なシステムパッケージとフォントを宣言します。メンテナーの非公開リポジトリは不要です。

```bash
git clone https://github.com/iamcheyan/dotfiles.git "$HOME/dotfiles"
cd "$HOME/dotfiles"
less dotlink/dotlinkrc
```

dotlink は `$HOME/dotfiles` から規則を読むため、既定のパスにクローンします。各規則のリンク元とリンク先を確認し、別のツールが管理するリンクも含め、既存設定は別途バックアップします。3 秒のカウントダウンは確認プロンプトではなく、インストールのプレビューもありません。通常の実行でシステムパッケージやサービスが変更される場合もあります。完全なロールバックが必要なら、**実行前に**隔離した VM の[インストール前チェックポイント](../scripts/cleanup.html)を作成します。

## 初期化

```bash
bash init.sh
```

Neovim サブモジュールを初期化して `dotlink link` を実行するため、通常は事前の手動初期化やリンクの再実行は不要です。通常モードでは Neovim のインストール処理を `--skip-plugins` 付きで呼び、プラグインは初回起動時に lazy.nvim が処理します。順序と失敗時の動作は [init.sh](../scripts/init.html)、軽量・修復モードは[オプション](options.html)を参照してください。

## インストール後

Zsh への切り替えとログインシェル変更の確認に同意しなかった場合は、今のセッションだけ切り替えられます。

```bash
exec zsh
```

初回起動時にプラグインのダウンロードが走る場合があります。完了メッセージだけで判断せず、[インストール後の確認](verify.html)でリンク、コマンド、バージョンを確認します。リンクだけを修復する場合も、先に [dotlink](../scripts/dotlink.html) の置き換えとバックアップを確認してください。
