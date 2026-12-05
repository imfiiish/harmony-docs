---
title: "使用断点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-breakpoint
fileName: ide-hmos-debug-native-breakpoint
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:36:13"
---
# 使用断点

点击编辑器左侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/hCoKC4QQQlGAc4vJOB9nzg/zh-cn_image_0000002820720955.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2E75DA9A801873E7727827EE3A15EC239AA9AADFBF43AF0FE5380955A57A8FE)图标，打开断点管理界面进行断点管理。

- 勾选复选框，启用该断点。
- 取消勾选复选框，禁用该断点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/bV6MXtblTsyKdkYpHDHxYQ/zh-cn_image_0000002791841014.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A084B434E6FBC10F21F786AC5C81913D444E24F28DA8F7D0AFC230760549A992)

#### 条件断点

在编辑器行号侧边栏单击鼠标右键，选择**添加条件****断点**并在输入框中设置表达式作为条件，使程序运行到断点且满足设置的条件时才会中断进程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/uT68A_reR1aaG6NUtNIdIg/zh-cn_image_0000002792000990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2037B0B2A1FF226AE48D0082F5C12DB5C0E2C8EDAAB757F2851B35C53C168E0)

#### 日志断点

在编辑器行号侧边栏单击鼠标右键，选择**添加记录点**设置日志断点，在输入框中添加表达式，可以使进程运行到断点时在console窗口打印相应日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/rDhY8IGNRb2eZkWG9Jy80w/zh-cn_image_0000002791841020.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=42C1EB492CEE8B9FE7663295B2D77000B33C02FAEA18E1CC604AFB418EE3E0E6)

未勾选**启用**的断点不会打印日志。

#### 临时断点

临时断点允许开发者在光标停留处设置断点，点击调试器![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/bC_ScI9YSAuiGC2uyLI7NQ/zh-cn_image_0000002791841012.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=50C742896A78E632427C02FDE04F6C7773115B39AE4B8E9E93B3E3E2D9DABFD5)图标，断点运行至光标停留处。该断点只生效一次，生效后该断点会被删除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/yGrFdwu2Ql6wHWoL8NkS5Q/zh-cn_image_0000002820680949.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=37C22FAA9BAD2FF0F928D5C2D8585EF02C59224D73F6A4A6D292EC1D02F1E550)

#### 函数断点

也称为方法断点或符号断点，使用函数名设置断点，当程序运行到对应函数时，中断进程。

在断点管理界面中点击“+”，在弹出窗口中填写函数名，添加函数断点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/KmU6SfB6SsOS2LAq4Q3rmQ/zh-cn_image_0000002792000986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5CFD69C52231A33A777B9C0B72F48144050D9758E27CCCF841099D78FB226C1)

#### 异常断点

异常断点可以使程序运行到抛异常或捕获异常的代码处停住。

其他系统异常，如SIGSEGV等信号量异常会默认捕获并中断进程。

在断点管理界面中勾选**catch catch**和**catch throw**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/JLqxn8aKSFOLdo_Rjzkh_w/zh-cn_image_0000002820680947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=12C555E7390E3A56D199EC73EB49C061804174780DFE9CA5FCF0D8E934C570E2)

#### 数据断点

支持三种类型的数据断点，即变量被读、被写、被读写时中断进程。

在变量列表中对某一个变量右键，在菜单中选择添加数据断点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/aWBtrLTNQAql7MiXTrAPRw/zh-cn_image_0000002791841016.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACFF1E3DD137B7C35CD5B8531F3D32B2551471DC43DDE219A54B1954A9AD0EDA)

在断点管理界面进行查看和禁用/启用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/8bVreWJqSpSMUFevdJ5CvQ/zh-cn_image_0000002820680951.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAE5A5D4672058A07F3D6D6DC17BF45E0D9D0D710A88F07BE17BC6CDD477F9F1)

1. 数据断点支持的类型受硬件限制，支持设置数据断点的变量类型size不能超过硬件支持的范围；
2. 受硬件限制，最多同时设置2个数据断点；
3. 对局部变量设置的数据断点，需要在离开作用域时手动删除，否则会由于变量地址被重用导致进程中断。
