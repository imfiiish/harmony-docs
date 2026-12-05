---
title: "ArkUI_SnapshotOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-snapshotoptions
fileName: capi-arkui-nativemodule-arkui-snapshotoptions
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_SnapshotOptions

```
typedef struct ArkUI_SnapshotOptions ArkUI_SnapshotOptions
```

#### Overview

Defines snapshot options, used to configure the snapshot behavior when taking a snapshot of a component. It applies to scenarios where the snapshot output effect needs to be controlled based on service requirements.

To use this struct, first call [OH_ArkUI_CreateSnapshotOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_createsnapshotoptions) to create a snapshot options object, and set the snapshot parameters through the related configuration APIs; then pass the object as the **snapshotOptions** parameter to [OH_ArkUI_GetNodeSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_getnodesnapshot). When the object is no longer used, you must call [OH_ArkUI_DestroySnapshotOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h#oh_arkui_destroysnapshotoptions) to release resources.

**Since**: 15

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_attributes.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-attributes-h)
