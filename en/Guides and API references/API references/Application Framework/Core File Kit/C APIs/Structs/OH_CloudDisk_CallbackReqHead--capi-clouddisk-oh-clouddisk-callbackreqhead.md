---
title: "OH_CloudDisk_CallbackReqHead"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-callbackreqhead
fileName: capi-clouddisk-oh-clouddisk-callbackreqhead
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:29"
---
# OH_CloudDisk_CallbackReqHead

```
typedef struct OH_CloudDisk_CallbackReqHead {...} OH_CloudDisk_CallbackReqHead
```

#### Overview

Cloud disk callback request header information.

**Since:** 26.0.1

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header File:** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [CloudDisk_SyncFolderPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) syncFolderPath | Sync root path to which the callback request belongs. **Since:** 26.0.1 |
| [OH_CloudDisk_CallbackType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#oh_clouddisk_callbacktype) callbackType | Callback request type. **Since:** 26.0.1 |
| [OH_CloudDisk_DataBuf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-databuf) reqKey | Hydration request identifier. **Since:** 26.0.1 |
