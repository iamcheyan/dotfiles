> 摘要：uname、lscpu、free、journalctl、systemctl 等系统信息与服务管理命令，使用通用的 Linux 排障流程。

# 系统信息与日志

这篇只记录跨发行版的诊断方法；服务名称、权限和是否使用 systemd 取决于你的系统与部署方式。

## 系统身份与资源

```bash
hostnamectl
uname -a
cat /etc/os-release
lscpu
free -h
lsblk
```

先确认系统身份和资源，再决定是否要安装、重启或清理。不要把本机的 CPU、内存、磁盘、内网地址或服务清单复制进公开配置。

## 内核与日志

```bash
dmesg -T | tail -50
journalctl -b -p warning
journalctl --disk-usage
journalctl -k --since '1 hour ago'
```

普通用户可能不能读取完整的内核日志。只在确认范围后使用 `sudo`，日志分享前删去令牌、地址、用户名、路径和聊天内容。

## systemd 服务

```bash
systemctl status 服务名
systemctl is-active 服务名
systemctl --failed
systemctl restart 服务名
systemctl daemon-reload       # 修改 unit 后才需要
systemctl --user status 服务名
systemctl --user list-timers
```

修改 unit 后先 `daemon-reload`，再只重启目标服务。`systemctl enable` 和 `start` 是不同动作；不要把进程存在当成服务健康，应用还要做真实请求或功能检查。

## 分层排查

| 层 | 示例检查 |
|---|---|
| 用户进程 | `ps`, `pgrep`, `systemctl --user` |
| 系统服务 | `systemctl`, `journalctl -u` |
| 容器 | `docker ps`, `docker logs`, `docker inspect` |
| 远程或虚拟化平台 | 查平台自身的控制面板；客户机不一定能操作宿主机 |

常用顺序：确认配置和命令 → 看进程 → 看监听端口 → 发一次健康请求 → 查看相关日志。修复前记录状态，避免误杀、删卷或重建生产数据。

<!-- lang:en -->

> Summary: System information and service-management commands such as uname, lscpu, free, journalctl and systemctl, using a portable Linux troubleshooting workflow.

# System Information and Logs

This page records portable diagnostics. Service names, permissions and whether systemd is present depend on your system and deployment.

## Identity and resources

```bash
hostnamectl
uname -a
cat /etc/os-release
lscpu
free -h
lsblk
```

Confirm identity and resources before installing, restarting or cleaning anything. Do not copy a machine's CPU, memory, disk, private addresses or service inventory into public configuration.

## Kernel and logs

```bash
dmesg -T | tail -50
journalctl -b -p warning
journalctl --disk-usage
journalctl -k --since '1 hour ago'
```

A normal user may not be able to read all kernel logs. Use `sudo` only for a known scope, and redact tokens, addresses, usernames, paths and private messages before sharing logs.

## systemd services

```bash
systemctl status service
systemctl is-active service
systemctl --failed
systemctl restart service
systemctl daemon-reload       # after editing a unit
systemctl --user status service
systemctl --user list-timers
```

After editing a unit, reload the manager and restart only the target service. `enable` and `start` are different actions. A process existing is not proof of health; make a real request or functional check.

## Layered troubleshooting

| Layer | Example checks |
|---|---|
| User processes | `ps`, `pgrep`, `systemctl --user` |
| System services | `systemctl`, `journalctl -u` |
| Containers | `docker ps`, `docker logs`, `docker inspect` |
| Remote or virtual platform | Use that platform's control plane; a guest may not control its host |

Usual order: verify configuration and command resolution → inspect the process → inspect listening ports → make one health request → read the relevant logs. Record state before repairs; do not kill broadly, delete volumes or rebuild production data casually.

<!-- lang:ja -->

> 要約：uname、lscpu、free、journalctl、systemctl などのシステム情報・サービス管理コマンドと、汎用的な Linux 障害調査手順です。

# システム情報とログ

ここでは移植性のある診断だけを扱います。サービス名、権限、systemd の有無は環境と配置によって異なります。

## システムとリソース

```bash
hostnamectl
uname -a
cat /etc/os-release
lscpu
free -h
lsblk
```

インストール、再起動、掃除の前にシステムの情報とリソースを確認します。特定マシンの CPU、メモリ、ディスク、非公開アドレス、サービス一覧を公開設定にコピーしません。

## カーネルとログ

```bash
dmesg -T | tail -50
journalctl -b -p warning
journalctl --disk-usage
journalctl -k --since '1 hour ago'
```

一般ユーザーはすべてのカーネルログを読めないことがあります。範囲を確認してから `sudo` を使い、ログを共有する前にトークン、アドレス、ユーザー名、パス、私的メッセージを削除します。

## systemd サービス

```bash
systemctl status サービス名
systemctl is-active サービス名
systemctl --failed
systemctl restart サービス名
systemctl daemon-reload       # unit を編集した後
systemctl --user status サービス名
systemctl --user list-timers
```

unit を編集した後は manager を reload し、対象サービスだけを再起動します。`enable` と `start` は別の操作です。プロセスが存在するだけでは正常とは限らないため、実際のリクエストや機能確認を行います。

## 層ごとの調査

| 層 | 確認例 |
|---|---|
| ユーザープロセス | `ps`、`pgrep`、`systemctl --user` |
| システムサービス | `systemctl`、`journalctl -u` |
| コンテナ | `docker ps`、`docker logs`、`docker inspect` |
| リモート・仮想化基盤 | 基盤側の管理画面を使う。ゲストからホストを操作できるとは限らない |

設定とコマンド解決を確認 → プロセス → リスニングポート → ヘルスリクエスト → 関連ログの順で調べます。修復前に状態を記録し、広範囲な kill、ボリューム削除、本番データの再構築を避けます。
