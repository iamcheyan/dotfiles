> 摘要：公开 dotfiles、私有 Chezmoi 和系统配置各自负责什么，以及如何叠加而不互相覆盖。

# 仓库边界

**本站记录的是公开配置的默认行为，不是某台机器的实际配置快照。** 克隆并使用本仓库不需要 Chezmoi，也不需要维护者的系统配置。

| 层级 | 负责内容 | 不负责 |
|---|---|---|
| 公开 dotfiles | Zsh、通用别名、tmux 主配置与会话保存/恢复逻辑、文件管理器、Neovim 子模块；由 `dotlink` 部署链接 | 私人覆盖、机器状态、凭据 |
| 私有 Chezmoi | 用户级配置与个人自动化，例如输入法、个人终端配置、私有 shell 扩展；`chezmoi apply` 部署受管理文件，额外的维护动作显式运行 | 公开 `~/.zshrc`、`~/.config/tmux/`、Neovim 主配置和系统服务 |
| 系统配置 | 系统软件包、服务、硬件、用户组等；NixOS 或 macOS 的系统及平台专属配置由各自的系统层负责 | 复制公开配置；保存明文凭据 |

## 实际加载顺序

- **Zsh**：`~/.zshrc` 由公开仓库的 `dotlink` 链接，不由 Chezmoi 管理。如果 `~/.config/aliases.conf` 存在，`zshrc` 先加载它，再加载仓库的 `aliases.conf`；同名定义可能被后者覆盖。然后加载 Git 忽略的 `local/` 常规文件（跳过 `README.md`）；这里可以覆盖前面的别名，但之后仍有工具初始化。见[本地扩展](local.html)。
- **tmux**：公开仓库部署 `~/.config/tmux/`，包含主配置、恢复配置和辅助脚本。`~/.config/tmux/private.conf` 在主配置中段按需加载；`~/.config/tmux/private-after.conf` 在后段按需加载。两者都不是使用公开配置的前提。见 [tmux 配置](../configs/tmux.html)。
- **Neovim**：主配置维护在独立的 [Neovim 仓库](https://github.com/iamcheyan/nvim)，也以子模块形式随公开 dotfiles 提供；不是 Chezmoi 的默认部署职责。见 [Neovim 配置](../configs/nvim.html)。

## 维护规则

- 文档先确认谁拥有配置，再区分默认启用、可选安装、手动动作与个人覆盖。不要把某台机器安装的工具直接描述成公开默认值。
- 公开配置可以检查可选命令或覆盖文件是否存在，但缺失时仍须可用。不要加入个人主机特判，也不要在两层复制同一份配置。
- 不在公开仓库或网站放私人地址、凭据、机器路径、Agent 路由和运行状态。私有仓库也不保存明文凭据。`.gitignore` 和本地扫描是补充，不替代提交前审查；发现凭据已泄漏应先轮换，不只是删除文件。

<!-- lang:en -->

> Summary: What public dotfiles, private Chezmoi and system configuration each own, and how to use them together without conflicts.

# Repository Boundaries

**This site documents public defaults, not a snapshot of any one machine.** The repository can be cloned and used without Chezmoi or the maintainer's system configuration.

| Layer | Owns | Does not own |
|---|---|---|
| Public dotfiles | Zsh, common aliases, the tmux base config and persistence logic, file managers and the Neovim submodule; `dotlink` deploys the links | Personal overrides, machine state, credentials |
| Private Chezmoi | User configuration and personal automation, such as input methods, personal terminal settings and private shell extensions; `chezmoi apply` deploys managed files, while extra maintenance actions are run explicitly | The public `~/.zshrc`, `~/.config/tmux/`, the main Neovim configuration or system services |
| System configuration | System packages, services, hardware and groups; NixOS and macOS use their respective system layers for system and platform-specific configuration | Copies of the public config or plaintext credentials |

## Actual load order

- **Zsh**: `dotlink` links `~/.zshrc`; Chezmoi does not manage it. The public `zshrc` sources `~/.config/aliases.conf` if it exists, then the repository's `aliases.conf`, so a public definition can replace one with the same name. Git-ignored regular files under `local/` load next (except `README.md`), so they can override those aliases, although some tools initialize later. See [local extensions](local.html).
- **tmux**: The public repository deploys `~/.config/tmux/`, including the base, restore and helper scripts. It optionally loads `~/.config/tmux/private.conf` in the middle and `~/.config/tmux/private-after.conf` near the end. Neither is required. See [tmux configuration](../configs/tmux.html).
- **Neovim**: The main config is maintained in the separate [Neovim repository](https://github.com/iamcheyan/nvim) and shipped as a public dotfiles submodule. It is not a Chezmoi default deployment. See [Neovim configuration](../configs/nvim.html).

## Maintenance rules

- Verify which source owns a setting and distinguish public defaults from optional installs, explicit actions and personal overrides. A tool installed on one machine is not necessarily a public default.
- Public configuration can detect optional commands or override files, but must work without them. Avoid host-specific code and duplicate ownership across layers.
- Keep private endpoints, credentials, machine paths, agent routes and runtime state out of the public repo and site. Keep plaintext credentials out of private Git, too. Ignore rules and local scans supplement review; if a credential leaks, rotate it rather than merely deleting the file.

<!-- lang:ja -->

> 要約：公開 dotfiles、プライベートな Chezmoi、システム設定の担当範囲と、競合しない重ね方。

# リポジトリの境界

**本サイトが説明するのは公開設定の既定動作であり、特定のマシンの設定ではありません。** Chezmoi や管理者のシステム設定がなくても、公開リポジトリをクローンして使えます。

| 層 | 担当するもの | 担当しないもの |
|---|---|---|
| 公開 dotfiles | Zsh、共通エイリアス、tmux の基本設定とセッション保存・復元、ファイルマネージャー、Neovim サブモジュール。リンクは `dotlink` で展開 | 個人用の上書き、マシンの状態、認証情報 |
| プライベートな Chezmoi | 入力メソッド、個人用端末設定、非公開のシェル拡張などのユーザー設定と自動化。管理対象ファイルは `chezmoi apply` で展開し、追加のメンテナンス操作は明示的に実行 | 公開の `~/.zshrc`、`~/.config/tmux/`、Neovim の主設定、システムサービス |
| システム設定 | システムパッケージ、サービス、ハードウェア、ユーザーグループ。NixOS や macOS 固有の設定は各システム層が管理 | 公開設定のコピー、平文の認証情報 |

## 実際の読み込み順

- **Zsh**：`~/.zshrc` は `dotlink` がリンクし、Chezmoi は管理しません。公開の `zshrc` は `~/.config/aliases.conf` があれば先に読み込み、その後にリポジトリの `aliases.conf` を読み込みます。同名の定義は後者で上書きされる場合があります。続いて Git 管理外の `local/` の通常ファイル（`README.md` を除く）を読み込みます。先に定義されたエイリアスを上書きできますが、一部のツールの初期化はその後に行われます。[ローカル拡張](local.html)を参照してください。
- **tmux**：公開リポジトリが `~/.config/tmux/`（基本設定、復元設定、補助スクリプト）を展開します。`~/.config/tmux/private.conf` は途中、`~/.config/tmux/private-after.conf` は末尾近くで、存在する場合のみ読み込みます。どちらも必須ではありません。[tmux 設定](../configs/tmux.html)を参照してください。
- **Neovim**：主設定は独立した [Neovim リポジトリ](https://github.com/iamcheyan/nvim)で管理し、公開 dotfiles にはサブモジュールとして含まれます。Chezmoi の既定の展開対象ではありません。[Neovim 設定](../configs/nvim.html)を参照してください。

## メンテナンスのルール

- 設定の管理元を確認し、公開の既定動作、任意インストール、手動操作、個人用の上書きを区別します。あるマシンに導入済みのツールを、公開の既定値として扱いません。
- 公開設定は任意のコマンドや上書きファイルの有無を確認できますが、それらがなくても動作する必要があります。ホスト固有の分岐や同じ設定の重複管理は避けます。
- 非公開の接続先、認証情報、マシン固有のパス、Agent のルーティング、実行時の状態を公開リポジトリやサイトに載せません。プライベートな Git にも平文の認証情報は保存しません。除外ルールやローカル検査だけに頼らず、漏えい時はファイルを消すだけでなく認証情報を更新します。
