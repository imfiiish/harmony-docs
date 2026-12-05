---
title: "OpenGTX_NetworkLatency"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_latency
fileName: _open_g_t_x___network_latency
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# OpenGTX_NetworkLatency

#### Overview

Describes the current device network latency information. This struct is passed by a game app after obtaining the network latency information. This parameter is typically used to optimize the network latency.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [opengtx_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengtx__base_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t [total](#total) | Total latency of a game, in ms. The value range is [0, 200]. |
| int32_t [up](#up) | Uplink latency of a game, in ms. The value range is [0, 200]. |
| int32_t [down](#down) | Downlink latency of a game, in ms. The value range is [0, 200]. |

#### Struct Member Variable Description

#### down

```
int32_t OpenGTX_NetworkLatency::down
```

**Description**

Downlink latency of a game, in ms. The value range is [0, 200].

#### total

```
int32_t OpenGTX_NetworkLatency::total
```

**Description**

Total latency of a game, in ms. The value range is [0, 200].

#### up

```
int32_t OpenGTX_NetworkLatency::up
```

**Description**

Uplink latency of a game, in ms. The value range is [0, 200].
