#!/usr/bin/env python3
"""Exercise the published tmux config and language selector in an isolated HOME/socket."""
import fcntl
import json
import os
import pty
import select
import shutil
import struct
import subprocess
import tempfile
import termios
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def check():
    if not shutil.which("tmux"):
        print("SKIP: tmux unavailable")
        return
    with tempfile.TemporaryDirectory(prefix="tmux-lang-test-") as work:
        scratch = Path(work)
        home = scratch / "home"
        config = home / ".config/tmux"
        config.mkdir(parents=True)
        (home / "dotfiles").symlink_to(ROOT, target_is_directory=True)
        for name in ("tmux.conf", "restore.conf", "restore-hooks.conf"):
            (config / name).symlink_to(ROOT / "config/tmux" / name)
        (config / "scripts").symlink_to(ROOT / "config/tmux/scripts", target_is_directory=True)
        tpm = config / "plugins/tpm/tpm"
        tpm.parent.mkdir(parents=True)
        tpm.write_text("# no external plugins in fixture\n")
        sockets = scratch / "sockets"
        sockets.mkdir(mode=0o700)
        env = {"HOME": str(home), "PATH": os.environ["PATH"], "TERM": "xterm-256color",
               "XDG_CONFIG_HOME": str(home / ".config"), "TMUX_TMPDIR": str(sockets), "LANG": "C.UTF-8"}
        name = "language-test"

        def tm(*args):
            return subprocess.run(["tmux", "-L", name, *args], env=env, check=True,
                                  capture_output=True, text=True).stdout.strip()

        child = None
        master = None
        try:
            tm("-f", str(config / "tmux.conf"), "new-session", "-d", "-s", "test", "-x", "100", "-y", "24", "sleep 30")
            pane = tm("list-panes", "-t", "test", "-F", "#{pane_id}")
            assert tm("show-option", "-gqv", "@dotfiles_lang") == "en"
            assert tm("show-option", "-gqv", "@ui_menu_close") == "Close Pane"
            socket_path = tm("display-message", "-p", "-t", pane, "#{socket_path}")
            master, slave = pty.openpty()
            fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 24, 100, 0, 0))
            child = subprocess.Popen(["tmux", "-L", name, "attach-session", "-t", "test"],
                                     stdin=slave, stdout=slave, stderr=slave, env=env, start_new_session=True)
            os.close(slave)

            def output(seconds=0.5):
                data = b""
                until = time.monotonic() + seconds
                while time.monotonic() < until:
                    ready, _, _ = select.select([master], [], [], 0.08)
                    if ready:
                        try:
                            data += os.read(master, 65536)
                        except OSError:
                            break
                return data

            output(0.2)
            labels = {"en": "Close Pane", "zh": "关闭分屏", "ja": "ペインを閉じる"}
            for lang, label in labels.items():
                selected = dict(env, TMUX=f"{socket_path},123,0")
                subprocess.run([str(ROOT / "scripts/tmux-language"), lang], env=selected,
                               check=True, capture_output=True)
                assert tm("show-option", "-gqv", "@dotfiles_lang") == lang
                assert tm("show-option", "-gqv", "@ui_menu_close") == label
                assert (config / "language.conf").read_text() == f"set -g @dotfiles_lang {lang}\n"
                close_label = tm("show-option", "-gqv", "@ui_menu_close")
                language_label = tm("show-option", "-gqv", "@ui_menu_language")
                assert close_label == label, f"{lang} menu label mismatch"
                assert language_label == {"en": "Language", "zh": "语言", "ja": "言語"}[lang]
                assert tm("show-option", "-gqv", "@ui_menu_sync_enable") == {"en": "Enable Sync Panes", "zh": "开启分屏同步", "ja": "ペイン同期を有効化"}[lang]
                assert tm("show-option", "-gqv", "@ui_destroy_prompt") == {"en": "Destroy session and saved state:", "zh": "删除会话及保存的状态：", "ja": "セッションと保存状態を削除："}[lang]
                assert tm("show-option", "-gqv", "@ui_copy_full_new") == {"en": "COPY MODE | New logs in background | q: live | y: copy", "zh": "复制模式 | 后台有新日志 | q: 看最新 | y: 再复制", "ja": "コピー中 | 新着ログあり | q: 最新へ | y: 再コピー"}[lang]

            os.write(master, b"\x02L")  # Prefix + L
            language_menu = output()
            assert "言語".encode() in language_menu
            assert all(item.encode() in language_menu for item in ("English", "中文", "日本語"))
            os.write(master, b"z")  # choose Chinese from the tmux menu
            deadline = time.monotonic() + 3
            while tm("show-option", "-gqv", "@dotfiles_lang") != "zh":
                assert time.monotonic() < deadline, "language menu selection was not applied"
                time.sleep(0.05)
            assert (config / "language.conf").read_text() == "set -g @dotfiles_lang zh\n"
            os.write(master, b"\x02X")  # cancel the localized destructive confirmation
            assert "删除会话及保存的状态".encode() in output()
            os.write(master, b"n")
            assert tm("has-session", "-t", "test") == ""
            assert tm("show-option", "-gqv", "@dotfiles_lang") == "zh"
            assert (config / "language.conf").stat().st_mode & 0o777 == 0o600
            print("PASS: default English; EN/ZH/JA menu, confirmation and persistence; session preserved")
        finally:
            if child and child.poll() is None:
                child.terminate()
                child.wait(timeout=5)
            if master is not None:
                os.close(master)
            subprocess.run(["tmux", "-L", name, "kill-server"], env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    check()
