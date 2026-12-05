---
title: "代码阅读"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-editer-overview
fileName: ide-hmos-editer-overview
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 代码编辑"
updated: "2026-11-28 01:35:19"
---
# 代码阅读

鸿蒙电脑DevEco Studio支持使用多种语言进行应用/元服务的开发，包括ArkTS、JS和C/C++。在编写应用/元服务阶段，可以通过掌握代码编写的各种常用技巧，来提升编码效率。

#### 代码高亮

支持对代码的关键字、运算符、字符串、类、标识符、注释等进行高亮显示。通过切换主题，代码高亮的颜色也会随之变化。开发者可以在**文件****> 设置****>****应用程序 > 外观**中切换**主题**，当前支持**深色模式**和**浅色模式**两种，选择主题之后，代码会有不同的高亮显示效果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/0UcKr-y4S7KkRgNZLul9Aw/zh-cn_image_0000002791841212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB6CF4CC047AA6685B5484EE2EB0221C91C0E35A20F1F9991972AC09CEAEEC2B)

#### 代码跳转

支持对代码中引用的类、方法、参数、变量等名称跳转到定义处、实现处以及引用位置。

#### 跳转到定义位置

在编辑器中，可以按住**Ctrl**键，鼠标单击代码中引用的类、方法、参数、变量等名称，会自动跳转到定义位置；也可以在名称处点击鼠标右键，在弹框中选择**转到** > **转到定义**（或单击快捷键**Ctrl+B**），跳转到定义位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/VNXoxzf3RhihbQ4Wc5X0zQ/zh-cn_image_0000002820721147.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD9D1C8E85CA57133256C0454DD636C12186161C7D3CA8B67414E739BEF116A4)

#### 跳转到实现位置

在编辑器中，选中引用的类、方法、参数、变量等名称后单击鼠标右键，在弹窗中选择**转到 > 转到实现**（或使用快捷键**Ctrl+Alt+B**）跳转到实现位置 。若变量名有多个实现，在弹窗中可选择想要查看的实现位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/5Z1Kis7fRKmvzUpfivuXcg/zh-cn_image_0000002791841208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5CBA44206C3CC9F7F65B5A8D4371DC59C154632CD1BD17C11157C863B535CC9)

#### 跳转到引用位置

在编辑器中，选中引用的类、方法、参数、变量等名称后单击鼠标右键，在弹框中选择**转到 >转到引用**（或使用快捷键**Ctrl+Shift+B**），可以跳转到变量被引用位置。若有多处引用，在弹窗中可选择想要查看的引用位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/7m12sbjVR6WnoO6GlxoGJA/zh-cn_image_0000002820681143.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=77D5AF389AA15803D608769360E49E053768D402D6E8A73F730E874A9ACC4175)

#### 跨语言跳转

支持在声明或引用了Native接口的文件中（如d.ts）跨语言跳转至其对应的C++函数，从而提升混合语言开发的开发效率。开发者可以选中接口名称单击右键，在弹出的菜单中选择**转到 >转到实现**（或使用快捷键**Ctrl+Alt+B**）实现跨语言跳转。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/P1u9d_bWRD6r6qKRavY2DQ/zh-cn_image_0000002820681149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=E58E5C3B4808AFAB3DAA99BE0898496CCCF9F164FA717844E87D87450F5E5631)

#### 代码格式化

代码格式化功能可以帮助开发者快速地调整和规范代码格式，提升代码的美观度和可读性。默认情况下，DevEco Studio已预置了代码格式化的规范，也可以个性化设置各个文件的格式化规范，设置方式如下：在**文件 >****设置****> 扩展**下，选择**ArkTS**/**JavaScript**/**Type****Script**，然后自定义格式化规范即可。

若想要快速对整个文件的代码进行格式化，可以点击鼠标右键，在弹框中选择**格式化文档**（或使用快捷键**Ctrl+Shift+L**） ；若想要对选定范围的代码进行格式化，可以选中代码并点击鼠标右键，在弹窗中选择**格式化选中内容**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/EoFmB_FfQ9yg8R8qwcHozw/zh-cn_image_0000002820681141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=67E5B1A8D60CD3B76D58DAC13D02CB39967E93938E1B0AD32A1FEBD812BE3A02)

#### 代码折叠

单击编辑器左侧边栏的折叠和展开按钮对代码块进行快速折叠和展开操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/7jgFjZYTRPqcFTRo60fjhQ/zh-cn_image_0000002820721149.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D8422A5BBF5E47686B29A058C966BDB40C35E29405A52C8C9DD348EA575E86)

#### 代码快速注释

支持对选择的代码块进行快速注释，使用快捷键**Ctrl+/**进行快速注释，对于已注释的代码块，再次使用快捷键**Ctrl+/**取消注释。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/RbPdQHF_S3eTZuz7fa46cg/zh-cn_image_0000002791841214.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAE5581B204C64BD518CFB0B01CD04BA70069C569F4B26B70E0ABB5C86577373)

#### 代码查找

#### 在文件中查找

支持开发者在当前文件中快速查找目标代码，操作步骤如下：

1. 打开目标文件，使用快捷键Ctrl+F打开查找界面。
2. 输入需要查找的代码字符串，支持通过大小写匹配、全字符匹配或正则匹配缩小搜索范围。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/V2QhpdjiQC6dYrY-ObsPRQ/zh-cn_image_0000002820681151.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D737249881B39B1697027F9E85982AD05203D3F3DDDC0C0C24E463E2014432E6)

点击搜索框左侧箭头（或使用快捷键Ctrl+R）展开查找界面，在上面输入框和下面输入框分别输入代码字符串和替换的字符串，点击替换逐个替换文件中字符串，点击替换全部替换文件中所有字符串。

#### 在项目中查找

支持在整个项目中查找特定的文本或代码片段，操作步骤如下：

1. 在左侧菜单栏中点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/KBVT3yxXSaO6GgvzyKXwJg/zh-cn_image_0000002792001178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0D65AF0E676EB7B9409B7ABE0109D79C61495F9BD7C72D9B1DEB302C6D50B1D)打开查找界面，在搜索框中输入查找内容后，编辑器会在项目中匹配并显示所有搜索结果，点击查找界面右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/pJD3tmJcS_qDG06oofGwjA/zh-cn_image_0000002820721155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF666130DE0611A887F741DEE8C4309A491ADAAAE1B9F9141D73EA57C9313B91)收起搜索结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/T_TVuTHvSEiyEU2DE3I72w/zh-cn_image_0000002791841206.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=575B5B753DB6E4DBB9BC309B68219DEA435E564783D2801B1DB30219701D35B9)
2. 支持通过文件类型和搜索范围过滤搜索结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/OK8h-OFMTFWV9dNY0mYvuw/zh-cn_image_0000002792001184.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=14CB96E038AA762C078A57D63AE081F1F417AB699A50BAE4ED554CF7FEE85CD8)
3. 点击搜索框右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/_H36rtG9TwKo4ReYMg3S5w/zh-cn_image_0000002820681147.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9573F274D71454F12CEFB741819904F67A5B070623D98A6AD796969EA08E249)支持替换操作，选择替换全部替换所有匹配内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/LdPCVTL_S1iO0efKZ6Mmww/zh-cn_image_0000002792001182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB6C317CCEE0C8335307519EBFF920131DE380C445C095C5CABED5E77841A5EB)

#### 全局查找

支持文件名、符号、命令及文本的全局查找。通过连续点击**两次****Shift**快捷键，打开代码查找界面，在搜索框中输入需要查找内容，下方窗口实时展示搜索结果。单击查找的结果可以快速打开所在文件的位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/LvwFsSAqRu6lBgAzxOtUHw/zh-cn_image_0000002820721145.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F5DBA2E208BD61A1C3AD8D9722B04170476348B8326BB73A656950ED03E797E)

#### 函数注释生成

DevEco Studio支持在函数定义处，快速生成对应的注释。在函数定义的代码块前，输入**"****/****"+回车键**，快速生成注释信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/bhE3RTcISQi_W5WTplIxmA/zh-cn_image_0000002792001180.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=859C40DC40CE096AE8740D2B537534F24AD4EFCD8EB05052840DC77E51A7035D)

#### 文件引用查找

DevEco Studio提供对文件或文件夹的查找引用，可以帮助开发者快速查看某个文件或文件夹被引用的位置，便于后续进行代码重构。

选中文件或文件夹，单击鼠标右键选择**查找用法**。在左侧搜索窗口查看文件被引用的位置，点击引用位置自动跳转到对应文件中。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/z0S7dZxxQpWcYAlUMzPLjA/zh-cn_image_0000002820681145.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2368021249EBE98495C037B76BB1750656711DF9D359FEC7A03F441DD3D404C)

#### 字体设置

编辑器支持开发者设置字体，选择**文件****> 设置**(或使用快捷键Ctrl+Alt+S打开)，在设置界面点击**编辑器 > 字体**，设置字体大小、字体样式和制表符大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/ZTyluZyRQ4mrnsMbZm0whg/zh-cn_image_0000002791841210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAA10E20222BC8A1D9DE138D8D476CED516CD10429CB486EF49C5DDC76701B55)
