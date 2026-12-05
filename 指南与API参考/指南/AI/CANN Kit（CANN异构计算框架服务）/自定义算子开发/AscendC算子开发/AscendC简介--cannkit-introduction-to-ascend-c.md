---
title: "AscendC简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-introduction-to-ascend-c
fileName: cannkit-introduction-to-ascend-c
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发"
updated: "2026-11-30 07:04:13"
---
# AscendC简介

#### 概述

AscendC是CANN Kit针对算子开发场景推出的编程语言，遵循C和C++标准规范，匹配开发者开发习惯；通过多层接口抽象、自动并行计算、孪生调试等关键技术，提高算子开发效率，助力AI开发者低成本完成算子开发和模型调优部署。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/X0HbOdYfTQKbXLgGU_qhoA/zh-cn_image_0000002826632967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=85548744F3223DF69CB0FC0F2FB40ECE4AD40D90F9316E7D00B70CCB6054D841)

使用AscendC进行自定义算子开发的突出优势有：

- 遵循C/C++编程规范，匹配开发者开发习惯。
- 自动并行调度，获得最优执行性能。
- 结构化核函数编程，简化算子开发逻辑。
- CPU/NPU孪生调试，提升算子调试效率。

开发者可以通过[AscendC主页](https://www.hiascend.com/cann)了解更详细的内容。

#### 使用须知

当前AscendC支持的产品型号为：Kirin9050/Kirin9020/Kirin9030/KirinX90系列处理器产品。
