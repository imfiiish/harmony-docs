---
title: "方案设计"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/reusable-develop-state-design
fileName: reusable-develop-state-design
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 应用和元服务可复用设计 > 开发态可复用设计"
updated: "2026-11-27 07:15:02"
---
# 方案设计

#### 多团队开发场景

应用和元服务由不同的团队开发，建议应用和元服务通过不同的工程开发，并实现代码复用。

- 元服务不分包建议的代码复用方案

- 元服务分包建议的代码复用方案

#### 元服务不分包

当元服务不分包时，建议开发者采用此方案复用代码。

通过[HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)实现代码复用。在元服务工程中通过HAR实现需要复用的功能模块，应用工程通过依赖元服务提供的HAR复用元服务的代码，具体方案设计请参考下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/19V6Y18nQEaixNHzfeQ9og/zh-cn_image_0000002152728180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE8B0EAF99669C5F8385143B37F2318C43DEBE46BF64D915836972A019891BB4)

#### 元服务分包

元服务分包场景代码复用有两个方案，方案选择取决于应用是否支持按需加载，如果支持按需加载建议采用方案1；如果不支持按需加载建议采用方案2。

- 方案1：通过[集成态HSP](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)实现代码复用。
  在元服务工程中通过集成态HSP实现可复用的功能模块，应用工程通过依赖集成态HSP复用元服务的代码，具体方案设计请参考下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/OTTd1v4pSm-LhBzTvu6zIg/zh-cn_image_0000002188087305.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B8C17F0F554B0418BF0B4A13FD7DB5201B7D83B7F88E5B7BC9738DAEE1550DB)
- 方案2：通过[HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)实现代码复用。
  在元服务工程中通过HAR实现可复用的功能模块，应用工程通过依赖元服务提供的HAR复用元服务的代码，具体方案设计请参考下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/5pwty_ytRimu3Q1yET4Arw/zh-cn_image_0000002152728176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FD3B3670B9A33E639B5A5C015E9D1B80ED18F9E2C67E42FD3C4B35D9383C231)

#### 单团队开发场景

应用和元服务由相同的团队开发，建议通过IDE提供的[多产物构建](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-customized-multi-targets-and-products)的能力实现一个工程同时开发应用和元服务。

- 元服务不分包建议的代码复用方案

- 元服务分包建议的代码复用方案

#### 元服务不分包

当元服务不分包时，建议开发者采用此方案复用代码。

通过[HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)实现代码复用。在工程中通过HAR实现需要复用的功能模块，应用和元服务依赖相同的HAR模块实现代码复用，具体方案设计请参考下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/zYp-znaoTy6DYlins6U5Mw/zh-cn_image_0000002152728172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7AD80531D34652A599E29EDE4B2C05C4304A67196B4D4994E479B0E8214CA91)

#### 元服务分包

元服务分包场景代码复用有两个方案，方案选择取决于应用是否支持按需加载，如果支持按需加载建议采用方案1；如果不支持按需加载建议采用方案2。

- 方案1：通过[HSP](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)实现代码复用。
  在工程中通过HSP实现可复用的功能模块，应用和元服务通过依赖相同的HSP实现代码复用，具体方案设计请参考下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/_dt6xy_CSvan66k6bjj3QQ/zh-cn_image_0000002188087297.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E7FB66CA545C89D059E273AAA813CB1EE7D8AD0893E6454CBBF809DCDC39B79)
- 方案2：通过[HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)实现代码复用。
  在工程中通过HAR实现可复用的功能模块，应用和元服务通过依赖相同的HAR实现代码复用，具体方案设计请参考下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/ut1e-T_XSD2x7yrZW7HftA/zh-cn_image_0000002188087301.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E444AC14FDBC5007984F15B02940AA9C504215A3D35A567037587E40541600A)
