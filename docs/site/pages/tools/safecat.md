> 摘要：只读预览配置文件并遮盖敏感值；环境文件按赋值遮盖，保留结构以便检查。

# safecat

## 用途

`safecat` 在终端输出前遮盖配置中的值，适合检查 `.env`、配置文件或准备安全的截图。它只读取文件，不修改原件，也不替换 `cat`。

## 安装与入口

仓库的 `aliases.conf` 提供 `safecat` 别名，调用 `tools/safecat.py`。Python 3.11+，无第三方依赖。重新加载 Zsh 配置或开新终端后使用：

```sh
safecat ~/.env
python3 -I tools/safecat.py settings.json
```

## 环境文件

对 `.env`、`.env.local`、`app.env` 等文件，按赋值遮盖每个非空值，不猜测变量名是否敏感。默认模式保留独立注释和空行；被注释掉的赋值会遮住值。简单长值保留前后各 4 个字符，短值或复杂值全部遮盖。

```sh
safecat .env
safecat .env.local
safecat --env < config.local
```

`--env` 对其他文件名或标准输入强制使用环境文件规则。

## 分享前完全遮盖

```sh
safecat --full .env
safecat --env --full < config.local
```

`--full` 遮盖完整值，并遮盖环境文件中的注释内容。变量名和空行保留，便于阅读结构。

## 其他配置文件

JSON、YAML、Shell 等其他文件按常见字段名匹配，如 `api_key`、`token`、`password`、`secret`、`authorization` 和 `cookie`。默认也只露出匹配值简单长字符串的首尾各 4 个字符；`--full` 可完全隐藏匹配值：

```sh
safecat app.json
safecat --full app.yaml
```

## 边界

`safecat` 是便于审阅的过滤器，不是形式化的秘密检测器。对非环境文件，未知或自定义键名可能不匹配；格式复杂或多行配置也要人工复查。分享输出前，优先使用 `--full`，并确认没有未遮盖的敏感内容。

回归测试使用虚构数据：`python3 tools/tests/safecat_test.py`。

<!-- lang:en -->

> Summary: Preview configuration files while masking values. Environment files mask assignments and preserve enough structure for review.

# safecat

## Purpose

`safecat` masks values before printing configuration to the terminal. Use it to inspect `.env` files, review settings, or prepare a safer screenshot. It reads files without changing them and leaves `cat` alone.

## Setup and command

The repository's `aliases.conf` defines `safecat` and invokes `tools/safecat.py`. It needs Python 3.11+ and has no third-party dependencies. Open a new Zsh session or reload the shell configuration:

```sh
safecat ~/.env
python3 -I tools/safecat.py settings.json
```

## Environment files

Files such as `.env`, `.env.local`, and `app.env` use assignment-based masking: every non-empty value is hidden, regardless of its variable name. By default, standalone comments and blank lines remain for context; values in commented-out assignments are hidden. Simple long values keep their first and last four characters. Short or complex values are fully masked.

```sh
safecat .env
safecat .env.local
safecat --env < config.local
```

Use `--env` to apply these rules to another filename or standard input.

## Fully mask before sharing

```sh
safecat --full .env
safecat --env --full < config.local
```

`--full` hides complete values and comments in environment files. Variable names and blank lines remain so the file's structure is readable.

## Other configuration files

For JSON, YAML, shell, and other files, matching uses common sensitive field names such as `api_key`, `token`, `password`, `secret`, `authorization`, and `cookie`. By default, simple long matched values show only their first and last four characters. `--full` hides each matched value completely:

```sh
safecat app.json
safecat --full app.yaml
```

## Limits

`safecat` is a review aid, not a formal secret detector. For files other than environment files, unknown or custom field names may not match. Complex or multiline formats also need manual review. Before sharing output, prefer `--full` and check that no sensitive content remains visible.

The regression test uses fictional data: `python3 tools/tests/safecat_test.py`.

<!-- lang:ja -->

> 要約：設定ファイルの値を隠して読み取り専用で表示します。環境ファイルは代入値を隠し、確認に必要な構造を残します。

# safecat

## 用途

`safecat` は、設定ファイルを端末に表示する前に値をマスキングします。`.env` の確認や、安全なスクリーンショットの作成に使えます。ファイルは読み取り専用で、`cat` の動作も変更しません。

## セットアップとコマンド

リポジトリの `aliases.conf` に `safecat` エイリアスがあり、`tools/safecat.py` を呼び出します。Python 3.11 以上が必要です。外部 Python パッケージは不要です。Zsh を再起動するか設定を再読込してください。

```sh
safecat ~/.env
python3 -I tools/safecat.py settings.json
```

## 環境ファイル

`.env`、`.env.local`、`app.env` などでは、変数名に関係なく、空でない代入値をすべて隠します。通常は独立したコメント行と空行を残します。コメントアウトされた代入の値も隠します。単純で長い値は先頭と末尾の 4 文字を残し、短い値や複雑な値は完全に隠します。

```sh
safecat .env
safecat .env.local
safecat --env < config.local
```

別のファイル名や標準入力にも同じルールを適用するには `--env` を使います。

## 共有前に値を完全に隠す

```sh
safecat --full .env
safecat --env --full < config.local
```

`--full` は値全体と環境ファイルのコメントを隠します。変数名と空行は、構造を確認できるよう残します。

## その他の設定ファイル

JSON、YAML、Shell などは、`api_key`、`token`、`password`、`secret`、`authorization`、`cookie` といった一般的なキー名で判定します。通常は単純で長い値の先頭と末尾 4 文字だけを残します。`--full` を指定すると該当値全体を隠します。

```sh
safecat app.json
safecat --full app.yaml
```

## 制限

`safecat` は確認を補助するフィルターで、秘密情報を完全に検出する保証はありません。環境ファイル以外では、独自のキー名を検出できない場合があります。複雑な形式や複数行の設定も手動確認が必要です。出力を共有する前に `--full` を使い、機密情報が残っていないことを確認してください。

回帰テストには架空データを使います：`python3 tools/tests/safecat_test.py`。
