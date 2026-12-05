---
title: "元服务工程中，创建一个卡片是放在entry模块目录下吗，还是放在独立的模块中？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-5
fileName: faqs-technology-5
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:22"
---
# 元服务工程中，创建一个卡片是放在entry模块目录下吗，还是放在独立的模块中？

需要先创建一个entry或者feature类型的模块，模块中需要有UIAbility，然后才可以在该模块中右键添加卡片。如果新建的是har或者shared模块，是无法创建卡片的。
