---
title: "代码生成/补全"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-completion
fileName: ide-code-completion
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑"
updated: "2026-11-28 01:32:57"
---
# 代码生成/补全

#### 代码自动补全

提供代码的自动补全能力，编辑器工具会分析上下文，并根据输入的内容，提示可补全的类、方法、字段和关键字的名称等，支持模糊匹配。

自动补全功能默认按最短路径进行排序，如仅需按照最近使用过的类、方法、字段和关键字等名称提供补全内容排序，可以在**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**）**> Editor > General > Code Completion** 中勾选“Sort suggestions by recently used”。

若已勾选代码补全按最近使用排序但未生效，请检查**Code Completion**页面，确保“Sort suggestions alphabetically”已取消勾选。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/RHmHwK4RQRyNe9gziQDSTw/zh-cn_image_0000002793023770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=1786A09C2353778683FE202CD98BC1CF632E70FE80064C8E179B518124ED13B7)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/hsV4p-wYSoun00XiKoIrGw/zh-cn_image_0000002821823721.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F9952ECBD41E12FAEA027295328363A82CD5877F64C70A31338D1D487516238)

#### 快速覆写父类

DevEco Studio提供Override Methods，辅助开发者根据父类模板快速生成子类中的方法，提升开发效率。将光标放于子类定义位置，使用**快捷键Ctrl+O**（macOS为**Control+O**），或右键单击**Generate**...，选择**Override Methods**，指定需要覆写的对象（方法、变量等），点击**OK**将自动生成该对象的覆写代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/14PJnCjKTlyI-_-4QRHAew/zh-cn_image_0000002793023766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E66302BCC2B3AF9E61C5D72E9D8A23E4950BC1C8A09EAA46043464FD1AE8AD8)

#### 快速生成构造器

编辑器支持为类快速生成一个对应的构造函数。

在类中使用**快捷键Alt+Insert**（macOS为**Command+N**），或单击鼠标右键选择**Generate**...，在弹窗中选择**Constructor**，选择一个或多个需要生成构造函数的参数，点击**OK**。若选择**Select None**，则生成不带参数的构造器。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/xHlaOqART5OVqO5BM_8Azg/zh-cn_image_0000002821823717.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=82BF8714DB636A70ECB79D03295827224A53C800EE991299657C9860696D4141)

#### 快速生成get和set方法

编辑器支持为类成员变量或对象属性快速生成get和set方法。

将光标放置在当前类中，单击右键选择**Generate...>Getter and Setter**，或者使用快捷键**Alt+Insert**（macOS为**Command+N**），在菜单中选择**Getter and Setter**，快速生成get()和set()方法。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/ObSxcUIGS6OIp9e3YrHfuQ/zh-cn_image_0000002793023768.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0B6F9C34A3E484F527A24A1D6C202C111BFF482C0780A002CE1CFB4500A1790)

#### 快速生成声明信息到Index文件

编辑器支持将HSP和HAR模块中变量、方法、接口、类等需要对外暴露的信息，通过**Generate...>Declarations**功能，批量在Index.ets文件中进行声明，便于其他模块调用。

在HSP或HAR模块内的文件编辑界面，单击右键选择**Generate...>****Declarations**，或者使用快捷键**Alt+Insert**（macOS为**Command+N**），在菜单中选择**Declarations**，按住快捷键Ctrl并选择需要声明的变量名、方法名、接口名、类名等，即可在模块的Index.ets文件中批量生成相应的声明信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/GSfn90KAQbaoi7ANZU3nvw/zh-cn_image_0000002821823719.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=90D48A576D4C379394FA12D7B750CF4637AD4C31FA94A3BE2854D1C1AED27CDC)
