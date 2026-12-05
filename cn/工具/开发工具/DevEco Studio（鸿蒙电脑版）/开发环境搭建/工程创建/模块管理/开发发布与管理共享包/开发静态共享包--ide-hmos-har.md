---
title: "开发静态共享包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-har
fileName: ide-hmos-har
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 开发环境搭建 > 工程创建 > 模块管理 > 开发发布与管理共享包"
updated: "2026-11-28 01:36:12"
---
# 开发静态共享包

HAR（Harmony Archive）是静态共享包，可以包含代码、C++库、资源和配置文件。通过HAR可以实现多个模块或多个工程共享ArkUI组件、资源等相关代码。HAR不同于HAP，不能独立安装运行在设备上，只能作为应用模块的依赖项被引用。

接下来，将简单介绍库模块的工程结构，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/1ndfX01QT3yBwnETzkPz1g/zh-cn_image_0000002792000854.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F52AC1FF7D1562A8EF17C8F2E32847440664F80F17DCBA00A7A10EDFF624BE38)

相关字段的描述如下，其余字段与Entry或Feature模块相关字段相同，可参考[C++工程目录结构](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-project-structure#section181711599584)。

- libs：用于存放.so文件。
- src > main > cpp > types：用于存放C++ API描述文件，子目录按照so维度进行划分。
- src > main > cpp > types > liblibrary > Index.d.ts：描述C++接口的方法名、入参、返回参数等信息。
- src > main > cpp > types > liblibrary > oh-package.json5：描述so三方包声明文件入口和so包名信息。
- src > main > cpp > CMakeLists.txt：CMake配置文件，提供CMake构建脚本。
- src > main > cpp > napi_init.cpp：共享包C++代码源文件。
- Index.ets：共享包导出声明的入口。

本文将介绍如何创建库模块、如何编译共享包、如何引用共享包资源，以及如何发布共享包。

#### 创建HAR模块

1. 点击菜单栏选择新建 > 模块，在工程中添加模块。
2. 在新建模块界面中，选择Static Library。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/L6MlUs9OQFCHpty9acg39Q/zh-cn_image_0000002820685199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=304111D940ED34B9B15D4F557D050125C469DD5A3D60E5BCC9619CB5D420A7CE)
3. 在模块信息界面中，设置新添加的模块信息，设置完成后，单击确认完成创建。
  - 模块名：新增模块的名称。
  - 设备类型：支持的设备类型。
  - Enable Native：是否创建一个用于调用C++代码的模块，勾选表示创建，未勾选表示不创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/s7fUFdNmRPC_ar4nes8isw/zh-cn_image_0000002792005298.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=35099B566022A6826F2062592B81724920613427A98CACE1DB66C8BFCFF7E361)
  创建完成后，会在工程目录中生成库模块及相关文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/xk0MWbpvSUaQFwuFPIED3A/zh-cn_image_0000002792000856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=78AE5602E7B5EF402D469C7950B47BF9D5F914BE01E357CD68ABB2A81D4096B6)

#### 编译HAR模块

开发完库模块后，选中模块名，然后通过鼠标右键，点击**构建模块**，生成HAR。

HAR可用于工程其它模块的引用，或将HAR上传至ohpm仓库，供其他开发者下载使用。若部分源码文件不需要打包至HAR中，可通过[创建.ohpmignore文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-profile#section1744183710558)，配置打包时要忽略的文件/文件夹。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/Oay7sKTARR2tCHNoUWXrSQ/zh-cn_image_0000002792000858.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D80CA930EEABEF45F198B7CA65F009321D237C16E8A44FF1DAF196535BEB337F)

编译构建的HAR可在模块下的build目录下获取，包格式为*.har。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/VXz6Mai8SoCvkhc63_gAlA/zh-cn_image_0000002820720827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=D95EE910B3584186DAD18CC2BC7D7A9A62D1F6F32D8D02861EDE818A34B358B3)

在编译构建HAR时，请注意以下事项：

- 编译构建HAR的过程中，不会将模块中的C++代码直接打包进.har文件中，而是将C++代码编译成动态依赖库.so文件放置在.har文件中的libs目录下。
- 在编译构建HAR的过程中，会生成资源文件ResourceTable.txt，以便编辑器可以对HAR中的资源文件进行联想。因此，如果不使用鸿蒙电脑DevEco Studio对HAR进行构建，则DevEco Studio的编辑器会无法联想HAR中的资源。
