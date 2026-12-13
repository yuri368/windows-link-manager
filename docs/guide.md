# 进阶使用与开发

## 配置与备份

配置是 UTF-8 文本。项目名用 `【】` 括起，之后每两行是一条记录：第一行是已有数据的**源**，第二行是要创建的**目标入口**。默认类型是目录联接点。下面是虚构路径：

```text
【示例应用】
D:\Example\Data
C:\Example\Data

# @type=file_symlink
D:\Example\settings.json
C:\Example\settings.json
```

`# @type=` 只对紧随其后的一对路径生效，可选 `junction`、`dir_symlink`、`file_symlink`、`hardlink`。使用绝对路径；支持外层双引号和 `%USERNAME%` 等环境变量。变量会在检查时展开，配置保留原写法。可从[已注释的配置模板](../examples/软链接.example.txt)起步。

表格编辑会按统一格式重写文本，需保留注释时请使用原始配置编辑。保存已有配置时，旧版本会留在配置旁的 `.backups`。配置和操作历史不是同一份数据：仅导入配置不会导入历史，也不会立即在磁盘上创建链接。

## 创建与移除

普通创建和移除一次点击即可，结果在状态栏。完成后只检查受影响的记录；F5 可手动全部刷新。「更多」中的备份、迁移和永久删除只作用于本次，并先预览；永久删除普通数据需要明确确认。表头复选框只勾选或取消当前可见记录；隐藏勾选项仍保留。

## 目标位置已经有数据怎么办？

| 策略 | 执行后的变化 |
| --- | --- |
| 保护普通目标（默认） | 不覆盖普通文件或文件夹。已有错误链接在通过校验后可只替换入口，不必开启永久删除。 |
| 备份后替换 | 将普通目标改名备份，再创建链接。预览和历史会显示备份位置。 |
| 移入源目录后创建交接点 | 仅用于 Junction：将普通目标目录的内容合并进已有的普通源目录，再创建入口。同名文件或类型冲突会阻止整批执行，不覆盖。 |
| 永久删除后创建 | 需要额外确认。不进回收站，没有备份；即使后续创建失败，已删除的数据也不能恢复。 |

「操作历史」可查看每次变更并预检中断的操作。只对能核实身份、且确实可逆的创建记录提供自动撤销。入口或备份被其他程序替换、迁入文件被修改时，工具会停止自动恢复，保留当前数据供人工核对。撤销迁移只移回本次迁入的内容，不动源目录原先的文件。

程序会拒绝路径循环、目标重叠、经过重解析点的父路径以及影响程序或状态目录的操作；不会自行开启开发者模式或提升权限。

## 源码运行

用 64 位 Python 3.11–3.14；依赖版本见 [requirements.txt](../requirements.txt)。双击仓库根目录的 `启动.cmd` 或 `启动.vbs`，首次运行会创建独立虚拟环境并联网安装依赖。启动日志在 `.state/launcher.log`。想不改动真实链接地体验界面，双击 `演示.cmd`；便携版也可运行 `WindowsLinkManager.exe --demo`。演示操作在内存中进行，手动导出配置仍会写入所选文件。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m linkmanager --demo
.\.venv\Scripts\python.exe -m linkmanager --check --config "C:\Example\links.txt"
```

`--check` 只检查配置语法，不验证实际文件系统。可用 `--demo --screenshot PATH` 保存演示截图。使用 `pip install .` 后的命令是 `windows-link-manager` 和 `windows-link-manager-cli`，该安装方式的数据目录为 `%LOCALAPPDATA%\WindowsLinkManager`。

## 测试与打包

```powershell
$env:QT_QPA_PLATFORM = "offscreen"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe scripts/build_release.py
.\.venv\Scripts\python.exe -m pip install PyInstaller==6.22.3
.\.venv\Scripts\python.exe scripts/collect_dependency_sources.py
.\.venv\Scripts\python.exe scripts/build_windows.py
```

从仓库根目录运行 `python -m scripts.benchmark_links` 可测单个和批量 Junction 的创建及移除。用 `--root H:\Yuri368` 指定测试盘；不会读取或修改现有配置和历史。

真实文件操作测试使用临时目录；没有 Windows 符号链接权限时，对应子用例会跳过。发行工作流在 Windows 上构建，使用 Inno Setup 6 生成当前用户安装器，在隔离目录测试安装、启动和卸载。项目源代码包及 Qt/PySide 对应源码面向开发者，使用程序无需下载。
