---
title: "Ability_ChildProcessConfigs"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ability-childprocessconfigs
fileName: capi-ability-childprocessconfigs
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > C API > 结构体"
updated: "2026-11-30 07:20:48"
---
# Ability_ChildProcessConfigs

```
typedef struct Ability_ChildProcessConfigs Ability_ChildProcessConfigs;
```

#### 概述

启动子进程的配置信息，包括子进程的进程名、数据沙箱与网络环境的共享模式、主进程与子进程的uid是否隔离的配置。开发者可以使用[OH_Ability_ChildProcessConfigs_SetProcessName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setprocessname)、[OH_Ability_ChildProcessConfigs_SetIsolationMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setisolationmode)、[OH_Ability_ChildProcessConfigs_SetIsolationUid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setisolationuid)接口来修改相应的配置信息。

**起始版本：** 20

**相关模块：** [ChildProcess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-childprocess)

**所在头文件：** [native_child_process.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-child-process-h)
