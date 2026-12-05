---
title: "自定义运行/调试配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-run-debug-configurations
fileName: ide-hmos-run-debug-configurations
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:35:40"
---
# 自定义运行/调试配置

#### 配置应用可调试

应用是否支持调试，根据app.json5的debug字段和build-profile.json5的debuggable字段综合判断，app.json5的优先级高于build-profile.json5。

1. 在app.json5中配置debug字段：
  - true：应用支持调试。
  - false：应用不支持调试。
2. 如果没有配置debug字段，则根据build-profile.json5的debuggable字段判断应用是否支持调试。
  - true：应用支持调试。当构建模式不是release时，debuggable的缺省值是true，即支持调试。
  - false：应用不支持调试。当构建模式为release时，debuggable的缺省值是false，即不支持调试。

#### 设置调试代码类型

点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/NZjOaDyJQX-2mgZ8ypvN9Q/zh-cn_image_0000002820681195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=41CEA06C6C5B49016D40A1087EB88D490875B794AB9CA483AC2126D4B6B24EF5)按钮，在菜单中点击**Application**并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/CLGD1K2JSHit-wRDOLSTJQ/zh-cn_image_0000002820721199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B185438BCA87A24B158A9E7E9EC8A19CE72D125917C780BBA96C8795BC97435E)按钮打开配置界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/cCobx-A_QDiS35e7LiCgNw/zh-cn_image_0000002820721195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1AEFB91026454EB035E807521C6BEA9834A8E0CF7604F20C54EC78F49A62644)

在配置界面中点击**调试器**选项并设置**调试类型**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/uZfiH27LTxCviJYBYzijKg/zh-cn_image_0000002820721191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F53166A95888A3A5A2A87F81FBAD5299454C36BB8F963541EFD73F987910A7D8)

工程调试类型默认为Detect Automatically，关于各调试类型的说明如下表所示：

| 调试类型 | 调试代码 |
| --- | --- |
| **Detect Automatically** | 新建工程默认调试器选项。根据工程模块及其依赖的模块涉及的编程语言，自动启动对应的调试器。 |
| **ArkTS/JS** | 调试ArkTS代码调试JS代码 |
| **Native** | 仅调试C/C++代码 |
| **Dual(ArkTS/JS + Native)** | 调试C/C++工程的ArkTS/JS和C/C++代码 |

#### 设置HAP安装方式

在调试阶段，HAP在设备上的安装方式有2种，可以根据实际需要进行设置。

- 安装方式一：先卸载应用/元服务后，再重新安装。该方式会清除设备上应用/元服务所有的缓存数据。
  DevEco Studio支持当代码无变化时，不进行推包安装。即根据模块有无变化来判断是否重新推送安装模块包，在运行调试时仅将有变化的模块及依赖它的模块重新推送安装至设备上。如entry依赖了HSP模块，当HSP模块有变化，运行调试时将同时推送安装HSP模块和entry模块。
- 安装方式二：采用覆盖安装方式，不卸载应用/元服务，该方式会保留应用/元服务的缓存数据。

设置方法如下：

点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/zqbJEpYzSLKsPJtngQOdxg/zh-cn_image_0000002820681193.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F317D32E879B5E680B5A2D787CC8A94F9937D2549F0F0B84099A4E8E890A57A1)按钮，在菜单中点击**Application**并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/uhLRbGyAQCuMAcMmG2bP5g/zh-cn_image_0000002792001234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EEC5D94461570B884FC9B3619CB2204ACA34949CD3AC519C62ED2093EFB9A71)按钮打开配置界面。在配置界面**通用**中设置指定模块的HAP安装方式，勾选**保留应用数据**，则表示采用覆盖安装方式，保留应用/元服务缓存数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/A7hGRv8MRli9nfcf4AD4wA/zh-cn_image_0000002791841256.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=405319577A67158331600FF0819D942D1BCBB49FF728299E69F17F41F2855B54)

#### 配置自定义调试参数

如果未进行自定义，将按默认配置安装和运行应用。如果开发者需要对应用安装、运行等流程增加参数配置，可在**安装参数**和**启动参数**下进行配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/S5vt1up8ROSneXJ4hfKLzw/zh-cn_image_0000002792001230.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=93CB487C9C806CBD76E09F1C323D2BE235B1CA22A587346B268856DD4DAF0D72)

- 安装参数
  - 启用源码行跳转：勾选启用源码行跳转表示在构建产物中系统组件增加debugline属性，用于开启ArkUI 界面检查器源码跳转功能。
  - 安装标志：输入bm install命令相关的选项，请参见bm install 参数。如设置"-w 360"，表示将超时等待时间设置为360秒。
- 启动参数
  - 启动：指定在安装应用后启动的Ability。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/0knw5esYQR6PhtdLmWvD_A/zh-cn_image_0000002791841260.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=67DF46EBCAB0E98A61A79B3F5397958B78B6089D51233B906CAF4CF52D58F587)
    - 空：只安装不启动任何Ability。
    - 默认 Ability：默认的EntryAbility，即module.json5文件中配置了“skills”属性的第一个ability；若无配置“skills”属性的ability，则取“mainElement”指定的ability（该ability需存在于“abilities”数组内）；若“mainElement”未指定，则取“abilities”数组内的第一个ability。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/YM0fplJ0RpGjL1cM2ZC5uQ/zh-cn_image_0000002792001236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F0511A3ABB3B77D808E8F14665501D56F8AD3CE0A9888F90A63F27A384D6B58)
    - 指定 Ability：工程中的UIAbility或ExtensionAbility。
      可以在工程中添加UIAbility或ExtensionAbility，详细请参阅[UIAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability)或[ExtensionAbility开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/extensionability-overview)。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/nggOKguLT8mezi4xAOmEDQ/zh-cn_image_0000002820681189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BF565A3D699278A7396F18409F902F8A1FFB9E6E85529DA629B354BAC73E33A)
  - 启动标志：输入aa start命令相关的选项，请参见aa start 参数。

#### 配置环境变量

如果开发者需要配置和管理应用开发环境，以及控制应用程序的行为，可配置环境变量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/zbFYn3wVT36QBfK_H-M1pg/zh-cn_image_0000002820721201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=36B577E3DE9A82338B3E323234C0D4EC3447B7CEC1AB2DE12FE11650A3E9A0F8)

点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/TSYMr9CXTd-wFhdtYSfzOg/zh-cn_image_0000002820681197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1D0D567B62466B25954E382B346E70F450C8A230BAA391AFD87DB8C0A797583)按钮，新增一行配置项。当前支持以下配置项：

- ASAN_OPTIONS：在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等，具体可配置的value请参见配置参数。若开发者未配置log_exe_name、abort_on_error，DevEco Studio将自动填充。ASAN_OPTIONS是应用级别的，只在entry和feature模块中配置生效，HAR/HSP模块配置不生效。

当配置环境变量后，**保留应用数据**覆盖安装不生效。

环境变量配置完成后，需确保环境变量已勾选。

#### 多模块调试

#### 安装多个模块

如果一个工程中同一个设备存在多个模块（如存在entry和feature模块），且存在模块间的调用时，在调试阶段需要同时安装多个模块的Hap包到设备中。此时，需要在**多包推送**中选择多个模块，启动调试时，DevEco Studio会将所有的模块都安装到设备上。

设置方法如下：

点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/PpNWn6p_RoOmL3q9_Wqz9A/zh-cn_image_0000002820681199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C55A897298C82B5187A317BF32F232A16F693BD84C99FD18962F5CC058FC643D)按钮，在菜单中点击**Application**并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Do1GoyiTTpe0QJykoEtNVQ/zh-cn_image_0000002820721205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8C8C2DD3612F6B0C4C6949A9E39F1FC4F04862963DA3FE60912AE67B870E913)按钮打开配置界面。在配置界面**通用**中，勾选**多包推送**，选择多个模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/qs1JiLZnRpedHfHl02Gjvw/zh-cn_image_0000002791841250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=941057E8C9A2DEBF35D52860F8CA738C6CF8A04CF79FA55FA9ED47DF2F960ABB)

#### 自动安装依赖

如果一个工程中entry/feature/HSP模块直接依赖其他HAR/HSP模块（如entry模块依赖HSP模块）及间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在调试阶段需要同时安装模块包及其所有依赖模块的包到设备中，此时，可以设置**自动依赖**，启动调试时会自动将所有依赖的模块都安装到设备上。

设置方法如下：

点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/dOoX9_4MRpGdN17DUTIqqA/zh-cn_image_0000002820721207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FE6586ED848E820D656A960885C559E876E9CF413BFA7285DEA33837CBD8A72)按钮，在菜单中点击**Application**并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/wzjPaQRqQTGb_29e1DR4Pw/zh-cn_image_0000002791841258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=8234DE84A2AD09E3E2FA0883567A4AE103648CFC72D79706556A0B4D7CE8C9A4)按钮打开配置界面。在配置界面**通用**中，勾选**自动依赖。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/sLl9PWB8TYmi6CMTT3fYfA/zh-cn_image_0000002791841262.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=46BE74C77589F2A751A7E987F4DF3EC6B2FE6A9AE431FAA696036CF2994810AC)

在**前置任务**中，可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/6RUVj6kYSmeT-zbb8LTP7w/zh-cn_image_0000002792001232.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA877B43E1007764128637B5A207B7DB3C0AB68159959D30AB50ADB90DFE8B27)添加应用启动前的任务，也可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/K9rcmDDoTCm-xXaRiyi1pw/zh-cn_image_0000002792001238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=33AF61AD32FE056AB5739E3DD085474A57FD278AA684C0AC2632EE905B0DF614)移除任务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/aH2qFX_9SsOiHufQMagaBA/zh-cn_image_0000002791841264.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C7B1ED35FBC541346609D4E24C7403E1C284D9C011F098D23CCE79B16E9F886)

在勾选**自动依赖**后，可以同时勾选**多包推送**，从而达到推送所有包的效果。
