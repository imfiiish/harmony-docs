---
title: "应用拍摄出现偏色如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-camera-25
fileName: faqs-camera-25
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 相机开发（Camera）"
updated: "2026-10-27 03:22:39"
---
# 应用拍摄出现偏色如何解决

#### 问题现象

应用强光环境下使用自定义相机拍照，效果偏白。

#### 背景知识

- 白平衡：主要用于调整图像中的颜色平衡，确保在不同光源下拍摄的照片或视频能够呈现出自然的白色，白平衡的调整可以有效地去除图像中的偏色现象，使图像看起来更加真实和美观。
- AutoExposure：自动曝光类，对设备自动曝光（AE）操作。用于调整图像的亮度，允许摄影师根据拍摄环境的光线条件手动调整图像的明暗程度，确保照片能够正确地表现景物的细节。
- setWhiteBalanceMode：设置白平衡模式。
  | 参数名 | 类型 | 必填 | 说明 |
  | --- | --- | --- | --- |
  | mode | [WhiteBalanceMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-e#whitebalancemode20) | 是 | 设置相机中的白平衡模式，如自动、阴天、白炽光等模式。 |
- setColorSpace：设置色彩空间。
  | 参数名 | 类型 | 必填 | 说明 |
  | --- | --- | --- | --- |
  | colorSpace | [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace) | 是 | 色彩空间，通过[getSupportedColorSpaces](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-colormanagementquery#getsupportedcolorspaces12)接口获取。 |

#### 问题定位

1. 应用中全局搜索setWhiteBalanceMode，查看有无白平衡模式的相关设置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/6U-Gr-QGRjyZvKm4N4g1fg/zh-cn_image_0000002628552462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121442Z&HW-CC-Expire=31536000000&HW-CC-Sign=039A4D859DEC522F1584B106F20363FDD586CFB59236547A6D5B97DFB7356DAB)
2. 相机在背光情况下拍摄时，需要增加曝光补偿以照亮主体；而在强光环境下，需要减少曝光补偿以避免画面过度曝光。应用中全局搜索setExposureBias，查看有无曝光补偿的相关设置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/CWrsnCyISCOP_0ZdEnA3sA/zh-cn_image_0000002658911785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121442Z&HW-CC-Expire=31536000000&HW-CC-Sign=657E395A3705A16C1688141F00D0568EB7C089A66DC7DD4DC5E34AE628921F9D)

#### 分析结论

用户在强光环境下拍照，应用未进行白平衡及曝光补偿的优化设置，导致拍摄的照片效果偏白。

#### 修改建议

1. 强光环境下，应用根据光线环境，通过setWhiteBalanceMode接口设置合适的白平衡模式或者通过setWhiteBalance接口设置白平衡值。
2. 强光环境下，应用需要减少曝光补偿以避免画面过度曝光，通过setExposureBias设置曝光补偿值。

#### 常见FAQ

Q：设置了正确的曝光和白平衡模式之后，为什么还会有偏色？

A：代码中未使用setColorSpace来设置色彩空间，此时画面默认为SDR拍摄效果，容易产生画面偏色问题。
