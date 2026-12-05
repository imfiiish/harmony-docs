---
title: "相机旋转角度的术语"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-term
fileName: camera-rotation-term
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Camera Kit（相机服务） > 开发相机应用基础能力(ArkTS) > 相机旋转"
updated: "2026-11-30 07:06:16"
---
# 相机旋转角度的术语

在适配相机旋转角度中涉及设备方向、镜头角度、屏幕显示角度等多个术语，开发者可以了解相关概念，帮助理解框架的运作机制。

#### 设备自然方向

**设备自然方向**指设备默认的使用方向，以手机为例，如图所示，手机的自然方向为竖屏且充电口向下。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/LLIuFU5tTVipTOjaJ05SFA/zh-cn_image_0000002797992340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B998A92DDD14DBA32DB7A9610A2A8AF32AC9EB7A3E499581B10568C367D1BDC)

#### 屏幕显示方向

**屏幕显示方向**指当前用户视角下，设备正确的显示方向。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/rqcYE6-rR5WNtS46z1n4zQ/zh-cn_image_0000002826632207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B71D0813BB679CCB37DEFA4BEDCD07FB856EB5E94033A44CE8982D93EC0F7C0)

#### 屏幕旋转角度

显示设备的屏幕顺时针旋转角度，简称为**屏幕旋转角度**，即设备从自然方向到当前方向的顺时针夹角。

如图所示，图示夹角即为屏幕旋转角度，可通过[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性)获取。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/Y0omhSDaRROVI1jwfngKNw/zh-cn_image_0000002826512267.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F4FCCF64D86E23ECE7B72E1DD1906B7B1060BCA3A40FC69C7CE1E91AC1503B2)

#### 相机镜头安装角度

**相机镜头安装角度**指相机采集图像方向到设备自然方向在顺时针方向的夹角。

以手机为例，手机后置相机传感器是横屏安装的，当手机在竖屏方向使用后置相机镜头拍摄时，相机采集到的原始图像方向如图所示。

此时图像需要顺时针旋转90度，才能与设备自然方向保持一致，所以**后置相机的镜头角度为90度**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/UVDj_UkcTOqhbh6pDA6x-g/zh-cn_image_0000002798152270.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4DDF3F5E84A1CFAEE588D9E86EA99B8AD0750A600BDBF90E9DE7CE5D3AB2BA0)

而手机前置镜头，是朝向使用者的，当手机在竖屏方向使用前置相机镜头拍摄时，出图方向与后置出图方向互为镜像，如下图所示，**前置相机的镜头角度为270度**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/CzSEuWrIQg-kl3BlVt4Ujg/zh-cn_image_0000002797992342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FCC4F27D4058094D40F978C860C3A6FBB007F1A22D2E2AE1434E8BDE6E58963)

#### 预览旋转角度

开发者可参考以下章节，了解框架实现的机制，在实际开发过程中，推荐通过接口[获取预览旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#预览)。

在预览时，图像旋转角度与屏幕显示旋转角度相关。系统将以原始图像方向为基线，根据相机镜头角度和屏幕显示补偿角度，旋转图像。

计算公式：图像旋转角度=镜头安装角度+屏幕显示补偿角度，屏幕显示补偿角度的值与屏幕旋转角度相等。

以手机设备为例展示相机在预览下如何处理图像，计算的角度设置给系统侧，作用于直接送显场景，应用自绘制参考[应用自绘制预览角度处理](#应用自绘制预览角度处理)。

| 设备和镜头方向 | 处理过程示意图 |
| --- | --- |
| **设备条件：** 手机竖屏、充电口向下。 使用后置相机拍摄。 **可得：** - 后置相机镜头角度 = 90° - 屏幕旋转角度= 0°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 0 - **图像预览旋转角度 = 90°+0° = 90°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/nub2q4HSTuKG-mUohzESzw/zh-cn_image_0000002826632209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=1253613B3EED5890D0B9E1AA4F04053C404ABC16512B066B84DCD8FE7CCE1632) |
| **设备条件：** 手机横屏、充电口向左。 使用后置相机拍摄。 **可得：** - 后置相机镜头角度 = 90° - 屏幕旋转角度 = 90°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 1 - **图像预览旋转角度 = 90°+90° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/VffnxIx6TeOqrc0-VYKDFQ/zh-cn_image_0000002826512269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=924AB7280782426AEF1B31438F83FC06FC3037CDFE9338936B83D427B61587F3) |
| **设备条件：** 手机竖屏、充电口向上。 使用后置相机拍摄。 **可得：** - 后置相机镜头角度 = 90° - 屏幕旋转角度 = 180°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 2 - **图像预览旋转角度 = 90°+180° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/nrYdLibSTTaXc_ezHBPd1w/zh-cn_image_0000002798152272.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=201739E2A256E0A6E727366A7B557B8235D1CA1D3D6F2CA678DA9395FAFAA849) |
| **设备条件：** 手机横屏、充电口向右。 使用后置相机拍摄。 **可得：** - 后置相机镜头角度 = 90° - 屏幕旋转角度 = 270°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 3 - **图像预览旋转角度 = 90°+270° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/mTaGgUZSSyGK3gl5Sw5ZRw/zh-cn_image_0000002797992344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6A0C2D5634EC3041F0D80E6A1DC3CFE50F823F78885569FB937552CDCDEB14E) |
| **设备条件：** 手机竖屏、充电口向下。 使用前置相机拍摄。 **可得：** - 前置相机镜头角度 = 270° - 前置相机镜像出图 - 屏幕旋转角度= 0°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 0 - **图像预览旋转角度 = 270°+0° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/zBbeEc5gRg6PlQgYr0_WXg/zh-cn_image_0000002826632211.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=6281BC3AA542CFFA2BDBBB0675DF45E3526291BF63024EAC247FB6F9EDE4C8B2) |
| **设备条件：** 手机横屏、充电口向左。 使用前置相机拍摄。 **可得：** - 前置相机镜头角度 = 270° - 前置相机镜像出图 - 屏幕旋转角度 = 90°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 1 - **图像预览旋转角度 = 270°+90° =0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/d17INYABTaKzVvrlhrUXdA/zh-cn_image_0000002826512271.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3897DB9B2AC2F5592A6076A6A1A8FC7F2525FA39C5B3186E2EC22FD3FE33413) |
| **设备条件：** 手机竖屏、充电口向上。 使用前置相机拍摄。 **可得：** - 前置相机镜头角度 = 270° - 前置相机镜像出图 - 屏幕旋转角度 = 180°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 2 - **图像预览旋转角度 = 270°+180° = 90°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/7IDZWyU8QM6ZR8h2Mce_tw/zh-cn_image_0000002798152274.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=C107E91B4A93E08D85212C3CF1FF88866AD8D618B61D7504AC6E4ED40BEDE6FD) |
| **设备条件：** 手机横屏、充电口向右。 使用前置相机拍摄。 **可得：** - 前置相机镜头角度 = 270° - 前置相机镜像出图 - 屏幕旋转角度 = 270°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 3 - **图像预览旋转角度 = 270°+270° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Oees9WLmRj27pCgSFO83iA/zh-cn_image_0000002797992346.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF73E52C3CE264B55C71130A7B52B85D08CCD9530E0CF57B0785FD7637549BF4) |

#### 应用自绘制预览角度处理

应用自绘制场景是指应用获取图片后，通过libyuv、GL等图形处理库进行二次处理，生成新的图像数据并送到显示设备进行渲染绘制。

常见的实现方式是通过使用imageReceiver创建的回调流，应用层作为消费端，自行处理图片旋转等操作，以适应自绘制场景的预览角度需求。自绘制场景预览角度与[预览旋转角度](#预览旋转角度)中描述的场景存在细微差异。

主要差异体现在使用前置镜头拍摄预览的场景：

- 自绘制场景可以按照[预览旋转角度](#预览旋转角度)中的图示方式，先根据镜头的安装角度进行旋转，随后进行镜像处理，最后再次旋转以适应屏幕角度。然而，这种方式包含多个步骤，较为繁琐，不被推荐。
- 自绘制场景也可以采取先旋转再镜像的方式，这种方式需要考虑水平镜像和垂直镜像，具体的处理步骤如下图所示，代码实现可参考[自绘制场景预览角度的归一化处理](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#自绘制场景预览角度的归一化处理)。

| 设备和镜头方向 | 处理过程示意图 |
| --- | --- |
| **设备条件：** 手机竖屏、充电口向下。 使用前置相机拍摄。 **可得：** - 前置相机镜头角度 = 270° - 前置相机镜像出图 - 屏幕旋转角度= 0°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 0 - **图像预览旋转角度 = 270°+0° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/79DK35EfTd2EE28V2fa6_Q/zh-cn_image_0000002826632213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=33713839428CF76202922B13B3C89B6EC6CD7095ECE0AE37BFA9E3171E6EE883) |
| **设备条件：** 手机横屏、充电口向左。 使用前置相机拍摄。 **可得：** - 前置相机镜头角度 = 270° - 前置相机镜像出图 - 屏幕旋转角度 = 90°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 1 - **图像预览旋转角度 = 270°+90° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/4o2GJyOYS_-KOIVTXFE4jg/zh-cn_image_0000002826512273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=96CD631DAFE23FF147EF61E35EBB701A7D9B9B360841418194E7BC9F24417F15) |

#### 拍照/录像角度

在拍照、录像时，图像旋转角度与设备重力方向（即设备旋转角度）相关。

- 使用后置相机拍摄时，图像旋转角度=[镜头安装角度](#相机镜头安装角度)+重力方向。
- 使用前置相机拍摄时，图像旋转角度=[镜头安装角度](#相机镜头安装角度)-重力方向。

| 设备和镜头方向 | 处理过程示意图 |
| --- | --- |
| **设备条件：** 手机横屏、充电口向左。 使用后置相机拍摄。 **可得：** - 后置相机镜头角度 = 90° - 设备旋转角度 = 90° - **图像预览旋转角度 = 90°+90° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/e1HPWnqDTG-GwyBC9f2kVQ/zh-cn_image_0000002798152276.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=01A633941997E6369795C5271BD53970CD30E42D1DA3E59DAE215C677C8CB3F0) |

应用需要监听[SensorId.GRAVITY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sensor#sensoronsensoridgravity9)事件，获取重力传感器在x、y、z三个方向上的数据，计算得出设备旋转角度，请参考[计算设备旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#计算设备旋转角度)。
