---
title: "创建模拟器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-create
fileName: ide-emulator-create
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 使用模拟器运行应用 > 管理模拟器"
updated: "2026-11-28 01:33:35"
---
# 创建模拟器

有网络环境可参考以下步骤创建模拟器，如果是无网络环境，请查看[离线部署模拟器](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-no-network)。

在macOS中，您可能在活动监视器中发现模拟器进程占用的内存超过设置的内存。实际上，活动监视器中的**Memory**并不代表模拟器进程实际使用的物理内存，更多详情请参考[本地模拟器启动与运行问题排查常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-running-faq-0003)。

#### 使用预置的模拟器

从DevEco Studio 6.1.0 Beta2版本开始，如果本地没有模拟器，DevEco Studio会预置模拟器，开发者无需创建即可快速使用。

该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

1. 选择预置模拟器：在设备选择框中，选择预置的模拟器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/y5e4mX5XTEKQSbfNvWfM7g/zh-cn_image_0000002821822081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=07F1ADDD141027BBE98079D336274CA4191D462D2D024B6AFD878A166EAE0BCA)
2. 下载镜像：首次使用时需要下载模拟器镜像，可通过以下任一方式完成。
  - 方式一：点击运行按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Tf26o0TGR163KWGULwrWpQ/zh-cn_image_0000002792862202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=47CF022089E25F629FF3B4E0B56A7462CC870F38ABC9DA7E261C550B3F83341A)，根据界面提示下载镜像。
  - 方式二：点击菜单栏Tools > Device Manager >![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/Z5WjG_WhQgmm9nDmMboS-A/zh-cn_image_0000002821742089.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A60C7972B7D5FFD3EC42A2432ADE16ED958FDC53F310088927DB0141C144573C)下载镜像。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/vMSgUZm9R6-RD2NncH-29g/zh-cn_image_0000002821742125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BBF7849384DBBE491EDBCA003F47E303D0E77CF8A7D6ECCD1C4061458D0E33C)
3. 运行使用：镜像下载完成后，点击运行按钮，即可一键完成启动模拟器、编译构建、推包运行操作。

#### 创建新的模拟器

创建模拟器时，如果无法选择模拟器支持的设备类型，请排查当前电脑环境或华为账号是否在模拟器支持的国家/地区内，或DevEco Studio是否升级到对应版本，模拟器支持的国家/地区、设备类型的起始版本号请参考[设备支持类型](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-devicetype)。

1. 点击菜单栏的**Tools > Device Manager**，点击右下角的**Edit**设置模拟器实例的存储路径**Local Emulator Location**，Mac默认存储在~/.Huawei/Emulator/deployed下，Windows默认存储在C:\Users\xxx\AppData\Local\Huawei\Emulator\deployed下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/xRTL4WlLRXanHJCzMUCy2g/zh-cn_image_0000002792862124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA1A6A7885A641E44999A80A7B378F32C38C931E8DFB7E43A3FD9B06E4407919)
2. 在**Local Emulator**页签中，单击右下角的**New Emulator**按钮，创建一个模拟器。
  在模拟器配置界面，可以选择一个默认的设备模板，首次使用时需点击设备右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/KIWxSb2nQza4ebL-S_6neg/zh-cn_image_0000002821742061.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FFE60CA372BC9C2F03D142AC7F96297BCE4CF380CC181FD4D4814A13B19DEB9)下载模拟器镜像，您也可以在该界面更新或删除不同设备的模拟器镜像。
  单击**Edit**可以设置镜像文件的存储路径。macOS默认存储在~/Library/Huawei/Sdk下，Windows默认存储在C:\Users\xxx\AppData\Local\Huawei\Sdk下。
  如果配置界面显示异常，例如设备列表为空等，可先关闭DevEco Studio，并进入~/Library/Huawei（Windows路径为C:\Users\xxx\AppData\Local\Huawei）目录，删除DevEcoStudiox.x文件夹（如DevEcoStudio6.0，具体文件夹名称和安装的DevEco Studio版本相关）以清理缓存。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/MkA5mmmzTiyUbA6J3f_Ofw/zh-cn_image_0000002793022168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0699668C34E4BE29223C51715E050049B63128939558876D5CF4A2A3E01926DA)
3. 单击**Next**，设置设备相关的参数。
  - Name：设置模拟器的名称。
  - Screen Profile：从DevEco Studio 6.0.0 Beta1版本开始，部分设备支持选择预置的机型配置或自定义屏幕配置，具体支持的设备请参考自定义屏幕配置。可点击下拉框选择预置的机型配置，也可点击Customize自定义配置，在自定义配置的情况下可以对屏幕尺寸、分辨率和DPI进行修改，取值范围参考界面提示。
    如果是Car设备，还支持新增或删除屏幕，关于多屏能力的介绍请参考[Car设备多屏能力](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-more-features#section5710121118389)。
    - Screen size：屏幕的对角线长度，单位为inch。
    - Resolution：分辨率，包括宽度和高度，单位为px。
    - DPI：像素密度，DPI 越高，UI组件占用的像素点越多，从而提供更精细的显示效果。
  - Boot options：模拟器启动方式。从DevEco Studio 6.1.0 Beta1版本开始支持。
    - Cold boot：冷启动，以开机启动的方式重新启动。
    - Quick boot：热启动，启动时加载上次关闭时保存的快照，启动后会恢复至上次关闭时的状态。
  - Memory：设置模拟器的内存。
  - Storage：设置模拟器的存储空间。
  确认所有参数后，点击**Finish**创建模拟器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/CKLIyz9QSdGYm1cbizXPLA/zh-cn_image_0000002821742101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AA71CB37265B6837931C1F8E6D27EA9B6AC849A295C9C24BCF7A3F30C0749CF)
4. 启动模拟器，有两种方式。
  - 从DevEco Studio 6.1.0 Beta2版本开始，创建后的模拟器会展示在设备列表中（最多10个），选择模拟器后，点击运行按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/WNPahk0BS8CfVDgUr4FjlQ/zh-cn_image_0000002792862214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=12739C2D9FA525E75F34E83AF496C3979646EBEB44C41C85F6B1C711F2B961D6)，即可一键完成启动模拟器、编译构建、推包运行操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/7Uq50beNQqSfxOGbfqJqgg/zh-cn_image_0000002821822069.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=61599E249FFA6FD9F4D75CBCB1F60DE6D583235BAD3E0D1AFFBB0B521DBF35D6)
  - 在设备管理器页面，单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/rB85xWjCTmeId9fhVAAlog/zh-cn_image_0000002792862092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=435F6A3E9AC97ED3149985769559C5C53A368E3C9DB1747A8A5D3F2F8F275982)启动模拟器。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/yIh6wDDZS-ixjeuaeXMaLA/zh-cn_image_0000002793022156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3372962DEA0CA81BB2D9697A3D7E89EE37B77C8D650048EB99447DE04D05148C)
5. 单击DevEco Studio的**Run > Run '模块名称'**或![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/k2uROlqBQ-mg-phSorfbQw/zh-cn_image_0000002821742015.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EF7F47A25CBA9E87B1B39A7FCC9C5849C961A1DC9E27515C32634E7496381E2)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/UvhNn_uqT_-lwIEK2-koTQ/zh-cn_image_0000002793022096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C8A75F053ADECA82FFA2F97140B807042501470559E754F62D81FA35AACA94D)
6. DevEco Studio会启动应用/元服务的编译构建与推包，完成后应用/元服务即可运行在模拟器上。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Ek1PP_cIRXC66esTOAKCfQ/zh-cn_image_0000002793022060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E5A6BE7E8AC82C35A98D4E7A254CE2A763FA05A10E0EAFD0E6D2C49C8A7D41F)
