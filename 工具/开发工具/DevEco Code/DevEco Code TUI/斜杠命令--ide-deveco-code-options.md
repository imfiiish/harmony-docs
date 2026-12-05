---
title: "斜杠命令"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-options
fileName: ide-deveco-code-options
lang: cn
section: "工具 > 开发工具 > DevEco Code > DevEco Code TUI"
updated: "2026-11-28 01:36:22"
---
# 斜杠命令

#### collect

DevEco Code从0.2.0版本开始，当DevEco Code出现异常（如卡顿、报错、崩溃等）时，支持通过该命令触发日志上传弹框，在弹框中勾选需要上传的日志文件，以便定位和修复工具问题。DevEco Code日志默认存储路径为：

- Windows：C:\Users\用户名\.local\share\deveco\log
- macOS：~/.local/share/deveco/log

鸿蒙电脑版DevEco Code不支持该命令。

**命令格式：**

```
/collect
```

若应用非正常退出（如卡顿闪退等），当应用再次启动时会自动弹出上传日志弹框。

执行/privacy命令，选择**disable crash detect**输入回车，可关闭自动触发上传日志功能。

#### analyze

DevEco Code从0.3.0版本开始，支持通过该命令触发DFX（HarmonyOS应用问题定位定界）诊断，对[AppFreeze](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appfreeze-guidelines)、[Cpp Crash](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cppcrash-guidelines)、[JS Crash](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jscrash-guidelines)三类故障类型的日志进行根因分析。用户指定日志文件路径后，DFX诊断将自动完成日志类型识别、符号解析、堆栈解析等处理流程，定位故障根因，输出分析报告并提供修复建议。若本地有日志对应源码，工具可给出源码级别的修复建议。

鸿蒙电脑版DevEco Code不支持该命令。

**命令格式：**

```
/analyze 用户需求描述
```

**示例：**

```
/analyze 请帮忙分析xxxx目录下的日志
/analyze 请帮忙分析xxxx目录下的日志：xxxappfreeze.log
```

- 分析AppFreeze日志时，可结合采样栈日志辅助定位；分析CppCrash日志时，可结合GWP-ASAN日志辅助定位。
- 执行该命令，需要安装Python 3.8及以上版本。
