---
title: "查看内存信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-memory-view
fileName: ide-hmos-debug-native-memory-view
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:36:16"
---
# 查看内存信息

在native调试窗口中，点击**内存**，打开内存查看窗口。

#### 查看指定地址内存

在内存视图中，填写地址、数量、进制，点击地址旁的搜索按钮，或者按回车键，查看对应地址处的内存。

返回的数据显示在下面的数据表中，第一列显示地址，0-F每个方框显示一个字节内存数据的十六进制形式，一行显示16个字节的内存数据，最后一列显示每一个字节对应的ASCII值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/yS4rfy9tTdqPlZTXJLSLIg/zh-cn_image_0000002791841304.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=748886F95DD1654C2621E9DD5831B8813AA89FF94148CF2A235595258D26000D)

支持内存值以十六进制、十进制、二进制展示，下拉框选择**Hexadecimal、Decimal或Binary**，默认为**Hexadecimal**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/g8EK_IxnTEekRm3ZgyCObw/zh-cn_image_0000002792001276.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=171A492FB49FBCD7BB8ABCF77D8F012AB663AC4051AFF816C9FAC0DE2F91B9A3)

#### 内存修改

可以在内存格上双击，输入想要修改的内存来修改对应地址处的内存值。十六进制可以输入1-2位，十进制可以输入1-3位，二进制可以输入1-8位，输入的值转换为十进制数值范围为0-255（一个字节8位）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/I3BL-5MTTXK2k7p4MVYjoQ/zh-cn_image_0000002820721247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC3670E1756490BD54F658ACDB8FB1F7BC9AB0BA8C2B81D5F9FC072569D1E5BA)

修改完之后，ASCII码也会同步刷新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/TziCnpnZTUaDgqhQxl4ILw/zh-cn_image_0000002820681239.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=884F4A8544F72265086FCD32EEBD11BB3FEDFB6E45FA2A1A4C9938C8D47E6CC4)
