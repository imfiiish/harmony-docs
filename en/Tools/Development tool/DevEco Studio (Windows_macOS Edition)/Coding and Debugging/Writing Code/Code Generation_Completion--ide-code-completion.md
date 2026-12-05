---
title: "Code Generation/Completion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-completion
fileName: ide-code-completion
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code"
updated: "2026-12-03 06:50:45"
---
# Code Generation/Completion

#### Intelligent Code Completion

With the intelligent code completion feature, the editor displays context-sensitive suggestions – fuzzy matching supported – for names of classes, methods, fields, keywords, and more.

By default, items in the suggestion list are sorted by the shortest path. To sort them by recency, choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Editor** > **General** > **Code Completion** and select **Sort suggestions by recently used**.

If the settings do not take effect, make sure **Sort suggestions alphabetically** is deselected on the **Code Completion** page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/-gWr8U4qT0mdnSC-uLnnAg/en-us_image_0000002793023770.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=B51D3906B505CCD455B610A4CC14D9D4524041BE3E0FD4B53C67CFA2AC3E8CBC)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/vC5CyNNTTCy4iUCJ-a0GRg/en-us_image_0000002821823721.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA3709234B7C93355E78892A08E6AA75531A5A6ED81BBBA1610F5AC17714228F)

#### Overriding Methods of a Parent Class

The Override Methods feature helps you quickly generate methods in a subclass based on the parent class template, improving development efficiency. Place the caret within the class where you want to override members from the base class, press **Ctrl+O** (**Control+O** on macOS), or right-click **Generate...**, choose **Override Methods** from the shortcut menu, specify the member (such as method and variable) to override, and click **OK**. The code of the overridden member is automatically generated.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/IK741uZKS8aAZu9AP_LEZQ/en-us_image_0000002793023766.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=611605E7E6ADC8DFB9B0114C7F5E9C08720CEBF31A38D7316FD8D2729B7DADAB)

#### Quickly Generating Constructors

The editor can quickly generate a constructor for a class.

Place the caret within the target class and press **Alt+Insert** (**Command+N** on macOS). Alternatively, right-click the class and choose **Generate...** from the shortcut menu. When prompted, select **Constructor**, select one or more parameters to be initialized in the new constructor, and click **OK**. If you select **Select None**, a constructor without parameters is generated.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/SV9urCz-Rz699xNX0jBnNg/en-us_image_0000002821823717.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=C50894137A900E059AEC3079A4BF88F252F4E54FA43BACBA638C36CE3A3D7CAF)

#### Quickly Generating Getters and Setters

The editor can quickly generate a getter and setter for a class member variable or object attribute.

Place the caret within the target class, right-click and choose **Generate...** > **Getter and Setter**, or press **Alt+Insert** (**Command+N** on macOS) and select **Getter and Setter**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/0UhOFg4aTamCXrQ7qXzFSg/en-us_image_0000002793023768.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8A59F154CEABD587BD517906DA28CCC21DE0435DAB56D6DF01197423CEA33D5)

#### Quickly Generating Declaration Information to an Index File

The editor enables the batch declaration of information in HSP and HAR modules that needs to be exposed externally, such as variables, methods, interfaces, and classes, in the **Index.ets** file, to facilitate calls from other modules.

To use this feature, in the file editing window of an HSP or a HAR module, right-click anywhere and choose **Generate...** > **Declarations**, or press **Alt+Insert** (**Command+N** on macOS) and select **Declarations** from the drop-down menu. While pressing and holding the **Ctrl** key, select the variables, methods, APIs, and classes that you need to declare. The corresponding declaration information will be batch generated in the module's **Index.ets** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/UOJP6LBoR0GSnyEM2yurIg/en-us_image_0000002821823719.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=17D773760DC1422A5E9D3CC1534A20F07000F2B3DBBFB59637D76CB2F556015C)
