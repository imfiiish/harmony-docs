---
title: "录屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-screen-recording
fileName: ide-screen-recording
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:33:32"
---
# 录屏

在应用开发过程中，可以使用录屏功能录制应用的运行状态，并通过录屏文件向他人展示正在开发的应用的各种功能效果。

#### 使用约束

- 如果设置了锁屏密码，录屏开始前请解锁设备屏幕，并且录屏时需要保持设备的屏幕解锁状态，锁屏会导致录屏应用无法正常拉起或退出。
- 穿戴设备、模拟器不支持录屏。

#### 通过DevEco Studio录屏

1. 连接真机设备，并在其中运行应用。
2. 在DevEco Studio底部切换到**Log**页签。
3. 点击左侧工具栏中![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/UvvfBc1JQxyLOHeg0FBmkQ/zh-cn_image_0000002821743803.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=747A27C16DDF3CD59D10E4F098BA35BC34EADE814E66DFE05EB1BC9611FA119A)，即可开始录屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/aVWQKJjvRrCTXauVuSsPOg/zh-cn_image_0000002793023860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EFA403877582C0A4E3551BFFA773453DF522CF094238EA1BEC2C5A8C14D769A)
4. 录屏时，需要先选择录屏文件的保存路径，开发者可使用默认路径或[设置自定义路径](#section89111791511)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/xF4e3gr_Q_CFoZhXheKYkA/zh-cn_image_0000002821823811.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CA690A451D0C81B8923D1669A4F4EDC9E9193C27E241C5ED96A3B6757E1C5B8)
5. 路径选择完毕后，点击**Start Recording**开始录屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/3XVMqyNkSs2dBIyoBAKWjw/zh-cn_image_0000002821823813.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F2E7A147CA693E069FA26AD119050DD27C73AA55F30A029100A82517A0CC08A)
6. 录制完操作流程之后，点击**Stop Recording**结束录屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/Ae33kswtRbaLNsNxUaQE6w/zh-cn_image_0000002821743807.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=51C000C6C1C556A9B1F2DA39D3C125848C47D6928E3E4CA44BC5F32A4F828CAB)
7. 结束录屏后，录屏文件将会保存到之前选择的路径下，可以选择调用系统播放器播放视频文件或打开文件所在的文件夹。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/QbN_L_AvSIuse865lxfK1w/zh-cn_image_0000002792863900.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2134659574D74FE391E837054865275FB25266B07155D1BEC90B041D00D31F35)

#### 设置录屏自定义路径

1. 点击DevEco Studio底部**Log**页签，选择**HiLog >****Settings****>****Record Screen**选项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/lfmPbl3ORqG8KJq6MruDrQ/zh-cn_image_0000002793023866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E09603B5552D6D1B56FB772A9B167BB7E16FF2C71B189823F439CAEA1CBC0A4)
2. 在弹出的界面选择自定义路径，当设置好路径并勾选“Use the selected path and auto-generated file name as defaults and don't ask again”选项后，录屏时将自动使用此时设置的路径以及以录屏时的时间戳构造的文件名作为录屏文件的保存地址及文件名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/cqwNReqLSNCbiLHeME9PMw/zh-cn_image_0000002821823817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FE0209833BF3D2C3C2384488AAD587DD82CC72B8A5ECCB4DB1C4C321A834F8D)

#### 通过命令行方式录屏

hdc是可以用于调试的命令行工具，通过该工具可以实现录屏功能。更多关于命令行工具hdc的说明请参见[hdc工具使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。

1. 启动录屏。
  ```
  hdc shell aa start -b com.huawei.hmos.screenrecorder -a com.huawei.hmos.screenrecorder.ServiceExtAbility --ps "CustomizedFileName" "test.mp4"   // 指定录屏文件名称为test.mp4
  ```
2. 停止录屏。
  ```
  hdc shell aa start -b com.huawei.hmos.screenrecorder -a com.huawei.hmos.screenrecorder.ServiceExtAbility
  ```
3. 获取录屏文件位置，记录为{RecordFile}。
  ```
  hdc shell mediatool query test.mp4 -u
  ```
  - 如果查询的结果中包含uri字段，则返回值第三行对应的录屏文件路径不允许直接下载。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/URY19zspQEGJ9Yyb-Ypbag/zh-cn_image_0000002821823819.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=601A2E7A9477C4352058F6868DF98E21480F65570110B08ADF943E52C1788583)
    需要再执行如下命令，指定该uri，将录屏文件复制到有下载权限的路径中（如/data/local/tmp）。
    ```
    hdc shell mediatool recv "file://media/Photo/2/VID_1736853237_001/test.mp4" /data/local/tmp
    ```
    命令返回值第二行即为录屏文件路径{RecordFile}。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/FqmndIUiRbiMETijcphIJw/zh-cn_image_0000002792863906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0ABD95E6C0B11E47A5F5206F5EFAA974E5058858F9C8D61B2ADE063037115DE3)
  - 如果查询结果不包含uri字段，则返回值第二行即为录屏文件路径{RecordFile}。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/V8WavxpGTD-ja40KbVT-NQ/zh-cn_image_0000002793023864.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=162E38E9C216C84C28D71E82B4B4DE250B04BEE9DF91C03A82CE23308D1621A4)
4. 指定上一个步骤中获取到的录屏文件路径{RecordFile}，下载录屏文件到本地。
  ```
  hdc file recv {RecordFile} d:\test.mp4
  ```
