> 摘要：这套配置由什么组成，以及如何按任务找到对应章节。

# 本章导读

## 这套配置解决什么问题

它把一台新机器变成可用的终端工作环境：Zsh 作为登录 shell，Zinit 管插件和命令行工具，fzf 系列函数负责文件与目录选择，Starship 画提示符，tmux 管会话，Neovim 作为编辑器。所有可公开复用的部分放在一个仓库里，用 `dotlink` 建立软链接，用 `init.sh` 做初始化。

三个仓库分工明确：

| 仓库 | 负责 |
|---|---|
| `iamcheyan/dotfiles` | 公开的 Zsh、CLI、应用配置、脚本和 dotlink |
| `iamcheyan/nvim` | Neovim 配置本体，作为 `config/nvim` 子模块固定版本 |
| 私有配置（未公开） | 系统包、机器专属编排、Agent、凭据 |

## 各章各自回答什么

1. **开始使用** — 怎么装，装完怎么确认没装坏。
2. **Zsh 与终端** — shell 启动时到底按什么顺序加载了什么。
3. **Linux 命令** — 系统命令与常用任务。
4. **工具目录** — 各工具的用途、命令和配置。
5. **自定义脚本** — `dotlink`、`init.sh`、`nvim-update` 等。
6. **Zsh 插件** — 插件、补全和交互行为。
7. **Tmux 插件** — 会话持久化、导航和复制等。
8. **应用配置** — 配置文件和键位。
9. **维护与边界** — 更新、检查、私人覆盖和公开仓库边界。

## 怎么读

安装前先看[安装流程](install.html)和 [dotlink 的备份行为](../scripts/dotlink.html)。查工具用[工具目录](../tools/index.html)；修改配置前先看[加载顺序](../shell/loading.html)和[映射清单](../configs/mapping.html)。

## 一条重要的前提

本站所有命令都以仓库里已跟踪的文件为依据。当文档和代码不一致时，以代码为准；发现不一致请在仓库提 issue，而不是照着旧文档操作。

<!-- lang:en -->

> Summary: What this setup consists of and where to find each topic.

# Chapter guide

## What this setup solves

It turns a fresh machine into a working terminal environment: Zsh as the login shell, Zinit managing plugins and CLI tools, the fzf function family handling file and directory selection, Starship drawing the prompt, tmux managing sessions, and Neovim as the editor. Everything reusable in public lives in one repository, linked into place by `dotlink` and bootstrapped by `init.sh`.

Three repositories divide the work:

| Repository | Owns |
|---|---|
| `iamcheyan/dotfiles` | Public Zsh, CLI, app configs, scripts and dotlink |
| `iamcheyan/nvim` | The Neovim configuration itself, pinned as the `config/nvim` submodule |
| Private setup (unpublished) | System packages, machine-specific orchestration, agents, credentials |

## What each chapter answers

1. **Getting started** — how to install, and how to confirm the install is not broken.
2. **Zsh & terminal** — what actually loads, in what order, when the shell starts.
3. **Linux commands** — commands for common tasks.
4. **Tools** — individual tool usage and configuration.
5. **Custom scripts** — `dotlink`, `init.sh`, `nvim-update`, and other scripts.
6. **Zsh plugins** — plugins, completion, and interactive behavior.
7. **Tmux plugins** — persistence, navigation, and copying.
8. **App configs** — configuration files and keys.
9. **Maintenance & boundaries** — updates, checks, private overrides, and repository boundaries.

## How to read this

Before installing, read the [installation walkthrough](install.html) and [dotlink backup rules](../scripts/dotlink.html). Use the [tool catalogue](../tools/index.html) for individual commands. Before editing a config, read the [load order](../shell/loading.html) and [mapping list](../configs/mapping.html).

## One important premise

Every command on this site is grounded in files tracked by the repository. When the docs and the code disagree, the code wins; if you spot a mismatch, open an issue instead of following stale docs.

<!-- lang:ja -->

> 要約：この構成の中身と、作業に応じた章の選び方。

# 章のガイド

## この構成が解決すること

新しいマシンをそのまま使えるターミナル環境に変えます。Zsh をログインシェルとし、Zinit がプラグインと CLI ツールを管理し、fzf 系関数がファイル・ディレクトリ選択を担い、Starship がプロンプトを描き、tmux がセッションを管理し、Neovim がエディタです。公開して再利用できる部分はすべて 1 つのリポジトリにまとめ、`dotlink` がシンボリックリンクを張り、`init.sh` が初期化します。

3 つのリポジトリで役割を分担します：

| リポジトリ | 担当 |
|---|---|
| `iamcheyan/dotfiles` | 公開する Zsh・CLI・アプリ設定・スクリプト・dotlink |
| `iamcheyan/nvim` | Neovim 設定本体。`config/nvim` サブモジュールとしてバージョン固定 |
| プライベート設定（非公開） | システムパッケージ、マシン固有の編成、エージェント、資格情報 |

## 各章が答えること

1. **はじめに** — インストール方法と、壊れていないことの確認。
2. **Zsh とターミナル** — シェル起動時に何がどの順で読み込まれるか。
3. **Linux コマンド** — よくある作業とシステムコマンド。
4. **ツール** — 個々のツールの使い方と設定。
5. **自作スクリプト** — `dotlink`、`init.sh`、`nvim-update` など。
6. **Zsh プラグイン** — プラグイン、補完、対話操作。
7. **Tmux プラグイン** — セッション保存、移動、コピーなど。
8. **アプリ設定** — 設定ファイルとキーバインド。
9. **メンテナンス** — 更新、確認、上書きとリポジトリの境界。

## 読み方

導入前に[インストール手順](install.html)と [dotlink のバックアップ](../scripts/dotlink.html)を確認します。個々のコマンドは[ツール一覧](../tools/index.html)を参照し、設定を変える前には[読み込み順](../shell/loading.html)と[マッピング一覧](../configs/mapping.html)を確認します。

## 大切な前提

このサイトのすべてのコマンドは、リポジトリで追跡されているファイルに基づきます。ドキュメントとコードが食い違う場合はコードが正です。不一致を見つけたら古いドキュメントに従うのではなく、issue を立ててください。
