---
title: "System Variables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-system-var
fileName: cannkit-basic-system-var
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:52"
---
# System Variables

Kirin X90 and Kirin 9030 do not support the following system variable access APIs:

**Table 1** System variable compatibility

| Basic API | Compatibility |
| --- | --- |
| CheckLocalMemoryIA | Not supported. CheckLocalMemoryIA monitors the UB read and write operations within the specified range. If the UB read and write operations within the specified range are monitored, an EXCEPTION error is reported. If the UB read and write operations within the specified range are not monitored, no error is reported. This API is a debugging API and has no impact on functions. |
