---
title: "OpenGTX_NetworkInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_info
fileName: _open_g_t_x___network_info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# OpenGTX_NetworkInfo

#### Overview

Describes the current device network information. This struct is passed by a game app after obtaining the network information.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [opengtx_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengtx__base_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OpenGTX_NetworkLatency](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_latency) [networkLatency](#networklatency) | Network latency in a game. If there is no uplink or downlink latency, set this variable to the value of **total** (total latency). The total game latency is divided into five levels: 0 ms, 50 ms, 100 ms, 150 ms, and 200 ms. When the level changes, the game app notifies OpenGTX of the change. |
| char* [networkServerIP](#networkserverip) | Game server IP address. The value is a string of 1 to 256 bytes. Example: 10.10.10.10. This parameter supports both IPv4 and IPv6 address formats. The value is a string of 1 to 256 bytes. It cannot be an empty string or null. You are advised to verify the format before setting this parameter. |

#### Struct Member Variable Description

#### networkLatency

```
OpenGTX_NetworkLatency OpenGTX_NetworkInfo::networkLatency
```

**Description**

Network latency in a game. If there is no uplink or downlink latency, set this variable to the value of **total** (total latency). The total game latency is divided into five levels: 0 ms, 50 ms, 100 ms, 150 ms, and 200 ms. When the level changes, the game app notifies OpenGTX of the change.

#### networkServerIP

```
char* OpenGTX_NetworkInfo::networkServerIP
```

**Description**

Game server IP address. The value is a string of 1 to 256 bytes.
