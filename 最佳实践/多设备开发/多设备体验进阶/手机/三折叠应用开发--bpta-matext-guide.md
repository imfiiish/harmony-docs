---
title: "三折叠应用开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-matext-guide
fileName: bpta-matext-guide
lang: cn
section: "最佳实践 > 多设备开发 > 多设备体验进阶 > 手机"
updated: "2026-11-30 08:01:32"
---
# 三折叠应用开发

#### 概述

华为推出的“三折叠”旗舰折叠手机，拥有三块可联动显示的屏幕，且三块屏幕均可折叠。相对于直板机，三折叠设备有以下明显特点：

- 设备屏幕尺寸可变，具有不同大小和形态的UX界面。
- 具有特殊的折叠状态和交互事件。三折叠具备折叠的能力，共有9种折叠状态，具体描述可以参考设备折叠能力章节。
- 不同折叠状态下，相机的可用状态及位置会发生变化。

三折叠主要产品为Mate XT、Mate XTs及Mate XT 2：

- Mate XT、Mate XTs常用的三种使用状态分别为：单屏态（F态）、双屏态（M态）和三屏态（G态）。
- Mate XT 2新增多个折叠形态，常用状态分别为：单屏态（F态、N态）、双屏态（LM态、RM态）和三屏态（G态）。

| 产品名称 | 示意图 |
| --- | --- |
| **Mate XT** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/emik4mhfSM6SKCNpI8ZRZw/zh-cn_image_0000002616066325.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BDCBDC3580AA6FA11BE9104C8F5101575B2CD6C8C320FCC80B317DE6225E19F) |
| **Mate XT 2** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/zZ2VN093TW6KOfCTZL4xHA/zh-cn_image_0000002747424571.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A576061194BF0E55ADE7D81932B6F393C2DD88A5C56388AD29A259A0B7A1AC5E) |

本文聚焦于三折叠应用的体验提升开发指导。如需多设备开发的基础通用能力指导，请参考“[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)”系列文章。

#### 产品硬件说明

#### 屏幕规格信息

本章节以Mate XTs和Mate XT 2的常用屏幕形态为例，介绍三折叠的屏幕规格信息：

| 产品名称 | 设备形态 | 屏幕规格信息(宽*高) | 示意图 |
| --- | --- | --- | --- |
| **Mate XTs** | 单屏态（F）(竖向) | 分辨率(vp)(向下取整)：350*776 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/3RRaexMOQGam5x1rb0W2mg/zh-cn_image_0000002718418234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC5A2EE9F6B2259AC7250B0188DB9CEFB71E31067BFEF7B103A4CB1260829E2D) |
| 分辨率(px)：1008*2232 |  |  |  |
| 横纵断点(横向*纵向)：sm*lg |  |  |  |
| 双屏态（M）(竖向) | 分辨率(vp)(向下取整)：712*776 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/fTYTMf28Q0-AbSafkjCQnw/zh-cn_image_0000002718258306.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A495CFB1124902F27938D0A23654B527E9C5290D2FFE472031302C01CA10084) |  |
| 分辨率(px)：2048*2232 |  |  |  |
| 横纵断点(横向*纵向)：md*md |  |  |  |
| 三屏态（G）(横向） | 分辨率(vp)(向下取整)：1107*776 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Je1MQ0ndTmWPgPmCER7_pg/zh-cn_image_0000002747938241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEBE8864D9308C93783CD5272034FAEC6D3F9090DB9CCD97A420AFEB3DD67801) |  |
| 分辨率(px)：3184*2232 |  |  |  |
| 横纵断点(横向*纵向)：lg*sm |  |  |  |
| **Mate XT** **2** | 单屏态（F）(竖向) | 分辨率(vp)(向下取整)：380*814 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/d5M_v3m1RhaqrbE_ECwLeQ/zh-cn_image_0000002747858189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=631EF08FD686EA9DE49B6FAE51A159B68F15737063D68AC29C2D549D84A3379D) |
| 分辨率(px)：1140*2442 |  |  |  |
| 横纵断点(横向*纵向)：sm*lg |  |  |  |
| 单屏态（N）(竖向) | 分辨率(vp)(向下取整)：378*744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/rEajhEDuSNSPaGQJGA03zQ/zh-cn_image_0000002718418266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0A13B9004EF8F505A7555AF0A0959DE0B2D210720E575489EE8D723E3F55A92) |  |
| 分辨率(px)：1136*2232 |  |  |  |
| 横纵断点(横向*纵向)：sm*lg |  |  |  |
| 双屏态（LM）(竖向) | 分辨率(vp)(向下取整)：709*744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/1L_fI2p-T4-Hsah2k0sQwA/zh-cn_image_0000002718258340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADC46B2CF51DAC4B7A814D172EEF533B0023D38DBC736AA92FB3D9A14389BC0B) |  |
| 分辨率(px)：2128*2232 |  |  |  |
| 横纵断点(横向*纵向)：md*md |  |  |  |
| 双屏态（RM）(竖向) | 分辨率(vp)(向下取整)：682*744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/cQjcwhvXSA6u6TlNeYjQNA/zh-cn_image_0000002747938271.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBCEC641544EAA565E16EBFF9389C6FA90EB5A8E06ECD6E81CB113A5C02CA8E5) |  |
| 分辨率(px)：2048*2232 |  |  |  |
| 横纵断点(横向*纵向)：md*md |  |  |  |
| 三屏态（G）(横向） | 分辨率(vp)(向下取整)：1061*744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/8RgCSyGzTDy4YPHFvgF6jg/zh-cn_image_0000002747858197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCAADDBD75D581135C6FF17A51E04967242ABA5F3AFDC4CF97CD13CAD678A2D5) |  |
| 分辨率(px)：3184*2232 |  |  |  |
| 横纵断点(横向*纵向)：lg*sm |  |  |  |

#### 相机硬件信息

本章节介绍三折叠的相机硬件信息。以Mate XTs和Mate XT 2的相机为例：各形态下均配置一个前置相机和一个后置相机。

| 产品名称 | 设备形态 | 相机硬件信息 | 示意图 |  |
| --- | --- | --- | --- | --- |
| **Mate XTs** | 单屏态（F）(竖向) | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/xC_kIJ-dQEOLRmB36uMUFQ/zh-cn_image_0000002718418276.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=92FE69EBAD6E3DBC09C49F31E0A66A7F030BEEE51282FC6428E0C7334E4AE33A) |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| 双屏态（M）(竖向) | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/NZtq_BakSHqA-4QxfLZ0_A/zh-cn_image_0000002718258346.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D49120BC85FFFDC8CEC6EAB85BC160BF25992083D8D1030A42765FAD29B272DB) |  |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| 三屏态（G）(横向） | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/aerQsDn5R2G7SowqT93H8A/zh-cn_image_0000002747938279.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD5D225CF5A62305EAA4106453B6DC9A310FF78A9E8DECE41892EDDC5E6221F0) |  |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| **Mate XT 2** | 单屏态（F）(竖向) | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/4fUL522gSgiyZKcHiJ_vQw/zh-cn_image_0000002747858199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD7D88077460C14FBD87D161E3D8DA7101FB6813AFD47C13F29ACC3C92C09651) |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| 单屏态（N）(竖向) | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/eSkEm5xNTsGtE7NjFCLavw/zh-cn_image_0000002718418278.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=776FA378EFD954253D426D88A4B42A3DAB1BE431E0C4C61461E74DAC5DC86565) |  |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| 双屏态（LM）(竖向) | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/flAfBHhAR0GpkeC9FH_yAQ/zh-cn_image_0000002718258348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B62A2BB0B978BC02D5FD6AC16D64018C4B90D1A3099284310618BA9B9128CE9) |  |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| 双屏态（RM）(竖向) | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/YpUDJ37hTWSFHjhBJyGNFQ/zh-cn_image_0000002747938281.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B97EE9EAFFC064091507D3B64ABAE301357FC1E25A0B5FDEA69EFFD9C9CE2532) |  |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |
| 三屏态（G）(横向） | 后置相机安装镜头角度 | 90度 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/uevaep8jTvmHHvCXyknQKw/zh-cn_image_0000002747858253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BAF5A6049D1BD60ED4E2B188902CAF2838CEFA55F9061C183FA1D868BA463A8) |  |
| 后置相机预览流旋转角度 | 90度 |  |  |  |
| 前置相机安装镜头角度 | 270度 |  |  |  |
| 前置相机预览流旋转角度 | 270度 |  |  |  |

相机预览流旋转角度=(镜头安装角度+屏幕旋转角度)%360，在设备状态改变后（如横竖屏旋转）需要重置相机预览流，更多相机硬件差异和开发详情可参考[相机硬件差异](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-camera)。

Mate XTs的双屏态（M态）及Mate XT 2的RM态下，前置相机功能可用，但由于设备开合角度和用户位置的限制，成像效果或使用体验可能不理想，因此不推荐在该状态下使用前置相机。

#### 设备折叠能力

三折叠屏拥有9种折叠状态，在不同折叠状态下展现出不同的特性；可将其理解为左右两块双折叠屏组合而成，左右两块折叠屏各自包含3种折叠状态（折叠态/展开态/半折态），整体即为3×3=9种折叠状态。

通过[display.getFoldStatus()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10)接口可获取折叠设备当前的折叠状态，返回结果可参考[FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldstatus10)。通过[display.getFoldDisplayMode()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetfolddisplaymode10)接口可获取折叠设备当前的屏幕显示模式，返回结果可参考[FoldDisplayMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#folddisplaymode10)。下表以Mate XTs产品为例，展示了三折叠的折叠状态和属性。

| [FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#foldstatus10) | [FoldDisplayMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#folddisplaymode10) | 效果图 |
| --- | --- | --- |
| FOLD_STATUS_EXPANDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/rC6mjeECTjC1quq6y3No6g/zh-cn_image_0000002585466708.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A140F12AD43E7EF55348EAAF62CFFC72040F944989E7D6A63E86DC7D8CC4BDF5) |
| FOLD_STATUS_FOLDED | FOLD_DISPLAY_MODE_MAIN | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/tqVhPkETT16F3uh1cQy9KA/zh-cn_image_0000002585626644.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FD8ED1F5F964C3C1CEEB2E242F78837B67D8067CB1260C77BD032C0B56F97F6) |
| FOLD_STATUS_HALF_FOLDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/LP4b-8ICSvW3DNe7hq7jPw/zh-cn_image_0000002615986359.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A43DC178D5F52803300727546C0A81C76E554BFF1996AD499A0F598661B9CCFC) |
| FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/arBs2W1MSXaAvxtTXSBC3w/zh-cn_image_0000002616066455.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7F178E2C046E27A3C7E660587DAA8471EDDB0D748DC3D0927CB40208C2680C5) |
| FOLD_STATUS_EXPANDED_WITH_SECOND_HALF_FOLDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/wE4BbPVnShSsGLFWY7FDsQ/zh-cn_image_0000002585466714.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=981B8FCB8C0E8EB8A22EC825CE9E39E708863A479FAD5F9AC9B1938170C04B6E) |
| FOLD_STATUS_FOLDED_WITH_SECOND_EXPANDED | FOLD_DISPLAY_MODE_MAIN | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/RwlP6QogS_iJS8IrewRxbw/zh-cn_image_0000002585626650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE6D1A4DAEE8C0F0D1B97B71718BA8D3CD7020B584E20541709878ACB607EC0A) |
| FOLD_STATUS_FOLDED_WITH_SECOND_HALF_FOLDED | FOLD_DISPLAY_MODE_MAIN | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/W7CWZoPQSRi44S753aWbhQ/zh-cn_image_0000002615986365.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6366AA2D05F8BD0999672087BD7C4993E1B0948DEDE891C3F3FB23439075046E) |
| FOLD_STATUS_HALF_FOLDED_WITH_SECOND_EXPANDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/79QCZMlVRk25GieXRmBJXQ/zh-cn_image_0000002616066461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1644E8DE5EE92ED45247B13F68DADC4531FF0FC4C529D0683759E9A3BD4D85CF) |
| FOLD_STATUS_HALF_FOLDED_WITH_SECOND_HALF_FOLDED | FOLD_DISPLAY_MODE_FULL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/kNnakoE9Sje5W3KJJKQ3zQ/zh-cn_image_0000002585466720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F124D95115320DC7A57EB99C514AEB9AD2DB71F184FD51FDBFE9A08B31E7A976) |

- 布局适配应优先基于响应式断点，而非设备折叠状态。统一通过横纵向断点判断页面布局，确保在不同屏幕状态下实现一致的响应式表现。切勿直接以设备折叠状态作为布局判断依据，避免因设备差异导致显示异常（如Pura X的FOLD_STATUS_EXPANDED状态对应的是展开态，为直板机布局；而三折叠的FOLD_STATUS_EXPANDED状态对应的是双屏态，应为大方形屏布局）。
- 仅悬停态等特殊场景可针对性优化，此类场景可借助折叠状态实现专属布局设计，效果可参考典型悬停适配案例。

#### 创新与体验提升

#### 交互跟手

三折叠的双屏态和三屏态拥有更宽广的显示视野，信息承载量更大，用户可操作范围也更广。为进一步提升双屏态和三屏态下的使用体验，建议适配系统全新交互能力，通过接入智感握姿、跟手弹窗和跟手半模态等新特性，让用户操作更快捷、高效。

1. 智感握姿：系统提供感知用户当前握持手信息的能力，应用可依据获取的手部信息，自适应调整核心交互组件的显示位置，有效提升用户单手操作便捷性。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/cxxdTnJyQ0yhcu7HiPVHWg/zh-cn_image_0000002585626656.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EBA3CE13F31BF12E397D0709147A80D162B21A8944A37749EA3631D0FC39623)
  通过订阅握持手状态变化感知事件[motion.on('holdingHandChanged')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-awareness-motion#motiononholdinghandchanged-20)，获取到握持手信息后，更改组件的显示位置。
2. 跟手弹框：为了减少用户操作路径过长的情况，在双屏态和三屏态可通过跟手弹窗进行展示，弹出框的弹出位置离手更近，以便用户能够快速操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/c7vlskvgSsmcMPLhvTl6Lg/zh-cn_image_0000002615986371.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F7C2CCD791B0A584755F75F6FCA88016AA968D90879243A01AA7093236619E5)
  构建UI布局时，可通过条件表达式判断：当横向断点为sm时，使用普通居中弹框；否则，使用跟手弹框[PopoverDialog](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-dialog#popoverdialog14)，提升大屏设备的操作效率。
3. 跟手半模态：在单屏态，半模态窗口通常从屏幕底部弹出；在双屏态，建议窗口居中显示；而在三屏态，可以考虑跟手半模态窗口或者居中半模态窗口显示，具体根据业务需要选择。
  使用[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet)绑定半模态转场时，设置半模态属性preferType为[SheetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11枚举说明).POPUP。设置该属性后，窗口宽度小于600vp的设备将默认显示底部弹窗，其他设备则自动适配为跟手弹窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/K19ShtXjTzGFMNr3yeVf1Q/zh-cn_image_0000002616066471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB36DC1F62AF800186457F2B024B1EB67D9D48A5DE42959AF0C0958F87469A2B)

#### 悬停态适配

Mate XT系列在双屏态下可切换至悬停态。悬停态支持设备平稳放置于桌面，实现免手持体验，常用于视频通话、视频播放、拍照、听歌等不需要频繁交互的场景。这种状态下，应用需要对中间折痕区域进行避让，并对上下两个界面进行悬停态布局适配。悬停态的实现方案可参考[折叠屏悬停态](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-folded-hover)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/VMy-JGBtSDKOD4f3GGmTyQ/zh-cn_image_0000002585466742.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=727DEF9E37192F4D2B570CBB4BB5005A33DAA911D7DEAD6513F6A722463C5657)

由于硬件形态存在差异，Mate XT 2不支持悬停态。

#### 开合适配

开合连续指应用在屏幕形态与窗口状态切换时，保持页面内容连贯，延续任务进度与运行状态。支持用户快速接续切换前的操作，打造流畅的切换体验。例如三折叠设备在单屏态、双屏态和三屏态之间切换时，应用页面内容保持不变、状态无缝接续，保障使用体验不受影响。具体实现方案，可参考[开合连续](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135)章节。

#### 悬浮组件

三折叠设备具备单屏、双屏、三屏三种形态，借助[HdsTabs (底部页签)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)组件的[barFloatingStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle)属性实现悬浮导航栏，可适配各类形态切换场景，充分释放屏幕可视区域；通过悬浮材质参数[SystemMaterialParams](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#systemmaterialparams)配置透明磨砂材质效果，提升界面通透感，适配沉浸式浏览体验。搭配[HdsTabsMiniBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs#hdstabsminibar)可扩展迷你标签栏，拓展多维度快捷入口，适配双屏态和三屏态的分区操作，同时保障单屏、双屏、三屏形态下交互逻辑统一，降低用户切换成本，有效提升操作效率与使用体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/v7q1YTooTmSBSbMATjhdTA/zh-cn_image_0000002585626678.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7159E519A3050A6B5E9007A4F34B481DC129B9FF05074D4393E4BDF4C640CBBC)

#### 视频自适应沉浸

三折叠设备具备单屏、双屏、三屏三种形态，为避免视频播放画面在形态切换时出现拉伸、裁剪、显示比例错乱等问题，可采用自适应沉浸全屏播放方案，精简界面元素、减少视觉干扰，让用户聚焦视频画面，充分利用大屏开阔视野，有效提升观看体验。具体实现方案，可参考[视频适配不同尺寸屏幕](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section1452572513130)章节。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/hM3uIKZYTIqHZhWcQN0chw/zh-cn_image_0000002615986397.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D58B8FB11989E1F956CB0C322C1625966AFA73E317C066AE3D30CD213BAEEF75)

#### 手写笔适配

三折叠的交互方式主要为触控屏，常见的操作有点击、双击、长按、拖拽等，应用可根据这些操作进行功能适配，详情可参考[多设备交互](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction)。

Mate XTs及Mate XT 2产品搭载手写笔，支持无感连接与低延迟传输，开盒即用，适用于全局批注、提笔速记及按键遥控等功能场景，实现流畅自然的书写与交互体验。系统提供的[Pen Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pen-introduction)能力，可助力开发者灵活接入手写套件、全局取色、一笔成形等接口，提升书写交互的扩展性与创作效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/SQ8wwAgkRqO3mfiD5n0Dxw/zh-cn_image_0000002616066493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=160C2C2EB7F2EF42A797003C248EA0384E133724AD395C322C64D7BA332D9839)

#### 键鼠适配

除触控屏交互外，三折叠还支持外接键鼠进行交互。以Mate XTs产品为例，键鼠交互事件的适配应包含：

- 鼠标悬浮效果：三折叠设备中，应用内可交互UI组件建议适配鼠标悬浮效果。开发方案请参考交互归一进行适配。
- 键盘快捷键：应用需支持常用快捷键响应，提升用户操作效率。开发方案请参考交互归一进行适配。

外接键盘时，系统默认提供ESC按键事件，若应用未监听ESC事件，则返回上一页。onKeyEvent事件是默认冒泡的，在其回调方法中，若按键事件已完成处理，建议返回true完成事件消费，避免事件继续向上冒泡，造成上层节点重复响应，导致按键事件被触发多次。

#### 焦点导航

三折叠设备接入键盘与应用程序进行间接交互时，建议将页面中可操作元素设置为可获焦状态，并配置获焦视觉效果，清晰指示当前焦点位置，以保证交互体验。开发方案请参考[焦点事件](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction#section168661941154220)。

通常情况下，三折叠设备以触控交互为主，可通过[交互归一](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-interaction#section088812013815)完成基础适配；当外接键鼠时，可额外适配鼠标悬浮效果、键盘快捷键及焦点导航，完善多输入方式的操作体验。

#### 全景多窗

[全景多窗](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-window-intro#全景多窗)旨在帮助用户高效处理多个任务。通过全景多窗，用户可以突破物理屏幕局限，在同一屏幕内并行运行多款应用，实现应用间快捷切换，提升操作效率。以Mate XTs产品为例，该产品三屏态横屏状态下拥有更大的显示视野，具备更强的信息展示与内容承载能力。可依托全景多窗能力，充分利用大屏空间优势，最高支持三个窗口同屏并行运行，助力用户一边浏览资讯、一边编辑内容、一边沟通办公，多任务同步处理、互不冲突，实现办公、娱乐、日常操作一站式协同。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/WpIPQQPsSPGUOOSazWz9aw/zh-cn_image_0000002585466754.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=99B110794E7B12CDB24C1F101EA965F3C53E7BCB2621204BDF969B70ABECF1C3)

#### 设备常见适配问题

#### 截断/留白

**平板布局正常，但是三折叠G态布局异常**

问题描述：应用页面在平板上显示正常，但在三折叠G态下出现图片过大、字体偏大、画面拉伸/压缩、界面留白等布局异常。

可能原因：开发者使用“deviceType === tablet”作为lg断点布局的判断条件，仅适配了平板设备，导致三折叠三屏态无法匹配正确布局，出现显示异常。

解决方案：UX布局应依据窗口尺寸与窗口形状判断，而非物理设备类型。同一套UX布局需在不同设备的相同尺寸窗口下保持一致：三折叠三屏态与平板布局保持一致，双屏态与双折叠展开态布局保持一致，单屏态与直板机布局保持一致。建议使用断点方案替代设备形态接口，实现统一的UX布局判断逻辑，详细说明可参考[断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301)。

三折叠不同折叠状态下展示的页面布局，统一使用一多横向断点进行判断。下列方式不推荐作为判断UX布局的条件：

1. deviceInfo.deviceType：通过设备类型区分UX布局，会导致同一种UX布局无法实现一次开发、多设备适配。
2. display.isFoldable、display.getFoldStatus、display.getFoldDisplayMode等折叠状态接口：该类接口无法区分双折叠、小折叠、阔折叠与三折叠设备，扩展性较差。多数折叠屏开合过程中出现的布局异常，均是直接以折叠状态、折叠显示模式作为布局判断条件所致；不同折叠屏即便处于同一折叠状态，屏幕实际属性差异较大，若共用一套布局易引发显示问题。

**展开态应用启动页面未铺满屏幕，出现异常布局**

问题描述：在折叠屏展开态启动应用时，应用的启动页面未铺满整个屏幕，出现白屏区域或者启动页被截断。

可能原因：应用未配置增强启动页。

解决方案：应用需要[配置增强启动页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/launch-page-config#配置增强启动页)，配置后启动页面中的背景、图片和图标等资源能根据窗口大小自适应填充，保证启动页面在不同设备形态上正常显示，配置中各标签的说明可参考[startWindow标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#startwindow标签)。

#### 异常旋转

**三折叠G态仅支持竖屏，无法旋转**

问题描述：三折叠设备在G态下，页面仅支持竖屏展示，无法旋转。

可能原因：开发者通过判断双折叠设备的折叠状态为FoldStatus.FOLD_STATUS_EXPANDED（展开态）时开启旋转支持，其余状态默认竖屏；但三折叠G态对应的折叠状态为FoldStatus.FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED，与双折叠判定逻辑不匹配，因此无法触发旋转，仅能竖屏显示。

解决方案：应用可使用[跟随桌面的旋转策略](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-direction#section3434202623320)，通过修改module.json5配置文件中的orientation属性为FOLLOW_DESKTOP解决该问题。

**折叠开合过程导致屏幕显示方向变化**

问题描述：三折叠设备在默认使用、未主动旋转屏幕的情况下，进行折叠开合操作时，屏幕显示方向会自动发生改变。

可能原因：三折叠设备在不同折叠形态下，即便屏幕旋转角度一致，系统对显示方向的定义也存在差异。

解决方案：开发时需留意三折叠不同折叠状态下默认显示方向的差异，避免因方向判断错误，而引发页面布局或功能异常。

| **三折叠屏幕折叠状态** | 单屏态(F态) | 双屏态(M态) | 三屏态(G态) |
| --- | --- | --- | --- |
| **效果图(充电口朝下)** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/QHBfxzi2SQiz2N5qpX0HUA/zh-cn_image_0000002585626692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F5F4A7042031F35617586759B8A3C10B513B8DA263788B20022022A02D91AA6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/rWJtZzs2RQqmDaEFAeNL6g/zh-cn_image_0000002615986407.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=744F631DFA0C303D27686DD5208AF95B577ED98FF190A8183FA47B80AB884D6F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/d2kOawLrSySfPSgxWpDBhQ/zh-cn_image_0000002616066501.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2679C8573994FFDFAF68324E21F8D2993DB87ADF68345056267F7DFE3F2A25C2) |
| **屏幕旋转角度([Display](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#display).rotation)** | 0 | 0 | 0 |
| **屏幕显示方向([Orientation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#orientation10))** | PORTRAIT竖屏 | PORTRAIT竖屏 | LANDSCAPE_INVERTED反向横屏 |
