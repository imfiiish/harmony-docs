---
title: "配置应用隐私说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-minigame-privacy-desc-0000002515400290
fileName: agc-help-release-minigame-privacy-desc-0000002515400290
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布小游戏"
updated: "2026-10-09 13:45:35"
---
# 配置应用隐私说明

如果检测到您的应用中涉及获取敏感隐私权限或者使用受限开放权限，您需要填写“应用隐私说明”。

如果您软件包中声明使用了受限开放权限，请确保您创建的发布Profile也申请了对应权限，否则您的游戏审核时将会被驳回。申请不一致，请重新[申请发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-profile-0000002248341090)，签名打包后重新[上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-minigame-upload-pkg-0000002458362097)。

1. 登录HarmonyOS 开发者中心，进入应用管理页面，点击左上角选择待上架的小游戏。
2. 左侧导航栏选择“元服务上架 > 版本信息”下待发布的版本。
3. 进入右侧页面的“应用隐私说明”区域，根据检测结果填写相关内容。
  - 涉及获取敏感隐私权限：需要为每个权限项说明权限使用理由，无需上传使用场景视频。
    权限使用理由请参考软件包中module.json5文件的[reason字段填写规范](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions#权限使用理由的文案内容规范)填写，如果系统已自动填充了reason中的内容，则无需再次填写。
  - 涉及获取受限开放权限：需要为每个权限项说明权限使用理由，并上传使用场景视频。
    - 使用场景视频：支持.mov,.mp4,.MOV,.MP4格式（编码格式为h.264），大小不超过500MB。
    - 权限使用理由：参考软件包中module.json5文件的reason字段填写规范填写，如果系统已自动填充了reason中的内容，则无需再次填写。权限使用理由不超过500个字符。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/SiiwSJ_fQKy66nLjUVN-4A/zh-cn_image_0000002748609121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B6FEA3D2C3F3FD65726C08B2BEEEAA8C8214B4B1A658F52B99D2C5A933C574E)
