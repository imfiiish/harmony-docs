---
title: "ohpm-repo mirror_storage"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-mirror_storage
fileName: ide-ohpm-repo-mirror_storage
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:47"
---
# ohpm-repo mirror_storage

同步sftp存储的包。

#### 前提条件

- 已成功执行start 命令或者restart 命令，ohpm-repo服务启动成功。
- 数据存储db模块的类型必须为mysql，文件存储store模块的类型必须为sftp。

#### 命令格式

```
ohpm-repo mirror_storage <source_sftp> <target_sftp> <target> [options]
```

#### 功能描述

该命令必须配置文件存储插件模块为sftp。命令会将源sftp目录下满足<target>条件的包同步到**目标sftp**目录下。

#### 参数

#### <source_sftp>

- 类型：String
- 必填参数

必须在mirror_storage命令后面配置<source_sftp>参数，指定**源sftp**配置的名字。

#### <target_sftp>

- 类型：String
- 必填参数

必须在mirror_storage命令后面配置<target_sftp>参数，指定**目标sftp**配置的名字。

#### <target>

- 类型：String
- 必填参数
- 格式： [<@scope>/]<pkg>[<@version>] 或 @all
- 说明： <@scope>和<@version>是可选的， <pkg>是包名。

必须在mirror_storage命令后配置<target>参数，指定满足条件的包；或使用@all指定所有包。

#### 选项

#### failed

- 默认值：无
- 类型：无

可以在mirror_storage命令后面配置--failed选项，则只同步在下载错误日志中未被处理的且满足<target>条件的包，如果同步成功，则相应的错误日志会被设置成handled。

#### 示例

执行以下命令，同步包repo_sftp2_mirror_gxy07056@2.0.0：

```
ohpm-repo mirror_storage test_one_sftp test_two_sftp repo_sftp2_mirror_gxy07056@2.0.0
```

说明：将名为test_one_sftp的sftp目录中repo_sftp2_mirror_gxy07056@2.0.0包同步到名为test_two_sftp的sftp目录中。

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/Dduu7TpJT0yrckhOe4O3JQ/zh-cn_image_0000002792863620.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6E5016E9B8D0F9EEDFAC105C1AB38C82870D83AA6FDF1BC3218E2629E78084D)
