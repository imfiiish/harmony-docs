---
title: "Rcp_Exclusions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions
fileName: _rcp___exclusions
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_Exclusions

#### Overview

URLs excluded from proxy processing.

If [Rcp_Request.url](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request#url) matches a pattern defined in [Rcp_Exclusions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___exclusions), [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) will not go through proxy processing.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_ExclusionsValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_exclusionsvaluetype) [type](#type) | Data type used in the union structure. |
| union { [Rcp_Urls](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___urls) * [urls](#urls); [Rcp_ExclusionFunction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_exclusionfunction) [exclusionFunction](#exclusionfunction); } data | URLs in the data chain. Callback function used to filter out URLs. |

#### Struct Member Variable Description

#### exclusionFunction

```
Rcp_ExclusionFunction Rcp_Exclusions::exclusionFunction
```

**Description**

Callback function used to filter out URLs.

#### type

```
Rcp_ExclusionsValueType Rcp_Exclusions::type
```

**Description**

Data type used in the union structure.

#### urls

```
Rcp_Urls* Rcp_Exclusions::urls
```

**Description**

URLs.
