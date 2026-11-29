> 摘要：df、du、mount、lsblk 等磁盘命令，以及安全检查挂载、空间和清理范围的方法。

# 磁盘与挂载

## 查看空间

```bash
df -h
df -h /
df -i
du -sh ./* 2>/dev/null | sort -rh | head
```

`du` 统计目录，`df` 统计文件系统；两者不一致时检查已删除但仍被进程打开的文件：

```bash
lsof +L1
```

`duf`、`ncdu` 和 `dust` 是可选的交互替代品。清理前先确认目录的所有者、挂载点、正在运行的任务和备份；不要递归删除未知的 `/data`、容器卷或项目目录。

## 块设备与挂载

```bash
lsblk -f
findmnt
findmnt /path/to/mount
blkid
```

移动硬盘的安全顺序是：确认设备和文件系统 → 确认目标目录为空或可用 → 挂载 → 使用 → `sync` → 卸载。设备名错一位可能覆盖数据。

```bash
sudo mount /dev/sdX1 /mnt/usb
sync
sudo umount /mnt/usb
```

## 网络文件系统

CIFS、NFS、SSHFS 和其他网络挂载需要分别遵循其认证和断开规则。不要把真实服务器、用户名、凭据文件或内网路径写进公开文档；示例使用占位符：

```text
//server.example/share /mnt/share cifs credentials=/path/to/credentials,uid=USER,gid=GROUP 0 0
```

凭据文件应由系统权限保护。卸载前停止使用该路径的程序；网络异常时先查 `findmnt`、进程和日志，不要强制删除挂载目录。

## 清理原则

- 先用 `df`、`du`、`docker system df` 找出责任范围；
- 先清理明确的缓存、停止容器或旧构建产物；
- 生产卷、照片、文档、数据库和远端挂载需要备份及恢复方案；
- 不使用 `docker compose down -v`、`rm -rf` 或 `mkfs` 作为第一步。

<!-- lang:en -->

> Summary: df, du, mount and lsblk, plus safe ways to inspect mounts, space and cleanup scope.

# Disks and Mounts

## Check space

```bash
df -h
df -h /
df -i
du -sh ./* 2>/dev/null | sort -rh | head
```

`du` measures directories while `df` measures filesystems. If they disagree, check deleted files still held open:

```bash
lsof +L1
```

`duf`, `ncdu` and `dust` are optional alternatives. Before cleaning, confirm ownership, mount points, running jobs and backups. Do not recursively delete an unknown `/data`, container volume or project directory.

## Devices and mounts

```bash
lsblk -f
findmnt
findmnt /path/to/mount
blkid
```

For removable media: confirm the device and filesystem, confirm the target directory, mount, use, `sync`, then unmount. One wrong device name can overwrite data.

```bash
sudo mount /dev/sdX1 /mnt/usb
sync
sudo umount /mnt/usb
```

## Network filesystems

CIFS, NFS, SSHFS and other network mounts have different authentication and disconnect rules. Never put real servers, usernames, credential files or private paths in public docs; use placeholders:

```text
//server.example/share /mnt/share cifs credentials=/path/to/credentials,uid=USER,gid=GROUP 0 0
```

Protect credential files with filesystem permissions. Stop programs using a mount before unmounting. On network failures, inspect `findmnt`, processes and logs instead of deleting the mount directory.

## Cleanup principles

- Use `df`, `du` and `docker system df` to establish scope first.
- Start with known caches, stopped containers or old build artifacts.
- Production volumes, photos, documents, databases and remote mounts need a backup and recovery plan.
- Do not start with `docker compose down -v`, `rm -rf` or `mkfs`.

<!-- lang:ja -->

> 要約：df、du、mount、lsblk などのディスクコマンドと、マウント、容量、掃除の範囲を安全に確認する方法です。

# ディスクとマウント

## 容量を見る

```bash
df -h
df -h /
df -i
du -sh ./* 2>/dev/null | sort -rh | head
```

`du` はディレクトリ、`df` はファイルシステムを測ります。数字が合わない場合は、削除済みでもプロセスが開いたままのファイルを調べます。

```bash
lsof +L1
```

`duf`、`ncdu`、`dust` は任意の代替ツールです。掃除の前に所有者、マウントポイント、実行中のジョブ、バックアップを確認し、未知の `/data`、コンテナボリューム、プロジェクトを再帰削除しません。

## ブロックデバイスとマウント

```bash
lsblk -f
findmnt
findmnt /path/to/mount
blkid
```

リムーバブルメディアは、デバイスとファイルシステムを確認 → 対象ディレクトリを確認 → mount → 使用 → `sync` → unmount の順です。デバイス名を一文字間違えるだけでデータを上書きします。

```bash
sudo mount /dev/sdX1 /mnt/usb
sync
sudo umount /mnt/usb
```

## ネットワークファイルシステム

CIFS、NFS、SSHFS などは認証と切断の規則が異なります。公開文書に実際のサーバー、ユーザー名、認証ファイル、非公開パスを書かず、プレースホルダーを使います。

```text
//server.example/share /mnt/share cifs credentials=/path/to/credentials,uid=USER,gid=GROUP 0 0
```

認証ファイルは権限で保護します。unmount 前にそのパスを使うプログラムを止め、ネットワーク障害ではディレクトリを削除せず `findmnt`、プロセス、ログを確認します。

## 掃除の原則

- まず `df`、`du`、`docker system df` で範囲を確定する。
- 既知のキャッシュ、停止コンテナ、古いビルド成果物から始める。
- 本番ボリューム、写真、文書、データベース、遠隔マウントにはバックアップと復旧手順が必要。
- `docker compose down -v`、`rm -rf`、`mkfs` を最初の手段にしない。
