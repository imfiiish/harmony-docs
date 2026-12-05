---
title: "L2 Cache"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-basic-l2cache
fileName: cannkit-basic-l2cache
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > AscendC昇腾到麒麟兼容性迁移指南 > Ascend910B/Ascend910C到KirinX90/Kirin9030迁移指导 > 基础API迁移指导"
updated: "2026-11-30 07:04:34"
---
# L2 Cache

KirinX90/Kirin9030处理器不支持L2 Cache，GlobalTensor::SetL2CacheHint接口不生效。算子代码无需进行修改。只影响性能，不影响功能。
