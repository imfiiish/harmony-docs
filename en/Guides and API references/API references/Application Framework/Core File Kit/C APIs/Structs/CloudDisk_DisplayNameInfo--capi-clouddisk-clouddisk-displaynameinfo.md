---
title: "CloudDisk_DisplayNameInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-displaynameinfo
fileName: capi-clouddisk-clouddisk-displaynameinfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:57:19"
---
# CloudDisk_DisplayNameInfo

```
typedef struct CloudDisk_DisplayNameInfo {...} CloudDisk_DisplayNameInfo
```

#### Overview

A struct that encapsulates the display name of the sync root path.

**Since**: 21

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header file**: [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t displayNameResId | Static resource ID corresponding to the display name of the application's sync root path. |
| char *customAlias | Pointer to the custom alias, which cannot contain the following characters: \/*?<>\|:". Additionally, the full name cannot be composed solely of spaces, a single dot (.), or two consecutive dots (..). |
| size_t customAliasLength | Length of the custom alias. Value range: [0, 255]. |
