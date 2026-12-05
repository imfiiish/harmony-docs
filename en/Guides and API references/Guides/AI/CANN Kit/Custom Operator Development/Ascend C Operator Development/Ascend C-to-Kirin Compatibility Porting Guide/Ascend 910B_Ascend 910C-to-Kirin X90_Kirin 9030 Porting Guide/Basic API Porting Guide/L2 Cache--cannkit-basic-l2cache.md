---
title: "L2 Cache"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-l2cache
fileName: cannkit-basic-l2cache
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:51"
---
# L2 Cache

Kirin X90 and Kirin 9030 do not support L2 cache, and the GlobalTensor::SetL2CacheHint API does not take effect. The operator code does not need to be modified. The performance is affected, but the function is not affected.
