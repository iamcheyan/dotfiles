#!/usr/bin/env bash
# Install TPM and all plugins declared by the dotfiles tmux configuration.
#
# Safe to run repeatedly. It never overwrites an existing TPM checkout or
# plugin directory, skips cleanly when tmux/git/configuration are unavailable,
# and exits 0 so a bootstrap step cannot fail the whole dotfiles initialization.

set -u

source "$(dirname -- "$0")/../tmux-ui-language.sh"

info() {
    dotfiles_tmux_msg "$@"
}

warning() {
    case "$1" in
        tpm_conflict) dotfiles_tmux_msg tpm_conflict "$2" >&2 ;;
        mkdir_failed) dotfiles_tmux_msg mkdir_failed "$2" >&2 ;;
        source_failed) dotfiles_tmux_msg source_failed "$2" >&2 ;;
        *) dotfiles_tmux_msg warning "$(dotfiles_tmux_msg "$@")" >&2 ;;
    esac
}

config_path="${XDG_CONFIG_HOME:-$HOME/.config}/tmux/tmux.conf"
if [ ! -f "$config_path" ]; then
    config_path="$HOME/.tmux.conf"
fi
if [ ! -f "$config_path" ]; then
    warning config_missing
    exit 0
fi

if ! command -v tmux >/dev/null 2>&1; then
    info tmux_missing
    exit 0
fi
if ! command -v git >/dev/null 2>&1; then
    info git_missing
    exit 0
fi

plugin_dir="${TMUX_PLUGIN_MANAGER_PATH:-${XDG_CONFIG_HOME:-$HOME/.config}/tmux/plugins}"
plugin_dir="${plugin_dir%/}"
tpm_dir="$plugin_dir/tpm"

if [ ! -d "$tpm_dir" ]; then
    mkdir -p "$plugin_dir" || {
        warning mkdir_failed "$plugin_dir"
        exit 0
    }
    if ! GIT_TERMINAL_PROMPT=0 git clone --depth 1 \
        https://github.com/tmux-plugins/tpm "$tpm_dir"; then
        warning clone_failed
        exit 0
    fi
elif [ ! -d "$tpm_dir/.git" ] && [ ! -x "$tpm_dir/bin/install_plugins" ]; then
    warning tpm_conflict "$tpm_dir"
    exit 0
fi

if [ ! -x "$tpm_dir/bin/install_plugins" ] || [ ! -x "$tpm_dir/bin/update_plugins" ]; then
    warning tpm_scripts
    exit 0
fi

if ! tmux start-server 2>/dev/null; then
    warning server_failed
    exit 0
fi

temporary_session=""
trap '[ -z "$temporary_session" ] || tmux kill-session -t "$temporary_session" 2>/dev/null || true' EXIT
if ! tmux has-session 2>/dev/null; then
    temporary_session="dotfiles-tpm-install-$$"
    if ! tmux new-session -d -s "$temporary_session" -c "$HOME" /bin/sh 2>/dev/null; then
        temporary_session=""
        warning session_failed
        exit 0
    fi
fi

# TPM resolves its plugin directory from the tmux server environment, not from
# the shell that invokes it. Set it before installing so fresh machines with no
# prior tmux session still use the dotfiles XDG plugin path.
tmux set-environment -g TMUX_PLUGIN_MANAGER_PATH "$plugin_dir/" || { warning path_failed; exit 0; }
export TMUX_PLUGIN_MANAGER_PATH="$plugin_dir/"


status=0
if ! "$tpm_dir/bin/install_plugins"; then
    warning install_failed
    status=1
fi
if ! "$tpm_dir/bin/update_plugins" all; then
    warning update_failed
    status=1
fi

# On a server created for this run, source the config so its TPM entry and
# bindings are active and a later acceptance check does not see returned 127.
if [ -n "$temporary_session" ]; then
    if ! tmux source-file "$config_path" 2>/dev/null; then
        warning source_failed "$config_path"
        status=1
    fi
    tmux kill-session -t "$temporary_session" 2>/dev/null || true
fi

if [ "$status" -eq 0 ]; then
    info installed
else
    warning setup_warnings
fi
exit 0
