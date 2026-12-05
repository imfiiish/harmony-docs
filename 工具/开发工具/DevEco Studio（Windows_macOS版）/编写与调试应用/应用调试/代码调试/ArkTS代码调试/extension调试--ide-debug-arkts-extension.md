---
title: "extension调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-extension
fileName: ide-debug-arkts-extension
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:23"
---
# extension调试

开发者可通过两种方式对[Extension Ability](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)生命周期函数进行调试。

- 应用安装到设备上后，通过等待调试方式进行调试。
- 修改运行调试配置项，指定当前运行或调试的Ability为Extension Ability。

#### 等待调试方式

1. 参考[等待调试](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process)对当前调试工程进行调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/zpDMJr1hR0qLmex0NBvTVg/zh-cn_image_0000002821743603.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B942C9CCDB4041CD4BF1AFB52F28CC23931E598DE177A156A80E4F3F3DAAFC25)
2. 在Extension Ability生命周期内设置断点。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/_xu9tRsFSam64dj-zEwg_w/zh-cn_image_0000002792863698.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1CE4BB476076554486A8D6915D2EC8937B386BBE50B63A9B29806E89AB23D81)
3. 等待Extension Ability生命周期函数代码调用从而命中断点。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/jJxVkC3GRnSiYP6sstGsEw/zh-cn_image_0000002792863696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FBEBDBB121D10DE8686F9723D3454386EB860DD4CE0863B64F6F3FD34693F7B)

#### 修改运行配置方式

1. 在运行调试窗口，运行配置项**Launch Options**选择**Specified Ability**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/qvo8T-x9Ta-8lbh_eI3pxg/zh-cn_image_0000002821743609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2745076F9B3CBE86B2307D89087BC53666625B3A756A69456DD092FCB9B1D2F7)
2. 选择需要进行调试的Extension Ability。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/hFTMJj3qRWe90Cp-zuCQ0Q/zh-cn_image_0000002821743607.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF426CBACD7F1255A175C8D900800BFA754F0649535809249FA17491DFDE9FAF)
3. 点击**OK**保存配置后，点击调试按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/5Z4XmmWPSq6VG17Y1hfyVQ/zh-cn_image_0000002792863706.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C452F53B6DA38957BC227DE3600CA56AAD65CEF3B6547AD1D2C57F4758C380B)，启动调试即可命中 Extension Ability 中的生命周期函数断点。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/PAI0BBi8SZ6_meU6L2MaHw/zh-cn_image_0000002792863702.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F17CC1AD3FC7E80C80B628A2EDDBD1D40FC3C25CED0A96EEF8375C130A082881)
