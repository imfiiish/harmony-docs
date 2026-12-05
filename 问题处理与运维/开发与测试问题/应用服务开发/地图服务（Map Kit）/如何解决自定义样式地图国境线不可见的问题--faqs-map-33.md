---
title: "如何解决自定义样式地图国境线不可见的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-map-33
fileName: faqs-map-33
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 地图服务（Map Kit）"
updated: "2026-10-27 03:02:31"
---
# 如何解决自定义样式地图国境线不可见的问题

#### 问题现象

使用Petal Maps Studio的Night模式预览时有国境线，发布后作为自定义地图在真机上运行，缩小至能见全国时，没有国境线，即肉眼不可见。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/BKrkfOBER4irIhm-CsUNmg/zh-cn_image_0000002658793633.png?HW-CC-KV=V1&HW-CC-Date=20261205T121446Z&HW-CC-Expire=31536000000&HW-CC-Sign=B37E53A23C6BBDA7663E9A5657CB5FED8702E3492F10E4B50CC129BAD96BC91F) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/mI8EbOLSRhS6GobeyT2zUQ/zh-cn_image_0000002628554266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121446Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFA3ADC53ECBD790A03BFD87EDFAD091AD8593A62860E7568EFAF69189A385EB)

#### 解决方案

浏览器中打开[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)，进入Night模式，在左侧目录找到Administrative>Country>Geometry>stroke>color，点击色板修改颜色，建议设置明亮的颜色。发布后在真机上验证，即可看见国境线。

效果图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/psTdBiKdQt-NMDDjUFdNvg/zh-cn_image_0000002658913587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121446Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1CB2EADEDE002CCEE274D4CEC8858D7414CC7B2DF517BB2A5FC44EE4697BAC6)
