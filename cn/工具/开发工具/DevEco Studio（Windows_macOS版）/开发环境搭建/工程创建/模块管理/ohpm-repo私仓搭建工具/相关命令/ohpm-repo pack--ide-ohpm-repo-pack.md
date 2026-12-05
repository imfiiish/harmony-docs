---
title: "ohpm-repo pack"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-pack
fileName: ide-ohpm-repo-pack
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:44"
---
# ohpm-repo pack

打包ohpm-repo部署目录文件。

#### 前提条件

已成功执行[start 命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-start)或者[restart 命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-restart)，ohpm-repo服务启动成功。

#### 命令格式

```
ohpm-repo pack <deploy_root>
```

#### 功能描述

用于打包ohpm-repo部署目录[deploy_root](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123)下的conf ，db和meta目录。

说明：

- 如果数据存储db模块使用的是mysql，则命令只打包conf和meta目录内容。
- 如果数据存储db模块使用的是filedb，则命令打包conf、db和meta目录内容，且在命令执行过程中，会先将ohpm-repo服务设置为只读模式，等打包完成以后，再将ohpm-repo服务重置为读写模式。
- 打包产物可通过ohpm-repo restore命令自动解压至<deploy_root>目录。

#### 参数

#### <deploy_root>

- 类型：String
- 必填参数

必须在pack命令后面配置<deploy_root>参数，指定待打包的[ohpm-repo私仓部署目录](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123)。

#### 示例

执行以下命令：

```
ohpm-repo pack D:\ohpm-repo
```

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/lTPUOI40QUuPaUR4J8h4bg/zh-cn_image_0000002792863492.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=18F3426DAEEC20E02AA0FC58C5861AA36696E32262FBB0E64523493280098543)
