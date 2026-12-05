---
title: "ohpm-repo restart"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-restart
fileName: ide-ohpm-repo-restart
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:34"
---
# ohpm-repo restart

重新启动ohpm-repo服务。

#### 前提条件

已成功执行[install命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-install)，并按要求刷新环境变量。

#### 命令格式

```
ohpm-repo restart
```

#### 功能描述

停止当前ohpm-repo服务，重新启动一个新的ohpm-repo服务。

启动时将ohpm-repo服务的pid存放到<deploy_root>/runtime/.pid文件，其中<deploy_root>为[ohpm-repo私仓部署目录](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123)。

#### 示例

执行以下命令：

```
ohpm-repo restart
```

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/ghqFerheTI2tNx0AXOeAcg/zh-cn_image_0000002821743583.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF467688D56A9DAA7339CC10C4B9D2FC04644C4398B1AC160FD9627BF6A24566)
