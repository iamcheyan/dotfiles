> 摘要：--minimal 与 --repair 的实际作用，以及静默忽略未知选项的风险。

# init.sh 选项

```bash
bash init.sh
bash init.sh --minimal
bash init.sh --repair
bash init.sh --minimal --repair
```

| 选项 | 作用 |
|---|---|
| 无 | 正常安装 |
| `--minimal` | 跳过 Neovim 安装器和字体安装，并从基础软件包列表移除 `translate-shell`、`yt-dlp`、`jq`、`viu` |
| `--repair` | 在正常流程上增加已知 Zinit 插件（Atuin、broot）的修复和 Atuin 迁移错误检查 |

`--minimal` 仍初始化 Neovim 子模块、部署链接，并执行平台允许的其他安装步骤，包括 Linux 上的 Docker 安装流程。它不是「只链接」或预览模式。`--repair` 也不是只修复；正常步骤仍会执行，除非配合 `--minimal` 跳过相应部分。

如果发现已知的 Atuin `20260224000100` 迁移错误，修复会把默认 `history.db` 移到带时间戳的备份，下一次使用会创建新库。旧历史留在备份，不会自动导回。详见 [init.sh](../scripts/init.html)。

未知参数（包括 `--help` 和 `--dry-run`）会被静默忽略。如果没有传入有效选项，就按正常模式安装。请先核对拼写，并参照[安装前检查](install.html)。

<!-- lang:en -->

> Summary: What --minimal and --repair actually do, and why unknown options are risky.

# init.sh options

```bash
bash init.sh
bash init.sh --minimal
bash init.sh --repair
bash init.sh --minimal --repair
```

| Option | Behavior |
|---|---|
| None | Normal installation |
| `--minimal` | Skip the Neovim installer and fonts; remove `translate-shell`, `yt-dlp`, `jq`, and `viu` from the base package lists |
| `--repair` | Add repairs for known Zinit plugin problems (Atuin and broot) and a check for the known Atuin migration error |

`--minimal` still initializes the Neovim submodule, deploys links, and runs other installers where applicable, including the Docker installation step on Linux. It is not link-only or preview mode. `--repair` also runs normal setup; combine it with `--minimal` to skip the same components as in minimal mode.

On the known Atuin `20260224000100` migration error, repair moves the default `history.db` to a timestamped backup and Atuin creates a fresh database on next use. Old history stays in the backup and is not automatically reimported. See [init.sh](../scripts/init.html).

Unknown arguments (including `--help` and `--dry-run`) are silently ignored. With no recognized options, init runs normally. Check the spelling and [review the pre-install steps](install.html) before running it.

<!-- lang:ja -->

> 要約：--minimal と --repair の実際の動作と、未知のオプションが無視されるリスク。

# init.sh のオプション

```bash
bash init.sh
bash init.sh --minimal
bash init.sh --repair
bash init.sh --minimal --repair
```

| オプション | 動作 |
|---|---|
| なし | 通常のインストール |
| `--minimal` | Neovim インストーラーとフォントを省き、基本パッケージ一覧から `translate-shell`、`yt-dlp`、`jq`、`viu` を除く |
| `--repair` | 既知の Zinit プラグインの問題（Atuin、broot）の修復と、Atuin の既知の移行エラーの確認を追加 |

`--minimal` でも Neovim サブモジュールの初期化、リンクの作成、Linux の Docker を含む対象 OS 向けの追加インストールは実行されます。リンク専用モードやプレビューではありません。`--repair` でも通常のセットアップは実行されます。省きたい処理があれば `--minimal` を併用します。

Atuin の既知の移行エラー `20260224000100` を検出すると、既定の `history.db` を日時付きバックアップに移動します。次回利用時に新しい DB が作られ、古い履歴はバックアップに残りますが自動では取り込まれません。詳細は [init.sh](../scripts/init.html) を参照してください。

未知の引数（`--help` や `--dry-run` を含む）は警告なしで無視されます。有効な引数がなければ通常のインストールになります。実行前にスペルと[事前確認](install.html)を確認してください。
