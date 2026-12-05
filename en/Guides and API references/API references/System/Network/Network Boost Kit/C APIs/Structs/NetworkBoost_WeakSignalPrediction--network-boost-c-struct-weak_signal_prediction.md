---
title: "NetworkBoost_WeakSignalPrediction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-weak_signal_prediction
fileName: network-boost-c-struct-weak_signal_prediction
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:38"
---
# NetworkBoost_WeakSignalPrediction

#### Overview

Defines weak signal prediction information.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_quality.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-quality)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| bool [isLastPredictionValid](#islastpredictionvalid) | Indicates whether the latest weak signal prediction is still valid. The options are **true** (yes) and **false** (no). When the value is **false**, the **startTime** and **duration** parameters do not take effect. |
| uint32_t [startTime](#starttime) | Predicted duration before the signal becomes weak, in seconds. The value is **0** or a positive number. |
| uint32_t [duration](#duration) | Predicted duration of the weak signal, in seconds. The value is a positive number. If the value is **0**, the prediction result is invalid. |

#### Member Variable Description

#### duration

```
uint32_t NetworkBoost_WeakSignalPrediction::duration
```

**Description**

Predicted duration of the weak signal, in seconds. The value is a positive number. If the value is **0**, the prediction result is invalid.

#### isLastPredictionValid

```
bool NetworkBoost_WeakSignalPrediction::isLastPredictionValid
```

**Description**

Indicates whether the latest weak signal prediction is still valid. The options are **true** (yes) and **false** (no). When the value is **false**, the **startTime** and **duration** parameters do not take effect.

#### startTime

```
uint32_t NetworkBoost_WeakSignalPrediction::startTime
```

**Description**

Predicted duration before the signal becomes weak, in seconds. The value is **0** or a positive number.
