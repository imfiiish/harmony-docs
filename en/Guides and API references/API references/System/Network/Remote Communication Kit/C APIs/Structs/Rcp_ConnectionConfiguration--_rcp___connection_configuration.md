---
title: "Rcp_ConnectionConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___connection_configuration
fileName: _rcp___connection_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:27"
---
# Rcp_ConnectionConfiguration

#### Overview

Connection configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| long [maxConnectionsPerHost](#maxconnectionsperhost) | Maximum number of connections to each host. Value range: 1 to 2147483647 Default value: **6** |
| long [maxTotalConnections](#maxtotalconnections) | Maximum number of total connections. Value range: 1 to 2147483647 Default value: **64** |
| long [maxCacheConnections](#maxcacheconnections) | Maximum number of cache connections. Value range: 1 to 2147483647 Default value: **64** |

#### Struct Member Variable Description

#### maxCacheConnections

```
long Rcp_ConnectionConfiguration::maxCacheConnections
```

**Description**

Maximum number of cache connections.

#### maxConnectionsPerHost

```
long Rcp_ConnectionConfiguration::maxConnectionsPerHost
```

**Description**

Maximum number of connections to each host.

#### maxTotalConnections

```
long Rcp_ConnectionConfiguration::maxTotalConnections
```

**Description**

Maximum number of total connections. The range is subject to the long value range.
