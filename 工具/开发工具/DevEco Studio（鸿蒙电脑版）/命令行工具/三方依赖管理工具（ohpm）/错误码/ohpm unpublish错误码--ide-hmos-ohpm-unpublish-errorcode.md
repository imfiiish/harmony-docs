---
title: "ohpm unpublish错误码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-ohpm-unpublish-errorcode
fileName: ide-hmos-ohpm-unpublish-errorcode
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 命令行工具 > 三方依赖管理工具（ohpm） > 错误码"
updated: "2026-11-28 01:36:11"
---
# ohpm unpublish错误码

#### 00610001 执行下架命令时未指定版本号

**错误信息**

Delete All Version Pkg Not Force.

**错误描述**

未强制下架不同版本的包。

**可能原因**

执行ohpm unpublish pkg命令时，未指定三方库版本号，且未配置强制下架参数--force。

**处理步骤**

未指定三方库版本时，需添加--force参数，强制下架该库所有版本。
