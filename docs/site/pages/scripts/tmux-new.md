> 摘要：tmux-new 启动或连接会话，并在 Linux 上有条件地处理无响应的默认服务器。

# tmux-new

仓库跟踪 `scripts/tmux-new`，但公开配置没有把它安装到 PATH。脚本最终执行 `/usr/bin/tmux`。无参数时创建或连接 `main`；首参数为 `new`、`new-session` 或以 `-` 开头时，按 `new-session -A` 处理；其他子命令直接传递。

```bash
bash scripts/tmux-new
bash scripts/tmux-new new -s work
bash scripts/tmux-new attach -t work
```

`-V` 等全局选项不会原样透传；查版本请用 `tmux -V`。

启动前检查 `${TMUX_TMPDIR:-/tmp}/tmux-$(id -u)/default`。如果 socket 存在但 `list-sessions` 失败，脚本用 Linux 的 `ss` 和 `/proc` 识别监听进程，并用 `ps` 查找 tmux 客户端。无法识别进程时不删除 socket；识别成功且未找到客户端时可能强制终止服务器并移除孤立 socket。检查不保证保留会话状态；不要把它当作持久化工具或通用 macOS 恢复脚本。

<!-- lang:en -->

> Summary: tmux-new starts or attaches to sessions and can recover an unresponsive default Linux server under specific conditions.

# tmux-new

`scripts/tmux-new` is tracked but the public config does not put it on PATH. It ultimately invokes `/usr/bin/tmux`. With no arguments it starts or attaches to `main`. A first argument of `new`, `new-session`, or an option starting with `-` routes to `new-session -A`; other subcommands are passed through.

```bash
bash scripts/tmux-new
bash scripts/tmux-new new -s work
bash scripts/tmux-new attach -t work
```

Global options like `-V` are not passed through as global options; use `tmux -V` to check the version.

Before launching, the script checks `${TMUX_TMPDIR:-/tmp}/tmux-$(id -u)/default`. If that socket exists and `list-sessions` fails, it uses Linux `ss` and `/proc` to identify the listener and `ps` to look for tmux clients. If it cannot identify the process it leaves the socket alone. If it identifies the process and finds no clients, it may forcibly stop the server and remove the orphaned socket. These checks do not preserve session state; this is neither a persistence tool nor a general macOS recovery script.

<!-- lang:ja -->

> 要約：tmux-new はセッションを作成・接続し、Linux では一定の条件で応答しない既定サーバーを復旧する。

# tmux-new

`scripts/tmux-new` はリポジトリの追跡対象ですが、公開設定では PATH に追加されません。最終的に `/usr/bin/tmux` を実行します。引数なしなら `main` を作成するか接続します。第 1 引数が `new`、`new-session`、または `-` で始まる場合は `new-session -A` に渡し、他のサブコマンドはそのまま渡します。

```bash
bash scripts/tmux-new
bash scripts/tmux-new new -s work
bash scripts/tmux-new attach -t work
```

`-V` などはグローバルオプションのまま渡されません。バージョンの確認には `tmux -V` を使います。

起動前に `${TMUX_TMPDIR:-/tmp}/tmux-$(id -u)/default` を確認します。ソケットが存在して `list-sessions` が失敗した場合、Linux の `ss` と `/proc` で待ち受けプロセスを特定し、`ps` で tmux クライアントを探します。プロセスを特定できなければソケットは残ります。特定でき、クライアントが見つからない場合は、サーバーを強制停止して孤立ソケットを削除することがあります。セッション状態を保護する仕組みではなく、macOS 向けの汎用復旧ツールでもありません。
