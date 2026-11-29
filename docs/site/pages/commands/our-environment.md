> 摘要：用公开 dotfiles 在不同终端里核对 Shell、配置链接、tmux 和 GitHub CLI。

# 终端环境实战

下面是可在自己的机器上执行的示例，不是维护者的机器清单。平台、终端与可选软件不同，结果也会不同。

## 确认当前加载的是哪份配置

```zsh
print -r -- "${ZSH_VERSION:-not running Zsh}"
ls -ld ~/.zshrc ~/.config/tmux/tmux.conf ~/.config/nvim
type -a f ffd find native-find grep native-grep
```

公开 `zshrc` 提供 `f`、`ffd` 等交互入口，并加载仓库别名。公开 `find` 和 `grep` 可借助 `fd` 或 `rg`，也提供绕过包装器的 `native-find`、`native-grep`。不要假设 Bash 脚本或 CI 中也加载了这些 Zsh 定义。详见 [Zsh 加载顺序](../shell/loading.html)和[搜索命令](search.html)。

## 在远程终端里保留工作

```bash
tmux new -s work       # 首次创建
tmux ls                # 查看已有会话
tmux attach -t work    # 断开 SSH 后重新连接
```

断开客户端与终止 tmux 会话不是一回事。剪贴板复制经过 tmux 和终端两层；使用 OSC 52 需要客户端支持并允许该序列，不能保证所有 SSH 和网页终端都可用。用无敏感内容的短文本测试，见 [tmux 配置](../configs/tmux.html)与 [tmux-yank](../tmux-plugins/yank.html)。

## 分开验证 Git 和 GitHub CLI

```bash
git status --short --branch
gh auth status
gh pr list --author @me
```

Git 远端可能走 SSH 或 HTTPS，`gh` 的 API 登录则是另一项检查。不要复制他人的认证目录或把令牌写进仓库；见 [GitHub CLI](../tools/gh.html)。

## 判断问题是否来自公开配置

先检查[安装结果](../start/verify.html)，再确认命令是否为可选安装、是否存在本地覆盖，以及系统是否负责提供该软件。不同仓库的分工见[仓库边界](../maintenance/boundaries.html)。

<!-- lang:en -->

> Summary: Check the shell, configuration links, tmux and GitHub CLI with public dotfiles across terminals.

# Terminal Environment in Practice

These are examples to run on your own machine, not a maintainer machine inventory. Results depend on your platform, terminal and optional software.

## Check which configuration is loaded

```zsh
print -r -- "${ZSH_VERSION:-not running Zsh}"
ls -ld ~/.zshrc ~/.config/tmux/tmux.conf ~/.config/nvim
type -a f ffd find native-find grep native-grep
```

The public `zshrc` provides interactive helpers such as `f` and `ffd` and loads repository aliases. The public `find` and `grep` wrappers can use `fd` or `rg`; `native-find` and `native-grep` skip the wrappers. Do not assume Bash scripts or CI jobs load those Zsh definitions. See [Zsh load order](../shell/loading.html) and [search commands](search.html).

## Keep work running in a remote terminal

```bash
tmux new -s work       # create the first time
tmux ls                # list sessions
tmux attach -t work    # reconnect after disconnecting from SSH
```

Disconnecting a client is not the same as ending a tmux session. Clipboard copying depends on both tmux and the terminal: OSC 52 requires a client that supports and allows it. Test with a short piece of non-sensitive text rather than assuming it works in every SSH or web terminal. See [tmux configuration](../configs/tmux.html) and [tmux-yank](../tmux-plugins/yank.html).

## Check Git and GitHub CLI separately

```bash
git status --short --branch
gh auth status
gh pr list --author @me
```

The Git remote may use SSH or HTTPS. API authentication in `gh` is a separate check. Do not copy someone else's authentication directory or store tokens in the repository; see [GitHub CLI](../tools/gh.html).

## Check whether a problem comes from public configuration

[Verify your installation](../start/verify.html), then check for optional tools, local overrides and dependencies provided by the operating system. See [repository boundaries](../maintenance/boundaries.html) for ownership.

<!-- lang:ja -->

> 要約：公開 dotfiles を使い、端末ごとにシェル、設定リンク、tmux、GitHub CLI を確認します。

# ターミナル環境の実践

自分のマシンで実行する例です。管理者個人の環境一覧ではなく、OS、端末、任意導入のツールによって結果は異なります。

## どの設定を読み込んでいるか確認する

```zsh
print -r -- "${ZSH_VERSION:-not running Zsh}"
ls -ld ~/.zshrc ~/.config/tmux/tmux.conf ~/.config/nvim
type -a f ffd find native-find grep native-grep
```

公開の `zshrc` は `f`、`ffd` などの対話用関数を定義し、リポジトリのエイリアスを読み込みます。`find` と `grep` のラッパーは `fd` または `rg` を利用でき、`native-find`、`native-grep` はラッパーを通さず実行します。Bash スクリプトや CI ジョブにも同じ Zsh 定義が読み込まれるとは限りません。[Zsh の読み込み順](../shell/loading.html)と[検索コマンド](search.html)を参照してください。

## リモート端末で作業を継続する

```bash
tmux new -s work       # 最初に作成
tmux ls                # セッションの一覧
tmux attach -t work    # SSH が切れた後に再接続
```

クライアントの切断と tmux セッションの終了は異なります。クリップボードへのコピーは tmux と端末の両方に依存します。OSC 52 は端末側で対応・許可されている必要があり、どの SSH 端末やブラウザー端末でも使えるわけではありません。機密を含まない短いテキストで試し、[tmux 設定](../configs/tmux.html)と [tmux-yank](../tmux-plugins/yank.html)を確認してください。

## Git と GitHub CLI を別々に確認する

```bash
git status --short --branch
gh auth status
gh pr list --author @me
```

Git リモートは SSH または HTTPS を使います。`gh` の API 認証は別途確認します。他人の認証ディレクトリをコピーしたり、トークンをリポジトリに保存したりしないでください。[GitHub CLI](../tools/gh.html)を参照してください。

## 公開設定に起因する問題か切り分ける

[導入結果](../start/verify.html)を確認し、任意導入のツール、ローカルでの上書き、OS が提供する依存関係を切り分けます。担当範囲は[リポジトリの境界](../maintenance/boundaries.html)を参照してください。
