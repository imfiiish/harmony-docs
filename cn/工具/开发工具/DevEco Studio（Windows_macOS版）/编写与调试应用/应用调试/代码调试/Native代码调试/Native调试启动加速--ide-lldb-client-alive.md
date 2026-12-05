---
title: "Native调试启动加速"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-lldb-client-alive
fileName: ide-lldb-client-alive
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:34:26"
---
# Native调试启动加速

在大型工程中，Native调试的启动耗时较长。为提升开发调试效率，从26.0.0版本开始，新增Native调试启动加速功能。开启该功能后，首次调试完成时，调试服务器会保持活跃状态，后续再次启动调试时，可以大幅减少调试连接的耗时。

#### 使用约束

- 该配置是工程级配置，每个工程需要单独开启。
- 同一个工程中，同时创建多个Native调试会话，该加速功能只对第一个调试会话有效。

#### 操作步骤

在**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**） **> Build, Execution, Deployment > Debugger > C++ Debugger**中，勾选**Keep LLDB client alive**开启Native调试启动加速功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/6pCZLm7bT1KQNfE6pMNzMg/zh-cn_image_0000002793215788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6314F098CAE24CCE8AF389E6E7544DC6444AEF9D3CE475527C41417F7F4A5308)

也可以通过调试窗口控制台的超链接跳转到设置中开启。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/YagANhvLROG5mzZN9LUW8Q/zh-cn_image_0000002793023190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A93FE56B47E49015B165FF5CBAE76CDD337AF07978CE8CBFADA5A6387A481BEA)

开启开关并启动调试后，DevEco Studio底部会有调试服务器图标，调试过程中不能关闭服务器。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/w0GPiqvwQrGdvcsWdvbvdw/zh-cn_image_0000002793023192.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=942838D93062C0DBF91DCD4FD94FA3DD95D497D36044CB65811547A5DD204288)

同时，开启开关后会占用内存和磁盘空间，在不调试时，可手动释放资源。

- 释放内存：点击DevEco Studio底部的调试服务器图标，关闭调试服务器释放内存。
- 释放磁盘空间：点击File > Invalidate Caches，勾选Clear LLDB caches，点击Invalidate and Restart重启DevEco Studio以清理缓存数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/dHdZEV1vTCmvkYuboIH4OQ/zh-cn_image_0000002793023194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBCA2AAD9236A5065238E80CBE6986754ED2241516787F5BE9196C9C3B2D1E97)
