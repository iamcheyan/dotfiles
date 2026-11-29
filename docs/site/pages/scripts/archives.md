> 摘要：从当前目录创建归档，或按两种方式解压 ZIP。

# 归档工具

## packtar.sh

在要打包的目录运行（公开配置没有 `packtar` 别名）：

```bash
bash "$HOME/dotfiles/tools/packtar.sh" myarchive
bash "$HOME/dotfiles/tools/packtar.sh" --day 7 myarchive
```

输出为父目录中的 `myarchive.tar.gz`，同名归档可能被覆盖。默认按修改时间选最近 1 天，`--day 0` 关闭时间筛选。脚本排除 `.git` 并读取可选的 `.tar-exclude`。在含 `.git` 目录的仓库根执行时间筛选时，用 Git 枚举已跟踪及未被忽略的未跟踪文件；其他情况下可能用 `find`，不能保证遵守所有忽略规则。不要把归档当完整备份；分享前用 `tar -tzf ../myarchive.tar.gz` 核对内容。

## 解压 ZIP

| 命令 | 搜索范围与目的地 |
|---|---|
| `bash "$HOME/dotfiles/tools/unzip_here.sh"` | 递归查找 `*.zip`，解压到每个 ZIP 所在目录 |
| `bash "$HOME/dotfiles/tools/unzip_all.sh"` | 仅匹配当前目录的 `*.zip`，分别解压到同名子目录 |

两者用 `unzip -n` 保留已有文件。对不熟悉的归档先检查内容，最好解压到空目录。

## 在 WSL 打开 Windows 资源管理器

`bash "$HOME/dotfiles/tools/open_windows_folder.sh"` 无参数时用 `wslpath -w` 转换当前目录并交给 `explorer.exe`；有参数时把参数合成路径直接传给 `explorer.exe`。

<!-- lang:en -->

> Summary: Archive the current directory or extract ZIP files in two ways.

# Archive Tools

## packtar.sh

Run this from the directory to archive. The public configuration does not define a `packtar` alias.

```bash
bash "$HOME/dotfiles/tools/packtar.sh" myarchive
bash "$HOME/dotfiles/tools/packtar.sh" --day 7 myarchive
```

The output is `myarchive.tar.gz` in the parent directory; an existing archive of that name may be overwritten. The default selects the last day by modification time; `--day 0` disables the time filter. The script excludes `.git` and reads an optional `.tar-exclude`. With a time filter at a repository root containing a `.git` directory, Git lists tracked files and non-ignored untracked files. Other cases can fall back to `find`, which does not guarantee Git ignore filtering. Do not treat the archive as a full backup; inspect it with `tar -tzf ../myarchive.tar.gz` before sharing.

## Extract ZIP files

| Command | Search and destination |
|---|---|
| `bash "$HOME/dotfiles/tools/unzip_here.sh"` | Find `*.zip` recursively and extract each beside its archive |
| `bash "$HOME/dotfiles/tools/unzip_all.sh"` | Match only `*.zip` in the current directory and extract each into a folder named after it |

Both use `unzip -n` to keep existing files. Inspect unfamiliar archives before extracting, preferably into an empty directory.

## Open Windows Explorer from WSL

`bash "$HOME/dotfiles/tools/open_windows_folder.sh"` uses `wslpath -w` on the current directory if no argument is provided. With arguments it joins them as a path and passes that directly to `explorer.exe`.

<!-- lang:ja -->

> 要約：現在のディレクトリをアーカイブし、2 種類の方法で ZIP を展開する。

# アーカイブツール

## packtar.sh

アーカイブするディレクトリから実行します。公開設定には `packtar` エイリアスはありません。

```bash
bash "$HOME/dotfiles/tools/packtar.sh" myarchive
bash "$HOME/dotfiles/tools/packtar.sh" --day 7 myarchive
```

親ディレクトリに `myarchive.tar.gz` を作り、同名のアーカイブがあれば上書きする場合があります。既定では更新時刻が直近 1 日のファイルを選び、`--day 0` で期間の絞り込みを無効にします。`.git` は除外し、`.tar-exclude` があれば読み込みます。`.git` ディレクトリを持つリポジトリルートで期間を絞る場合、Git で追跡済みのファイルと無視されていない未追跡ファイルを列挙します。それ以外では `find` を使う場合があり、Git の無視規則は保証されません。完全なバックアップの代わりにはせず、共有前に `tar -tzf ../myarchive.tar.gz` で内容を確認します。

## ZIP を展開する

| コマンド | 検索範囲と展開先 |
|---|---|
| `bash "$HOME/dotfiles/tools/unzip_here.sh"` | `*.zip` を再帰検索し、各 ZIP のあるディレクトリに展開 |
| `bash "$HOME/dotfiles/tools/unzip_all.sh"` | 現在のディレクトリの `*.zip` のみを対象とし、それぞれ同名のサブディレクトリに展開 |

どちらも `unzip -n` を使い既存ファイルを保持します。見慣れないアーカイブは先に中身を確認し、できれば空のディレクトリに展開します。

## WSL から Windows Explorer を開く

`bash "$HOME/dotfiles/tools/open_windows_folder.sh"` は引数がなければ `wslpath -w` で現在のディレクトリを変換します。引数があればパスとして連結し、そのまま `explorer.exe` に渡します。
