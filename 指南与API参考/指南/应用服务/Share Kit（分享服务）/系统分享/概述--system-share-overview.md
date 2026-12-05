---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/system-share-overview
fileName: system-share-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Share Kit（分享服务） > 系统分享"
updated: "2026-11-30 07:07:17"
---
# 概述

#### 场景介绍

在手机设备中，分享框通过模态弹窗方式被拉起，效果如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/Mldq28NsRi6zbn0BLI1s4w/zh-cn_image_0000002826632885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B39BC7360FB332EF74EC1A6B1B2A5E3B78DBAD334EFEB6F2A273146B2A288A4)

在2in1设备上分享框通过Popup形式展示，效果如图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/F_mYyWatQrK-7J5x8e1IUQ/zh-cn_image_0000002826512943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=71A4DA84338E3FFF3645F9CC6A0D181A2DD9FD278121792038EFC34C99A92F95)

1. 宿主应用可以分享一段文本、一个文件或一条备忘录到其他应用。
2. 宿主应用可以分享多个内容，如文本、图片等到其他应用。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/1Jb8dBFITkSPzOzo3TkOWw/zh-cn_image_0000002798152948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDC5801F483C62D88D77EAA846845D3803892EF8AEB0941BE037A547C077E47E)

流程说明：

1. 宿主应用构造分享数据、构造ShareController以及注册分享面板状态监听（可选）。
2. 宿主应用拉起系统分享面板。
3. 用户可选择目标设备或者应用。
4. 目标应用处理分享数据，并关闭系统分享面板。

#### 设计规范

宿主应用接入系统分享时，根据不同的内容类型，应选择恰当的分享方式。详细参见：[系统分享设计指南](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/share-0000001957076313)。
