---
title: "拍摄美化类"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/responsive-design-examples3-0000001746498074
fileName: responsive-design-examples3-0000001746498074
lang: cn
section: "设计 > 应用设计 > 应用设计最佳实践"
updated: "2026-06-22 09:09:19"
---
# 拍摄美化类

拍摄美化场景主要包括拍摄、图片视频浏览以及图片视频的美化编辑等。拍摄美化类的应用通常有修图、加水印、加文本、特效处理等功能。在用户进行图像处理后，可以增强图片的观赏性和分享性。

此类应用有如下特点：

- 界面简洁
- 操作方式易于理解
- 图像处理功能丰富
- 支持批量处理，高效率和体验优化

#### 沉浸式拍照

#### 自适应布局

拍摄时，基于不同设备的物理尺寸和持握方式自动调整快门键等按钮的位置，以便提供大尺寸屏幕上更易操作的使用体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/cOZyPBQuRTWUczEqK-taiA/zh-cn_image_0000002330924742.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B2CDDBD60C4D4756C71C45FED76C67EFE2925C6F2D7053217A3A5DDA3DBAA65)

#### 图片浏览

浏览图片时，建议随着屏幕变宽展示更多的图片数量，但要注意信息过密的问题。手机、折叠屏、平板建议每行分别显示4、6、8张图片，平板上默认显示侧边目录栏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/e9HYhjnKQ0CD9LeKwZcVvQ/zh-cn_image_0000002330924734.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3B23FD328767280C60DB5AB1FC02AEDE85227349C8B4728CB692CB5CA738BD0)

图片浏览界面，建议支持通过双指缩放调整列数。

缩放手势调整宫格列数的开发指南，请参阅 [API 参考 (PinchGesture)。](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pinchgesture)

#### 图片选择器

在进行图片选择器的设计时，建议根据不同屏幕尺寸设备，自动调整布局和大小以适应。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/9XDGbXlFT8KuZZK_yyIzhQ/zh-cn_image_0000002330924746.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8CE3E3DF1815CA502D106236EC5DC5B9E61CB08ABDB414ED54C7402C9E42A59)

#### 查看图片详情

全屏查看图片时，应优先确保图片在不同设备上都能完整显示，不存在截断情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/Uq0K5vFaRvetdYhQNuqTTA/zh-cn_image_0000002330924730.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=F63C7CD70B81D4FDC8CC495337EF42878215D881FFE90705F43AA7921A4BDAF4)

#### 图片编辑

图片或视频编辑时，在手机和折叠屏上，建议默认上下布局，在平板和电脑上建议默认左右布局；在折叠屏上，建议提供布局切换按钮，允许手动调整布局样式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/SX1-DZBXScOX8nczEGRrmg/zh-cn_image_0000002364803189.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFE3CD47C67E6A6BA7B8E0859424A3A3B48049EA24283B5EF5FE69F7E368CF6C)

在折叠屏上，通过按钮切换上下布局和左右布局的示例：

自适应布局的开发指南，请参阅[自适应布局场景。](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout)
