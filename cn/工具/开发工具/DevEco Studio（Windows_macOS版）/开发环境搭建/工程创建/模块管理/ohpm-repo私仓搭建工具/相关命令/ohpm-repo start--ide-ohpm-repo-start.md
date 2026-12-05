---
title: "ohpm-repo start"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-start
fileName: ide-ohpm-repo-start
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:32"
---
# ohpm-repo start

启动ohpm-repo服务。

#### 前提条件

已成功执行[install命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-install)，并按要求刷新环境变量。

#### 命令格式

```
ohpm-repo start
```

#### 功能描述

用于启动ohpm-repo服务，创建一个ohpm-repo实例。

启动时将ohpm-repo服务的pid存放到<deploy_root>/runtime/.pid文件中，其中<deploy_root>为[ohpm-repo私仓部署目录](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123)。

#### 示例

执行以下命令：

```
ohpm-repo start
```

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/3wt0zpCbQCyUH1Ensy6tNg/zh-cn_image_0000002821823641.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B3FE0792C94BCB547B3D8491ADC85A9D8661FEEBB5C161BA3FDF9E2AEE2B8D7)
