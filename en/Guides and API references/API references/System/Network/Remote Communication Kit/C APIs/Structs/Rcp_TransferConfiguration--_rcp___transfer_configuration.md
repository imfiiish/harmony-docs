---
title: "Rcp_TransferConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_configuration
fileName: _rcp___transfer_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_TransferConfiguration

#### Overview

Transmission configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool [autoRedirect](#autoredirect) | Indicates whether to automatically follow HTTP redirect responses. The options are **true** (yes) and **false** (no). The default value is **true**. |
| [Rcp_Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___timeout) [timeout](#timeout) | Timeout settings. If this variable is not set, the default timeout setting is applied. |
| bool [assumesHTTP3Capable](#assumeshttp3capable) | Indicates whether the target server is assumed to support HTTP/3. The options are **true** (yes) and **false** (no). The default value is **false**. |
| [Rcp_PathPreference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_pathpreference) [pathPreference](#pathpreference) | Request path preferences. |

#### Struct Member Variable Description

#### assumesHTTP3Capable

```
bool Rcp_TransferConfiguration::assumesHTTP3Capable
```

**Description**

Indicates whether the target server is assumed to support HTTP/3. The options are **true** (yes) and **false** (no). The default value is **false**.

#### autoRedirect

```
bool Rcp_TransferConfiguration::autoRedirect
```

**Description**

Indicates whether to automatically follow HTTP redirect responses. The options are **true** (yes) and **false** (no). The default value is **true**.

#### pathPreference

```
Rcp_PathPreference Rcp_TransferConfiguration::pathPreference
```

**Description**

Request path preferences.

#### timeout

```
Rcp_Timeout Rcp_TransferConfiguration::timeout
```

**Description**

Timeout settings. If this variable is not set, the default timeout setting is applied. Otherwise, the specified timeout setting is used.
