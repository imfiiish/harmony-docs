---
title: "HMS_NativeBridge_AddrInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge-hms-nativebridge-addrinfo
fileName: capi-nativebridge-hms-nativebridge-addrinfo
lang: en
section: "Guides and API references > API references > System > Hardware > Wear Engine Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# HMS_NativeBridge_AddrInfo

```
typedef struct {...} HMS_NativeBridge_AddrInfo
```

#### Overview

Struct of the app address information.

**Since:** 26.0.1

**Related module:** [NativeBridge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativebridge)

**Header file:** [wear_engine_slim.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wear-engine-slim-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t sucCallback | Address of the success callback function. **Since:** 26.0.1 |
| uint32_t failCallback | Address of the failure callback function. **Since:** 26.0.1 |
| uint32_t context | App context address. **Since:** 26.0.1 |
| uint32_t node | Local node address. **Since:** 26.0.1 |
