---
title: "使用断点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-breakpoint
fileName: ide-hmos-debug-arkts-breakpoint
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:36:14"
---
# 使用断点

鸿蒙电脑DevEco Studio ArkTS代码调试支持行断点、日志断点等多种不同类型的断点，这些断点可以触发不同的操作。

#### 行断点

行断点是最常见的类型，用于在指定的代码行暂停应用的执行。在暂停时，可以检查变量，对表达式求值。然后逐行执行，以确定运行时错误的原因。

如需添加行断点，请按以下步骤操作：

1. 找到需要暂停执行的代码行。
2. 点击该代码行的左侧边线。当设置断点后，相应的代码行旁会出现断点图标，如图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/beDF4uJmQzu4siWaW0N75w/zh-cn_image_0000002820681095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3037E255BF08EE627B19A3D1A1105F4A6E1855B4CD005139361E243DFC81CDC9)
  在设置的断点红点处，鼠标右键选择**编辑断点**，在表达式输入框中设置表达式作为条件。此类断点仅在满足特定条件时暂停应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/HSeMx5wPQayzGXCnhBdMCg/zh-cn_image_0000002820721101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8D6E22637777DD000B9BB79E4277774DBF0E81E491FEEC1EC92BA1694C92047)
3. 点击调试图标 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/MWOsKYeMRZCW_iiukoyckg/zh-cn_image_0000002791841160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A29520E8D1A1F57125E1CD7FCD501EDD093BA5AA30FF44D188C6F6C31CAF17CC)，开始调试。如果应用已经在运行，请点击附加调试图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/HRfnHL0fTAiTatrX1yC0uQ/zh-cn_image_0000002820681099.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=10EBF09185BE9548DBC51587673C9C3645FF79D42A881D79366CB9DC6609A47F)。
  当应用运行到断点处，会在断点处停住，并高亮显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/4h51THZJRoGeFvqYu1EJqg/zh-cn_image_0000002792001140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2874F870297B2843C3ACAB0F08DCB5077D3335FF6BAB2E4F906C799C96C953C1)

#### 日志断点

日志断点可以帮助开发者减少在业务代码中添加额外的日志代码。在编辑器行号侧边栏单击鼠标右键，选择**添加记录点**设置日志断点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/U7hmKmkRRwevEShnpR-Tew/zh-cn_image_0000002791841162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DF31968A7080553D7DA5E017CF0B05994FD902DC69544D8CD345F144374633A)

在日志消息输入框中添加需要记录的模板字符串表达式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/RB_oxf23S2KhltEcZUIC1A/zh-cn_image_0000002820721105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C2C0663E21BDA768E6762325D796CC750212EA1C4585F107D948670B9FA0E0D)

#### 临时断点

临时断点允许开发者在光标停留处设置断点，点击调试器![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/ihDI5R1eS3O3MXLu7tsxdQ/zh-cn_image_0000002820681093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5693DA22557196C8D747E78772FB9EAFAB1F2BC7CE94424B0765E65EF72E0524)图标，断点运行至光标停留处。该断点只生效一次，生效后该断点会被删除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/BQpg9qBqQ0-jn-QmhFzV3Q/zh-cn_image_0000002791841158.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D713EF82D38CE6730D3B6C46B7E9A1D81E3B17F84DA8AA034643F8C323CBDCA)

#### 命中数断点

命中数断点允许开发者设置断点命中次数，当达到命中次数时才会触发断点。在编辑器行号侧边栏单击鼠标右键，选择**添加命中数断点**，在输入框中输入命中次数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/kmrzW6ohTZeIkRtlXaX_lQ/zh-cn_image_0000002791841164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=59B1AAF3874B07DF1C660B3D32F182FC33D80ECD8BFF753A2249A4DCE4790FA6)

#### 异常断点

异常断点会在应用执行时发生异常的地方暂停应用。在[断点管理](#section168791742202819)中，勾选**Caught Exceptions/Uncaught Exceptions**，开启异常断点。

- Caught Exceptions："caught" 表示已被捕获的异常。当程序执行到已捕获的异常时，它会被捕获并由catch语句块进行处理，程序可以继续执行。
- Uncaught Exceptions："uncaught" 表示未捕获的异常，当程序执行到未捕获的异常时，它会停止运行并抛出错误。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/0R7c-6MqTZS8K4j9SFqrdQ/zh-cn_image_0000002792001136.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABC37D60039086E3D56A457D84C21238BF7BCF5C1B01E386DDEF2FC0AD3DD3C9)

#### 断点管理

点击编辑器左侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/otDyECTaQwmcJwKYO2fV-w/zh-cn_image_0000002820681101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A9471601AF3A3D024ADE654E1D532F91506A9564E402EF5BEB39578083291D9)图标，打开断点管理界面进行断点管理。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/P3j6cFuMS_iQyVY9bCxKyA/zh-cn_image_0000002792001134.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=92E39E482462E24A9412C76F86B1196804D24F97663EB122387C0CD1757BB096)

#### 批量操作断点

在断点管理窗口中，**Ctrl + 鼠标左键**可以选择多个断点。选中后点击鼠标右键，选择**全部禁用**、**全部启用**或**全部删除**可对断点批量禁用、使能或移除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/n6S-68UFSLegd0cGrjVQBA/zh-cn_image_0000002792001132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=00CDCEE20740E75EFB1B9C00768540F8B8824344E867D32D6AF788F4BD06F209)
