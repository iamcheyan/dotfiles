> 摘要：apt、pacman、nix、cargo、npm、pipx 等包管理命令，以及公开 init.sh 与系统配置的边界。

# 软件包管理

公开 dotfiles 只负责用户级配置和跨平台初始化；系统包的最终所有权属于操作系统或系统配置。安装前先确认当前平台和包管理器，不要把某台机器的包清单当成项目默认值。

## Debian / Ubuntu（apt）

```bash
sudo apt update
sudo apt install 包名
sudo apt remove 包名
sudo apt autoremove
apt search 关键词
apt policy 包名
dpkg -S /path/to/file
```

Debian 包名和命令名可能不同，例如 `fd-find` 提供 `fdfind`。公开初始化器会在可用的发行版分支中安装基础工具；可选现代工具缺失时，Shell 应保留回退。

## Arch（pacman）

```bash
sudo pacman -Syu
sudo pacman -S --needed 包名
sudo pacman -Rns 包名
pacman -Ss 关键词
pacman -Qi 包名
```

不要执行部分升级 `pacman -Sy 包名`；需要安装新包时一起完成完整系统升级。

## NixOS（nix）

NixOS 的系统包和服务应写入用户自己的 flake；公开 `init.sh` 不替代它，也不引用维护者的主机名：

```bash
nixos-rebuild build --flake .#主机名
nixos-rebuild switch --flake .#主机名
nix flake check
nix shell nixpkgs#包名
nix-collect-garbage
```

先 `build` 或 `check`，确认通过后再切换。个人的 `nixos-config` 不属于本公开仓库。

## 语言与项目级工具

```bash
corepack pnpm install
npm install
cargo install 包名
pipx install 包名
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

不要直接污染发行版管理的 Python；PEP 668 环境优先使用 `pipx` 或虚拟环境。Node、Rust 和 Python 的版本应以项目文件和锁文件为准。

## GitHub Release 与容器

从 Release 安装二进制时先确认来源并校验 SHA-256；不要把令牌写入 URL、Shell 历史或仓库。容器项目运行 `docker compose config` 和 `docker inspect` 查看挂载后，再决定是否更新；没有备份和恢复方案时不要执行 `down -v` 或删除卷。

```bash
gh release list --repo owner/repo --limit 5
docker compose config
docker inspect 容器名
docker system df
```

<!-- lang:en -->

> Summary: apt, pacman, nix, cargo, npm and pipx, with the boundary between public init.sh and system configuration.

# Package Management

Public dotfiles owns user configuration and cross-platform initialization. The operating system or system configuration owns system packages. Identify the platform and package manager before installing; do not treat one machine's inventory as a project default.

## Debian / Ubuntu (apt)

```bash
sudo apt update
sudo apt install package
sudo apt remove package
sudo apt autoremove
apt search keyword
apt policy package
dpkg -S /path/to/file
```

Package names and command names may differ: for example, `fd-find` provides `fdfind`. The public initializer installs the baseline on supported distribution branches, while optional tools must keep shell fallbacks.

## Arch (pacman)

```bash
sudo pacman -Syu
sudo pacman -S --needed package
sudo pacman -Rns package
pacman -Ss keyword
pacman -Qi package
```

Avoid partial upgrades such as `pacman -Sy package`; install new packages as part of a full system upgrade.

## NixOS (nix)

NixOS packages and services belong in the user's flake. Public `init.sh` neither replaces that layer nor refers to a maintainer host:

```bash
nixos-rebuild build --flake .#hostname
nixos-rebuild switch --flake .#hostname
nix flake check
nix shell nixpkgs#package
nix-collect-garbage
```

Build or check first, then switch. A personal `nixos-config` is not part of this public repository.

## Language and project managers

```bash
corepack pnpm install
npm install
cargo install package
pipx install package
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Do not pollute a distribution-managed Python. Prefer `pipx` or a virtual environment in PEP 668 environments, and follow project lockfiles for Node, Rust and Python versions.

## GitHub Releases and containers

Verify the source and SHA-256 before installing a Release binary; never put tokens in URLs, shell history or repositories. Run `docker compose config` and `docker inspect` to review mounts before updating a container project. Without a backup and recovery plan, do not run `down -v` or delete volumes.

<!-- lang:ja -->

> 要約：apt、pacman、nix、cargo、npm、pipx などのパッケージ管理と、公開 init.sh とシステム設定の境界。

# パッケージ管理

公開 dotfiles はユーザー設定とクロスプラットフォームの初期化を担当し、システムパッケージは OS またはシステム設定が担当します。導入前に現在の OS とパッケージマネージャーを確認し、特定マシンの一覧を既定値とみなさないでください。

## Debian / Ubuntu（apt）

```bash
sudo apt update
sudo apt install パッケージ名
sudo apt remove パッケージ名
sudo apt autoremove
apt search キーワード
apt policy パッケージ名
dpkg -S /path/to/file
```

Debian ではパッケージ名とコマンド名が異なる場合があります。例えば `fd-find` は `fdfind` を提供します。公開初期化器は対応するディストリビューション分岐で基礎ツールを導入し、任意ツールがない場合も Shell のフォールバックを残します。

## Arch（pacman）

```bash
sudo pacman -Syu
sudo pacman -S --needed パッケージ名
sudo pacman -Rns パッケージ名
pacman -Ss キーワード
pacman -Qi パッケージ名
```

`pacman -Sy パッケージ名` のような部分アップグレードは避け、新しいパッケージは完全なシステム更新と一緒に導入します。

## NixOS（nix）

NixOS のパッケージとサービスはユーザー自身の flake に置きます。公開 `init.sh` がその層を置き換えたり、管理者のホスト名を参照したりすることはありません。

```bash
nixos-rebuild build --flake .#ホスト名
nixos-rebuild switch --flake .#ホスト名
nix flake check
nix shell nixpkgs#パッケージ名
nix-collect-garbage
```

先に build または check を実行し、通過してから切り替えます。個人の `nixos-config` は公開リポジトリに含まれません。

## 言語・プロジェクト用ツール

```bash
corepack pnpm install
npm install
cargo install パッケージ名
pipx install パッケージ名
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

ディストリビューション管理下の Python を汚さないでください。PEP 668 環境では `pipx` または仮想環境を使い、Node、Rust、Python のバージョンはプロジェクトのロックファイルに従います。

## GitHub Release とコンテナ

Release のバイナリは出所と SHA-256 を確認してから導入し、トークンを URL、Shell 履歴、リポジトリに書きません。コンテナを更新する前に `docker compose config` と `docker inspect` でマウントを確認します。バックアップと復旧手順がない場合は `down -v` やボリューム削除を実行しません。
