---
title: "ohpm ping"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-ping
fileName: ide-ohpm-ping
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 命令行工具 > 三方依赖管理工具（ohpm） > 常用命令"
updated: "2026-11-28 01:34:04"
---
# ohpm ping

ping ohpm 仓库地址。

#### 命令格式

```
ohpm ping
```

#### 功能描述

对给定的或者是配置中的仓库地址进行身份验证。如果有效，将会输出相关信息，比如以下内容：

```
ohpm INFO: PING your_registry
ohpm INFO: PONG 255ms
```

否则将会输出错误信息，比如以下内容：

```
ohpm INFO: PING your_registry
ohpm ERROR: HttpCode 404, API ping in your_registry - Not Found
```

#### Options

#### registry

- 默认值：""
- 类型：URL

可以在 ping 命令后面配置 --registry <registry> 参数，指定仓库地址；如果没有指定，默认从配置中获取仓库地址。

#### fetch_timeout

- 默认值：60000
- 类型：number
- 别名：ft

可以在 ping 命令后面配置 --ft <number> 或者 --fetch_timeout <number> 参数，设置操作的超时时间，如果没有指定，默认超时时间为 60000 ms。

#### strict_ssl

- 默认值：true
- 类型：boolean

可以在ping命令后面不配置参数、配置--strict_ssl或--strict_ssl true参数时，开启校验HTTPS证书。

从ohpm 26.0.0.630版本开始，如需关闭校验，可配置--no-strict_ssl或--strict_ssl false参数，推荐使用--no-strict_ssl参数。

#### log_level

- 默认值：无
- 类型：string

从ohpm 6.0.2.636版本开始，可以在 ping 命令后配置--log_level <string>参数，指定执行当前命令的日志级别（info、debug、warn、error），如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### debug

- 默认值：false
- 类型：boolean

从ohpm 6.0.2.636版本开始，可以在命令后配置--debug参数，指定执行当前命令的日志级别为debug，该配置仅在当前命令行生效，不修改.ohpmrc中的日志级别，如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。
