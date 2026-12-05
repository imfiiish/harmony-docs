---
title: "OH_CloudDisk_CallbackContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-callbackcontext
fileName: capi-clouddisk-oh-clouddisk-callbackcontext
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:38"
---
# OH_CloudDisk_CallbackContext

```
typedef union OH_CloudDisk_CallbackContext {...} OH_CloudDisk_CallbackContext
```

#### Overview

Union of callback request context information.

**Since:** 26.0.1

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header File:** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_CloudDisk_FetchDataRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-fetchdatarequest) *fetchData | Request to fetch data. Takes effect when callbackType is OH_CLOUD_DISK_CALLBACK_TYPE_FETCH_DATA. **Since:** 26.0.1 |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) *cancelFetchData | Request to cancel fetching data. Takes effect when callbackType is OH_CLOUD_DISK_CALLBACK_TYPE_CANCEL_FETCH_DATA. **Since:** 26.0.1 |
| [OH_CloudDisk_DehydrateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-dehydrateinfo) *dehydrateData | Dehydrate authorization request. Takes effect when callbackType is OH_CLOUD_DISK_CALLBACK_TYPE_DEHYDRATE. **Since:** 26.0.1 |
