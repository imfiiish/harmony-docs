---
title: "批量导入和批量移除so库"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-import-so
fileName: ide-import-so
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建"
updated: "2026-11-28 01:32:29"
---
# 批量导入和批量移除so库

从26.0.1版本开始，DevEco Studio支持批量导入和批量移除基于CMake工程构建生成的so库。若当前工程引用了其他工程模块构建的so库，开发者在当前工程中批量导入so库后，可直接查看so库的源码，实现代码阅读、断点调试与问题定位等功能，避免在多个工程间来回切换，提升开发效率。

#### 使用说明

导入其他工程模块so库时，DevEco Studio根据so库的CMake工程的构建信息，将so库的源码关联到当前工程。

CMake工程的构建目录中需包含compile_commands.json文件、CMake File API的请求文件、CMake File API的响应文件，具体说明如下：

| 文件 | 说明 |
| --- | --- |
| compile_commands.json | 编译数据库文件，用于记录每个源文件的编译命令、头文件路径和宏定义。 存放路径：构建目录/compile_commands.json。 |
| CMake File API的请求文件 | 用来通知CMake在配置阶段所需的构建信息。 存放路径：构建目录/.cmake/api/v1/query/codemodel-v2。 |
| CMake File API的响应文件 | 由CMake在配置阶段自动生成，以.json格式文件描述构建系统的结构信息，提供给DevEco Studio解析，实现代码阅读、断点调试与问题定位等功能。 存放路径：构建目录/.cmake/api/v1/reply/。 |

执行如下命令生成compile_commands.json文件和codemodel的相关文件：

1. 在工程目录内创建构建目录，如build_ohos。
  ```
  mkdir build_ohos
  ```
2. 创建CMake File API的请求文件。
  ```
  cmake -E make_directory build_ohos/.cmake/api/v1/query
  cmake -E touch build_ohos/.cmake/api/v1/query/codemodel-v2
  ```
3. CMake配置。
  ```
  cmake -S entry/src/main/cpp -B build_ohos -DCMAKE_EXPORT_COMPILE_COMMANDS=ON -DCMAKE_TOOLCHAIN_FILE="deveco安装目录/deveco-studio/sdk/default/openharmony/native/build/cmake/ohos.toolchain.cmake" -G Ninja
  ```
4. 编译。
  ```
  cmake --build build_ohos
  ```
5. 构建目录结构如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/5lcHPvnoStq2UKI7XFUYVA/zh-cn_image_0000002821742721.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B134678E96D3C572DCE2312EE68930AC203C11E7BDC8376537DFBAF74CCD7E9)

#### 批量导入so库

1. 点击左侧导航栏的**Project**展开工程目录，将需要导入的so库文件复制到模块的libs目录下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/2Swm45rpSyu5yKrlDWamNw/zh-cn_image_0000002793022776.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=9460E08C6D086194B3D9D032F02ADCCF2BEB84AC11BD1D3D117EBC228073BC5F)
2. 点击**File > Sync and Refresh Project**进行工程同步。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/cJ9p_PaoSYOlpnREc-0hiw/zh-cn_image_0000002792862814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=70100CA9BF042917B4889C094FB7246DBD970BC9EDDA17D4D75F63E1625F1DBC)
3. 在**External Libraries**上右键，点击**Import Source Code of .so Library**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ukg4lVWkRCaPYCmuJHe_iA/zh-cn_image_0000002792862804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=20B15E16CCD689CCE3464254E3EE6DD99B11C726B854E478882276E04B3FB97B)
4. 点击**.so Mapping File**尾部的文件夹图标，打开文件资源管理器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/1Gl-sq7NSJWhQ1TvSNddAQ/zh-cn_image_0000002821822717.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=02285B7B7E9D63662B76D3B0B790ACD2C411CAFA8AAE9EB2A6E12B2A22E9B930)
5. 选择CMake项目的配置描述文件codemodel-v2-xxxx.json（文件路径为构建目录路径/.cmake/api/v1/reply/codemodel-v2-xxxx.json），点击**OK**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/VqlDB1w8Rau7SPISPPY3EA/zh-cn_image_0000002821822719.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=0013E9BA23BFF4651B79F07299F57EF4BEADE39A23F41EFD1279917608B93BF6)
6. 工具自动解析并展示匹配的so库，可选择单个或多个so库，也可在搜索栏输入关键字搜索，勾选后点击**OK**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/1Vo1MiurSReWZtGrY-RyDw/zh-cn_image_0000002821822711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AEF2A6B5CDA3E48CFDFC5770F0B709944BEB4E61B96396776A32CA63499C7C2)
7. 导入完成后，点击**OK**确认。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/CCpMODoASlyXke9zEuGkIQ/zh-cn_image_0000002821822721.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A84553D89216737559A3B248EE67A178D6071B89F4881890DDC53FCFAB894D2)
8. 点击**File > Sync and Refresh Project**进行工程同步， 等待索引完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/HY8m-bpeR8GoUSFYOTte_g/zh-cn_image_0000002821742709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CC21C1D5685DD01228F4D6BE793462A9D776BAE30FB82A02C02BEFA6CC455A6)

#### 批量移除so库

1. 点击左侧导航栏的**Project**展开工程目录，在**External Libraries**上右键，点击**Remove SO**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/UlIzcKEJS1OwusWp7j_W3Q/zh-cn_image_0000002793022768.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=185FD7322CAB940F6E26B5EF2A8BCB9128F1DDCB6D173D54F23E184C70558850)
2. 在弹出的对话框中，列表仅展示已成功导入的so库，可直接勾选或通过搜索框过滤，选中需移除的so库，点击**OK**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/lLy-QbQ_QmeK2yzYnVw6cg/zh-cn_image_0000002793022780.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0613E33C1A7E39CC8CF007BAE741A75277081D3D8D842F7BCD34918B01C3A10)
3. 移除操作完成后，点击**OK**确认。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/tiOXIUhZSqChr9GYH9hgDg/zh-cn_image_0000002793022774.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ED112DB4F61621BEF1F71FDA7537639DB91CA5B8F34F6B7FC2EA50F27D0CECF)
4. 同步工程
  点击File，选择**Sync and Refresh Project**进行工程同步，然后等待索引完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/TEzCfKgOR2u540jaerzndA/zh-cn_image_0000002793022772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A9AFAED932A166D193FD31373AD80F03434F936106BB762509251290E8F487D)
