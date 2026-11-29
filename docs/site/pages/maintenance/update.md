> 摘要：分别更新公开配置、Neovim 子模块、编辑器二进制和 Zinit 插件，并选择合适的回退方式。

# 更新流程

## 公开配置与子模块

```bash
cd "$HOME/dotfiles"
git status --short
git submodule status -- config/nvim
git -C config/nvim status --short
```

最后一条用于已初始化的子模块。先保存主仓库和子模块里的本地改动。然后执行：

```bash
git pull --ff-only && git submodule update --init --recursive -- config/nvim
```

如果不能快进，先检查分叉，不要用硬重置代替更新。子模块跟随主仓库记录的提交，不是 Neovim 配置仓库的最新分支。`bash pull.sh` 是另一种选择：快进拉取并同步、更新**所有**声明的子模块（包括 Ranger），不运行 dotlink。单独链接到 `~/nvim` 的用户应在该 checkout 中更新配置。

仅修改源文件内容时无需重建链接；仅新增或变更映射时，先按 [dotlink](../scripts/dotlink.html) 核对整段规则并备份。删除规则不会删除旧链接。核对后可用 `exec zsh` 重载 shell。

## Neovim 二进制与 Zinit 插件

`nvim-update` 是独立的用户级稳定版更新器，不更新 Neovim 配置。详见 [nvim-update](../scripts/nvim-update.html)；NixOS 用户应通过自己的系统配置更新。运行 `command -v nvim` 和 `nvim --version` 验证实际使用的二进制。

在已加载 Zinit 的交互式 Zsh 中，`zinit update --all` 更新其管理的插件和工具，`zinit update sharkdp/fd` 更新单项；系统包另行管理。

## 回退

- **公开配置**：先保存本地改动。从选定提交恢复所需文件，或对已发布且应撤销的提交在干净工作树上使用 `git revert <commit>`。不要把 `git reset --hard` 当作常规回退。若回退的是子模块指针，按新的指针更新子模块。
- **Neovim 二进制**：仅在确认 `~/.local/bin/nvim` 是更新器管理的链接、且旧版本完整可运行并与配置兼容时，才把它指回已保留的旧版本。不要覆盖其他安装器管理的路径。见 [nvim-update](../scripts/nvim-update.html)。
- **整个 init 安装**：Git 回退不撤销系统包、服务或登录 shell 变更；完整回滚和局部配置恢复见[清理与回滚](../scripts/cleanup.html)。

## 维护者更新 Neovim 指针

在 `iamcheyan/nvim` 发布配置提交后，在 dotfiles 中将 `config/nvim` checkout 到该已发布提交，检查 `git diff --submodule`，再单独记录 `config/nvim` 的指针变更。不要把子模块工作树中的本地修改当作可发布的指针。

<!-- lang:en -->

> Summary: Update the public config, Neovim submodule and binary, and Zinit plugins separately; choose the rollback that matches the change.

# Update Process

## Public configuration and submodule

```bash
cd "$HOME/dotfiles"
git status --short
git submodule status -- config/nvim
git -C config/nvim status --short
```

The last command is for an initialized submodule. Save local work in both repositories first. Then run:

```bash
git pull --ff-only && git submodule update --init --recursive -- config/nvim
```

If fast-forward fails, inspect the divergence; do not substitute a hard reset. The submodule follows the commit recorded by dotfiles, not the latest Neovim config branch. Alternatively, `bash pull.sh` fast-forwards and synchronizes and updates **all** declared submodules (including Ranger); it does not run dotlink. If you link to a separate `~/nvim` checkout, update its config there.

Source-only edits do not require relinking. For added or changed mappings, inspect the entire section and back up targets as described in [dotlink](../scripts/dotlink.html). Deleting a rule does not remove an old link. After verifying, use `exec zsh` to reload the shell.

## Neovim binary and Zinit plugins

`nvim-update` is a separate user-local stable release updater; it does not update Neovim configuration. See [nvim-update](../scripts/nvim-update.html); on NixOS, update through your system configuration. Verify the active binary with `command -v nvim` and `nvim --version`.

In an interactive Zsh with Zinit loaded, `zinit update --all` updates the plugins and tools it manages; `zinit update sharkdp/fd` updates one. System packages are managed separately.

## Rollback

- **Public configuration:** Save local work first. Restore specific files from a chosen commit, or use `git revert <commit>` in a clean worktree to undo a published commit. Do not use `git reset --hard` as routine rollback. If reverting a submodule pointer, update the submodule to the newly recorded commit.
- **Neovim binary:** Point `~/.local/bin/nvim` back to an older retained release only after verifying that the link is managed by the updater and that the older release runs and is compatible with your config. Do not overwrite paths managed by another installer. See [nvim-update](../scripts/nvim-update.html).
- **Entire init run:** Git rollback does not undo packages, services, or login-shell changes. See [Cleanup and rollback](../scripts/cleanup.html) for full rollback and partial configuration recovery.

## Maintainer: update the Neovim pointer

After publishing a config commit in `iamcheyan/nvim`, check out that published commit at `config/nvim`, review `git diff --submodule`, and record the pointer change in dotfiles separately. Local edits in a submodule worktree are not a publishable pointer.

<!-- lang:ja -->

> 要約：公開設定、Neovim サブモジュールと実行ファイル、Zinit プラグインを別々に更新し、変更に合った戻し方を選ぶ。

# 更新手順

## 公開設定とサブモジュール

```bash
cd "$HOME/dotfiles"
git status --short
git submodule status -- config/nvim
git -C config/nvim status --short
```

最後のコマンドは初期化済みのサブモジュール向けです。先に両リポジトリで未保存の作業を保全し、次を実行します。

```bash
git pull --ff-only && git submodule update --init --recursive -- config/nvim
```

早送りできない場合は分岐を確認し、ハードリセットで代用しないでください。サブモジュールは Neovim 設定の最新ブランチではなく、dotfiles が記録したコミットにそろいます。`bash pull.sh` でも早送り更新でき、Ranger を含め**すべて**の宣言済みサブモジュールを同期・更新しますが、dotlink は実行しません。別の `~/nvim` へリンクしている場合はそちらで設定を更新します。

リンク元のファイル内容だけの変更なら、リンクの再作成は不要です。規則を追加・変更したときだけ、[dotlink](../scripts/dotlink.html) に従ってセクション全体を確認し、対象をバックアップします。規則の削除だけでは既存リンクは消えません。確認後、`exec zsh` でシェルを読み直せます。

## Neovim 本体と Zinit プラグイン

`nvim-update` は安定版の実行ファイルをユーザー領域で更新するもので、Neovim の設定更新とは別です。[nvim-update](../scripts/nvim-update.html) を参照してください。NixOS ではシステム設定で更新します。実際の実行ファイルは `command -v nvim` と `nvim --version` で確認します。

Zinit を読み込んだ対話型 Zsh では、`zinit update --all` で管理対象のプラグインとツールを、`zinit update sharkdp/fd` で個別の項目を更新できます。システムパッケージは別に管理します。

## ロールバック

- **公開設定:** まずローカルの作業を退避します。必要なファイルだけを指定コミットから復元するか、公開済みの変更を取り消すならクリーンな作業ツリーで `git revert <commit>` を使います。通常の回復手段として `git reset --hard` は使わないでください。サブモジュールの参照を戻したら、そのコミットにサブモジュールを更新します。
- **Neovim 本体:** `~/.local/bin/nvim` が更新スクリプト管理下にあり、保存済みの旧版が動作し、設定と互換性があることを確認してからリンクを戻します。他のインストーラーが管理するパスを上書きしないでください。[nvim-update](../scripts/nvim-update.html) を参照してください。
- **init 全体:** Git ではパッケージ、サービス、ログインシェルの変更は戻せません。完全な巻き戻しと部分的な設定復元は[クリーンアップとロールバック](../scripts/cleanup.html)を参照してください。

## メンテナー向け：Neovim の参照を更新する

`iamcheyan/nvim` で設定のコミットを公開してから `config/nvim` をその公開コミットに切り替え、`git diff --submodule` を確認します。dotfiles には参照先の変更だけを記録します。サブモジュール内で未コミットの変更を行っても、他の利用者には届きません。
