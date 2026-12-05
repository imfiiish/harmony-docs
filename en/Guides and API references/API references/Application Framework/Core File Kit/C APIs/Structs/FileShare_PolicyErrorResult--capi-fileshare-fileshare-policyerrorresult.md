---
title: "FileShare_PolicyErrorResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileshare-fileshare-policyerrorresult
fileName: capi-fileshare-fileshare-policyerrorresult
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:56:21"
---
# FileShare_PolicyErrorResult

```
typedef struct FileShare_PolicyErrorResult {...} FileShare_PolicyErrorResult
```

#### Overview

The URI policy result when permission granting or activation fails, used to record the failed URI, error code, and failure reason.

**Since**: 12

**Related module**: [fileShare](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileshare)

**Header file**: [oh_file_share.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-file-share-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *uri | URI for which permission grant or activation failed. |
| [FileShare_PolicyErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-file-share-h#fileshare_policyerrorcode) code | Error code corresponding to the URI for which the permission grant or activation failed. |
| char *message | Reason corresponding to the URI for which the permission grant or activation failed. It is managed by the system and does not need to be released manually. |
