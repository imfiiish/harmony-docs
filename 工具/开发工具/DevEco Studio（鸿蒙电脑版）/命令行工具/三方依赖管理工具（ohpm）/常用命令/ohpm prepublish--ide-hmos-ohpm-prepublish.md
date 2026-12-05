---
title: "ohpm prepublish"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-ohpm-prepublish
fileName: ide-hmos-ohpm-prepublish
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 命令行工具 > 三方依赖管理工具（ohpm） > 常用命令"
updated: "2026-11-28 01:36:11"
---
# ohpm prepublish

预发布一个三方库。

命令支持配置log_level和debug参数，用于查看日志级别和指定执行当前命令的日志级别。

#### 命令格式

```
ohpm prepublish [options] <har_or_tgz_file>
```

- har_or_tgz_file：压缩包路径，可以是 .har 包格式和由 hsp 模块打包出来的 .tgz 包格式，必选参数。

#### 功能描述

- 拥有publish命令的所有内容校验规则，可以在发布前检测待发布的三方库能否通过ohpm客户端校验。
- 只校验待发布三方库内容，不对publish_registry、publish_id、key_path等做校验。
- 包的格式、结构及具体校验规则可参考publish命令说明。

#### Options

无。

#### log_level

- 默认值：无
- 类型： string

可以在 prepublish 命令后配置--log_level <string>参数，指定执行当前命令的日志级别（info、debug、warn、error），如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### debug

- 默认值：false
- 类型： boolean

可以在命令后配置--debug参数，指定执行当前命令的日志级别为debug，该配置仅在当前命令行生效，不修改.ohpmrc中的日志级别，如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### 示例

预发布工作目录下的三方库，执行以下命令：

```
ohpm prepublish publish_test.har
```

结果示例：

```
ohpm prepublish publish_test.har
prepublish publish_test 1.0.0 succeed.
```
