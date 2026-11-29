> 摘要：dotlink 的实际参数、映射规则，以及替换目标前如何检查和备份。

# dotlink

## 用法

`dotlink` 是 Bash 写的配置链接工具，不需要 Chezmoi。无论从哪里运行，它都读取 `$HOME/dotfiles/dotlink/dotlinkrc`。Zsh 加载公开的 `aliases.conf` 后，也可使用别名 `dotlink`。

| 第一个参数 | 行为 |
|---|---|
| 无 | 执行适用于当前平台的所有配置段，不是预览 |
| `link` | 执行 `[link]` 和匹配平台的 `[link:linux]` 或 `[link:macos]` |
| `backups` | 执行匹配的显式复制规则；目标省略时，非通配符规则默认复制到 `$HOME/dotfiles/backups/` 下的同名项 |
| `backups_by_path` | 执行匹配的按源路径保存的备份规则，根目录是 `$HOME/dotfiles/backups/` |

公开的配置文件当前只有启用的 `[link]` 段。两个备份段不是 `link` 覆盖前的自动备份。脚本只读取第一个参数：`list`、`--help`、`--dry-run` 作为首参数会报错；**不要把 `--dry-run` 加在 `link` 后面**，它会被忽略并实际写入。也没有按单个目标过滤的参数。

## 映射规则

```ini
[link]
$HOME/dotfiles/zshrc:$HOME/.zshrc  # Zsh
$HOME/dotfiles/config/nvim:$HOME/.config/nvim
```

每条规则是 `源:目标`；支持 `$HOME` 和 `#` 注释。源文件名的 `*` 可匹配同一目录内的文件和目录，每项使用原文件名，目标应写成目录（如 `$HOME/.config/example`），不带 `*`。请以配置文件为准；Vifm 当前使用逐条映射。

显式运行 `link` 时，如果仓库声明了 Neovim 子模块，脚本会设置递归 Git 配置，并在 `config/nvim/init.lua` 缺失时初始化该子模块。无参数模式没有这项预检查。链接 `~/.config/nvim` 时，如果 `~/nvim/init.lua` 存在且其 `origin` 匹配 `iamcheyan/nvim`，则使用 `~/nvim`，否则使用子模块。

## 替换前核对

```bash
less "$HOME/dotfiles/dotlink/dotlinkrc"
ls -ld "$HOME/.zshrc" "$HOME/.config/nvim" "$HOME/.config/starship.toml"
```

对所有生效规则核对来源、目标及归属，不仅是上面的三个示例。正确的链接会跳过；指向别处的链接会被替换，旧链接不会备份。普通文件或目录会被删除；对非通配符规则，**即使源不存在，也可能先删除目标**。若目标由其他工具管理，不要运行整段。

先独立保存要保留的文件、目录和链接，再用一个新目录为本次运行启用额外备份：

```bash
backup_dir=$(mktemp -d "$HOME/dotlink-backup.XXXXXXXX") &&
  DOTLINK_BACKUP_DIR="$backup_dir" bash "$HOME/dotfiles/dotlink/dotlink" link
```

只有设置非空 `DOTLINK_BACKUP_DIR` 时才会尝试复制已有普通目标，保留其相对 HOME 的路径。复制失败不一定阻止删除，所以不能用它代替事先备份。完成后核对链接和备份内容。`init.sh` 使用的时间戳备份与恢复方法见[清理和回滚](cleanup.html)。

<!-- lang:en -->

> Summary: The actual dotlink arguments and mapping rules, and how to inspect and back up targets before replacement.

# dotlink

## Usage

`dotlink` is a Bash configuration linker; it does not require Chezmoi. It always reads `$HOME/dotfiles/dotlink/dotlinkrc`, regardless of where it is invoked. Zsh also gets a `dotlink` alias after loading the public `aliases.conf`.

| First argument | Behavior |
|---|---|
| None | Run all applicable sections; this is not a preview |
| `link` | Run `[link]` and the matching OS-specific `[link:linux]` or `[link:macos]` sections |
| `backups` | Run matching explicit copy rules; a non-wildcard rule with no destination defaults to the same basename under `$HOME/dotfiles/backups/` |
| `backups_by_path` | Run matching backup rules that reproduce the source path under `$HOME/dotfiles/backups/` |

The shipped rules currently enable only `[link]`. The two backup sections are separate from pre-replacement backups in `link`. The script reads only its first argument: `list`, `--help`, and `--dry-run` are rejected in that position. **Do not append `--dry-run` to `link`:** it is ignored and the links are changed. There is no single-target filter.

## Mapping rules

```ini
[link]
$HOME/dotfiles/zshrc:$HOME/.zshrc  # Zsh
$HOME/dotfiles/config/nvim:$HOME/.config/nvim
```

Each rule is `source:destination`, with `$HOME` expansion and `#` comments. A `*` in the source basename matches files and directories in that directory. Each match retains its basename; give a destination directory such as `$HOME/.config/example`, without `*`. The shipped Vifm rules are explicit mappings, not wildcards.

An explicit `link` configures recursive Git updates if the Neovim submodule is declared and initializes it if `config/nvim/init.lua` is missing. The no-argument mode does not perform that precheck. For `~/.config/nvim`, dotlink prefers `~/nvim` when `~/nvim/init.lua` exists and its `origin` matches `iamcheyan/nvim`; otherwise it uses the submodule.

## Inspect before replacing

```bash
less "$HOME/dotfiles/dotlink/dotlinkrc"
ls -ld "$HOME/.zshrc" "$HOME/.config/nvim" "$HOME/.config/starship.toml"
```

Check the sources, destinations, and ownership of every active rule, not just these three examples. Correct links are skipped. Mismatched links are replaced without saving the old link. Regular files and directories are removed; for a non-wildcard rule, **the target can be removed even if the source is missing**. Do not run the whole section over targets managed elsewhere.

Independently save any files, directories, and links you want to keep. Then use a fresh directory for an additional backup on this run:

```bash
backup_dir=$(mktemp -d "$HOME/dotlink-backup.XXXXXXXX") &&
  DOTLINK_BACKUP_DIR="$backup_dir" bash "$HOME/dotfiles/dotlink/dotlink" link
```

Only a nonempty `DOTLINK_BACKUP_DIR` enables the attempted copy of existing non-symlink targets, preserving paths relative to HOME. A failed copy does not necessarily prevent deletion, so this is not a substitute for your own backup. Verify the links and backup contents afterward. See [Cleanup and rollback](cleanup.html) for the timestamped backups made by `init.sh` and how to restore them.

<!-- lang:ja -->

> 要約：dotlink が受け付ける引数、リンク規則、置き換え前の確認とバックアップ。

# dotlink

## 使い方

`dotlink` は Bash 製の設定リンクツールで、Chezmoi は不要です。起動ディレクトリに関係なく `$HOME/dotfiles/dotlink/dotlinkrc` を読みます。Zsh で公開の `aliases.conf` を読み込んだ後は `dotlink` エイリアスも使えます。

| 第 1 引数 | 動作 |
|---|---|
| なし | 対象 OS に適用される全セクションを実行。プレビューではない |
| `link` | `[link]` と、OS が一致する `[link:linux]` または `[link:macos]` を実行 |
| `backups` | 対象の明示的なコピー規則を実行。ワイルドカードを使わず宛先を省略すると `$HOME/dotfiles/backups/` 以下の同名の項目にコピー |
| `backups_by_path` | 対象の規則を実行し、`$HOME/dotfiles/backups/` 以下にコピー元のパス構造を再現 |

同梱の設定で有効なのは現在 `[link]` のみです。2 種類のバックアップセクションは `link` の置き換え前バックアップとは別です。スクリプトは第 1 引数しか読みません。`list`、`--help`、`--dry-run` を先頭に渡すとエラーになります。**`link` の後ろに `--dry-run` を付けないでください。** 無視されて実際に書き換えます。対象を 1 件に絞る引数もありません。

## マッピング規則

```ini
[link]
$HOME/dotfiles/zshrc:$HOME/.zshrc  # Zsh
$HOME/dotfiles/config/nvim:$HOME/.config/nvim
```

規則は `リンク元:リンク先` の形式で、`$HOME` の展開と `#` コメントに対応します。リンク元のファイル名にある `*` は同じディレクトリ内のファイルやディレクトリにマッチします。個々の名前はそのまま使われるため、リンク先は `$HOME/.config/example` のように `*` を付けずディレクトリを指定します。同梱の Vifm 規則は個別に記述されています。

明示的に `link` を実行すると、Neovim サブモジュールの宣言があれば Git の再帰更新を設定し、`config/nvim/init.lua` がなければ初期化します。引数なしの場合、この事前確認はありません。`~/.config/nvim` には、`~/nvim/init.lua` が存在し `origin` が `iamcheyan/nvim` と一致するときは `~/nvim` を、そうでなければサブモジュールをリンクします。

## 置き換え前に確認する

```bash
less "$HOME/dotfiles/dotlink/dotlinkrc"
ls -ld "$HOME/.zshrc" "$HOME/.config/nvim" "$HOME/.config/starship.toml"
```

上の 3 例だけでなく、有効な全規則のリンク元・リンク先・管理元を確認します。正しいリンクはスキップされます。異なるリンクは置き換えられ、古いリンク自体は保存されません。通常のファイルやディレクトリは削除されます。ワイルドカードなしの規則では、**リンク元が存在しなくても先にリンク先が削除される場合があります**。別のツールが管理している対象があれば、セクション全体を実行しないでください。

必要なファイル、ディレクトリ、リンクは別途保存してから、追加のバックアップ用に新しいディレクトリを指定します。

```bash
backup_dir=$(mktemp -d "$HOME/dotlink-backup.XXXXXXXX") &&
  DOTLINK_BACKUP_DIR="$backup_dir" bash "$HOME/dotfiles/dotlink/dotlink" link
```

`DOTLINK_BACKUP_DIR` が空でない場合に限り、既存の非シンボリックリンクを HOME からの相対パスを保ってコピーしようとします。コピーが失敗しても削除が止まるとは限らないため、事前バックアップの代わりにはなりません。実行後はリンクとバックアップの中身を確認します。`init.sh` が作る日時付きバックアップと復元は[クリーンアップとロールバック](cleanup.html)を参照してください。
