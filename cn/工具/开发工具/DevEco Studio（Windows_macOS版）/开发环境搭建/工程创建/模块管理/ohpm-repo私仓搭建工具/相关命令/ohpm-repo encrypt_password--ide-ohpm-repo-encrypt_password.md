---
title: "ohpm-repo encrypt_password"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-encrypt_password
fileName: ide-ohpm-repo-encrypt_password
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 相关命令"
updated: "2026-11-28 01:34:43"
---
# ohpm-repo encrypt_password

对键入的密码类型字符串进行加密。

#### 命令格式

```
ohpm-repo encrypt_password [options]
```

#### 功能描述

使用指定的加密组件加密从标准输入读取的数据，并在标准输出中输出密文。

#### 选项

#### crypto_path

- 类型：String
- 必填参数

必须在encrypt_password命令后面配置--crypto_path <string>参数，指定加密组件的路径。如果是完整组件，将用该组件对键入的密码内容进行加密。如果是一个空目录，则命令将生成新的加密组件并对键入的密码内容进行加密。

#### 示例

执行以下命令：

```
ohpm-repo encrypt_password --crypto_path D:\encryptPath
```

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/4WKjeXl_QRu6cggg7K6PvA/zh-cn_image_0000002792863564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=36572C801F8D43459DFFB7030A492543EE45B499573DAE735EECEC50C4F57780)
