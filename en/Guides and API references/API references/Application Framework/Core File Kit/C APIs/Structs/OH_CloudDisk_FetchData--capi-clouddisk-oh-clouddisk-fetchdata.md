---
title: "OH_CloudDisk_FetchData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-fetchdata
fileName: capi-clouddisk-oh-clouddisk-fetchdata
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:39"
---
# OH_CloudDisk_FetchData

```
typedef struct OH_CloudDisk_FetchData {...} OH_CloudDisk_FetchData
```

#### Overview

Result of fetching cloud file data.

**Since:** 26.0.1

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header File:** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t offset | Starting offset of this data in the file, in bytes. **Since:** 26.0.1 |
| uint64_t size | Length of the data downloaded this time, in bytes. **Since:** 26.0.1 |
| uint64_t totalSize | Total size of the cloud file, in bytes. It is determined when [OH_CloudDisk_Execute()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#oh_clouddisk_execute) is first called to return the data, and must remain consistent in subsequent returns. **Since:** 26.0.1 |
| [OH_CloudDisk_DataBuf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-databuf) data | File data buffer. **Since:** 26.0.1 |
| bool isComplete | Whether this is the last block of data. true indicates that the current data block is the last block of file hydration; false indicates that more data remains to be transferred. **Since:** 26.0.1 |
