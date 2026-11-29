> 摘要：ip、ss、curl、ssh、rsync 等网络命令，以及不泄露私人基础设施的排障方法。

# 网络与传输

公开文档使用通用主机名、端口和路径。实际网络边界、VPN、代理、NAS 与远程服务属于部署环境，不是 dotfiles 默认配置。

## 查看网络状态

```bash
ip -br addr
ip route
ip link
ss -ltn
ss -s
```

端口被占时先查看监听 PID 和完整命令行，再决定是否换端口或停止目标服务：

```bash
ss -ltnp | rg ':端口号'
ps -fp PID
```

不要把私有 IP、MagicDNS 名称、真实端口清单或内部域名放入公开仓库。

## 连通性和 HTTP

```bash
ping -c 4 example.com
curl --fail --max-time 10 https://example.com/
curl -I https://example.com/
```

脚本和 cron 必须使用超时，并检查 HTTP 状态和响应内容；DNS 成功或进程存在都不代表应用正常。需要认证的请求不要把 header、Cookie 或完整 URL 写进日志。

## SSH 与端口转发

```bash
ssh user@example.com
ssh -L 8080:127.0.0.1:80 user@example.com
rsync -av --exclude=.git ./ user@example.com:/path/to/backup/
```

首次连接核对主机指纹；使用 `~/.ssh/config` 和密钥权限管理连接。示例中的用户名、主机和远端路径都要替换，不要把凭据放在命令行。

## VPN、代理与文件共享

Tailscale、WireGuard、SSHFS、CIFS 和代理的配置取决于系统层或私有层。公开 dotfiles 可以提供通用命令，但不应宣称某个私人服务、地址或 VPN 是所有用户的实际入口。

```bash
tailscale status
findmnt /path/to/share
```

## 失败排查

`curl` 卡住：加 `--max-time`；连接拒绝：先看监听端口和服务日志；连接超时：区分 DNS、防火墙、路由和服务端；SSH 失败：用 `ssh -vv`，但分享日志前清理用户名、地址、指纹和认证信息。

<!-- lang:en -->

> Summary: ip, ss, curl, ssh and rsync, with troubleshooting practices that do not expose private infrastructure.

# Network and Transfer

Public docs use generic hosts, ports and paths. Network boundaries, VPNs, proxies, NAS and remote services belong to a deployment environment, not to the dotfiles default.

## Inspect network state

```bash
ip -br addr
ip route
ip link
ss -ltn
ss -s
```

When a port is occupied, inspect its PID and full command line before changing the port or stopping anything:

```bash
ss -ltnp | rg ':port'
ps -fp PID
```

Do not put private IPs, MagicDNS names, real port inventories or internal domains in public files.

## Connectivity and HTTP

```bash
ping -c 4 example.com
curl --fail --max-time 10 https://example.com/
curl -I https://example.com/
```

Scripts and cron jobs need timeouts and should check both status and response. DNS success or a process existing does not prove that an application works. Never log auth headers, cookies or complete sensitive URLs.

## SSH and forwarding

```bash
ssh user@example.com
ssh -L 8080:127.0.0.1:80 user@example.com
rsync -av --exclude=.git ./ user@example.com:/path/to/backup/
```

Verify the host fingerprint on first connection. Use `~/.ssh/config` and key permissions for connection management; replace the example user, host and path, and keep credentials out of the command line.

## VPNs, proxies and shares

Tailscale, WireGuard, SSHFS, CIFS and proxies depend on the system or private layer. Public dotfiles can document generic commands, but must not claim that a private service, address or VPN is every user's entry point.

```bash
tailscale status
findmnt /path/to/share
```

## Failure triage

For a hanging `curl`, add `--max-time`. For connection refused, inspect the listener and service logs. For a timeout, separate DNS, firewall, routing and server causes. For SSH failures, use `ssh -vv`, but redact users, addresses, fingerprints and auth data before sharing logs.

<!-- lang:ja -->

> 要約：ip、ss、curl、ssh、rsync などのネットワークコマンドと、非公開インフラを漏らさない障害調査の方法です。

# ネットワークと転送

公開文書では一般的なホスト名、ポート、パスを使います。ネットワーク境界、VPN、プロキシ、NAS、遠隔サービスは配置環境に属し、dotfiles の既定ではありません。

## ネットワーク状態を見る

```bash
ip -br addr
ip route
ip link
ss -ltn
ss -s
```

ポートが使用中なら、変更や停止の前に PID と完全なコマンドラインを確認します。

```bash
ss -ltnp | rg ':port'
ps -fp PID
```

非公開 IP、MagicDNS 名、実際のポート一覧、内部ドメインを公開ファイルに書きません。

## 接続と HTTP

```bash
ping -c 4 example.com
curl --fail --max-time 10 https://example.com/
curl -I https://example.com/
```

スクリプトや cron にはタイムアウトを付け、ステータスと応答内容を確認します。DNS が引けることやプロセスが存在することだけで、アプリが正常とは限りません。認証ヘッダー、Cookie、機密 URL をログに残しません。

## SSH とポート転送

```bash
ssh user@example.com
ssh -L 8080:127.0.0.1:80 user@example.com
rsync -av --exclude=.git ./ user@example.com:/path/to/backup/
```

初回接続ではホスト指紋を確認します。接続管理には `~/.ssh/config` と鍵の権限を使い、例のユーザー、ホスト、パスを置き換えて、認証情報をコマンドラインに置きません。

## VPN、プロキシ、共有

Tailscale、WireGuard、SSHFS、CIFS、プロキシの設定はシステム層またはプライベート層に依存します。公開 dotfiles は一般的なコマンドを説明できますが、特定の非公開サービス、アドレス、VPN を全ユーザーの入口として説明しません。

```bash
tailscale status
findmnt /path/to/share
```

## 失敗の切り分け

`curl` が固まる場合は `--max-time` を追加します。接続拒否なら待ち受けとログ、タイムアウトなら DNS・ファイアウォール・ルート・サーバーを分けて確認します。SSH の失敗には `ssh -vv` を使えますが、ログ共有前にユーザー名、アドレス、指紋、認証情報を削除します。
