---
title: "管理体检报告"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-history-reports
fileName: ide-app-analyzer-history-reports
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检"
updated: "2026-11-28 01:34:01"
---
# 管理体检报告

AppAnalyzer支持查看、导出、导入体检报告，具体如下。

#### 查看报告

#### DevEco Studio 6.0.1 Beta1及以上版本

1. 在DevEco Studio中，点击菜单栏Tools > AppAnalyzer，弹出AppAnalyzer页面。
2. 点击底部History按钮，可查看体检报告卡片，点击卡片可跳转至详细的体检报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/vVx7XVfJQ3-sx9jTt9xkAg/zh-cn_image_0000002793023294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6319AD305F3A330E12E4EC1B89E5753AB9047556EF3D1A08600FD635A3B4326)

#### DevEco Studio 6.0.1 Beta1以下版本

1. 在DevEco Studio中，点击菜单栏Tools > AppAnalyzer，弹出AppAnalyzer页面。
2. 点击底部历史记录按钮，可查看最近15次的体检报告记录，点击时间戳可跳转至详细的体检报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/b2J7PAQlQcq8zdV4g2a2Hw/zh-cn_image_0000002792863324.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD3FE1776EE204B75BACAC8AD86EF513343318F27814479B814B8A68724B6F2E)

#### 导出报告

从DevEco Studio 6.1.0 Release版本开始，AppAnalyzer支持导出体检报告，以实现报告的共享。使用该功能，需要满足以下条件。

- 支持导出场景化体检、规则体检、上架前体检这三种体检方式的报告。
- 历史版本生成的体检报告不支持导出，仅DevEco Studio 6.1.0 Release及以上版本生成的体检报告才支持导出。

操作步骤如下：

1. 点击AppAnalyzer底部的History按钮，选择符合条件的报告卡片进入报告页面，点击右上角的Export按钮，选择需要保存的路径，点击OK后，等待报告导出。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/11ar73bGRN6-ZqUA4Uhs4w/zh-cn_image_0000002821743235.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9C6B7A678BF06E37D942EA2BC0EE9C2F55B7E522D96F0B2DA7186B93F7B0615)
2. 报告导出成功后，在DevEco Studio右下角会弹框提示，点击View the report可打开报告保存的路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/RaLppmKYS0WPJYJmS1_8BQ/zh-cn_image_0000002792863328.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2C8ED10753767BCDB83CAC34DE845722B6AC5E9EF43A8B525E7BE27090B3701)

#### 导入报告

从DevEco Studio 6.1.0 Release版本开始，如需查看他人的体检报告，可使用导入报告功能，需要满足以下条件。

- 支持导入场景化体检、规则体检、上架前体检这三种体检方式的报告。如需导入DevEco Testing的报告，请查看导入DevEco Testing的检测报告进行诊断。
- 导入报告使用的DevEco Studio版本，要求不低于导出报告时使用的版本，仅校验版本号前两位，例如6.1.x.x导出的报告，可以在6.1.x.x及以上版本中导入。

操作步骤如下：

1. 点击AppAnalyzer底部的History按钮，点击右上角的Import > Analyzer Report，根据界面提示，确保即将导入的报告满足相关要求。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/vhoHZesrSg-uCMfiLwyrUg/zh-cn_image_0000002821743231.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CCEF73B9E5E9C6B8CCDB880FFA0CFC12C8FF8131A4126ABEC35EDA86E4BD652)
2. 选择本地的体检报告zip文件，点击OK后，等待报告导入。导入成功后，AppAnalyzer会自动打开报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/lFi-5z7bT2KDDVLVut7Q_w/zh-cn_image_0000002792863326.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=35880929F7B24F3DC6615C57BEFB9B7C9CD921409400E86F4A145641C5FF50BF)
