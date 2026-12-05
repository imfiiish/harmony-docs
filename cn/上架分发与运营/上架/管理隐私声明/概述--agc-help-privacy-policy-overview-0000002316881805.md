---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-privacy-policy-overview-0000002316881805
fileName: agc-help-privacy-policy-overview-0000002316881805
lang: cn
section: "上架分发与运营 > 上架 > 管理隐私声明"
updated: "2026-10-09 13:45:46"
---
# 概述

发布应用/元服务时，您需要提供隐私政策，以便用户了解应用的数据收集和使用情况。

- HarmonyOS应用：支持选择自定义隐私政策，或者使用隐私声明托管服务生成隐私声明。
  - 如果已经有专门描述隐私政策和用户隐私权利的网站：在发布时，可以直接填写网址，无需参考本章节进行隐私声明托管。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/eRnPkQpjT2GwlTSdKZdmHA/zh-cn_image_0000002757067303.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FC7BF00C4BC16C91339E81084F2A20ED83764431DC137514403C2B3AAF3934B)
  - 如果没有：当应用发布地区包含中国大陆区域，且分发设备为手机、平板或PC/2in1时，可以使用HarmonyOS 开发者中心的隐私声明托管服务，基于标准化模板生成自己的隐私声明。在发布时，选择创建的内容即可。具体请参见配置隐私政策（HarmonyOS应用）和配置用户协议。“用户协议”非必须配置项，您可以根据实际情况进行选择是否配置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/uXzY8uwVT0-wopwFLHTXcg/zh-cn_image_0000002727667600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E094DD0B4627BCB8CDB9704B5CD3F05C3F081DB5A759E12DC953A20ED9E8C6B)
- 元服务：必须使用HarmonyOS 开发者中心的隐私声明托管服务，基于标准化模板生成自己的隐私声明。在发布时，选择创建的内容即可。具体请参见配置隐私政策（元服务）和配置用户协议。“用户协议”非必须配置项，您可以根据实际情况进行选择是否配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/jJ8FK5MxRZq3n9H5mP6dJg/zh-cn_image_0000002748530095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2C0568FB69FD3D46D2B5512B656172B216A90C76470CCC35751B15A5C75C427)
  若账号下的部分元服务无需使用隐私托管服务，请联系华为申请。在收到申请后，华为将在1-3个工作日内安排对接人员。申请方法如下：
  - 申请邮箱地址：agconnect@huawei.com。
  - 邮件标题：[托管隐私声明禁用清单]-[应用类型]-[应用名称]-[应用包名]-[应用ID]-[Developer ID]，应用包名等查询方法可参见查看应用信息。
  - 邮件正文：请说明申请原因。

如果在应用/元服务中使用了隐私托管服务，则首次打开应用/元服务，会默认显示标准化隐私弹窗，您可以在应用/元服务中集成AppGallery Kit的[隐私管理服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-privacy)实现查询隐私链接、查询隐私签署状态、停止隐私协议和拉起标准化隐私弹窗等功能。

- 请在应用/元服务上架前，使用debug模式模拟接入隐私管理服务，验证隐私弹窗效果。
- 请在应用/元服务启动时，主动监听隐私弹框签署结果公共事件或查询隐私签署状态，确保用户同意隐私声明之后，再执行业务代码，如申请设备权限。
- 请勿在应用/元服务中自行实现弹窗展示隐私声明，否则会因为重复弹窗问题导致上架审核被驳回。

| 应用隐私弹窗 | 元服务隐私弹窗 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/B0lv3muNQVCtXXwMgKB0eQ/zh-cn_image_0000002719090186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=5870C5BF9079ED2D4C2A85519A5770AB1CC8AF94F981A85D3AE63E5713A45C7B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/9NSxhpljSa21SUc5vX9XLA/zh-cn_image_0000002719090188.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A227B3DF4F38D959E515CD617EBBD92C054A5FF1CE0DDA3FD0E621420F8DEAE) |

当您使用隐私托管服务完成隐私声明配置后，您可以在应用/元服务中集成AppGallery Kit的[隐私管理服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-privacy)实现查询隐私链接、查询隐私签署状态、停止隐私协议和拉起标准化隐私弹窗等功能。
