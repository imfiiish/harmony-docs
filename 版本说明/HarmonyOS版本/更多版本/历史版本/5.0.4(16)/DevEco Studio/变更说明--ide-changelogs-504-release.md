---
title: "变更说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/ide-changelogs-504-release
fileName: ide-changelogs-504-release
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.4(16) > DevEco Studio"
updated: "2026-11-30 09:44:08"
---
# 变更说明

#### DevEco Studio连接设备时更改设备日志输出等级为INFO

升级到DevEco Studio 5.0.4 Release（5.0.11.100）及以上版本，通过DevEco Studio连接设备时，设备日志输出等级为INFO。

**变更影响**

如果设备日志输出等级不是INFO，在连接DevEco Studio后会被更改为INFO，设备会输出INFO及以上级别的日志。断开DevEco Studio后，设备日志输出等级仍为INFO。

重启设备后，设备的日志等级请参考[hilog查看和设置日志级别](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog#查看和设置日志级别)。

**适配指导**

连接DevEco Studio时，可通过以下命令自定义设备日志输出等级。

```
hdc shell hilog -b <loglevel>
```
