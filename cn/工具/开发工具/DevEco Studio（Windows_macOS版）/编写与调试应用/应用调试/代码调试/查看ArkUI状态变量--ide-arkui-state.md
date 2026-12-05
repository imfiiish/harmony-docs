---
title: "查看ArkUI状态变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-state
fileName: ide-arkui-state
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试"
updated: "2026-11-28 01:34:01"
---
# 查看ArkUI状态变量

从DevEco Studio 6.0.2 Beta1版本开始，支持在调试时查看ArkUI状态变量的实时变化情况。

在调试窗口中，点击**Layout Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/qJD335HvRXyPxkEdMw18uw/zh-cn_image_0000002793022614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E98CA477470B3A5AA1CBC36877B6A87F315F0E5D6FE0813947F54F9EFFD9857)，勾选**ArkUI State**，打开ArkUI状态变量面板。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/i9sgdwiYSq-lK7GktegkEQ/zh-cn_image_0000002793022616.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=779DBEC0B91500A5B1307F2F0C2D01DA69BAF199AF571FE7D1946EEA7AE37155)

状态变量面板分为总览（Summary）和当前值（Current Value）两个子面板：

- 总览面板显示了当前应用运行时，状态变量更新的总体情况，包含了状态变量的名称、更新次数、装饰器类型、所属组件、所属类、当前值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/g8ONaLFtQte-uSITnL7BXQ/zh-cn_image_0000002821742559.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4191E5F906D4C9D766D606D2CA2502389E77E54461950421C6278865802A7ED)
- 当前值面板记录了状态变量实时变化的数据，包含了状态变量的更新时间、名称、所属组件、所属类、装饰器类型、当前值、影响的组件数量。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/KixPzsQESI-wyL_PZI8JIQ/zh-cn_image_0000002821822551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5969E5D32BE8E7F7AD60AACA6D252D472624ED14ADA48B51FD50FFEECB06D123)当点击右侧的箭头时，新弹出的面板将显示当前选中状态变量影响的组件列表，包含影响组件的组件名、组件ID、是否为自定义组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/zDsTbRjGSdSFEhGIKI1IKQ/zh-cn_image_0000002793022610.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=89B4F5CBF6355EC78C2FCE86B708AB17F3B747E66F2C1E9EE38CA089D432FE43)

- 打开状态变量面板后才会开始监听状态变量的更新，因此，无法查看面板打开前状态变量的更新情况。
- 同一次调试过程中，关闭状态变量面板不会清空之前的数据，当前值面板最多展示1000条数据，超过限制后，仅展示最新的1000条数据。
