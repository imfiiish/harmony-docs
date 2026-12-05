---
title: "ohpm-repo check_storage"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-check_storage
fileName: ide-ohpm-repo-check_storage
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:47"
---
# ohpm-repo check_storage

检查sftp中存储包的完整性。

#### 前提条件

- 已成功执行start 命令或者restart 命令，ohpm-repo服务启动成功。
- 数据存储db模块的类型必须为mysql，文件存储store模块的类型必须为sftp。

#### 命令格式

```
ohpm-repo check_storage <target> [options]
```

#### 功能描述

命令根据元数据检查sftp存储的包是否存在且完整。

#### 参数

#### <target>

- 类型：String
- 必填参数
- 格式： [<@scope>/]<pkg>[<@version>]或@all
- 说明： <@scope>和<@version>是可选的，<pkg>是包名。

必须在check_storage命令后面配置<target>参数，指定要检查的包或者用@all指定检查所有包。

#### 选项

#### failed

- 默认值：无
- 类型：无

可以在check_storage命令后面配置--failed选项 ，则只检查在下载错误日志中未被处理的且满足<target>条件的包。

#### 示例

执行以下命令，检查包@ohos/basic-ftp的完整性：

```
ohpm-repo check_storage @ohos/basic-ftp
```

检查@ohos/basic-ftp包在所有sftp存储目录中的完整性。

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/9XBykieGSiqIIs47U5wv9Q/zh-cn_image_0000002793023612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D9B9F4ADFCE18E812D72EC4C39629DD4AFD9457D714835AA18A2E0E469869CE)
