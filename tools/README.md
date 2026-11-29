# Tools 工具文档

专业工具和工作流脚本目录，包含复杂、特定用途的工具。

## 工具列表

### 1. `packtar.sh` - 目录打包工具

**功能**：将当前目录打包为 `tar.gz` 文件，并放置到父目录。

**用法**：
```bash
packtar myarchive                  # 打包为 myarchive.tar.gz
packtar backup-$(date +%Y%m%d)    # 使用日期命名
```

**别名**：`packtar`, `sh:packtar`

---

### 2. `unzip_here.sh` - 批量解压工具

**功能**：递归查找当前目录下的所有 `.zip` 文件并自动解压。

**用法**：
```bash
unzip:here                         # 解压当前目录下所有 .zip
sh:unzip                           # 同上
```

**别名**：`unzip:here`, `sh:unzip`, `sh:unzip_here`

---

### 3. `open_windows_folder.sh` - WSL Windows 文件夹打开工具

**功能**：在 WSL 环境中使用 Windows 的 `explorer.exe` 打开文件夹。

**用法**：
```bash
win:open                          # 打开当前目录
win:open /path/to/folder          # 打开指定目录
```

**别名**：`win:open`, `sh:open_windows_folder`

---

### 4. `winetricks.sh` - Winetricks 工具

**功能**：智能运行 Winetricks，支持 Flatpak 和系统安装版本。

**用法**：
```bash
winetricks <command>              # 运行 winetricks 命令
winetricks corefonts              # 安装核心字体
```

**别名**：`winetricks`

---

---
## 相关文档

- [Scripts README](../scripts/README.md) - Scripts 目录详细说明

## find / grep 兼容命令

`find.sh`、`grep.sh` 和 [完整说明](README-find-grep.md) 已归本仓库维护。公开 `aliases.conf` 提供 `find`、`grep`、`native-find` 和 `native-grep`；可选 fd/rg 不存在或参数不支持时回退系统命令。

## `safecat`：脱敏预览配置

需要 Python 3.11 或更新版本，无第三方依赖。Zsh 加载 `aliases.conf` 后可直接用 `safecat`，也可在仓库根目录运行 `python3 -I tools/safecat.py`。不修改原文件，也不替换 `cat`。

```sh
safecat .env
safecat --full .env
safecat --env < config.local
```

- 对 `.env`、`.env.local`、`app.env` 等文件，按赋值脱敏，不靠变量名猜测。默认保留独立的注释和空行；被注释掉的赋值也会遮住值。简单长值保留前后各 4 个字符，短值和复杂值全遮。
- `--full` 不露出值的首尾，并遮住 `.env` 的注释内容。`--env` 可对其他文件名或标准输入强制应用 `.env` 规则。
- 其他文件只按常见敏感字段名匹配。工具仅用于预览，不保证识别所有凭据；分享前建议使用 `--full` 并人工复查。

回归测试：`python3 tools/tests/safecat_test.py`，只用虚构数据。
