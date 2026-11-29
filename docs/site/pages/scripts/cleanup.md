> 摘要：区分完整的 init 回滚、配置链接的局部恢复、构建产物清理和系统清理。

# 清理与回滚

## 完整回滚 init.sh

`uninstall.py` 不会撤销软件包、服务、登录 shell、系统配置或第三方安装器的改动。需要完整回滚时，**在安装前**为隔离的虚拟机建立覆盖所有受影响磁盘的检查点。没有安装前基线就不能用此方法逆转旧安装；不要按脚本中的包名批量卸载。

在 **Proxmox VE 宿主机**（不是客体）上运行 `scripts/init-checkpoint.sh`。先关闭并核对目标 VM，用实际 VMID 替换示例中的 `123`。保存检查点后再启动客体安装。要恢复，先另存检查点之后的工作，再关机并恢复同一个标签：

```bash
# 安装前：先预览，再执行
bash scripts/init-checkpoint.sh save 123 before-init
bash scripts/init-checkpoint.sh save 123 before-init --apply

# 需要恢复时：先预览，再执行
bash scripts/init-checkpoint.sh restore 123 before-init
bash scripts/init-checkpoint.sh restore 123 before-init --apply
```

不加 `--apply` 只预览。VM 必须已关机；恢复只接受带脚本预期标记的 `dfinit-<LABEL>` 快照。核对磁盘覆盖范围：恢复会丢弃快照后的**所有**被纳入快照的本地改动，不只 init 的结果；外部挂载和远端服务不在恢复范围内。恢复后手动启动 VM 并验证文件和服务。

## 只移除或恢复配置链接

在 `~/dotfiles` 中以普通用户运行。`uninstall.py` 默认只预览；`--apply` 才执行。它只处理已知且仍指向本 checkout 对应源的链接，包括由旧版本生成的配置链接；不碰普通文件、链接到独立 Neovim 仓库的配置、软件包或 checkout 本身。

```bash
python3 uninstall.py
python3 uninstall.py --apply
```

执行时，移除或替换的链接会留在 `~/.dotfiles-uninstall-*` 下，保留 HOME 相对路径。需要恢复这些链接时，将备份中的符号链接复制回原位置，不要覆盖之后创建的配置。

若要恢复 init 备份中的原件，选择 HOME 下实际存在的 `dotfiles_backup_YYYYMMDD_HHMMSS` 目录（下面仅为名称示例）。只恢复目标仍是本 checkout 的链接、且备份中有对应普通文件或目录的条目；没有原件或目标已变更时保持不动。

```bash
backup="$HOME/dotfiles_backup_20260101_120000"
python3 uninstall.py --restore-dotlink-backup "$backup"
python3 uninstall.py --restore-dotlink-backup "$backup" --apply
```

## 只清理生成物

```bash
python3 uninstall.py --clean-only
python3 uninstall.py --clean-only --apply
```

仅清理 Git 忽略的 `build/site/` 文件和 `__pycache__/` 下的 Python 字节码。`--clean` 可与链接移除或恢复一起使用；`--clean-only` 不能与 `--restore-dotlink-backup` 同用。不会清理本地覆盖或其他忽略文件。

## 其他系统脚本

- `tools/clear.sh` 是 WSL 系统清理脚本，与卸载无关。它没有预览或 WSL 检查；可能调用 `sudo apt autoremove -y`、清理历史日志并删除 `/tmp/*`。不确定影响时不要运行整段。Snap 步骤只统计磁盘占用。
- `tools/winetricks.sh` 是包装器。在 Silverblue/Kinoite 上通过名为 `wine` 的已有 Toolbox 容器运行；其他系统上缺少 Winetricks 时会尝试用 apt、dnf 或 pacman 安装。即使只传 `--help`，也可能先触发安装。

<!-- lang:en -->

> Summary: Distinguish full init rollback, partial config restoration, generated-file cleanup, and system cleanup.

# Cleanup and rollback

## Full init.sh rollback

`uninstall.py` does not undo package, service, login-shell, system configuration, or third-party installer changes. For full rollback, take a checkpoint of an isolated VM covering every affected disk **before installing**. An older installation without a baseline cannot be undone this way. Do not bulk-remove packages based on the installer lists.

Run `scripts/init-checkpoint.sh` on the **Proxmox VE host**, not the guest. Stop the intended VM and replace the example `123` with its actual VMID. Save the checkpoint before starting the guest to install. To restore, save any later work elsewhere, stop the guest again, and use the same label:

```bash
# Before installing: preview, then apply
bash scripts/init-checkpoint.sh save 123 before-init
bash scripts/init-checkpoint.sh save 123 before-init --apply

# To restore: preview, then apply
bash scripts/init-checkpoint.sh restore 123 before-init
bash scripts/init-checkpoint.sh restore 123 before-init --apply
```

Without `--apply`, the helper only previews. The VM must already be stopped, and restore requires the expected marker on the `dfinit-<LABEL>` snapshot. Verify disk coverage: rollback discards **all** later local changes on the snapshotted disks, not just init changes. External mounts and remote services are not restored. Boot the guest separately and verify its files and services.

## Remove or restore config links only

Run as a regular user from `~/dotfiles`. `uninstall.py` previews by default and writes only with `--apply`. It handles known links still pointing at the matching source in this checkout, including links created by older versions. It leaves regular files, links to a standalone Neovim checkout, packages, and the checkout itself alone.

```bash
python3 uninstall.py
python3 uninstall.py --apply
```

Removed or replaced links are saved under `~/.dotfiles-uninstall-*` with their HOME-relative paths. To put a saved link back, copy it as a symlink to its original location without overwriting newer configurations.

To restore originals copied by init, choose an existing `dotfiles_backup_YYYYMMDD_HHMMSS` directory directly under HOME (the name below is only an example). A target must still be a link to this checkout and have a matching, non-symlink file or directory in the backup. Changed targets and links without originals are left alone.

```bash
backup="$HOME/dotfiles_backup_20260101_120000"
python3 uninstall.py --restore-dotlink-backup "$backup"
python3 uninstall.py --restore-dotlink-backup "$backup" --apply
```

## Clean generated files only

```bash
python3 uninstall.py --clean-only
python3 uninstall.py --clean-only --apply
```

This only removes Git-ignored files in `build/site/` and Python bytecode in `__pycache__/`. Use `--clean` to include cleanup with link removal or restoration; `--clean-only` cannot be combined with `--restore-dotlink-backup`. Local overrides and other ignored files are left alone.

## Other system scripts

- `tools/clear.sh` is a WSL system cleanup script, not an uninstaller. It has no preview or WSL detection and can run `sudo apt autoremove -y`, delete old logs, and remove `/tmp/*`. Do not run the entire script unless you want those effects. The Snap step only reports disk usage.
- `tools/winetricks.sh` is a wrapper. On Silverblue/Kinoite it runs in an existing Toolbox container named `wine`; elsewhere it tries apt, dnf, or pacman when Winetricks is missing. Even `--help` may trigger installation first.

<!-- lang:ja -->

> 要約：init の完全な巻き戻し、設定リンクの部分復元、生成物やシステムのクリーンアップの違い。

# クリーンアップとロールバック

## init.sh の完全なロールバック

`uninstall.py` はパッケージ、サービス、ログインシェル、システム設定、外部インストーラーの変更を元に戻しません。完全に戻すには、**インストール前に**隔離した VM の影響を受ける全ディスクを対象としたチェックポイントを作成します。インストール前の状態が残っていない場合、この方法は使えません。スクリプトに記載されたパッケージを一括で削除しないでください。

`scripts/init-checkpoint.sh` はゲスト内ではなく **Proxmox VE ホスト**で実行します。対象の VM を停止し、例の `123` を実際の VMID に置き換えます。チェックポイントを保存したらゲストを起動してインストールします。復元するときは、その後の作業を別の場所に保存してから再び停止し、同じラベルを指定します。

```bash
# インストール前：プレビューしてから適用
bash scripts/init-checkpoint.sh save 123 before-init
bash scripts/init-checkpoint.sh save 123 before-init --apply

# 復元時：プレビューしてから適用
bash scripts/init-checkpoint.sh restore 123 before-init
bash scripts/init-checkpoint.sh restore 123 before-init --apply
```

`--apply` を付けない場合はプレビューのみです。VM は停止済みでなければならず、復元には `dfinit-<LABEL>` スナップショットに所定のマーカーが必要です。対象ディスクの範囲を確認してください。復元すると init の変更だけでなく、対象ディスク上のスナップショット以降のローカル変更が**すべて**失われます。外部マウントやリモートサービスは対象外です。復元後は別途 VM を起動してファイルとサービスを確認します。

## 設定リンクだけを削除・復元する

通常ユーザーで `~/dotfiles` から実行します。`uninstall.py` は既定ではプレビューし、`--apply` の指定時だけ変更します。旧バージョンが作成したリンクを含め、このチェックアウト内の対応するソースを指している既知のリンクだけが対象です。通常ファイル、独立した Neovim チェックアウトへのリンク、パッケージ、リポジトリ本体は変更しません。

```bash
python3 uninstall.py
python3 uninstall.py --apply
```

削除・置換したリンクは、HOME からの相対パスを保ったまま `~/.dotfiles-uninstall-*` に保存されます。戻す場合はリンクとして元の場所にコピーし、新しい設定を上書きしないでください。

init が保存した元の設定を戻すには、HOME 直下に実在する `dotfiles_backup_YYYYMMDD_HHMMSS` を選びます（下の名前は例です）。このチェックアウトへのリンクが残り、バックアップに対応する通常ファイルまたはディレクトリがある場合だけ復元します。変更済みの対象や元ファイルがないリンクはそのままです。

```bash
backup="$HOME/dotfiles_backup_20260101_120000"
python3 uninstall.py --restore-dotlink-backup "$backup"
python3 uninstall.py --restore-dotlink-backup "$backup" --apply
```

## 生成物だけを削除する

```bash
python3 uninstall.py --clean-only
python3 uninstall.py --clean-only --apply
```

Git が無視している `build/site/` 内のファイルと `__pycache__/` 内の Python バイトコードだけが対象です。リンクの削除・復元と一緒に行う場合は `--clean` を使います。`--clean-only` と `--restore-dotlink-backup` は併用できません。ローカル設定や他の無視ファイルは削除しません。

## その他のシステムスクリプト

- `tools/clear.sh` は WSL 向けシステムクリーンアップ用であり、アンインストーラーではありません。プレビューや WSL の判定はなく、`sudo apt autoremove -y`、古いログの削除、`/tmp/*` の削除などを実行します。影響が不明なら全体を実行しないでください。Snap の処理はディスク使用量を表示するだけです。
- `tools/winetricks.sh` はラッパーです。Silverblue/Kinoite では既存の `wine` Toolbox コンテナで実行し、それ以外では Winetricks がなければ apt、dnf、pacman での導入を試します。`--help` だけでも先にインストールが走る場合があります。
