---
title: "内容预约"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/appointment-content-0000002625212312
fileName: appointment-content-0000002625212312
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 应用推广引擎"
updated: "2026-11-27 02:18:06"
---
# 内容预约

#### 概述

您的应用在鸿蒙应用市场上发布之后，您可以通过内容预约服务，在活动上线前向用户推广您应用内的相关活动，高效触达目标用户，提高用户活跃度。

如果您的鸿蒙应用使用内容预约服务，首先需要在[开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home)上架应用，再在[应用推广引擎](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/resources/scheduledService/mgt)使用内容预约服务，以便在应用市场推广您应用内的活动。

内容预约审核通过后，应用市场将出现对应的内容预约卡片，用户可以通过点击卡片查看对应活动并体验您的应用，如果用户没有下载，将引导用户下载应用；如果用户已经安装应用，则可以在活动上线时进行提示并跳转至应用内对应页面。

#### **前提条件**

1. 您的鸿蒙应用已在鸿蒙应用市场发布上架。
2. 若未在开发者中心创建鸿蒙应用，请参考创建HarmonyOS应用，开始创建并提交应用上架。
3. 登录应用推广引擎时，使用有对应权限的账号。

#### **账号授权**

若您登录的是账号持有者账号，则无需授权。若您登录的是协作者账号，请根据以下步骤让持有者给您授权。

- 账号持有者账号登录应用推广引擎。
- 点击右上角-账号管理-新增按钮。若您的账号已被账号持有者授予过其他权限，请找到对应的华为账号，编辑权限即可。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/u4hYPSSMQdWZpcE5GUc8Jw/zh-cn_image_0000002658513729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=66F6486200ECA9DE0C643E68F8F2A16AFB98520679564B208454FA8D7A35CD71)
- 填写需增加协作者对应权限的账号id（手机号/邮箱），勾选内容推广，预约宣发权限，选择授权应用，并保存。

#### **内容预约操作指引**

进入内容预约页面创建任务，根据指引填写相关信息。

入口：[预约发布服务](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/resources/scheduledService/mgt)。

1. 进入内容预约服务页面：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/Ft0v06xdQ0aWJDQFPGgLMw/zh-cn_image_0000002628434348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BC75C69EC76A1B1CF60E6E42EDF1B30226FC7660E7334B2397CC8512830ABE9)
2. 点击“新增发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/nf4TunrhTQGpd2_7XdcoIQ/zh-cn_image_0000002658633673.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C2A3BEA59BD896E60249FCD7A0AD03F79C2E33DA1373458C6165F7D38C7E94C)
3. 选择内容预约。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/pyfuvpLiQ1KLZXMRaCbyTQ/zh-cn_image_0000002628274446.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=38936D4E513B392BC46123EFB6A721593F25B560326ED1142C1F2110D2BC3AD2)
4. 选择已上架应用创建任务，填写相关信息。
5. 提交项目，待审核通过后，即可根据上线时间开始投放。审核一般在7个工作日内完成，请根据投放计划提前预留时间。

#### **预约内容填写说明**

|  |  |
| --- | --- |
| 内容预约任务设置项 | 说明 |
| 应用名称 | 必填项，读取开发者在开发者中心已上架的鸿蒙应用。 |
| 任务名称 | 必填项，系统自动初始化名称，支持手动修改。 |
| 预计上线时间 | 必填项，内容活动上线时间，仅支持选择当前时间及以后的时间。 |
| 内容名称 | 必填项，内容的自定义名称，该名称不会在应用市场展示。 |
| 内容标题 | 必填项，内容在内容卡片及内容详情页展示的标题。 |
| 简短描述 | 必填项，内容在内容卡片及内容详情页展示的简短描述。 |
| 详细描述 | 必填项，内容在内容详情页展示的详细描述。 |
| 封面图片/封面视频 | 必填项，用于在内容卡片上展示。 图片支持上传PNG、JPEG、JPG格式文件，大小不超过 500 KB，尺寸 1920*1080像素（请确保宽高比16:9）。 视频为选填项，规格支持MP4、MOV格式，大小请在120s内300M以内，建议尺寸1920*1080。 说明： 输出样式： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/hwPKZPB_Q3e7KSoPftKRlg/zh-cn_image_0000002657355197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EBFAC82E3E990E60C756A460F9C4CA81BB05E1974E80A69EDC4DA1B72DD2721) 设计规范要求： 应用页/游戏页： ①黄色区域为素材的重心。 ②红色区域为标题和内容介绍放置区域，系统会自动生成蒙层+模糊效果。 ③蓝色区域会出现截断。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/eUTdEvKLT0aFc3aiuP9X0Q/zh-cn_image_0000002671495828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=96F238D9E7AC1180B78ED9E10D295956EB154E715F3D2509D1CE242C042772C4) 上线效果： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/fZj3nZxNRmqFg4eoOT9GUQ/zh-cn_image_0000002627155852.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F88A15445D3008E0C646F725930824E0E9DE62B432736D429CAA0D67A3FFE81) 应用详情页： ①黄色区域为素材的重心。 ②红黑色区域为标题和内容介绍放置区域，系统会自动生成蒙层+模糊效果。 ③蓝色区域为素材的辅助区域，左/右上角出现截断。 上线效果： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/2IB6kaKQR4y6TcwaW403ZA/zh-cn_image_0000002626995942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C527F09DE7D3325308F65BA6B098FA33423D8400AEF7CA0996B8168E680A7C2) |
| 详情页图片/详情页视频 | 必填项，用于在内容详情页上展示。 图片支持上传PNG、JPEG、JPG格式文件，大小不超过 500 KB，尺寸1080*1920像素（请确保宽高比9:16）。 视频为选填项，规格支持MP4、MOV格式，大小请在120s内300M以内，建议尺寸1080*1920 说明： 输出样式： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/bpIO9QbEQyuxaLCDQvx0wA/zh-cn_image_0000002657355199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=924D27C155E1945451420FEC4795A20B7C0FEA8CFEB8CACD1DE8A51C9033BA98) 设计规范要求： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/zjHY0b7cQZCJVzTYEfRIfQ/zh-cn_image_0000002657235251.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FC9239AFE58992A432EB74436181DDF9CC4145202FC922590221CD1E97FEDDF) ①蓝色区域为素材的辅助区域，会出现截断。 ②黄色区域为素材的重心。 ③红色区域作为底部区域一般会有标题或者应用列表，系统会自动生成蒙层+模糊效果，内容主体应避开该区域。 上线效果： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/CzVzRgn9R-e07Av3vkrgqQ/zh-cn_image_0000002627155854.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4A288E35FE0B4FEC22B678580B50421592B0EB1A29B48F20F5B3C75D4E8328A) |
| 内容deeplink | 必填项，跳转至应用内的对应内容界面。 |

#### **管理内容预约任务**

在预约发布服务管理台，可以对预约任务进行管理。

#### **修改内容预约任务**

在预约发布管理台处，找到想要修改的内容预约任务，点击"编辑"。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/5N5qzmYjRpS_8E0TD2yLJw/zh-cn_image_0000002754506787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=35CB7A47CAAD70BB76790B2DD3EC018314591D27FB3F09C9D2A3493D81F0ADB1)

#### **查看内容预约任务**

在内容预约管理台处，找到想要查看的内容预约任务，点击任务名称即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/tUvM1KmeQwWbPa-SQoUsDQ/zh-cn_image_0000002754467505.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A8F8CA426B7EBEC7D1714162588CAD58508A5E2908034924CD2C484335A578D)

#### **暂停内容预约任务**

在内容预约管理台处，找到想要暂停的预约发布任务，点击任务左侧按钮置灰即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/QOFLexTITXuuMGhMj4HExg/zh-cn_image_0000002657235253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=5374DE653B9AF11DC4F2CE6E33AB7D1FB802BA91BE3188FE18BD94B3C155B323)

#### **重启内容预约任务**

在内容预约管理台处，找到想要重启的预约发布任务，点击任务左侧按钮变蓝即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/apexCsDDQP232k_p_5GvJg/zh-cn_image_0000002627155856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=84D3F17F7A62D48FEFC234CFCA7CD1E5D6EE1BDD4FEAE5F5180FE53288EA4E1D)

#### **查看内容预约驳回原因**

在预约发布管理台处，找到被驳回的内容预约项目，最右侧操作栏有【查看报告】按钮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/Rl9_wm2YR4WcqI-TXh_3Jw/zh-cn_image_0000002724953240.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=48601ACF393BAB8840907EB197F803C1086E738C4F80D27D87BCB8E8B45DF8C5)

点击查看报告即可查看驳回原因。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/gR698v5HTia0gz2GTee1Mw/zh-cn_image_0000002754672989.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB5F4A15B8FBDB4991379AA4240FC23CEC3C8B51AC3128FCF33B377ED575B65F)

#### **删除预约发布任务**

在预约发布管理台处，找到想要删除的预约发布项目，点击“删除”即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/SZRHcl32TL6AhYl1HuPxYg/zh-cn_image_0000002626995948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E87B13AB41CF95B2EB88298A985F495B6734C8A12D70D2A9B9C96A6C8ECDF54)

#### **数据分析**

您可以在[数据分析](https://developer.huawei.com/consumer/cn/service/apcs/aggrowth/chassis/resources/scheduledService/analysis)页面，对已创建的预约发布任务进行数据分析和导出。当前支持应用、日期、任务维度的检索，查询预约量、展示量、取消预约量以及预约率的数据和趋势。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/Juz6fRftQJy1R5-fVHvMyA/zh-cn_image_0000002657355203.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=8645D85A96816480D4551A94A03E4982BBB32B2A8D51CDF897B6BFC9C2588BA4)

#### **FAQ**

**1.为什么创建内容预约任务时选不到我的应用****？**

开发者您好，一般有两种情况：1.您的应用在[开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home)状态异常，请确认应用是已经正常上架的状态。2.您登录应用推广引擎的开发者账号没有权限，请用主账号或有授权的账号创建内容预约任务。

**2.如何获取deeplink？**

开发者您好，可以参考[使用Deep Linking实现应用间跳转](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/deep-linking-startup)，构建deeplink。
