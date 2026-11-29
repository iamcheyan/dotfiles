> 摘要：ps、top、kill、jobs、nohup 等进程与作业控制命令，包含安全终止和资源检查方法。

# 进程与作业

## 查看进程

```bash
ps
ps aux
ps -ef --forest
pgrep -af 'pattern'
pidof command
```

先用 `pgrep -af` 精确确认命令行和 PID，再决定是否发送信号。不要使用宽泛的 `pkill -f python`、`pkill node` 或 `killall`，这可能误杀无关服务。

## 监视资源

```bash
top
htop
btop
free -h
ps aux --sort=-%mem | head
cat /proc/pressure/memory
```

`btop`、`procs` 等是可选工具；缺少时使用 `top`、`ps`。内存紧张时暂停启动重任务，并先找出真正的高占用进程，而不是凭名称猜测。

## 终止进程

```bash
kill PID                 # 先请求正常退出（SIGTERM）
kill -HUP PID            # 仅在程序文档支持时重载
sleep 3
kill -9 PID              # 最后手段，可能丢数据
```

数据库、写文件和容器进程尤其不应直接 `-9`。状态为 `D` 的进程通常在等待 I/O，强杀也未必有效；僵尸进程应检查其父进程。

## 作业与后台运行

```bash
command &
Ctrl+Z; bg
jobs
fg %1
nohup command >out.log 2>&1 &
disown %1
```

对于长任务，优先使用 tmux 或 systemd，而不是把大量命令丢进后台。日志文件不要包含凭据；结束后清理不再需要的会话和临时文件。

## 排障顺序

确认目标 → 读取完整命令行 → 看 CPU、内存、I/O 和打开文件 → 发送 TERM → 查看日志和退出状态 → 只有必要时才 KILL。验证服务时还要访问它的接口；“进程还在”不是功能正常的证明。

<!-- lang:en -->

> Summary: Process and job control with ps, top, kill, jobs and nohup, including safe termination and resource checks.

# Processes and Jobs

## Inspect processes

```bash
ps
ps aux
ps -ef --forest
pgrep -af 'pattern'
pidof command
```

Use `pgrep -af` to confirm the exact command line and PID before sending a signal. Avoid broad `pkill -f python`, `pkill node` or `killall` patterns; they can terminate unrelated services.

## Monitor resources

```bash
top
htop
btop
free -h
ps aux --sort=-%mem | head
cat /proc/pressure/memory
```

`btop` and `procs` are optional; use `top` and `ps` when they are absent. Under memory pressure, pause new heavy work and identify the actual consumer instead of guessing from a process name.

## Terminate a process

```bash
kill PID                 # request a clean exit (SIGTERM)
kill -HUP PID            # reload only when documented by the program
sleep 3
kill -9 PID              # last resort; data may be lost
```

Do not send `-9` casually to databases, writers or containers. A process in `D` state is usually waiting for I/O, and a zombie requires attention to its parent.

## Jobs and background work

```bash
command &
Ctrl+Z; bg
jobs
fg %1
nohup command >out.log 2>&1 &
disown %1
```

Prefer tmux or systemd for long-running work. Keep credentials out of logs and clean up sessions and temporary files when finished.

## Troubleshooting order

Confirm the target → read the full command line → inspect CPU, memory, I/O and open files → send TERM → read logs and exit status → use KILL only if necessary. Test the service endpoint as well; a process existing is not proof that its function works.

<!-- lang:ja -->

> 要約：ps、top、kill、jobs、nohup などのプロセス・ジョブ操作と、安全な終了、リソース確認の方法です。

# プロセスとジョブ

## プロセスを見る

```bash
ps
ps aux
ps -ef --forest
pgrep -af 'pattern'
pidof command
```

シグナルを送る前に `pgrep -af` でコマンドラインと PID を正確に確認します。広すぎる `pkill -f python`、`pkill node`、`killall` は無関係なサービスまで終了させるため避けます。

## リソースを監視する

```bash
top
htop
btop
free -h
ps aux --sort=-%mem | head
cat /proc/pressure/memory
```

`btop` や `procs` は任意ツールです。未導入なら `top` と `ps` を使います。メモリが逼迫したら重い作業の開始を止め、名前で決めつけず実際の消費元を調べます。

## プロセスを終了する

```bash
kill PID                 # 正常終了を要求（SIGTERM）
kill -HUP PID            # プログラムが対応する場合だけ reload
sleep 3
kill -9 PID              # 最後の手段。データを失う可能性がある
```

データベース、書き込み中のプロセス、コンテナに `-9` を安易に送らないでください。`D` 状態は I/O 待ちの場合が多く、ゾンビは親プロセスを調べます。

## ジョブとバックグラウンド

```bash
command &
Ctrl+Z; bg
jobs
fg %1
nohup command >out.log 2>&1 &
disown %1
```

長時間の処理には tmux や systemd を優先します。ログに認証情報を含めず、終了後は不要なセッションと一時ファイルを整理します。

## 調査の順序

対象を確認 → 完全なコマンドラインを読む → CPU、メモリ、I/O、開いているファイルを調べる → TERM → ログと終了状態 → 必要な場合だけ KILL。サービスのエンドポイントも確認し、プロセスが存在するだけで正常と判断しません。
