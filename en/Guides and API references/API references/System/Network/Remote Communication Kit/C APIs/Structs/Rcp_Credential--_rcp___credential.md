---
title: "Rcp_Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___credential
fileName: _rcp___credential
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:33"
---
# Rcp_Credential

#### Overview

Credential used for server identity verification, including the user name and password.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char * [username](#username) | User name of a credential. The default value is **""**. |
| char * [password](#password) | Password of a credential. The default value is **""**. |

#### Struct Member Variable Description

#### password

```
char* Rcp_Credential::password
```

Description

Password of a credential. The default value is **""**.

#### username

```
char* Rcp_Credential::username
```

Description

User name of a credential. The default value is **""**.
