---
title: "attach启动调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-attach-arkts-debug
fileName: ide-hmos-attach-arkts-debug
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:36:12"
---
# attach启动调试

开发者也可以通过将调试程序附加到已运行的应用进行调试。

附加调试和调试的区别在于，附加调试可以先运行应用/元服务，然后再启动调试，或者直接启动设备上已安装的应用/元服务进行调试；而调试是直接运行应用/元服务后立即启动调试。

#### 前提条件

当前设备上被附加调试的应用代码和本地代码一致，且已提前进行构建生成必要的sourceMap文件。

#### 使用约束

附加调试不支持的场景：

- 本地无源码。
- 应用包名不匹配，将出现提示“所选进程与当前项目的包名不匹配！”，但不阻塞调试过程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/AFoMHHxbTPap7w7nCkDJKg/zh-cn_image_0000002792001174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=858A051F90AEB38F157AA244C0C8A5604A5628504CFEFF18C91709620A6FDF72)

#### 操作步骤

1. 在工具栏中，选择调试的设备，并单击附加调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/J9ul2QYHSwK5ZrJJ1gAYcg/zh-cn_image_0000002791841202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFB7D12C848A11170923BC43BD6F8E7BEF53DAB1AA1FDC1E6BA1CB65D78F3FED)
2. 选择要调试的应用进程，若应用包名与当前工程不一致，则需勾选显示所有进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/VJ3nVoqwRGuhN01UoKZYRA/zh-cn_image_0000002791841204.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FFFE52FC0D38508B7BC665F9EDE3FE10211A05B7AF93A0D40611CEDAD0215A6)
3. 选择需要使用的调试配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/sis345zrSPyxxzB5cOtEwg/zh-cn_image_0000002792001176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AEEF0E3F5E0860B1A054516E040B2A63110CF12FD3DB6F94478B8173682C009)
4. 选择好调试配置进行附加调试后，调试类型不可改变，只可在运行/调试配置界面修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/iuPtMzRzQ1uGSFIdClhsZg/zh-cn_image_0000002820721143.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=146E660078A77D251D1337ABC685EC8F896D97096130E6C369ABA51C3B357C26)
5. 点击确定开始附加调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/8msrdi4CSrSO5wpNoT12wQ/zh-cn_image_0000002820681139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F85219394A8991320E4D594BAA4CE4368C4F8CFB06A53C99168D632929D14534)
