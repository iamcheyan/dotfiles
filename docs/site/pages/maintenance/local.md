> 摘要：使用 Git 忽略的 local/、理解 aliases 加载顺序，并避免依赖私有仓库。

# 私人覆盖

## 使用 local/

```bash
mkdir -p "$HOME/dotfiles/local"
"${EDITOR:-vi}" "$HOME/dotfiles/local/custom.zsh"
```

例如：

```zsh
alias work='cd ~/projects/work'
export PROJECTS_DIR="$HOME/projects"
```

`zshrc` 按 Zsh 的 glob 顺序 source `local/` 下每个普通文件（包含隐藏文件，不递归），唯独跳过 `README.md`。不限 `.zsh` 扩展名：不要把笔记、备份文件或凭据放进去。Git 只跟踪 `local/README.md`；其他文件不会随仓库更新或备份。`init.sh` 不另行创建本地覆盖文件。

## 加载顺序

1. 如存在，读取 `~/.config/aliases.conf`。
2. 读取仓库内的 `aliases.conf`；同名别名可覆盖第一步的定义。
3. 读取 `local/` 中的普通文件，适合在公共别名之后覆盖它们。
4. 后续仍有公共 helper、可选 widget/补全和 PATH 调整；这些设置可能再改动函数、键位或 PATH。

公开仓库不提供 `aliases/` 子仓库，也不会自动读取它。现有的私有配置管理器可以维护 `~/.config/aliases.conf`，但不是前置条件。密钥请保存在密码管理器等专用存储中，而不是会被 `source` 的文件里。

## 确认是否生效

```bash
git -C "$HOME/dotfiles" check-ignore -v local/custom.zsh
exec zsh
```

重开后用 `type work` 检查示例别名；若未加载，确认文件是 `local/` 下的普通文件且没有语法错误。若只是绑定或 PATH 被覆盖，检查加载顺序中的后续步骤。

<!-- lang:en -->

> Summary: Use Git-ignored local overrides, understand alias load order, and avoid depending on private repositories.

# Private Overrides

## Use local/

```bash
mkdir -p "$HOME/dotfiles/local"
"${EDITOR:-vi}" "$HOME/dotfiles/local/custom.zsh"
```

For example:

```zsh
alias work='cd ~/projects/work'
export PROJECTS_DIR="$HOME/projects"
```

`zshrc` sources each regular file directly in `local/`, in Zsh glob order, including hidden files and excluding only `README.md`. The extension need not be `.zsh`; do not put notes, backups, or credentials in this directory. Git tracks only `local/README.md`. Other files are not updated or backed up by Git; init does not create local override files.

## Load order

1. Source `~/.config/aliases.conf` if it exists.
2. Source the repository's `aliases.conf`; it can replace earlier aliases of the same name.
3. Source regular files in `local/`; use them for overrides after public aliases.
4. Public helpers, optional widgets/completions, and PATH adjustments still follow and may change functions, bindings, or PATH again.

The public repository neither ships an `aliases/` child repository nor loads one automatically. An existing private config manager may maintain `~/.config/aliases.conf`, but is not required. Keep credentials in a password manager or other dedicated store, not in files sourced by the shell.

## Verify

```bash
git -C "$HOME/dotfiles" check-ignore -v local/custom.zsh
exec zsh
```

Use `type work` in the new shell to check the example alias. If it is missing, check that the file is a regular file directly in `local/` and has no syntax errors. If a binding or PATH was overwritten, check the later startup steps.

<!-- lang:ja -->

> 要約：Git が無視する local/、エイリアスの読み込み順、非公開リポジトリに依存しない上書き方法。

# プライベートな上書き

## local/ を使う

```bash
mkdir -p "$HOME/dotfiles/local"
"${EDITOR:-vi}" "$HOME/dotfiles/local/custom.zsh"
```

例：

```zsh
alias work='cd ~/projects/work'
export PROJECTS_DIR="$HOME/projects"
```

`zshrc` は `local/` 直下の通常ファイルを Zsh のグロブ順に読み込みます。隠しファイルも対象ですが、`README.md` は除外し、サブディレクトリは再帰しません。拡張子は `.zsh` に限られないため、メモ、バックアップ、認証情報は置かないでください。Git の追跡対象は `local/README.md` のみです。他のファイルは Git で更新・バックアップされず、init も上書き用ファイルを作成しません。

## 読み込み順

1. あれば `~/.config/aliases.conf` を読み込む。
2. リポジトリの `aliases.conf` を読み込む。同名のエイリアスは前の定義を上書きできる。
3. `local/` の通常ファイルを読み込む。公開エイリアスの後に上書きできる。
4. その後も公開ヘルパー、オプションのウィジェットや補完、PATH 調整があり、関数やキーバインド、PATH は再変更される場合がある。

公開リポジトリに `aliases/` という別リポジトリは同梱されず、自動でも読み込みません。すでに使っている非公開の設定管理ツールで `~/.config/aliases.conf` を管理できますが、必須ではありません。認証情報はシェルが読み込むファイルではなく、パスワードマネージャーなどに保存してください。

## 動作確認

```bash
git -C "$HOME/dotfiles" check-ignore -v local/custom.zsh
exec zsh
```

新しいシェルで `type work` を実行し、例のエイリアスを確認します。見つからない場合は、`local/` 直下の通常ファイルか、構文エラーがないかを確認します。キー割り当てや PATH が上書きされる場合は、後続の起動処理を確認してください。
