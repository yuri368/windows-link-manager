# Windows 链接管理器

把数据放在另一块盘，让应用仍从原路径访问。Windows Link Manager 可以按项目创建、检查和移除 **目录联接点（Junction）、文件或目录符号链接，以及同卷文件硬链接**。创建前会列出每一项要改动什么。

**[下载 Windows x64 便携版（2.0.4）](https://github.com/yuri368/windows-link-manager/releases/download/v2.0.4/windows-link-manager-2.0.4-windows-x64.zip)** · [所有发行版与安装器](https://github.com/yuri368/windows-link-manager/releases/latest)

支持 Windows 10（1809 或更新版本）和 Windows 11 x64。把 ZIP **完整解压**到可写文件夹，双击 `WindowsLinkManager.exe`，保留旁边的 `_internal` 文件夹。不需要另装 Python。

**从旧版升级？** 新解压的便携版不会自动查找旧配置。先关闭旧程序并备份；要沿用旧记录，将旧程序目录中的 `软链接.txt` 复制到新程序旁。需要操作历史时也保留 `.state`，需要配置备份时保留 `.backups`。不用迁移磁盘上已经创建的链接。

![演示界面：按项目浏览链接、检查状态，在下方查看链接入口与实际数据。所有路径均为示例。](docs/images/main-light.png)

## 创建第一条链接

例如，数据已放在 `D:\Example\Data`，应用仍要访问 `C:\Example\Data`：

1. 点「新增」，目录到目录可选 Junction。**源**填已有数据 `D:\Example\Data`；**目标**填应用访问的入口 `C:\Example\Data`。保存只写配置，不动数据。
2. 勾选这条记录，点「预览并创建」。核对源、目标与处理方式，再确认执行。高亮行只是查看；筛选后隐藏的勾选项仍会参与批量操作。
3. 按 `F5` 刷新，看状态是否为「链接正确」。侧栏可只看「需处理」；详情显示「链接入口 → 实际数据」，硬链接则是同一文件的两个名称。

## 哪些操作会动数据？

- **删配置**只删列表记录；**仅移除链接**只移除经过核对的入口，保留源数据。普通文件、目录和无法确认的硬链接不会被当成链接删除。
- **保护普通目标**是默认策略。若目标已有普通文件或文件夹，先看预览；可选备份后替换，而不是直接覆盖。
- **永久删除后创建**会删除目标及其内容，不进回收站、不能撤销。**移入源目录后创建交接点**则会移动数据，仅适用于 Junction。两者都不是普通的「仅移除链接」。
- 文件和目录符号链接需要 Windows 开发者模式或相应权限；硬链接限于同一卷上的文件。工具不会自动提权。

[进阶指南：配置格式、目标策略、历史恢复、源码运行与打包](docs/guide.md) · [配置模板](examples/软链接.example.txt) · [深色界面](docs/images/main-dark.png) · [版本说明](docs/release-notes.md)

项目采用 [GPL-3.0-only](LICENSE)。第三方组件沿用各自许可证，见 [第三方许可与版权告知](THIRD_PARTY_NOTICES.md)。
