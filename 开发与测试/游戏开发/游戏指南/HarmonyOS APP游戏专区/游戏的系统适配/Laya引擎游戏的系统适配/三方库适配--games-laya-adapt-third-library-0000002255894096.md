---
title: "三方库适配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-laya-adapt-third-library-0000002255894096
fileName: games-laya-adapt-third-library-0000002255894096
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏的系统适配 > Laya引擎游戏的系统适配"
updated: "2026-10-26 08:58:34"
---
# 三方库适配

三方库一般是软件作者为了发布方便、替换方便或者二次开发的目的，而发布的一组可以单独于应用程序进行compile time或者runtime链接的二进制可重定位目标码文件。从本质上来说库是一种可执行代码的二进制形式，由于不同操作系统的本质不同，因此库的二进制是不兼容的。因此需要针对不同的操作系统对三方库进行编译。

#### 三方库编译方式

三方库集成编译主要有源码集成方式和库文件集成方式。

#### 源码集成方式

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/y7U9_PvKTIicXYDhILmr2Q/zh-cn_image_0000002382055085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B78EDBB0E37E634DB6DBFD04C670F0C0AE3B3B827BB6E5494A2D03AE9AF0D3C)

#### 库文件集成方式

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/TapFhOFvT-Gnqsnqaq6w6w/zh-cn_image_0000002382174797.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=A891D09BD87D15975E8FC44ED9C7E3FBFA87EA4D8BA8A8A507E059E01DC656F6)

您可以通过三方库文件的CMakeLists.txt中add_library方式区分集成方式，也可简单地通过目录来进行判定。

若三方库中使用不同平台文件夹来存放平台编译好的库文件即为库文件集成方式。库文件集成方式需将三方库使用HarmonyOS NDK进行编译，编译好后添加HarmonyOS目录，将库文件放到HarmonyOS目录下，如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/GETfMl01SCuakkpoWYCAdg/zh-cn_image_0000002348294584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C085C2BAB3FF84DCDFA31DF005C76CDFEC49A5C44A422291076C59E9BE6D6CD)

#### 编译指导

- 源码集成方式
  DevEco Studio使用CMake构建工具，您可参考[CMake相关语法](https://cmake.org/cmake/help/latest/index.html)自行完成源码的集成。
- 库文件集成方式
  HarmonyOS 5.0及以上系统的三方库编译使用OHOS NDK进行编译，具体请参见[OHOS NDK使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ndk-development-overview)，其中包括编译CMake构建的库、编译非CMake构建的库和编译有依赖的库相关指导。
  游戏工程编译完成后，将编译好的三方库文件复制到游戏工程对应目录即可。
  为协助您提升适配HarmonyOS 5.0及以上系统的效率，当前已提供了为HarmonyOS 5.0及以上系统快速编译、验证以及长期维护 的C/C++开源库：[HPKBUILD build script](https://gitee.com/han_jin_fei/lycium?_from=gitee_search)。您可以选择性地使用该开源项目。该项目下main目录包含目前已经进行HarmonyOS 5.0及以上系统的适配的各个开源三方库相关编译脚本，每个开源三方库编译脚本都在一个独立的目录中，其中包含：构建描述文件（HPKBUILD）、用于校验官方源码压缩包的校验值（SHA512SUM）。部分三方库由于平台差异问题，已做patch处理，故有些三方库目录下会有patch文件，详情可参考libzip目录。
