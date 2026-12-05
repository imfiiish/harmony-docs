---
title: "穿戴应用如何获取对应手表侧指纹"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-wear-engine-1
fileName: faqs-wear-engine-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 硬件 > 穿戴服务（Wear Engine Kit）"
updated: "2026-10-27 03:22:17"
---
# 穿戴应用如何获取对应手表侧指纹

#### 问题现象

穿戴应用如何获取对应手表侧指纹，本地调试与正式发布是否有所不同。

#### 解决方案

- 正式发布指纹可在证书、APP ID和Profile查看，其中APP ID为穿戴应用指纹信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/fDWWfHRJT0aGjRYGk_KvBQ/zh-cn_image_0000002658854363.png?HW-CC-KV=V1&HW-CC-Date=20261205T121442Z&HW-CC-Expire=31536000000&HW-CC-Sign=32EE27B4BF2A159A7CBBA5B210BE292D8C283C118C8A4A485F5AF4D9D4A4D96C)
- 参考使用AppInfo模块时，如何获取应用身份标识。
- 本地调试所用指纹可使用以下命令获取：hdc shell bm dump -n应用bundleName | grep appIdentifier。
