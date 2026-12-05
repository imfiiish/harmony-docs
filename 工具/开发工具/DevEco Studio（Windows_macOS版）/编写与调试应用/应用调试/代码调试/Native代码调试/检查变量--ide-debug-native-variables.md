---
title: "检查变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-variables
fileName: ide-debug-native-variables
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:34:16"
---
# 检查变量

调试时，在“Variables”页面查看变量，支持查看全局/静态变量、寄存器变量和局部变量。

#### 查看全局/静态变量

点击“Edit Configurations...”打开调试配置，在 native 调试配置界面中勾选“Show static/global variables in the Variables Pane”，调试过程中变量列表会展示全局/静态变量。

#### Simplify STL

在菜单栏点击“File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Debugger > C++ Debugger”，通过勾选“Display STL variables as visualization in the Variables Pane”在变量列表中展示简化后的 STL 变量值，或去掉勾选以展示其原始结构。

#### 变量监视

在"Watches"列表中输入表达式，然后点击Add to Watches 图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/EVhUe1xASHKyZJj-DQq1vQ/zh-cn_image_0000002821823885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B98B6893F20ABEB2A5359592E3717D91CA317C5DCB29AE5114F10D2EE1FB0B4)，或在某个变量右键菜单中的“Add to Watches”添加监视的表达式，在每次程序停住之后会计算表达式的值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/6V-gir_qS4yFkrhyelmlKA/zh-cn_image_0000002793023940.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C918CC684F682A69F14538990E032C11BE5A303A723BAFDF2CCDE8572D13C30D)

#### 表达式求值

通过点击“Evaluate Expression...”按钮，或Watches 页面中的输入行中，输入表达式进行计算。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Tdb49Cz_RuSNURbAASiDvw/zh-cn_image_0000002821743879.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3968702DCE9DF51A67CF4FD1C3EAC7F445DEE9C11B975BEA2B12260C1EF1F9D1)

#### 查看十六进制视图

在“Variables”页面点击鼠标右键，弹出框中选择“Show As Hex Values”，此时页面中的整型变量会以十六进制进行展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/wNc3djRMTeuunoT1xHOPuw/zh-cn_image_0000002792863978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0365705184ED4F4437047B23F8B88DA598B29E7F16EED9035490FAFF89E373EC)

#### 查看函数返回值

当使用“Step Out”从一个函数内步出后，变量列表中的“ReturnValues”会展示所步出函数的返回值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/RbRF1LHnSFSMh80JqzE14Q/zh-cn_image_0000002793023936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=50A48C2AA8243D78E8733EB1CA575CA5662179029CC4AC1AD1EE3EF9E91C93BA)

- 无法查看长度超过64位的数据结构。
- 无法查看引用类型返回值。
- Step Out返回的位置存在断点时，无法查看函数返回值。

#### 其他说明

对于特定类型的变量，还支持查看bitmap预览、查看较长的字符串等功能。

- ...View Bitmap：支持在调试时查看bitmap预览。

- ...View：支持展开查看较长的字符串。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/vc-ysut6T1ee8xDA6mA9Bw/zh-cn_image_0000002821743881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=35626DC703648B334072A2E2C60D20B75FED0A94A19B6F459D847C2CF9FD3256)
