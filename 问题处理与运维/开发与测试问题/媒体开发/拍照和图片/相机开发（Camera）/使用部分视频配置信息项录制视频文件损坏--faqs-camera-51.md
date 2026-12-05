---
title: "使用部分视频配置信息项录制视频文件损坏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-camera-51
fileName: faqs-camera-51
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 相机开发（Camera）"
updated: "2026-10-27 03:22:45"
---
# 使用部分视频配置信息项录制视频文件损坏

#### 问题现象

在进行自定义相机开发时，选择部分视频配置信息项[VideoProfile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-i#videoprofile)进行视频录制，录制出的文件会损坏，无法在视频列表中找到录制的视频，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/9dsPeW__SdiFaEQTPVMS1A/zh-cn_image_0000002658791855.png?HW-CC-KV=V1&HW-CC-Date=20261205T121442Z&HW-CC-Expire=31536000000&HW-CC-Sign=74BCAF49AD4BFE5186FDD81F612910C152340E5C035A85FE8AAAC8E153AE40B9)

#### 解决方案

打印目前所选择的视频配置信息项，结果如下：

```
Current video format is 2002 with width 640 and height 480
```

在选择视频配置信息项时，部分[VideoProfile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-i#videoprofile)的[CameraFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-e#cameraformat)为2002（CAMERA_FORMAT_YCRCB_P010）类型，需要使用[HDR录像](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-hdr-recording)的开发能力，不然会导致文件损坏。普通录像需要选择CameraFormat为1003（CAMERA_FORMAT_YUV_420_SP）的VideoProfile，重新选择VideoProfile后的录制效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/t6dHeTKRRsSiKxppQezJZA/zh-cn_image_0000002628552476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121442Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0EDD74B6329333DB347A8F83562C384B8863A094DDEE00D04512A6DA77B554A)
