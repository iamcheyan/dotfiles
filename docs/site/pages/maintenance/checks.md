> 摘要：修改配置后运行语法检查、隔离的脚本测试和站点验证。

# 检查与测试

## 静态检查

在仓库根目录运行。使用对应的解释器；`-n` 只检查语法，不证明运行时依赖或加载顺序正常。

```bash
zsh -d -n zshrc
zsh -d -n aliases.conf
bash -n init.sh
bash -n dotlink/dotlink
bash -n scripts/init-checkpoint.sh
git diff --check
```

## 隔离测试

```bash
bash scripts/tests/init_checkpoint_test.sh
bash scripts/tests/nvim_update_test.sh
bash scripts/tests/tmux_plugins_test.sh
python3 scripts/tests/pipx_install_test.py
```

检查点测试使用假的 `qm`，覆盖预览、保存、恢复和拒绝条件，不接触真实 VM。Neovim 更新器测试用本地 release 数据和归档检查安装、重复运行、摘要错误和拒绝覆盖；需要 `curl`、`jq`、`tar` 和 SHA-256 工具。仅测试链接或配置恢复时，使用临时 HOME，不要在真实 HOME 里测试覆盖。运行完整 `init.sh` 需要另外准备隔离环境；它没有预览模式。

## 文档站

```bash
python3 scripts/tests/docs_catalogue_test.py
python3 docs/site/build.py
```

构建使用 Python Markdown（版本见发布工作流），输出到 `build/site/`。检查改动页面的中文、英文、日文和链接。测试脚本检查已登记的 Markdown 文件是否存在，不代替渲染或内容检查；构建与发布详见[本站的构建与发布](site.html)。

提交前用 `git status --short` 和 `git diff` 查看实际改动，不要包含私有路径、凭据、本地配置或生成产物。

<!-- lang:en -->

> Summary: Run syntax checks, isolated script tests, and site verification after changing configuration.

# Checks and Tests

## Static checks

Run these at the repository root. Use the right interpreter; `-n` checks syntax, not runtime dependencies or load order.

```bash
zsh -d -n zshrc
zsh -d -n aliases.conf
bash -n init.sh
bash -n dotlink/dotlink
bash -n scripts/init-checkpoint.sh
git diff --check
```

## Isolated tests

```bash
bash scripts/tests/init_checkpoint_test.sh
bash scripts/tests/nvim_update_test.sh
bash scripts/tests/tmux_plugins_test.sh
python3 scripts/tests/pipx_install_test.py
```

The checkpoint test uses fake `qm` to exercise preview, save, restore, and rejection cases without touching a real VM. The Neovim updater test uses local release metadata and an archive to check installation, repeat runs, digest failure, and overwrite refusal; it needs `curl`, `jq`, `tar`, and a SHA-256 utility. Use a temporary HOME to test link replacement or config restoration. A full run of `init.sh` requires a separate isolated environment; it has no preview mode.

## Documentation site

```bash
python3 scripts/tests/docs_catalogue_test.py
python3 docs/site/build.py
```

The build uses Python Markdown (see the deploy workflow for the version) and writes to `build/site/`. Check Chinese, English, Japanese, and links on changed pages. The catalogue test verifies that registered Markdown files exist; it does not check rendering or content. See [Building and Publishing This Site](site.html).

Before committing, inspect the actual changes with `git status --short` and `git diff`. Keep private paths, credentials, local configuration, and generated output out of the change.

<!-- lang:ja -->

> 要約：設定変更後に構文チェック、隔離したスクリプトテスト、サイト検証を実行する。

# チェックとテスト

## 静的チェック

リポジトリのルートで実行します。適切なシェルを使ってください。`-n` は構文を確認するだけで、実行時の依存関係や読み込み順は検証しません。

```bash
zsh -d -n zshrc
zsh -d -n aliases.conf
bash -n init.sh
bash -n dotlink/dotlink
bash -n scripts/init-checkpoint.sh
git diff --check
```

## 隔離テスト

```bash
bash scripts/tests/init_checkpoint_test.sh
bash scripts/tests/nvim_update_test.sh
bash scripts/tests/tmux_plugins_test.sh
python3 scripts/tests/pipx_install_test.py
```

チェックポイントテストは偽の `qm` を使い、実際の VM に触らずにプレビュー、保存、復元、拒否条件を検証します。Neovim 更新テストはローカルのメタデータとアーカイブで導入、再実行、ダイジェストエラー、上書き拒否を確認します。`curl`、`jq`、`tar`、SHA-256 ツールが必要です。リンク置換や設定復元のテストには一時 HOME を使います。`init.sh` 全体を試すには別途隔離環境を用意してください。プレビューモードはありません。

## ドキュメントサイト

```bash
python3 scripts/tests/docs_catalogue_test.py
python3 docs/site/build.py
```

ビルドは Python Markdown（バージョンは公開ワークフローを参照）を使い、`build/site/` に出力します。変更したページの中国語、英語、日本語とリンクを確認します。カタログテストは登録済み Markdown の存在確認であり、表示や内容の確認は別です。詳細は[本站のビルドと公開](site.html)を参照してください。

コミット前に `git status --short` と `git diff` で変更を確認し、非公開パス、認証情報、ローカル設定、生成物を含めないようにします。
