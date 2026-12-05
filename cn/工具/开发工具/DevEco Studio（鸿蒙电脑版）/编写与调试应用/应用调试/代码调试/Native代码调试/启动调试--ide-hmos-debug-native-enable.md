---
title: "启动调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-enable
fileName: ide-hmos-debug-native-enable
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:36:12"
---
# 启动调试

支持debug模式启动调试，启动调试前选择对应的设备进行调试，可参考[debug启动调试](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-debug)。

在启动调试前，点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/YUaTUEcIRE6JGuV5PAd5ig/zh-cn_image_0000002792001088.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7838C5C48FF5D62E6866561B6A0EE76D2177D7AA32534C812AE0D58F4F84D415)按钮，在菜单中点击**Application**并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/8BwbGZt6Szq6GfcuUdknMw/zh-cn_image_0000002820721051.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=90D785568C21F54D6761E8E2415CA2CD579BAD3FE3405685069AE53A6FB70C9B)按钮打开配置界面。在**调试器**中选择**调试类型**为Dual (ArkTS/JS + Native) 、Native 或Detect Automatically，设置调试代码类型为C/C++。

Detect Automatically类型会根据当前工程是否为Native工程判断是否启动Native调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/NkDXSoYGRLaazUYa1RWPYw/zh-cn_image_0000002792001086.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BE31D7B61CB1E8E0CBAA5934C551D3A762704BD03D19A818D899B75BE691365)

**调试器**中还支持自定义以下配置：

- 查看静态/全局变量：勾选在变量面板中显示静态/全局变量，调试过程中变量列表会展示静态/全局变量。
- 符号表路径：在符号目录页签，点击+，可以添加符号表路径，即带有调试信息的so库。例如，您可以先编译带有调试信息的so库，然后将其调试信息裁剪掉，在设备侧运行无调试信息的so库，调试时将带有调试信息的so库路径添加在这里，可以实现对该so库的调试。
- **预设调试器命令：**在**LLDB启动命令**页签和**LLDB附加命令**页签中预设lldb命令。在**LLDB启动命令**页签中的命令会在LLDB调试器启动之后立即执行，在**LLDB附加命令**页签中的命令会在LLDB调试器成功attach到进程之后执行。
- 日志通道：在日志目标通道中设置LLDB日志输出格式，以冒号分隔的条目列表，每个条目都以一个通道开头，后跟一个以空格分隔的类别列表。
