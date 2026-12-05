---
title: "关于实况窗数量约束的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-faq-5
fileName: liveview-faq-5
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Live View Kit（实况窗服务） > Live View Kit常见问题"
updated: "2026-11-30 07:08:43"
---
# 关于实况窗数量约束的问题

1. 创建实况时的id约束：
  - 唯一性：应用可以一次性创建多个实况窗，需要保证每个实况窗id唯一。同一id在同一时刻只能创建一个实况窗。
  - 实况窗id复用限制：当实况窗结束后，Live View Kit可以立即通过该id再次创建，Push Kit在12小时内不允许重复使用该id创建实况窗。
2. 展示实况窗时的交互约束：在通知中心通过滑动最多展示24条实况窗。通过点击胶囊弹出的实况窗列表，无法滑动，只能展示5条实况窗。
