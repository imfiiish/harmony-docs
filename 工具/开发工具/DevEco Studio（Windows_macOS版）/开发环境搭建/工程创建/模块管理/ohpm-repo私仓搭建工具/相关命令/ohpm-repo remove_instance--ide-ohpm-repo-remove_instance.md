---
title: "ohpm-repo remove_instance"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-remove_instance
fileName: ide-ohpm-repo-remove_instance
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:48"
---
# ohpm-repo remove_instance

删除本机实例信息。

#### 前提条件

- 已成功执行start 命令或者restart 命令，ohpm-repo服务启动成功。
- 数据存储db模块的类型必须为mysql，文件存储store模块的类型必须为sftp或custom。

#### 命令格式

```
ohpm-repo remove_instance
```

#### 功能描述

该命令会停止当前运行的ohpm-repo服务，同时删除本机在mysql和sftp中的实例信息。命令要求数据存储db模块必须使用mysql，文件存储store模块必须使用sftp或custom。

#### 示例

执行以下命令：

```
ohpm-repo remove_instance
```

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/1qVyI0hCRUCQ_ZLYkeHTAA/zh-cn_image_0000002793023542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D688BB8971D692E34BB935FC4BB77B09E29ECD49B9F6FE0AAA8F23AF19AF3306)
