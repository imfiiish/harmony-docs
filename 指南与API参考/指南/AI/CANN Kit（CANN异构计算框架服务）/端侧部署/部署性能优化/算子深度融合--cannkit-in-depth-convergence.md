---
title: "算子深度融合"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-in-depth-convergence
fileName: cannkit-in-depth-convergence
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 端侧部署 > 部署性能优化"
updated: "2026-11-30 07:04:22"
---
# 算子深度融合

模型推理时结合硬件深度融合，减少对DDR的访问，提升能效比。目前仅支持编译前可变shape场景，调用[HMS_HiAIOptions_SetTuningStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningstrategy)设置模型优化策略为"HIAI_TUNING_STRATEGY_ON_DEVICE_TUNING"。
