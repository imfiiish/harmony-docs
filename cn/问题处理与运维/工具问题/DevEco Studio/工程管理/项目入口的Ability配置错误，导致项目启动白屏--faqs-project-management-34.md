---
title: "项目入口的Ability配置错误，导致项目启动白屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-34
fileName: faqs-project-management-34
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:58"
---
# 项目入口的Ability配置错误，导致项目启动白屏

#### 问题现象

工程中存在多个模块，其中包括HAP模块hapA中依赖了HAR模块harA，现在选择模块hapA，然后启动项目后，应用界面呈现白屏。工程目录如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/yIvezrz1S5mha6U1q-9x6A/zh-cn_image_0000002628567966.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=473B5F8BFCF71BE2C95ED296780202F1603B680C3AA3C05B4833F931CC3B2B71)

#### 背景知识

- HAP是应用安装和运行的基本单元。HAP包是由代码、资源、第三方库、配置文件等打包生成的模块包，其主要分为两种类型：entry和feature。详情可参考HAP。
- HAR是静态共享包，可以包含代码、C++库、资源和配置文件。通过HAR可以实现多个模块或多个工程共享ArkUI组件、资源等相关代码。HAR不支持在设备上单独安装或运行，只能作为应用模块的依赖项被引用。详情可参考HAR。
- Stage模型应用程序中，HAR模块支持在配置文件中声明UIAbility组件，但不支持在配置文件中声明page页面，可以包含page页面，并通过命名路由的方式进行跳转，详情可参考Stage模型应用程序包结构选择合适的包类型。

#### 问题定位

- 在DevEco中展开HAR模块harA的模块目录，检查下是否模块创建后手动添加了UIAbility组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/OVIbH4HfRjK9Ek_AA81QVw/zh-cn_image_0000002658927287.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=A142C808D856268668AF61C46C10888C4F203D848F76A909BF1EABB25B40FC94)
- 在DevEco中依次选择“hapA”-“Edit Configurations”-“Launch Options”-“Ability”,查看项目入口的Ability配置的是否正确。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/qzM6LSF3Sf61uiwHvD89_A/zh-cn_image_0000002658807331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=39F3DAF5235968134A0277EB215AEE46F0502B07CA9D8F3C4FFE307DE642C145)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/pwQNto-pTb2pJHmGf3F6vg/zh-cn_image_0000002628408070.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=74129FD6E3A99FEA4D4CB4921121C998AFAC0C0CF8B3937A3BB7938CD5A348AA)

#### 分析结论

在选择模块hapA启动项目时，由于模块harA中手动添加并声明了UIAbility组件，而HAR模块中不支持在配置文件中声明page页面，模块hapA依赖了harA，项目入口的Ability配置成了模块harA的UIAbility，所以启动后应用呈现白屏。

#### 修改建议

在DevEco中依次选择“hapA”-“Edit Configurations”-“Launch Options”-“Ability”,将项目入口的Ability配置成模块hapA的UIAbility。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/CRm6aNcIR-CloVLalh59cw/zh-cn_image_0000002628567970.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E24C5D3FC0338446290335D51EE5DCBBAB6E35061680CF87EB5E8B90925C0D6)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/hl7pxYkpRw66UmQgYyOiHw/zh-cn_image_0000002658927289.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA452C6360D480518148BED8DF1ED277B770D2C2F2D0243452A83348EFCC697A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/n9FnXiIPTfC58pLH7Udh4A/zh-cn_image_0000002658807335.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=E258E2C8F9FCFBFBB04F59FB9236E5ADD52004030001EAE314417D2A694B3D90)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/I8kpg_KaQGy3rlNh1hqTLw/zh-cn_image_0000002628408074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAED361B0515DE807D66314A0E5ED0EADE675877C207BF02DA449CE66D34DB5C)
