---
title: "开发动态共享包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hsp
fileName: ide-hmos-hsp
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 开发环境搭建 > 工程创建 > 模块管理 > 开发发布与管理共享包"
updated: "2026-11-28 01:36:12"
---
# 开发动态共享包

鸿蒙电脑DevEco Studio支持开发动态共享包[HSP（Harmony Shared Package）](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)。在应用/元服务开发过程中部分功能按需动态下载，或开发元服务场景时需要分包加载，可使用HSP实现相应功能。当有多个安装包需要资源共享时，也可利用HSP减少公共资源和代码重复打包。

HSP只支持在应用内共享，不支持跨应用共享。

HSP及其使用方都必须使用[模块化编译](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-esmodule-compile)模式。

#### 创建HSP模块

1. 点击菜单栏选择新建 > 模块，在工程中添加模块。
2. 模板类型选择Shared Library。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/qeqd2FwoTo-q9ieBW3YNRw/zh-cn_image_0000002820685367.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B862757AB89ED1437E7A3BA1A83C201DDC271F92D2AE2074FFB3B3F930CAF04F)
3. 在模块信息界面中，设置新添加的模块信息，设置完成后，单击确认完成创建。
  - 模块名：新增模块的名称，如设置为sharedlibrary。
  - 设备类型：支持的设备类型。
  - Enable Native：是否创建一个用于调用C++代码的模块，勾选表示创建，未勾选表示不创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/e-1t7jMURemULLPwjI5Kzw/zh-cn_image_0000002792005658.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=52ABD0B02421128A37FC22D9541595D102076555CA34648321402DEBCBE9BE60)
  创建完成后，会在工程目录中生成库模块及相关文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/8W2feDYdTD-siroRCyI59g/zh-cn_image_0000002792000870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A280990684208D95318CECB6A12DC9AC6C88F8EEE08F176A6CCD05644F4DC39)

#### 编译HSP模块

如果HSP未开启[混淆](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-build-obfuscation)，则后续HSP被集成使用时，将不会再对HSP包进行混淆。

参考[应用内HSP开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)开发完库模块后，选中模块名，然后通过鼠标右键点击**构建****模块**，进行编译构建，生成HSP。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/bKNeIIqBT7ub0M99tZCPNw/zh-cn_image_0000002820680837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=50B7E4112673EB82F66445866B29DB2D211BFBDA4D51186B57B88D67F164AC81)

打包HSP时，会同时默认打包出HAR，在模块下build目录下可以看到*.har和*.hsp。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/NVTOKR9rQ_mN0N2MXjoJXg/zh-cn_image_0000002820720845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B33C4808B85028C2A0588CCE38B91C82983362603CEC7406A88B87B5DEC9B6C)
