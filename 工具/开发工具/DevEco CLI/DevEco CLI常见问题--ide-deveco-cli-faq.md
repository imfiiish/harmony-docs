---
title: "DevEco CLI常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-cli-faq
fileName: ide-deveco-cli-faq
lang: cn
section: "工具 > 开发工具 > DevEco CLI"
updated: "2026-11-28 01:36:29"
---
# DevEco CLI常见问题

#### 在鸿蒙电脑执行DevEco CLI命令时，提示"Signal 5（core dumped）"

**问题现象**

DevEco CLI命令执行错误，提示"Signal 5（core dumped）"。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/GnKtG7sTRVe1AnCMVC6uPA/zh-cn_image_0000002821822649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=04261D483587C78E80B895C3FC58F2F976E093E62C3EF477C91013A9537CE8D0)

**可能原因**

使用其他来源（如DevNode-OH）的node，未使用DevEco Studio或Command Line Tools中自带的node。

**解决措施**

重新配置环境变量，具体请参考[搭建环境（鸿蒙电脑）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-cli-install#section31836342457)。

#### 在鸿蒙电脑执行DevEco CLI命令时，提示“Permission denied：node”

**问题现象**

执行安装命令或检验环境搭建等命令时，提示没有node权限。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/ByrlZJwiT36lDlabSql7rg/zh-cn_image_0000002793022708.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=223149FFAE3B17FB9D84F230CEE033B285E11F968DFDAC71CEFE62C1CCE22D9F)

**可能原因**

配置环境变量时，未使用命令行解压命令行工具commandline-tools-harmonyos-xxx.tar.gz，直接鼠标右键解压，导致压缩包中的文件执行权限和软链接丢失。

**解决措施**

在终端中执行以下命令，对命令行工具解压。更多请参考[搭建环境（鸿蒙电脑）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-cli-install#section31836342457)。

```
tar -zxvf commandline-tools-harmonyos-xxx.tar.gz
```

#### 在鸿蒙电脑执行npm install -g @deveco/deveco-cli@stable命令报错

**问题现象**

在鸿蒙电脑上执行npm install -g @deveco/deveco-cli@stable命令安装DevEco CLI时，有报错提示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/GpO0Fb-XSUqWyKB5YlnoDQ/zh-cn_image_0000002793022710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=54EAE1C2997FB9535F1E2D92F64F82FC7C9DE9334237D09A83D3B1C524355F58)

**可能原因**

鸿蒙电脑版DevEco CLI只发布了尝鲜版，未发布稳定版。

**解决措施**

通过npm install -g @deveco/deveco-cli命令安装尝鲜版。
