---
title: "双折叠应用开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-foldable-guide
fileName: bpta-foldable-guide
lang: cn
section: "最佳实践 > 多设备开发 > 多设备体验进阶 > 手机"
updated: "2026-11-30 08:01:05"
---
# 双折叠应用开发

相对于直板机，双折叠有以下明显特点：

- 设备屏幕尺寸可变，具有不同大小和形态的UX界面。
- 具有特殊的折叠状态和交互事件。包含三种状态：折叠态，展开态和悬停态。
  - 展开态：双折叠完全展开后的形态。有更大的屏幕尺寸，可充分显示应用内容。
  - 折叠态：双折叠折叠后的形态。折叠后屏幕尺寸变小。
  - 悬停态：双折叠处于完全展开和折叠的中间状态，可平稳放置。
- 不同折叠状态下，相机的可用状态和位置会发生变化。

双折叠目前主要的产品有Mate X系列，示意图如下。

| 产品名称 | 示意图 |
| --- | --- |
| Mate X系列 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/EBsNiZYxSOeKme0IkY3dag/zh-cn_image_0000002616066035.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED41FE51E4429B2A7C9E2AFFA2A881BB56B3ED4E1859BA46D52F55FB3FAAB6DD) |

本文聚焦于双折叠应用的体验提升开发指导。如需多设备开发的基础通用能力指导，请参考“[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)”系列文章。

#### 产品硬件说明

本章以Mate X5产品为例，介绍双折叠的屏幕方向、屏幕尺寸以及相机硬件参数等信息。

#### 屏幕规格信息

**折叠态屏幕规格信息**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 屏幕旋转角度(rotation) | 0(0度) | 1(90度) | 2(180度) | 3(270度) |
| 折叠态示意图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/RHr8MXeJSYKCth6_rdU5ag/zh-cn_image_0000002585466290.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=709FCC20EE525C7E9BA783ACD3889FA64F91AB6129E37410F297961F6E0B07AA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/N-2441rMR5-E7oNokJnYdw/zh-cn_image_0000002585626228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDE68CB257B6F980A39B5CCAE8514DF0AAD0C7919DAF3EF84047480C1A85BC4B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/4W4jdH99TFmT3-Kikic8Hw/zh-cn_image_0000002615985939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=846BA87AAD0C5E67666953AA404AFC6E834F1450FB1FDA817C16F0C8A0EA70B1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/7yIC6XBuT_-uATwWB5XYDQ/zh-cn_image_0000002616066041.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E965F93C4FD0CD7CCC1C7B703EF28A6545C01806E7F27FAED0483B201DF5E28) |
| 屏幕方向([Orientation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#orientation10)) | 竖屏PORTRAIT | 横屏LANDSCAPE | 反向竖屏PORTRAIT_INVERTED | 反向横屏LANDSCAPE_INVERTED |
| 屏幕ID | 0 | 0 | 0 | 0 |
| 分辨率(vp)(向下取整) | 345*801 | 801*345 | 345*801 | 801*345 |
| 分辨率(px**)(宽*高**) | 1080*2504 | 2504*1080 | 1080*2504 | 2504*1080 |
| 横纵断点 | 横向断点sm，纵向断点lg | 横向断点md，纵向断点sm | 横向断点sm，纵向断点lg | 横向断点md，纵向断点sm |

**展开态屏幕规格信息**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 屏幕旋转角度(rotation) | 0(0度) | 1(90度) | 2(180度) | 3(270度) |
| 展开态示意图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/RNhDoZMiS3eZ4pT9d99L8Q/zh-cn_image_0000002585466294.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A630CA4DA6F82A2A24D06C8E8105C6E49ED5F48B17BCC10BDFAC1A0625554417) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/vvvHViiwSSOt15_53t4ScA/zh-cn_image_0000002585626236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=04A9EF306449725BD10433D1E61517DCD22FEE489E40E47A9910B155D519DBBF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/sLS8tU8JR0mXCD9-ENLWOQ/zh-cn_image_0000002615985943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=696232CA303E24BC11E97F1D7320499C0CEF94252F7A24A017E91EAF76ED443D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/5-pIlgleSNCeWLU1iGUVDQ/zh-cn_image_0000002616066047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5DE76A0BD317B717532343B7E60B68338B4BC5B4F369FF58B640694D7749E47) |
| 屏幕方向([Orientation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#orientation10)) | 竖屏PORTRAIT | 横屏LANDSCAPE | 反向竖屏PORTRAIT_INVERTED | 反向横屏LANDSCAPE_INVERTED |
| 屏幕ID | 0 | 0 | 0 | 0 |
| 分辨率(vp)(向下取整) | 711*798 | 798*711 | 711*798 | 798*711 |
| 分辨率(px**)(宽*高**) | 2224*2496 | 2496*2224 | 2224*2496 | 2496*2224 |
| 横纵断点 | 横向断点md，纵向断点md | 横向断点md，纵向断点md | 横向断点md，纵向断点md | 横向断点md，纵向断点md |

- 上述双折叠屏幕尺寸参数以Mate X5产品为例展示属性，其它双折叠产品可通过display的getDefaultDisplaySync()方法获取设备屏幕分辨率(px)，再调用px2vp()接口转换为vp值。
- 悬停态在不同旋转角度下的硬件参数和展开态一致，适配悬停态可参考折叠屏悬停态。
- 设备屏幕和窗口方向详细信息可参考窗口方向。

#### 相机硬件信息

双折叠有默认的[相机镜头安装角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-term#相机镜头安装角度)，在使用时需要考虑镜头角度和设备的旋转角度，具体定义可参考[预览旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-term#预览旋转角度)。双折叠相机前置和后置镜头角度以及需要设置的预览流旋转角度如下，折叠态和展开态下的相机参数一致。

**折叠态相机硬件信息**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 屏幕旋转角度(rotation) | 0(0度) | 1(90度) | 2(180度) | 3(270度) |
| 折叠态示意图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/rRBTGV7HTteNvahW43PSqQ/zh-cn_image_0000002585466300.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C044AC3C80F5309D0582B7726783B976E10420D81209A6423A5EADC799DB0D12) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/WAVUF7NrTL6ip11mUGfEhQ/zh-cn_image_0000002585626244.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC6B98BD80F45BDB6632CC982C4E4F43BC3509A35E9A11F6272D16BF879BCEBD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/r3dLhJ66RaSWENrIXiHH3Q/zh-cn_image_0000002615985949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=973F228F9AAB9CC55695534B562AC93FE68067A9AEEAD411504A2E8DD7B746C0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/c61MHLrsSkmiV184xC-SwQ/zh-cn_image_0000002616066053.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FC893FE1524778B8D9ED90D993CBBADC39B0B77EEB2CCBC730D617DEE7F205D) |
| 后置相机镜头角度 | 90度 | 90度 | 90度 | 90度 |
| 后置相机拍摄预览流旋转角度 | 90度 | 180度 | 270度 | 0度 |
| 前置相机镜头角度 | 270度 | 270度 | 270度 | 270度 |
| 前置相机拍摄预览流旋转角度 | 270度 | 0度 | 90度 | 180度 |

**展开态相机硬件信息**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 屏幕旋转角度(rotation) | 0(0度) | 1(90度) | 2(180度) | 3(270度) |
| 展开态示意图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/aZUFKWVFSveUzh9b6NeBYw/zh-cn_image_0000002585466314.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BBCB98DF137ED9D68090E9C4764A7349F1F066095135DBED762F0EB9504F854) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/69XdWMo2Q8mCPof8xenrWw/zh-cn_image_0000002585626288.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C3CCD865CAFBDAE64EF5B8262D45580AF5B26D2F7D4FCA07281B1360D9D6A40) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/4mEGzWPLQtK637c0iiifGg/zh-cn_image_0000002615985999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6830C928BC43F9DEB68BE6A835968A0F756FFFC96C1B76B75AD23AFB7B9E2EE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Z7N6p7kGTf-00C9EQ4GrfA/zh-cn_image_0000002616066097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DA70988150FCADA5B6EC650D2B7CB3C238CD4027CE7702BEF278BE193EACD17) |
| 后置相机镜头角度 | 90度 | 90度 | 90度 | 90度 |
| 后置相机拍摄预览流旋转角度 | 90度 | 180度 | 270度 | 0度 |
| 前置相机镜头角度 | 270度 | 270度 | 270度 | 270度 |
| 前置相机拍摄预览流旋转角度 | 270度 | 0度 | 90度 | 180度 |

- 双折叠后置相机安装角度为90°，前置相机安装角度为270°，和折叠状态无关。可通过CameraDevice接口获取相机安装角度cameraOrientation。
- 更多相机硬件差异和开发详情可参考相机硬件差异。

#### 设备折叠能力

双折叠具备独特的折叠功能，在不同折叠状态下展现出不同的特性。

通过[display.isFoldable()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displayisfoldable10)接口可判断设备是否支持折叠，若支持则返回true，否则返回false。通过[display.getFoldStatus()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10)接口可获取折叠设备当前的折叠状态，返回结果可参考[FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldstatus10)。下表以Mate X5产品为例，展示了双折叠的折叠状态和属性。

|  | 折叠态 | 悬停态 | 展开态 |
| --- | --- | --- | --- |
| **示意图** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/nRpvNn2XRrem9mP3oewIXg/zh-cn_image_0000002585466350.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=481BFD7AB36D7F864AF5F42B7F1AEC680978DFFC6F62FBD162AFBDCDED0D4873) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/kinkx5C2Rpy42DZWNIq4Jg/zh-cn_image_0000002585626294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7EFFFF83EC18C2BBA5F94801625DDBC986B2E10A5B7E74952A5F33DD0AB5DA2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/Pup5etkIQ8Wf4qWgS5y-tg/zh-cn_image_0000002615986003.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF1B852627EEFDDE58362F247FE5E699F8C468DAD6852250552880437696F60E) |
| **isFoldable** | true |  |  |
| **FoldStatus** | FOLD_STATUS_FOLDED | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |

#### 小折叠硬件说明

**概述**

相对于直板机，小折叠有以下特点：

- 具有特殊的折叠状态和交互事件。包含三种状态：折叠态，展开态和悬停态。
  - 展开态：小折叠完全展开后的形态。形态为直板机。
  - 折叠态：小折叠折叠后的形态。折叠后屏幕尺寸很小，有一定的交互空间。
  - 悬停态：小折叠处于完全展开和折叠的中间状态，可平稳放置。

小折叠目前共有两款产品，Pocket系列和Nova Flip系列，示意图如下。

| 产品名称 | 示意图 |
| --- | --- |
| Pocket系列 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/5f0ygvEQS5SvJ97uNJAvLg/zh-cn_image_0000002616066105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4F5CCBDB5D0A0ECF50A43E9BD71977A59877185E0518872FC6E88FF9C408333) |
| Nova Flip系列 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/eQlGF_R-QpuJ0_VPjOX5uw/zh-cn_image_0000002585466356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1963C520AC97EF7EE3184BA4C5FC1E9A6F3BC881A7EEB216B3DB78B42CA764FB) |

**设备折叠能力**

通过[display.isFoldable()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displayisfoldable10)接口可判断设备是否支持折叠，若支持则返回true，否则返回false。通过[display.getFoldStatus()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10)接口可获取折叠设备当前的折叠状态，返回结果可参考[FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldstatus10)。下表以Pocket系列产品为例，展示了小折叠的折叠状态和属性。

|  | 折叠态 | 悬停态 | 展开态 |
| --- | --- | --- | --- |
| **示意图** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/p8Qrv4LjSMmUDfK0d4XfcQ/zh-cn_image_0000002585626302.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7CC13CF18BE0678B546131A89941FA9A7A3C0783E3555CD1ACA4EDEF31F1A1B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/uhf_W_GSSyWoIrxNtPVqQA/zh-cn_image_0000002615986011.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=70C315E4627F48C8DF17FF2031AF850C827F4CF4B3D2474B26AC001313DFD941) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/sG6m7M93RDq44r06Lo1HIg/zh-cn_image_0000002616066111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CF667CEFE95C562BC19D49C4144D1124CD00A7D6833CB2FC5B4A505A3979C97) |
| **isFoldable** | false |  |  |
| **FoldStatus** | FOLD_STATUS_FOLDED | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |

小折叠折叠态外屏屏幕较小，外屏的开发与ArkTS卡片开发一致，实现可参考[ArkTS卡片开发](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui)，需要注意将form_config.json配置文件中的supportShapes字段设置为“circle”。卡片的设计标准可参考[服务卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-service-widget-0000002087671904)。

#### 创新与体验提升

#### 交互跟手

双折叠展开态拥有更宽广的显示视野，信息承载量更大，用户可操作范围也更广。为进一步提升双折叠的使用体验，建议适配系统全新交互能力，通过接入智感握姿、跟手弹框和跟手半模态等新特性，让用户操作更快捷、高效。

1. 智感握姿：系统提供感知用户当前握持手信息的能力，应用可依据获取的手部信息，自适应调整核心交互组件的显示位置，有效提升用户单手操作便捷性。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/zqVxNnnySdeLog6AeXGK8g/zh-cn_image_0000002585466362.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=86E521980AFC1A3025DA6CF5346075D6EB9CE0E50707BB1F5BE5488BE4BBFECF)
  通过订阅握持手状态变化感知事件[motion.on('holdingHandChanged')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-awareness-motion#motiononholdinghandchanged-20)，获取到握持手信息后，更改组件的显示位置。
2. 跟手弹框：为了减少用户操作路径过长的情况，在折叠态和展开态可通过跟手弹框进行展示，弹出框的弹出位置离手更近，以便用户能够快速操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/5LHaEMJmQG-cmb_M6MigAw/zh-cn_image_0000002585626308.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F59855D85E82B9B7D168A3B02786FFA527FCB906F9F9212ECAF90A61C3E456C)
  构建UI布局时，可通过条件表达式判断：当横向断点为sm时，使用普通居中弹框；否则，使用跟手弹框[PopoverDialog](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-dialog#popoverdialog14)，提升大屏设备的操作效率。
3. 跟手半模态：在折叠态，半模态窗口通常从屏幕底部弹出；在展开态，可以考虑跟手半模态窗口或者居中半模态窗口显示，具体根据业务需要选择。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/pXP3VB7BQ4er2cMvKZm6VA/zh-cn_image_0000002615986035.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C1AEAE47863D3E7E119B9EDA36C64D1216D36B178D41618FF21751D6BD2E01B)
  使用[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet)绑定半模态转场时，设置半模态属性preferType为[SheetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11枚举说明).POPUP。设置该属性后，窗口宽度小于600vp的设备将默认显示底部半模态弹窗，其他设备则自动适配为跟手半模态弹窗。

#### 悬停态适配

双折叠展开态时可切换至悬停态。悬停态支持设备平稳放置于桌面，实现免手持体验，常用于视频通话、视频播放、拍照、听歌等不需要频繁交互的场景。这种状态下，应用需要对中间折痕区域进行避让，并对上下两个界面进行悬停态布局适配。悬停态的实现方案可参考[折叠屏悬停态](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-folded-hover)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/ud0-_jvNTqGH2IAB5qZtpA/zh-cn_image_0000002616066165.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C49067225A23D01F7BD16DB4BDC39BCCF4AD94130E902BE1C98276F1A1DA4AE)

#### 开合适配

开合连续指应用在屏幕形态与窗口状态切换时，保持页面内容连贯，延续任务进度与运行状态。支持用户快速接续切换前的操作，打造流畅的切换体验。例如双折叠设备在折叠态和展开态之间切换时，应用页面内容保持不变、状态无缝接续，保障使用体验不受影响。具体实现方案，可参考[开合连续](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135)章节。

#### 悬浮组件

在双折叠设备上，可以借助[HdsTabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)组件的[barFloatingStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle)属性实现悬浮导航栏，可适配各类形态切换场景，充分释放屏幕可视区域；通过悬浮材质参数[SystemMaterialParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#systemmaterialparams)配置透明磨砂材质效果，提升界面通透感，适配沉浸式浏览体验。搭配[HdsTabsMiniBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#hdstabsminibar)可扩展迷你标签栏，拓展多维度快捷入口，适配展开态的分区操作，同时保障折叠态和展开态下交互逻辑统一，降低用户切换成本，有效提升操作效率与使用体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/i2q-CGXJTfSweTLFmbzv_Q/zh-cn_image_0000002585466424.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DAF87DBF6592433B9212C05AE04B5114BC1CD465F527DEA51637E8CB1D90700)

#### 视频自适应沉浸

双折叠设备可以切换折叠态和展开态，且窗口模式可以转换分屏、悬浮窗，为避免视频播放画面在形态切换时出现拉伸、裁剪、显示比例错乱等问题，可采用自适应沉浸全屏播放方案，精简界面元素、减少视觉干扰，让用户聚焦视频画面，充分利用大屏开阔视野，有效提升观看体验。具体实现方案，可参考[视频适配不同尺寸屏幕](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section1452572513130)章节。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/tiy0ijiYSP-L01LdGtHWmQ/zh-cn_image_0000002585626364.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=36ECF0781835453B923659F2F4DF5694D7C4A65157C551F80B9C6354F5811E07)

#### 全景多窗

[全景多窗](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-window-intro#全景多窗)旨在帮助用户高效处理多个任务。通过全景多窗，用户可以突破物理屏幕局限，在同一屏幕内并行运行多款应用，实现应用间快捷切换，提升操作效率。双折叠可依托全景多窗能力，充分利用大屏空间优势，最高支持三个窗口同屏并行运行，助力用户一边浏览资讯、一边编辑内容、一边沟通办公，多任务同步处理、互不冲突，实现办公、娱乐、日常操作一站式协同。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/PWjIOq3bQK-5pymeI_tzlQ/zh-cn_image_0000002615986079.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B2335375AA8679499C09EC367CAEE69BDD2E299751EB785B4A07BCF7DAED8D2)

#### 设备常见适配问题

#### 截断/留白

**应用启动页面未铺满屏幕或出现异常布局**

问题描述：在双折叠展开态启动应用时，应用的启动页面未铺满整个屏幕，出现白屏区域或者启动页面被截断。

解决方案：应用需要[配置增强启动页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/launch-page-config#配置增强启动页)，配置后启动页面中的背景、图片和图标等资源能根据窗口大小自适应填充，保证启动页面在不同设备形态上正常显示，配置中各标签的说明可参考[startWindow标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#startwindow标签)。

**如何实现不同折叠状态下的页面布局**

问题描述：应用页面布局在不同折叠状态下适配方式不明确或适配出现异常。

解决方案：推荐使用断点适配页面布局。依据不同断点对应的UX设计规范，分别开发对应的页面布局。通过[window.on('windowSizeChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#onwindowsizechange7)监听页面的断点变化，即可实现不同折叠状态下的页面布局适配，详细开发方案参考[断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301)的开发案例。
