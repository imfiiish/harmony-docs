---
title: "使用TSan检测线程错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-tsan
fileName: ide-hmos-tsan
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:36:09"
---
# 使用TSan检测线程错误

TSan（ThreadSanitizer）是一个检测数据竞争的工具。它包含一个编译器插桩模块和一个运行时库。TSan开启后，会使性能降低5到15倍，同时使内存占用率提高5到10倍。关于TSan的检测原理请参考[TSan](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-tsan-detection)。

#### 使用约束

- ASan、TSan、UBSan、HWASan不能同时开启，四个只能开启其中一个。
- TSan开启后会申请大量虚拟内存，其他申请大虚拟内存的功能（如gpu图形渲染）可能会受影响。

#### 开启TSan

可通过以下两种方式开启TSan。

#### 方式一

1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/SF94AiEKSrCcav3LcpIViw/zh-cn_image_0000002820680899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4216602FB723B8071E15C0131ED43266F1BAC49F1DD6A529BE318DB112DCED0B)按钮，在菜单中点击Application并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/HCB49WeORtWZgOkz6Nd-Lg/zh-cn_image_0000002820680895.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC50D961B1F23CD06751291A132E0675CD5038EEC008263A17F117DB267F5E23)按钮打开配置界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/RG7PbbH_TVWZpFt52G0gaw/zh-cn_image_0000002820680897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=565D83E96F79DB8C83285DA6C83F0842059A39C916B57DB705F27C6578FA3FCD)
2. 在配置界面点击故障分析，勾选数据竞争检测。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/bXSqp1U2RlWk5d0ofEt2IA/zh-cn_image_0000002791840964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5F92F3549067F84C252DBDA03144C539BAE9FC561836E6957ABD5CC1FC6BD32)
3. 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_TSAN=ON”，表示以TSan模式编译so文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/7uI4pjtsTnONoaFS8zbgxg/zh-cn_image_0000002791840968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C6AC73EB8CF246CB185830F4839FE0E8C258BD76E6D9659FAE80E41429C3E6)

#### 方式二

1. 修改工程目录下AppScope/app.json5，添加TSan配置开关。
  ```
   "tsanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/BUSpksC4SumYT6fo4V-M4w/zh-cn_image_0000002791840962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=34789691E2FBC83799F53A06126B426D81822CBAD85B51B3F2D2B2B5D0300FB9)
2. 设置模块级构建TSan插桩。
  在需要开启TSan的模块中，通过添加构建参数开启TSan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
  ```
  "arguments": "-DOHOS_ENABLE_TSAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Ws53oCY7RW6-XaiVkhp4IQ/zh-cn_image_0000002791840960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=609D7901A7C1BA0D43FC360918D6C66B3B28FD1F63089EDF322B40F9C0A4024D)

#### 使用TSan

1. 运行或调试当前应用。
2. 当程序出现线程错误时，弹出TSan log信息，点击信息中的链接即可跳转至引起线程错误的代码处。日志中的异常检测类型请参考TSan异常检测类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/fbkNhVNuTLmN5vgY_rgydQ/zh-cn_image_0000002820680891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABC7B45D2A470F24496021FD8524BDF41765062BA5F5A922826BC490C40635C3)
