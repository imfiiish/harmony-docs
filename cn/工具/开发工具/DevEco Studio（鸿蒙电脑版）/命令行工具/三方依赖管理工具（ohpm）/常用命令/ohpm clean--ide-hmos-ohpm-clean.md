---
title: "ohpm clean"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-ohpm-clean
fileName: ide-hmos-ohpm-clean
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 命令行工具 > 三方依赖管理工具（ohpm） > 常用命令"
updated: "2026-11-28 01:36:11"
---
# ohpm clean

清理工程下所有模块的ohpm安装产物。

支持配置log_level和debug参数，用于查看日志级别和指定执行当前命令的日志级别。

#### 命令格式

```
ohpm clean|cls
```

#### 功能描述

清理工程下所有模块的oh_modules目录、oh-package-lock.json5文件和oh-package-targetName-lock.json5文件（指定选项--target_path安装时生成），清理完成后会在控制台打印耗时信息。

#### Options

#### keep-lockfile

- 默认值：false
- 类型： boolean
- 别名：kl

可以在 clean 命令后面配置--kl或者--keep-lockfile参数，执行清理时会保留oh-package-lock.json5文件和oh-package-targetName-lock.json5文件（指定选项--target_path安装时生成）。

#### log_level

- 默认值：无
- 类型： string

可以在 clean 命令后配置--log_level <string>参数，指定执行当前命令的日志级别（info、debug、warn、error），如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### debug

- 默认值：false
- 类型： boolean

可以在命令后配置--debug参数，指定执行当前命令的日志级别为debug，该配置仅在当前命令行生效，不修改.ohpmrc中的日志级别，如果未指定该值则日志级别为.ohpmrc中配置的log_level的级别。

#### 注意事项

- clean命令只会清理工程根目录和在build-profile.json5文件中modules节点下配置的模块。
- 当build-profile.json5文件不存在时，当前oh-package.json5文件所在目录即为工程根目录。

#### 示例

当前工程为 test，子模块为testModule1，工程结构如下：

```
test 
|————testModule1   
     |————libs   
     |————oh-package.json5 
|————build-profile.json5 
|————oh-package.json5
```

在当前工程的任意子目录执行（以libs目录下执行为例）：

```
ohpm clean
```

结果示例：

```
/storage/Users/currentUser/test/testModule1/libs ohpm clean 
ohpm DEBUG: startClean. 
ohpm DEBUG: clean all modules under: /storage/Users/currentUser/test 
ohpm DEBUG: begin to clean module: /storage/Users/currentUser/test/testModule1 
ohpm DEBUG: begin to clean module: /storage/Users/currentUser/test 
ohpm DEBUG: clean module: /storage/Users/currentUser/test/testModule1 succeed. 
ohpm DEBUG: clean module: /storage/Users/currentUser/test succeed. 
clean completed in 0s 67ms
```
