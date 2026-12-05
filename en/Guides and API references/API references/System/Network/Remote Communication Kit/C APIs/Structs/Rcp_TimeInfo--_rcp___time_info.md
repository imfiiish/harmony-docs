---
title: "Rcp_TimeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___time_info
fileName: _rcp___time_info
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_TimeInfo

#### Overview

Response timer information.

It will be collected in [Rcp_Response.timeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response#timeinfo). [Rcp_TracingConfiguration.collectTimeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___tracing_configuration#collecttimeinfo) specifies whether to collect the information.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double [totalTime](#totaltime) | Total time used for HTTP transmission in milliseconds (including host name lookup and TCP connection). |
| double [nameLookUpTime](#namelookuptime) | Time elapsed from the start of the request to the completion of remote host name lookup, in milliseconds. |
| double [connectTime](#connecttime) | Time elapsed from the start of the request to the establishment of a connection with the remote host (or proxy), in milliseconds. |
| double [preTransferTime](#pretransfertime) | Time elapsed from the start of the request to the time when the data transmission is ready, in milliseconds. |
| double [fileTime](#filetime) | Time elapsed since the last time a remote file was modified, in milliseconds. |
| double [startTransferTime](#starttransfertime) | Time elapsed till the first byte is received, in milliseconds. |
| double [redirectTime](#redirecttime) | Time spent on all redirection steps (including host name lookup and connection), in milliseconds. |
| double [tlsHandshakeTime](#tlshandshaketime) | Time elapsed from the start of the request to the establishment of a TLS handshake with the remote host (or proxy), in milliseconds. |

#### Struct Member Variable Description

#### connectTime

```
double Rcp_TimeInfo::connectTime
```

**Description**

Time elapsed from the start of the request to the establishment of a connection with the remote host (or proxy), in milliseconds.

#### fileTime

```
double Rcp_TimeInfo::fileTime
```

**Description**

Time elapsed since the last time a remote file was modified, in milliseconds.

#### nameLookUpTime

```
double Rcp_TimeInfo::nameLookUpTime
```

**Description**

Time elapsed from the start of the request to the completion of remote host name lookup, in milliseconds.

#### preTransferTime

```
double Rcp_TimeInfo::preTransferTime
```

**Description**

Time elapsed from the start of the request to the time when the data transmission is ready, in milliseconds.

#### redirectTime

```
double Rcp_TimeInfo::redirectTime
```

**Description**

Time spent on all redirection steps (including host name lookup and connection), in milliseconds.

#### startTransferTime

```
double Rcp_TimeInfo::startTransferTime
```

**Description**

Time elapsed till the first byte is received, in milliseconds.

#### tlsHandshakeTime

```
double Rcp_TimeInfo::tlsHandshakeTime
```

**Description**

Time elapsed from the start of the request to the establishment of a TLS handshake with the remote host (or proxy), in milliseconds.

#### totalTime

```
double Rcp_TimeInfo::totalTime
```

**Description**

Total time used for HTTP transmission in milliseconds (including host name lookup and TCP connection).
