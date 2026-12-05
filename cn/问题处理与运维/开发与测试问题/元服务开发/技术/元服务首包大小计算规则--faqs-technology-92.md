---
title: "元服务首包大小计算规则"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-92
fileName: faqs-technology-92
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:28"
---
# 元服务首包大小计算规则

#### 问题现象

元服务首包HAP依赖其他HSP包，HAP加依赖的HSP大小已超过2MB，为何可以打包成功？

#### 背景知识

元服务为了实现快速启动效果，对HAP和HSP文件大小做了限制，单个包文件（加上其依赖的所有共享包），大小不能超过2MB，具体参考：[分包](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-subcontract)。

#### 解决方案

结论：元服务单包体积限制是基于**压缩后**的文件大小。在打包发布版本时，系统将校验包体积是否满足上架要求，开发者需确保HAP/HSP（含其直接依赖包）压缩后大小**不超过2MB**。

- 场景一：首包HAP不直接依赖HSP包
  首包HAP不直接依赖HSP包，指在entry模块的oh-package.json5中dependencies字段未声明依赖的HSP包。
  Navigation[跨模块页面路由](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-inter-module-page-routing)支持首包Navigation跳转的目标NavDestination在不同的HSP分包且该HSP包未被首包依赖。由于未被直接依赖，打包时HSP大小不会统计到首包中，首包HAP加上间接依赖的HSP1和HSP2大小（压缩后）虽然超过2MB，依然可以打包成功。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/C0bR-YLKQS2Rl9dx54BJIg/zh-cn_image_0000002628398628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F92CAE08E1D37872BE8F34D17D349BC3B3F956D2456BB616E34FD38E82DCF54)
- 场景二：首包HAP直接依赖HSP包
  首包直接依赖HSP包，指在entry模块的oh-package.json5中dependencies字段直接声明了依赖的HSP包。
  1. 压缩后首包HAP+依赖的HSP小于2MB，打包成功：
    通过DevEco Studio直接打开APP包，发现首包HAP加依赖的HSP1和HSP2虽然大于2MB，但通过压缩软件打开发现，压缩后的首包加依赖包的大小是小于2MB，所以能够打包成功。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/4KpF4_dKS1-Gf0u5-ut5PQ/zh-cn_image_0000002658797905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C6C4F41109BAD4AD0D8F877C4068F28FB874ACB2512DD6A8ED1511F4435E543)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/zLRD77OzTJ6EDUBWJluMmg/zh-cn_image_0000002628558536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=40A9CBEDC6664C6BD529C58D5BD5994D0F103476C5385C358E68C50A3E0F1EDB)
  2. 压缩后首包HAP+依赖的HSP大于2MB，打包失败：
    选择场景一的HSP1和HSP2，并在entry模块的oh-package.json5中dependencies字段直接声明了依赖的HSP1和HSP2，由于压缩后的首包HAP加HSP1，HSP2大小超过2MB，打包失败，报错内容符合预期：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/Ac3-n1iwSbiykhGfIm22RA/zh-cn_image_0000002658917845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=213751F22BCDECBB61719482CFA15838B9905E6668CE17E25BB43522BB493866)

#### 总结

元服务首包大小计算规则是首包本身加上直接依赖的HSP包**压缩后**的大小。通过Navigation跨模块路由，首包HAP无需直接依赖分包HSP，可以有效降低首包大小。
