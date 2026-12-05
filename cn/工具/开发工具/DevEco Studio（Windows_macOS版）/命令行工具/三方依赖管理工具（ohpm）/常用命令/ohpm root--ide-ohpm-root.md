---
title: "ohpm root"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-root
fileName: ide-ohpm-root
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 命令行工具 > 三方依赖管理工具（ohpm） > 常用命令"
updated: "2026-11-28 01:34:04"
---
# ohpm root

在标准输出中打印有效的 oh_modules 目录路径信息。

#### 命令格式

```
ohpm root
```

#### 功能描述

可以在模块的任意子目录下执行，用于打印命令工作路径下所在包的有效 oh_modules 目录路径信息。

#### Options

#### prefix

- 默认值：""
- 类型：string

可以在 root 命令后面配置 --prefix <string> 参数，用来指定包的根目录，该目录下必须存在 oh-package.json5 文件，将会打印该根目录中有效的 oh_modules 目录路径信息。

#### log_level

- 默认值：无
- 类型：string

从ohpm 6.0.2.636版本开始，可以在 root 命令后配置--log_level <string>参数，指定执行当前命令的日志级别（info、debug、warn、error），如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### debug

- 默认值：false
- 类型：boolean

从ohpm 6.0.2.636版本开始，可以在命令后配置--debug参数，指定执行当前命令的日志级别为debug，该配置仅在当前命令行生效，不修改.ohpmrc中的日志级别，如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### 示例

项目结构为：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/5oEfr0rSQ3aMJMgP962RXQ/zh-cn_image_0000002793022500.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F61EA995964E82B82B19B5949DA8473A8E83110F89C79DE94218A1BD6E790035)

在entry模块的src目录下执行：

```
ohpm root
```

结果示例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/tvVUrvw6SvSQKQn70LKZvA/zh-cn_image_0000002792862528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=204CAA8EDE413675308C5B7882DD7436DD5FECBF53A22516DAFA1078F608BA4D)
