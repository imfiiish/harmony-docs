---
title: "Ability_ChildProcessConfigs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ability-childprocessconfigs
fileName: capi-ability-childprocessconfigs
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:57:45"
---
# Ability_ChildProcessConfigs

```
typedef struct Ability_ChildProcessConfigs Ability_ChildProcessConfigs;
```

#### Overview

Configuration information for starting a child process, including the process name of the child process, the sharing mode of the data sandbox and network environment, and the configuration of whether the UID of the main process and the child process are isolated. Developers can use [OH_Ability_ChildProcessConfigs_SetProcessName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setprocessname), [OH_Ability_ChildProcessConfigs_SetIsolationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setisolationmode), and [OH_Ability_ChildProcessConfigs_SetIsolationUid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h#oh_ability_childprocessconfigs_setisolationuid) to modify the corresponding configuration information.

**Since**: 20

**Related module**: [ChildProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-childprocess)

**Header file**: [native_child_process.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-child-process-h)
