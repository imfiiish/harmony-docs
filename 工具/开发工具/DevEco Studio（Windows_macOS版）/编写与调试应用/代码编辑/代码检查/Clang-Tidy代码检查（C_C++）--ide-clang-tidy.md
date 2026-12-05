---
title: "Clang-Tidy代码检查（C/C++）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-clang-tidy
fileName: ide-clang-tidy
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查"
updated: "2026-11-28 01:33:54"
---
# Clang-Tidy代码检查（C/C++）

DevEco Studio支持通过内置的Clang-Tidy和自定义的Clang-Tidy对C/C++代码进行静态检查，以及支持配置检查规则，帮助开发者快速发现C++编码的问题。

#### 检查规则配置

当前支持通过三种方式配置检查规则。

#### 方式一：在Clang-Tidy Checks中配置

1. 在菜单栏进入**File > Settings...**（macOS系统为**DevEco Studio > Preferences/Settings...**）> **Languages & Frameworks** > **C/C++**，勾选**Use clang-tidy via clangd to enable the following checks**选项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/NDWNB2eQQNiruXDp-vnfJw/zh-cn_image_0000002821823173.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9D6646D5E34263E5CC3471F49BFBEF9B472B6C246A2FE07DBE72FC653EAE2D3)
2. 在选项下方添加检查规则，多条规则用英文逗号隔开，检查规则具体请参考[Clang-Tidy Checks网站](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html)。
  添加检查规则时，可点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/TYtGhF3oSkyGm-zE0768_g/zh-cn_image_0000002793023226.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=16D776FDD5AB29E7F35A981FF42FE2D53F15143210C034D5513FB599FBFD00D1)按钮展开规则填写框，在不同行添加规则。添加完成后点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/kzONdd-oSi2mSqapTFGsQQ/zh-cn_image_0000002792863270.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=51528273DF8AFFE62A6D5719002EEC93A3A9A46C12FF3C7125B69659568263DA)按钮，多条规则会自动用英文逗号隔开。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/OgIB0dW3TUq_kEQMDz_PCQ/zh-cn_image_0000002792863274.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=B497FF33E405712ADC791F77332CF3A25C42B0A4CF421AC82A4973A1A2A82924)

#### 方式二：在 .clang-tidy文件中配置

1. 在工程根目录中或在编辑器中搜索找到并打开 .clang-tidy文件。
2. 在**Checks**字段中添加检查规则，多条规则使用英文逗号隔开，检查规则具体请参考[Clang-Tidy Checks网站](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/wtCOOXpmRMu-UxifGKQMZQ/zh-cn_image_0000002821743183.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=166E51F9D326B706A4121C3977D6E63482F5B0B8869BA939B2E2D2C93C596E50)

#### 方式三：在Inspection-checks中配置

1. 通过如下两种方法进入Inspect Code。
  - 在工程目录顶部或工程目录中任意文件，单击鼠标右键选择Inspect Code...。
  - 在菜单栏点击Code > Inspect Code...。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/PyUdOTAcR0qsun3gNbyB1g/zh-cn_image_0000002793023228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDD5541F9D0D2237EA566A0158EA6D382A0A91940BA09766E7A4A2FD6342F34B)
2. 点击**Configure...** **> CPP > clang-tidy**，在**checks**中添加检查规则，多条规则使用英文逗号隔开，检查规则具体请参考[Clang-Tidy Checks网站](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html)。
  添加检查规则时，可点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/U_KWh3VJSVK6VVzS3eArUg/zh-cn_image_0000002792863268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB6519EEA7D31ACDE0E5737BA37F60C16A41C65071598DBAF1AC66EF819DDC4B)按钮展开规则填写框，在不同行添加规则。添加完成后点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/uXGFFo_yTRGastgfkUIglQ/zh-cn_image_0000002793023238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=76807A567FF869638430A5929A1F6EABD073B91EF7BC078D2DB1BFEDC962F731)按钮，多条规则会自动用英文逗号隔开。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/AqdAD-v2TKKpNuaIkRPsxw/zh-cn_image_0000002821743179.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=25835236889918DDAB5564BCEF4B1FAB61E8DFA7FF0C567372BC67D87279EFFD)

#### 通过内置Clang-Tidy检查代码

使用内置Clang-Tidy进行代码自动实时检查和手动检查。

#### 自动实时检查

**生效规则**

若勾选了**live update****（show in “Current File”）**，自动实时检查时，[Clang-Tidy Checks](#section386618116187)、[.clang-tidy文件](#section158716295189)和[Inspection-checks中](#section841663417181)配置的规则均生效；若不勾选**live update****（show in “Current File”）**，自动实时检查时，[Clang-Tidy Checks](#section386618116187)和 [.clang-tidy文件](#section158716295189)中配置的规则生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/Ne0IT30WQ1yQeegb6-oukw/zh-cn_image_0000002792863260.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9C5942FEEC8CF26EE89A7472ED507600FBCE527F1E26C7E92CD11453740C4FC)

**操作步骤**

代码编辑时，工具自动提示语法错误等，将鼠标放置在错误代码处会显示详细的错误信息。

#### 手动检查

**生效规则**

手动检查时，仅[Inspection-checks中配置的规则](#section841663417181)生效。

**操作步骤**

1. 通过如下两种方法，进入手动检查入口。
  - 在工程目录顶部或工程目录中任意文件，单击鼠标右键选择Inspect Code...。
  - 在菜单栏点击Code > Inspect Code...。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/qh9j9QQOTU-mXfoYtX0ngg/zh-cn_image_0000002821743177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F3BA189F3C6539EDF37570BAB2F687A09A37F04AE14DE6D537F7D41A3C2BDCA)
2. 指定检查范围，如整个工程、某个模块或者具体文件，单击**Analyze**按钮执行代码检查。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/HCEdWW6BQo6bftH05lZk4A/zh-cn_image_0000002821743169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=25C2785F0E3907E7DC1DE584F3807FF2C720689FB1CB0CC422A1FF9AFE241C8A)
3. 检查完成后在界面左下方可查看告警文件和告警信息，点击告警信息可跳转至具体代码位置，开发者可在界面右下方代码区和上方代码区编辑修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/1hRP9KF9ToaF2n_JerJl1A/zh-cn_image_0000002792863272.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F61D3E5C6D4AF1B847094E12669689BDFE9B68820CC763AB217C4698B31AB7A)

#### 通过自定义Clang-Tidy检查代码

从26.0.0版本开始，支持使用自定义Clang-Tidy进行代码自动实时检查和手动检查。

**生效规则**

1. 勾选Prefer .clang-tidy files over IDE settings时，自动实时检查和手动检查时，.clang-tidy文件中配置的规则生效。
2. 不勾选Prefer .clang-tidy files over IDE settings时，自动实时检查和手动检查时，Inspection-checks中配置的规则生效。

**操作步骤**

1. 在菜单栏进入**File > Settings...**（macOS系统为**DevEco Studio > Preferences/Settings...**）> **Languages & Frameworks** > **C/C++**，勾选**Use external Clang-Tidy instead of the built-in one**，添加clang-tidy.exe程序文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/nRxtQ0pmT-Wa_5qk-0z5Hg/zh-cn_image_0000002821743181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=247B203979483F8B0E9D4064BDACEE6313CEECB2D38BD9D129BBBAB201BA2C6C)
  clang-tidy.exe可从DevEco Studio安装目录中获取。
2. 选择生效规则和开启实时检查。
  - 进入clang-tidy界面，若勾选Prefer .clang-tidy files over IDE settings， .clang-tidy文件中配置的规则生效；若不勾选Prefer .clang-tidy files over IDE settings，Inspection-checks中配置的规则生效。
  - 若勾选live update（show in “Current File”），会开启自动实时检查；若不勾选，需要手动检查，手动检查操作具体请参考内置Clang-Tidy的手动检查。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/05x92kg8TVS3pajf9anhSA/zh-cn_image_0000002821823175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2145537362D298E069B26DBA5BBC9D1D6555A0E3A18DD6A773024116014003F)
