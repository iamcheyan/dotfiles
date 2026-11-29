> 摘要：tmux-continuum 负责定时保存；公开配置使用 tmux-persist 的钩子按会话恢复。

# tmux-continuum

## 公开配置

`config/tmux/tmux.conf` 通过 TPM 加载 `tmux-plugins/tmux-continuum`。`config/tmux/restore.conf` 将 `@continuum-save-interval` 设为 `15`（分钟），并将 `@continuum-restore` 设为 `off`。这里关闭的是 **continuum 的启动恢复**，不是所有自动恢复。TPM 加载之后，`restore-hooks.conf` 注册 `session-created` 钩子：创建与快照同名的会话时，公开脚本会尝试恢复该会话，并在最新快照为空时寻找较早的有效快照。

## 保存链路

- continuum 依靠 `status-right` 的刷新触发保存，不是独立的后台定时器。自定义状态栏时保留它加入的 `#(...)`，或在加载 TPM 前设置 `status-right`。
- `restore.conf` 为 continuum 配置了公开的 `continuum_save_wrapper.sh`，该脚本调用 tmux-persist 的 `save.sh quiet all`。TPM 插件也可能设置这个兼容选项，排错时查看生效值。
- 分离客户端和关闭会话时另有公开的保存保护钩子。会话数据由 [tmux-persist](persist.html) 管理；continuum 不是第二套快照存储。

## 排错

```bash
tmux show-options -gv @continuum-save-interval
tmux show-options -gv @continuum-restore
tmux show-options -gv @resurrect-save-script-path
tmux show-options -gv status-right
tmux show-hooks -g session-created
```

若未定时保存，检查两个插件均已安装、状态栏启用且仍含 continuum 的保存命令。若新会话恢复了旧布局，即使 `@continuum-restore` 为 `off`，也应检查 `session-created` 钩子。可用 `Prefix + Ctrl+s` 手动保存。

<!-- lang:en -->
> Summary: tmux-continuum schedules saves; the public config uses tmux-persist hooks to restore individual sessions.

# tmux-continuum

## Public configuration

`config/tmux/tmux.conf` loads `tmux-plugins/tmux-continuum` through TPM. `config/tmux/restore.conf` sets `@continuum-save-interval` to `15` minutes and `@continuum-restore` to `off`. This disables **continuum's startup restore**, not all automatic restoration. After TPM loads, `restore-hooks.conf` registers a `session-created` hook. When you create a session with a saved name, the public guard attempts to restore it and looks for an older usable snapshot if the latest one is empty.

## How saves run

- Continuum triggers saves through `status-right` refreshes; it is not a separate background timer. If you customize the status line, keep the `#(...)` command continuum adds, or set `status-right` before TPM loads.
- `restore.conf` configures the public `continuum_save_wrapper.sh`, which calls tmux-persist's `save.sh quiet all`. A TPM plugin can also set this compatibility option, so inspect its effective value when troubleshooting.
- Separate public hooks guard saves on client detach and session close. [tmux-persist](persist.html) owns the snapshots; continuum does not maintain a second store.

## Troubleshooting

```bash
tmux show-options -gv @continuum-save-interval
tmux show-options -gv @continuum-restore
tmux show-options -gv @resurrect-save-script-path
tmux show-options -gv status-right
tmux show-hooks -g session-created
```

If scheduled saving does not work, check that both plugins are installed and the enabled status line still contains continuum's save command. If a new session restores an old layout even with `@continuum-restore` off, check the `session-created` hook. Use `Prefix + Ctrl+s` to save manually.

<!-- lang:ja -->
> 要約：tmux-continuum は定期保存を担当し、公開設定では tmux-persist のフックでセッションごとに復元します。

# tmux-continuum

## 公開設定

`config/tmux/tmux.conf` は TPM 経由で `tmux-plugins/tmux-continuum` を読み込みます。`config/tmux/restore.conf` は `@continuum-save-interval` を `15` 分、`@continuum-restore` を `off` に設定します。無効になるのは **continuum の起動時復元**であり、すべての自動復元ではありません。TPM の読み込み後、`restore-hooks.conf` が `session-created` フックを登録します。保存済みの名前でセッションを作ると公開スクリプトが復元を試み、最新のスナップショットが空なら過去の有効なスナップショットを探します。

## 保存の仕組み

- continuum は `status-right` の更新を使って保存を実行します。独立したバックグラウンドタイマーではありません。ステータス行をカスタマイズするときは、continuum が追加する `#(...)` を残すか、TPM の読み込み前に `status-right` を設定してください。
- `restore.conf` は公開の `continuum_save_wrapper.sh` を指定し、そのスクリプトは tmux-persist の `save.sh quiet all` を呼び出します。TPM プラグインもこの互換オプションを設定することがあるため、問題があれば実際の値を確認してください。
- クライアント切断時とセッション終了時には、別の公開フックが保存を保護します。スナップショットは [tmux-persist](persist.html) が管理し、continuum は別の保存先を持ちません。

## トラブルシューティング

```bash
tmux show-options -gv @continuum-save-interval
tmux show-options -gv @continuum-restore
tmux show-options -gv @resurrect-save-script-path
tmux show-options -gv status-right
tmux show-hooks -g session-created
```

定期保存されない場合は、両方のプラグインがインストールされ、ステータス行が有効で continuum の保存コマンドが残っているか確認します。`@continuum-restore` が off でも新しいセッションに以前のレイアウトが戻る場合は、`session-created` フックを確認してください。手動保存は `Prefix + Ctrl+s` です。
