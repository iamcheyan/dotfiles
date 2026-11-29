> 摘要：维护这套配置需要知道的事：谁拥有哪一层、怎么更新、怎么验证。

# 本章导读

## 三层配置

```text
┌─────────────────────────────────────────┐
│ 系统层（NixOS / nixos-config）          │
│   系统包、服务、硬件、用户组            │
├─────────────────────────────────────────┤
│ 私有层（chezmoi）                       │
│   Agent、输入法、终端、密钥、机器专属   │
├─────────────────────────────────────────┤
│ 公开层（本仓库）                        │
│   Zsh、CLI、应用配置、脚本              │
└─────────────────────────────────────────┘
```

同一份配置**只在一个仓库拥有**，不跨层复制。

## 本章内容

| 文档 | 回答什么 |
|---|---|
| [仓库边界](boundaries.html) | 什么该放这里，什么不该 |
| [更新流程](update.html) | git pull、子模块、Neovim 升级 |
| [检查与测试](checks.html) | 改完怎么验证 |
| [私人覆盖](local.html) | local/ 与别名加载顺序 |
| [本站构建](site.html) | 这个网站怎么生成和发布 |

## 维护者的日常

```bash
# 改配置
cd ~/dotfiles
$EDITOR zshrc

# 验证
zsh -d -n zshrc
git diff --check

# 提交
git add zshrc && git commit -m "..." && git push
```

Neovim 配置在独立仓库维护，dotfiles 只更新子模块指针。

## 普通用户的日常

按[更新流程](update.html)检查本地修改，再快进更新。只有映射新增或变更时才考虑重新链接；先核对规则并备份。

<!-- lang:en -->

> Summary: What you need to know to maintain this configuration: who owns which layer, how to update, and how to verify.

# Reading Guide for This Chapter

## The Three Configuration Layers

```text
┌─────────────────────────────────────┐
│ 系统层（NixOS / nixos-config）          │
│   系统包、服务、硬件、用户组            │
├─────────────────────────────────────┤
│ 私有层（chezmoi）                       │
│   Agent、输入法、终端、密钥、机器专属   │
├─────────────────────────────────────┤
│ 公开层（本仓库）                        │
│   Zsh、CLI、应用配置、脚本              │
└─────────────────────────────────────┘
```

The same configuration is **owned by only one repository** and is never copied across layers.

## What This Chapter Covers

| Document | What it answers |
|---|---|
| [Repository Boundaries](boundaries.html) | What belongs here and what does not |
| [Update Process](update.html) | git pull, submodules, Neovim upgrades |
| [Checks and Tests](checks.html) | How to verify after making changes |
| [Private Overrides](local.html) | local/ and alias load order |
| [Building This Site](site.html) | How this site is generated and published |

## The Maintainer's Daily Routine

```bash
# 改配置
cd ~/dotfiles
$EDITOR zshrc

# 验证
zsh -d -n zshrc
git diff --check

# 提交
git add zshrc && git commit -m "..." && git push
```

The Neovim configuration is maintained in a separate repository; dotfiles only updates the submodule pointer.

## The Ordinary User's Daily Routine

Follow the [update process](update.html) to check local changes and fast-forward. Relink only when mappings are added or changed, after reviewing the rules and backing up targets.

<!-- lang:ja -->

> 要約：この設定を維持するために知っておくべきこと：誰がどの層を所有するか、どう更新するか、どう検証するか。

# 本章のガイド

## 3 層の設定

```text
┌─────────────────────────────────────┐
│ 系统层（NixOS / nixos-config）          │
│   系统包、服务、硬件、用户组            │
├─────────────────────────────────────┤
│ 私有层（chezmoi）                       │
│   Agent、输入法、终端、密钥、机器专属   │
├─────────────────────────────────────┤
│ 公开层（本仓库）                        │
│   Zsh、CLI、应用配置、脚本              │
└─────────────────────────────────────┘
```

同じ設定は**1 つのリポジトリだけが所有**し、層をまたいでコピーしません。

## 本章の内容

| ドキュメント | 回答すること |
|---|---|
| [リポジトリの境界](boundaries.html) | 何をここに置くべきか、何を置くべきでないか |
| [更新手順](update.html) | git pull、サブモジュール、Neovim のアップグレード |
| [チェックとテスト](checks.html) | 変更後にどう検証するか |
| [プライベートな上書き](local.html) | local/ とエイリアスの読み込み順 |
| [本サイトのビルド](site.html) | このサイトの生成と公開の仕組み |

## メンテナーの日常

```bash
# 改配置
cd ~/dotfiles
$EDITOR zshrc

# 验证
zsh -d -n zshrc
git diff --check

# 提交
git add zshrc && git commit -m "..." && git push
```

Neovim の設定は独立したリポジトリで管理されており、dotfiles はサブモジュールのポインタを更新するだけです。

## 一般ユーザーの日常

[更新手順](update.html)に沿ってローカル変更を確認してから早送り更新します。リンクの作り直しを検討するのは規則を追加・変更したときだけです。先に規則を確認し、バックアップを取ります。
