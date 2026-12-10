#!/bin/sh
# Shared user-facing tmux messages. Templates are fixed here; arguments are data.

dotfiles_tmux_language() {
    if command -v tmux >/dev/null 2>&1; then
        dotfiles_lang_value=$(tmux show-option -gqv @dotfiles_lang 2>/dev/null) || dotfiles_lang_value=
        case "$dotfiles_lang_value" in
            en|zh|ja) printf '%s\n' "$dotfiles_lang_value"; return ;;
        esac
    fi
    if [ -r "$HOME/.config/tmux/language.conf" ]; then
        while IFS= read -r dotfiles_lang_line || [ -n "$dotfiles_lang_line" ]; do
            case "$dotfiles_lang_line" in
                'set -g @dotfiles_lang en') printf 'en\n'; return ;;
                'set -g @dotfiles_lang zh') printf 'zh\n'; return ;;
                'set -g @dotfiles_lang ja') printf 'ja\n'; return ;;
            esac
        done < "$HOME/.config/tmux/language.conf"
    fi
    printf 'en\n'
}

dotfiles_tmux_msg() {
    dotfiles_msg_lang=$(dotfiles_tmux_language)
    case "${1:-}" in
        en|zh|ja) dotfiles_msg_lang=$1; shift ;;
    esac
    dotfiles_msg_key=$1
    shift
    case "$dotfiles_msg_lang:$dotfiles_msg_key" in
        zh:recovery_running) dotfiles_msg_format='tmux 恢复失败：旧服务器 %s 仍在运行\n' ;;
        ja:recovery_running) dotfiles_msg_format='tmux の復旧に失敗しました：古いサーバー %s はまだ実行中です\n' ;;
        *:recovery_running) dotfiles_msg_format='tmux recovery failed: stale server %s is still running\n' ;;
        zh:recovery_clients) dotfiles_msg_format='跳过 tmux 恢复：服务器 %s 仍有连接的客户端（%s）\n' ;;
        ja:recovery_clients) dotfiles_msg_format='tmux の復旧を中止しました：サーバー %s に接続中のクライアントがあります（%s）\n' ;;
        *:recovery_clients) dotfiles_msg_format='tmux recovery skipped: server %s has connected clients (%s)\n' ;;
        zh:recovery_listener) dotfiles_msg_format='跳过 tmux 恢复：无法安全地确认套接字监听进程\n' ;;
        ja:recovery_listener) dotfiles_msg_format='tmux の復旧を中止しました：ソケットの待受プロセスを安全に特定できません\n' ;;
        *:recovery_listener) dotfiles_msg_format='tmux recovery skipped: socket listener could not be safely identified\n' ;;
        zh:recovery_socket) dotfiles_msg_format='tmux 恢复失败：无法删除遗留套接字 %s\n' ;;
        ja:recovery_socket) dotfiles_msg_format='tmux の復旧に失敗しました：残存するソケット %s を削除できません\n' ;;
        *:recovery_socket) dotfiles_msg_format='tmux recovery failed: could not remove orphaned socket %s\n' ;;
        zh:destroy_usage) dotfiles_msg_format='用法：tmux-destroy-session 会话名\n' ;;
        ja:destroy_usage) dotfiles_msg_format='使い方：tmux-destroy-session セッション名\n' ;;
        *:destroy_usage) dotfiles_msg_format='usage: tmux-destroy-session SESSION\n' ;;
        zh:destroy_helpers) dotfiles_msg_format='tmux-destroy-session：tmux-persist 辅助脚本不可用；拒绝关闭 %s\n' ;;
        ja:destroy_helpers) dotfiles_msg_format='tmux-destroy-session：tmux-persist の補助スクリプトを利用できません。%s の終了を拒否します\n' ;;
        *:destroy_helpers) dotfiles_msg_format='tmux-destroy-session: tmux-persist helpers are unavailable; refusing to kill %s\n' ;;
        zh:destroy_snapshots) dotfiles_msg_format='tmux-destroy-session：快照目录不存在；拒绝关闭 %s\n' ;;
        ja:destroy_snapshots) dotfiles_msg_format='tmux-destroy-session：スナップショットのディレクトリがありません。%s の終了を拒否します\n' ;;
        *:destroy_snapshots) dotfiles_msg_format='tmux-destroy-session: snapshot directory is absent; refusing to kill %s\n' ;;
        zh:copy_missing) dotfiles_msg_format='tmux-copy：找不到 tmux-clipboard-copy 辅助脚本\n' ;;
        ja:copy_missing) dotfiles_msg_format='tmux-copy：tmux-clipboard-copy の補助スクリプトが見つかりません\n' ;;
        *:copy_missing) dotfiles_msg_format='tmux-copy: tmux-clipboard-copy helper not found\n' ;;
        zh:clipboard_prefix) dotfiles_msg_format='tmux-clipboard-copy：' ;;
        ja:clipboard_prefix) dotfiles_msg_format='tmux-clipboard-copy：' ;;
        *:clipboard_prefix) dotfiles_msg_format='tmux-clipboard-copy: ' ;;
        zh:clipboard_copied) dotfiles_msg_format='已通过 %s 复制\n' ;;
        ja:clipboard_copied) dotfiles_msg_format='%s でコピーしました\n' ;;
        *:clipboard_copied) dotfiles_msg_format='copied with %s\n' ;;
        zh:clipboard_failed) dotfiles_msg_format='后端 %s 不可用或失败\n' ;;
        ja:clipboard_failed) dotfiles_msg_format='バックエンド %s を利用できないか、処理に失敗しました\n' ;;
        *:clipboard_failed) dotfiles_msg_format='backend %s unavailable or failed\n' ;;
        zh:clipboard_none) dotfiles_msg_format='没有可用的剪贴板后端（wsl/wayland/x11/mac）\n' ;;
        ja:clipboard_none) dotfiles_msg_format='使用できるクリップボードのバックエンドがありません（wsl/wayland/x11/mac）\n' ;;
        *:clipboard_none) dotfiles_msg_format='no working clipboard backend (wsl/wayland/x11/mac)\n' ;;
        zh:warning) dotfiles_msg_format='警告：%s\n' ;;
        ja:warning) dotfiles_msg_format='警告：%s\n' ;;
        *:warning) dotfiles_msg_format='warning: %s\n' ;;
        zh:config_missing) dotfiles_msg_format='找不到 tmux 配置；跳过 TPM 和插件安装。\n' ;;
        ja:config_missing) dotfiles_msg_format='tmux の設定が見つかりません。TPM とプラグインのセットアップをスキップします。\n' ;;
        *:config_missing) dotfiles_msg_format='tmux configuration not found; skipping TPM and plugin setup.\n' ;;
        zh:tmux_missing) dotfiles_msg_format='未安装 tmux；跳过 TPM 和插件安装。\n' ;;
        ja:tmux_missing) dotfiles_msg_format='tmux がインストールされていません。TPM とプラグインのセットアップをスキップします。\n' ;;
        *:tmux_missing) dotfiles_msg_format='tmux is not installed; skipping TPM and plugin setup.\n' ;;
        zh:git_missing) dotfiles_msg_format='未安装 git；跳过 TPM 和插件安装。\n' ;;
        ja:git_missing) dotfiles_msg_format='git がインストールされていません。TPM とプラグインのセットアップをスキップします。\n' ;;
        *:git_missing) dotfiles_msg_format='git is not installed; skipping TPM and plugin setup.\n' ;;
        zh:mkdir_failed) dotfiles_msg_format='无法创建 %s。\n' ;;
        ja:mkdir_failed) dotfiles_msg_format='%s を作成できませんでした。\n' ;;
        *:mkdir_failed) dotfiles_msg_format='could not create %s.\n' ;;
        zh:clone_failed) dotfiles_msg_format='无法克隆 TPM；未安装 tmux 插件。\n' ;;
        ja:clone_failed) dotfiles_msg_format='TPM をクローンできませんでした。tmux プラグインはインストールされていません。\n' ;;
        *:clone_failed) dotfiles_msg_format='could not clone TPM; tmux plugins were not installed.\n' ;;
        zh:tpm_conflict) dotfiles_msg_format='%s 已存在，但不是 TPM 检出目录；拒绝覆盖。\n' ;;
        ja:tpm_conflict) dotfiles_msg_format='%s は既に存在しますが、TPM のチェックアウトではありません。上書きを拒否します。\n' ;;
        *:tpm_conflict) dotfiles_msg_format='%s exists but is not a TPM checkout; refusing to overwrite it.\n' ;;
        zh:tpm_scripts) dotfiles_msg_format='TPM 已存在，但缺少安装脚本；跳过。\n' ;;
        ja:tpm_scripts) dotfiles_msg_format='TPM はありますが、インストール用スクリプトがありません。スキップします。\n' ;;
        *:tpm_scripts) dotfiles_msg_format='TPM is present but its installer scripts are missing; skipping.\n' ;;
        zh:server_failed) dotfiles_msg_format='无法启动 tmux 服务器；跳过 TPM 和插件安装。\n' ;;
        ja:server_failed) dotfiles_msg_format='tmux サーバーを起動できませんでした。TPM とプラグインのセットアップをスキップします。\n' ;;
        *:server_failed) dotfiles_msg_format='could not start the tmux server; skipping TPM and plugin setup.\n' ;;
        zh:session_failed) dotfiles_msg_format='无法创建临时 tmux 会话；跳过 TPM 安装。\n' ;;
        ja:session_failed) dotfiles_msg_format='一時的な tmux セッションを作成できませんでした。TPM のセットアップをスキップします。\n' ;;
        *:session_failed) dotfiles_msg_format='could not create a temporary tmux session; skipping TPM setup.\n' ;;
        zh:path_failed) dotfiles_msg_format='无法设置 tmux 插件路径。\n' ;;
        ja:path_failed) dotfiles_msg_format='tmux プラグインのパスを設定できませんでした。\n' ;;
        *:path_failed) dotfiles_msg_format='could not configure the tmux plugin path.\n' ;;
        zh:install_failed) dotfiles_msg_format='TPM 插件安装出错。\n' ;;
        ja:install_failed) dotfiles_msg_format='TPM プラグインのインストールでエラーが発生しました。\n' ;;
        *:install_failed) dotfiles_msg_format='TPM plugin installation reported an error.\n' ;;
        zh:update_failed) dotfiles_msg_format='TPM 插件更新出错。\n' ;;
        ja:update_failed) dotfiles_msg_format='TPM プラグインの更新でエラーが発生しました。\n' ;;
        *:update_failed) dotfiles_msg_format='TPM plugin update reported an error.\n' ;;
        zh:source_failed) dotfiles_msg_format='插件安装后无法加载 %s。\n' ;;
        ja:source_failed) dotfiles_msg_format='プラグインのインストール後に %s を読み込めませんでした。\n' ;;
        *:source_failed) dotfiles_msg_format='could not source %s after plugin installation.\n' ;;
        zh:installed) dotfiles_msg_format='TPM 和 tmux 插件已安装。\n' ;;
        ja:installed) dotfiles_msg_format='TPM と tmux プラグインをインストールしました。\n' ;;
        *:installed) dotfiles_msg_format='TPM and tmux plugins are installed.\n' ;;
        zh:setup_warnings) dotfiles_msg_format='TPM 安装完成，但有警告；请查看上方输出。\n' ;;
        ja:setup_warnings) dotfiles_msg_format='TPM のセットアップが完了しましたが、警告があります。上の出力を確認してください。\n' ;;
        *:setup_warnings) dotfiles_msg_format='TPM setup completed with warnings; inspect the output above.\n' ;;
        zh:skip_empty) dotfiles_msg_format="persist-save-guard：跳过空会话 '%s'\n" ;;
        ja:skip_empty) dotfiles_msg_format="persist-save-guard：空のセッション '%s' をスキップします\n" ;;
        *:skip_empty) dotfiles_msg_format="persist-save-guard: skipping empty session '%s'\n" ;;
        zh:language_usage) dotfiles_msg_format='用法：tmux-language {en|zh|ja}\n' ;;
        ja:language_usage) dotfiles_msg_format='使い方：tmux-language {en|zh|ja}\n' ;;
        *:language_usage) dotfiles_msg_format='Usage: tmux-language {en|zh|ja}\n' ;;
        zh:locale_missing) dotfiles_msg_format='找不到 tmux 语言文件：%s\n' ;;
        ja:locale_missing) dotfiles_msg_format='tmux の言語ファイルが見つかりません：%s\n' ;;
        *:locale_missing) dotfiles_msg_format='tmux locale file missing: %s\n' ;;
        zh:language_set) dotfiles_msg_format='tmux 语言已设为中文。\n' ;;
        ja:language_set) dotfiles_msg_format='tmux の表示言語を日本語に設定しました。\n' ;;
        *:language_set) dotfiles_msg_format='tmux language set to English.\n' ;;
        zh:language_conflict) dotfiles_msg_format='已保留自定义 language.conf；请在文件内修改 @dotfiles_lang。\n' ;;
        ja:language_conflict) dotfiles_msg_format='カスタム language.conf は維持しました。ファイル内の @dotfiles_lang を変更してください。\n' ;;
        *:language_conflict) dotfiles_msg_format='Custom language.conf was preserved; edit @dotfiles_lang in that file instead.\n' ;;
        *) return 1 ;;
    esac
    printf "$dotfiles_msg_format" "$@"
}
