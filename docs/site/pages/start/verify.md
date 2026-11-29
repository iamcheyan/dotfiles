> 摘要：核对实际加载的 Zsh、配置链接、Neovim 和可选工具。

# 安装后核对

## 核对部署链接

```bash
ls -ld ~/.zshrc ~/.vimrc ~/.config/nvim ~/.config/starship.toml
readlink ~/.config/nvim
```

将结果与 `dotlink/dotlinkrc` 对照。`~/.config/nvim` 通常链接到 `~/dotfiles/config/nvim`，满足条件时也会链接到独立的 `~/nvim`。若使用子模块，检查 `git -C "$HOME/dotfiles" submodule status -- config/nvim` 和 `config/nvim/init.lua`。发现异常时先诊断来源，别直接重跑整套安装；见 [dotlink](../scripts/dotlink.html)。

## 在新的交互式 Zsh 中检查

```zsh
print -r -- "$ZSH_VERSION"
for cmd in git curl fzf fd fdfind rg eza bat zoxide atuin nvim tmux; do
  command -v "$cmd" || print -r -- "Not found: $cmd"
done
type f ffd ra lfm v vssh
zinit list
print -r -- "$FZF_DEFAULT_COMMAND"
bindkey '^R'
```

`$ZSH_VERSION` 确认当前运行的是 Zsh；`$SHELL` 则可能仍是原登录 shell。Debian/Ubuntu 的 `fd` 可能叫 `fdfind`；两者都没有时，fzf 使用 `find`。`vssh` 是别名，`ffd` 有 `noglob` 别名。`eza`、`bat` 等可选命令不是启动条件；Ranger 不会自动安装，即使 `ra` 已定义。

## 核对 Neovim

```bash
command -v nvim
nvim --version | head -n 1
tree-sitter --version
```

当前配置需要 Neovim 0.12+，Treesitter 需要 Tree-sitter CLI 0.26.1+。轻量模式不安装编辑器，但仍部署配置。首次打开 Neovim 时让 lazy.nvim 完成安装，再用 `:checkhealth` 排查。若实际运行的是较旧的二进制，检查 PATH 和安装管理方式；不要覆盖不属于 [nvim-update](../scripts/nvim-update.html) 的链接。

<!-- lang:en -->

> Summary: Verify the active Zsh, deployed links, Neovim, and optional tools.

# Post-install verification

## Check deployed links

```bash
ls -ld ~/.zshrc ~/.vimrc ~/.config/nvim ~/.config/starship.toml
readlink ~/.config/nvim
```

Compare the results with `dotlink/dotlinkrc`. `~/.config/nvim` normally points to `~/dotfiles/config/nvim` but may point to a qualifying standalone `~/nvim` checkout. For the submodule, check `git -C "$HOME/dotfiles" submodule status -- config/nvim` and that `config/nvim/init.lua` is present. Diagnose unexpected targets before rerunning installers; see [dotlink](../scripts/dotlink.html).

## Check in a new interactive Zsh

```zsh
print -r -- "$ZSH_VERSION"
for cmd in git curl fzf fd fdfind rg eza bat zoxide atuin nvim tmux; do
  command -v "$cmd" || print -r -- "Not found: $cmd"
done
type f ffd ra lfm v vssh
zinit list
print -r -- "$FZF_DEFAULT_COMMAND"
bindkey '^R'
```

`$ZSH_VERSION` verifies the running shell; `$SHELL` may still name the old login shell. On Debian/Ubuntu, `fd` may be named `fdfind`; without either, the fzf file command falls back to `find`. `vssh` is an alias and `ffd` has a `noglob` alias. Optional tools such as `eza` and `bat` are not required for startup. Ranger is not automatically installed, even if `ra` is defined.

## Check Neovim

```bash
command -v nvim
nvim --version | head -n 1
tree-sitter --version
```

The current configuration requires Neovim 0.12+ and Treesitter needs Tree-sitter CLI 0.26.1+. Minimal mode still deploys the config but skips the editor installer. Let lazy.nvim finish on first launch, then use `:checkhealth` to diagnose problems. If an older binary wins on PATH, check its installation owner; do not overwrite a link that [nvim-update](../scripts/nvim-update.html) does not manage.

<!-- lang:ja -->

> 要約：実行中の Zsh、設定リンク、Neovim、オプションのツールを確認する。

# インストール後の確認

## 作成されたリンク

```bash
ls -ld ~/.zshrc ~/.vimrc ~/.config/nvim ~/.config/starship.toml
readlink ~/.config/nvim
```

`dotlink/dotlinkrc` と照合します。`~/.config/nvim` は通常 `~/dotfiles/config/nvim` を指しますが、条件を満たす場合は独立した `~/nvim` を指します。サブモジュールを使う場合は `git -C "$HOME/dotfiles" submodule status -- config/nvim` と `config/nvim/init.lua` の有無を確認します。リンク先が想定と違う場合は、インストールを繰り返す前に原因を確認してください。[dotlink](../scripts/dotlink.html) を参照してください。

## 新しい対話型 Zsh で確認

```zsh
print -r -- "$ZSH_VERSION"
for cmd in git curl fzf fd fdfind rg eza bat zoxide atuin nvim tmux; do
  command -v "$cmd" || print -r -- "Not found: $cmd"
done
type f ffd ra lfm v vssh
zinit list
print -r -- "$FZF_DEFAULT_COMMAND"
bindkey '^R'
```

`$ZSH_VERSION` で実行中のシェルを確認します。`$SHELL` は元のログインシェルを指している場合があります。Debian/Ubuntu では `fd` が `fdfind` の場合があります。どちらもなければ fzf のファイル検索は `find` にフォールバックします。`vssh` はエイリアス、`ffd` には `noglob` エイリアスがあります。`eza` や `bat` は起動に必須ではありません。`ra` が定義されていても Ranger は自動導入されません。

## Neovim の確認

```bash
command -v nvim
nvim --version | head -n 1
tree-sitter --version
```

現在の設定には Neovim 0.12 以降、Treesitter には Tree-sitter CLI 0.26.1 以降が必要です。軽量モードでは設定を配置しますが、本体の導入は省略します。初回起動時は lazy.nvim の導入が完了してから `:checkhealth` を使います。古い実行ファイルが優先される場合は PATH と管理元を確認し、[nvim-update](../scripts/nvim-update.html) の管理外のリンクを上書きしないでください。
