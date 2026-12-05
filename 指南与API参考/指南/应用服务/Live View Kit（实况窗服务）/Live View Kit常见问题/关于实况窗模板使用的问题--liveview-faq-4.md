---
title: "关于实况窗模板使用的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-faq-4
fileName: liveview-faq-4
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Live View Kit（实况窗服务） > Live View Kit常见问题"
updated: "2026-11-30 07:08:22"
---
# 关于实况窗模板使用的问题

#### 采用进度可视化模板并且indicatorType为INDICATOR_TYPE_OVERLAY时，图片较宽，无法完全覆盖进度条

当indicatorType=INDICATOR_TYPE_OVERLAY时，图标区域为64*56vp，图片较宽时会按比例进行缩放。应用需要自己修改图片大小和样式来达到想要的效果。

理想效果图 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/pV9tG_n2TpeiMtX4yZqT2A/zh-cn_image_0000002826512737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=F15CCA665F3A1D4AAE70D1A07D868B84FD8DBDDE24D9345A3EDAA2FE1BE6F55C)

#### 如何修改 "实况窗左上角图标"

除导航模板通过[currentNavigationIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-liveviewmanager#navigationlayout)设置左上角图标外，其他模板不支持修改实况窗左上角图标，默认展示为应用Logo图标。
