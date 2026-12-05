---
title: "ohpm-repo import_userinfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-import-userinfo
fileName: ide-ohpm-repo-import-userinfo
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令 > 数据迁移相关命令"
updated: "2026-11-28 01:34:58"
---
# ohpm-repo import_userinfo

导入用户DB数据。

#### 前提条件

已成功执行[export_userinfo 命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo)。

#### 命令格式

```
ohpm-repo import_userinfo <zip_file> [options]
```

#### 功能描述

根据提供的zip文件导入用户DB数据到ohpm-repo。

#### 参数

#### <zip_file>

- 类型：String
- 必填参数

必须在import_userinfo命令后面配置<zip_file>参数，指定执行[export_userinfo 命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-export-userinfo)导出的zip文件。

#### 选项

#### clean-db

- 默认值：false
- 类型：Boolean

可以在import_userinfo命令后面配置--clean-db参数，指定在导入数据前先清空DB数据。

#### 示例

执行以下命令：

```
ohpm-repo import_userinfo <zip_file> --clean-db
```

结果示例：

```
PS D:\> ohpm-repo import_userinfo D:\export_userInfo_1754738056722.zip --clean-db
[2025-08-09T19:19:31.623] [INFO] default - verifying the validity of the meta crypto component.
[2025-08-09T19:19:31.633] [INFO] default - the meta crypto component is verified successfully.
[2025-08-09T19:19:31.639] [INFO] default - initialize "file database" successfully.
[2025-08-09T19:19:31.660] [INFO] default - all database data has been cleaned.
[2025-08-09T19:19:31.660] [INFO] default - importing data in the 'user.json' file.
...
[2025-08-09T19:19:31.673] [INFO] default - importing data in the 'system_security.json' file.
[2025-08-09T19:19:31.674] [INFO] default - data import finished.
```
