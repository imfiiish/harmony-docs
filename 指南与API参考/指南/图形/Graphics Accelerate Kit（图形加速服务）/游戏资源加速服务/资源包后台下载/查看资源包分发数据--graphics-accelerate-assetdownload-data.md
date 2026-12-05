---
title: "查看资源包分发数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-assetdownload-data
fileName: graphics-accelerate-assetdownload-data
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > 游戏资源加速服务 > 资源包后台下载"
updated: "2026-11-30 07:05:19"
---
# 查看资源包分发数据

资源包下载任务正式发布后，开发者可以前往AppGallery Connect查看资源包分发情况。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，点击“分析”，在应用列表中选择对应的游戏。
2. 选择“分发分析 > 资源包后台下载分析”，在页面右侧切换“资源包版本”和“日期”为展示依据查看资源包下载数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/lKbRWhRrSR6sdFvbFV1kXg/zh-cn_image_0000002798152462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE58BDA679807CB56E8AC9744A104DEB982D564E50E932B4D4FCA5EBE6D798C2)
  | 参数 | 单位 | 说明 |
  | --- | --- | --- |
  | 累计下载设备数 | - | 触发下载的总设备数。 |
  | 累计下载成功设备数 | - | 下载成功的总设备数。 |
  | 累计前台下载流量大小 | MB | 处于前台阶段下载资源包的累计大小。 |
  | 累计后台下载流量大小 | MB | 处于后台阶段下载资源包的累计大小。 **说明**：下载一个资源包时，其前台下载的包大小+后台下载的包大小=资源包文件的大小。比如前台下载500MB，后台下载500MB，一个资源包文件总计为1000MB。 |
