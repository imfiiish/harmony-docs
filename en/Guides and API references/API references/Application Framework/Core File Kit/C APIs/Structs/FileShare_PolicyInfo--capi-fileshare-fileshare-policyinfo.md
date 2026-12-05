---
title: "FileShare_PolicyInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileshare-fileshare-policyinfo
fileName: capi-fileshare-fileshare-policyinfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:56:39"
---
# FileShare_PolicyInfo

```
typedef struct FileShare_PolicyInfo {...} FileShare_PolicyInfo
```

#### Overview

Policy information for granting or activating URI access permissions, used to describe the target URI and access mode in cross-application file sharing scenarios.

**Since**: 12

**Related module**: [fileShare](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileshare)

**Header file**: [oh_file_share.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-file-share-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *uri | URI for which access permission needs to be granted or activated. It must comply with the system URI format specification. |
| unsigned int length | Byte length of the string pointed to by uri, excluding the string terminator '\0'. |
| unsigned int operationMode | URI access mode for granting or activating permissions. **READ_MODE** indicates read permission, and **WRITE_MODE** indicates write permission. Example: **FileShare_OperationMode.READ_MODE** or **FileShare_OperationMode.READ_MODE\|FileShare_OperationMode.WRITE_MODE**. |
