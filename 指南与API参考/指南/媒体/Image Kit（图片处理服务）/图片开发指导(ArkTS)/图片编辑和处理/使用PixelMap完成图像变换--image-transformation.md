---
title: "使用PixelMap完成图像变换"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-transformation
fileName: image-transformation
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Image Kit（图片处理服务） > 图片开发指导(ArkTS) > 图片编辑和处理"
updated: "2026-11-30 07:06:09"
---
# 使用PixelMap完成图像变换

图片处理指对PixelMap进行相关的操作，如获取图片信息、裁剪、缩放、偏移、旋转、翻转、设置透明度、读写像素数据等。图片处理主要包括图像变换、[位图操作](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-pixelmap-operation)，本文介绍图像变换。

#### 开发步骤

图像变换相关API的详细介绍请参见[Interface (PixelMap)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)。

1. 完成[图片解码](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-decoding)，获取PixelMap对象。
2. 获取图片信息。
  ```
  // 获取图片大小。
  await this.pixelMap.getImageInfo().then((info: image.ImageInfo) => {
    this.imageInfo = info;
    Logger.info('Image width: ', info.size.width.toString());
    Logger.info('Image height: ', info.size.height.toString());
  }).catch((err: BusinessError) => {
    Logger.error('Failed to obtain the image pixel map information. The error is: ', String(err));
  });
  ```
3. 进行图像变换操作。
  原图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/r9H9Me-LRQCh4HU3dXAiVA/zh-cn_image_0000002826632221.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA0F2E8D900B5EF0DDDE5A097F5C56671816AE5824B363606493677BF5539F20)
  - 裁剪
    ```
    const imageInfo = this.pixelMap.getImageInfoSync();
    const cropWidth = Math.min(400, imageInfo.size.width); // 原图宽度小于400时防止裁剪区域超出范围。
    const cropHeight = Math.min(400, imageInfo.size.height); // 原图高度小于400时防止裁剪区域超出范围。
    // x：裁剪起始点横坐标0。
    // y：裁剪起始点纵坐标0。
    // width：原图宽度不小于400时，裁剪宽度400，方向为从左到右（裁剪后的图片宽度为400）。
    // height：原图高度不小于400时，裁剪高度400，方向为从上往下（裁剪后的图片高度为400）。
    this.pixelMap.crop({ x: 0, y: 0, size: { width: cropWidth, height: cropHeight } }).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/pbbHdDUjQbqIfDiSFAEhoA/zh-cn_image_0000002826512281.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=20F4587E0CFBFB05AA52471EBF5038E089813E02A5FA12DCFCAB116B5E3B52AC)
  - 缩放
    ```
    // 宽为原来的0.5倍。
    // 高为原来的0.5倍。
    this.pixelMap.scale(0.5, 0.5).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/2PUFG6X8QP64TmSLwV7EAg/zh-cn_image_0000002798152284.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=F308A044B06CA042E8ADB57AFCC44D5F9F11AB54CA1F199D52E2B1091326A194)
  - 平移
    ```
    // 向右平移100像素并向下平移100像素。
    this.pixelMap.translate(100, 100).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/WaDmdHdERSi0FvnLB_cElg/zh-cn_image_0000002797992356.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=A126C4599FD164568000F14BBAC4202421AE6B4C717F7E0F9FD127AEC07CBBB6)
  - 旋转
    ```
    // 顺时针旋转90°。
    this.pixelMap.rotate(90).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/l93rDRrPTpaOkiEM9-My5w/zh-cn_image_0000002826632223.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=2798708E7A287C641EA5D372F1E5B766E2FE2ACE3BE2EE1290FBA25C6C56AD92)
  - 翻转
    ```
    // 垂直翻转。
    this.pixelMap.flip(false, true).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/ikG_0_aTRGeidjWNlUXVcQ/zh-cn_image_0000002826512283.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=0265A8FC375C34E782190ABC5E956769B0B77A071229EF5FFD69BE28A2C10903)
    ```
    // 水平翻转。
    this.pixelMap.flip(true, false).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/gMqlNEzBSgm_MlHiUCilDg/zh-cn_image_0000002798152286.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D7A2F1C3F5E4181F56707DFC1C2BBA612B1047C9CDA42197A792DBE39F459E1)
  - 透明度
    ```
    // 将所有像素的透明度改为0.5。
    this.pixelMap.opacity(0.5).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/x73ttMOhQ-KftqhJ_iD9qQ/zh-cn_image_0000002797992358.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECE6911C7AD8BE1C49DCDA7B4D7A53B2A74211B93BFDB5AE7E43EB9C95C5410E)
