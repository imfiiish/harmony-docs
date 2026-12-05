---
title: "三方库源码调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-source-code-debugging
fileName: ide-source-code-debugging
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试"
updated: "2026-11-28 01:33:52"
---
# 三方库源码调试

三方共享包分为静态共享包HAR和动态共享包HSP，两种共享包的源码调试方式有所区别，具体请查看以下指导。

#### 区分字节码HAR和源码HAR

HAR包分为字节码HAR和源码HAR，同时满足以下两个条件的是字节码HAR，否则是源码HAR，更多关于如何构建源码HAR和字节码HAR的指导请查看[构建HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-har)。

1. 查看HAR包的ets目录下存在.abc文件。
2. 查看HAR包的oh-package.json5文件，存在byteCodeHar字段并且值为true。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/yYMvqCdgR1aAYGaieaysXA/zh-cn_image_0000002821742671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C55E95BF4475F9AB505852F34A5D5F3641BE8D617EF321FD372DAF6CFA72DD28)

#### 字节码HAR调试

#### C++代码调试

如果HAP/HSP引用字节码HAR包，同时HAR包中包含C++代码，参考以下步骤对该HAR包进行调试。

1. 点击Run > Edit Configurations > Debugger > Symbol Directories页签，点击+，添加带调试信息的so文件，so文件在{ProjectPath}/{ModuleName}/build/{product}/intermediates/libs/default/arm64-v8a路径下。
  在工程级或模块级build-profile.json5中添加strip字段并设置为false，可以生成带调试信息的so文件，具体请参考[配置CPP](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-cpp#section2182144382320)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/bUAqeCkbQKmNxWVzhw_OTA/zh-cn_image_0000002792862764.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=1855973A1FBF7DC6C1B39D2F0C8EFE28BF7DB4A479A3B05C2908DEE43FAAB4DB)
2. DevEco Studio调试应用时会优先加载配置的so文件，本地so文件包含调试信息时，可以正常调试源码。由于so的源码文件信息为编译时的文件路径，若与本地的源码文件路径不一致时，需要关联源码文件，有两种方式：
  - 方式一：可以在LLDB Startup Commands页签中添加命令做映射，示例如下。
    ```
    settings set -- target.source-map {old-path} {new-path}
    ```
    - old-path：编译时的文件路径。
    - new-path：本地的源码文件路径。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/QI5KX4t3TrqgeZs9h7HVPQ/zh-cn_image_0000002792862770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C50DFFE71F30306F60C87D8F9E307B91696AB1DB8B81AE7D469618852D9D6987)
  - 方式二：当Step Into进入汇编代码后，会弹出源码关联的提示，请点击Select file，选择本地对应C++源码进行关联。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/8IzB9SDFQ6G3ULYEu0hvwQ/zh-cn_image_0000002821822679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5873181A7F9E9617F1FC23EF1BA69174C76F3A9DC68A7FB7FAC40654D96D8CE)

#### ArkTS代码调试

假如在工程A（HAR包工程）中以debug模式编译得到字节码HAR包，工程B（主工程）中引用该字节码HAR包，并且本地有HAR包的源码，要调试该字节码HAR，有两种方式：在主工程中调试或在HAR包工程中调试。

release模式编译的字节码HAR不支持调试。

- 方式一：在主工程中调试。
  1. 在主工程中导入字节码HAR对应的模块，确保模块的层级目录与HAR包工程的保持一致，例如HAR模块都在工程根目录下。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/d4jT9NLkRbqpl96hYO7bdw/zh-cn_image_0000002793022738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A92EAE59E6660435C7DA0E11F7688DA0C7345157C3C5BF044F8244C1939BBB2)
  2. 导入成功后，由于debug模式编译的字节码HAR中包含sourceMap，调试时默认会关联当前工程的源码，此时可以在HAR模块上直接添加断点。
- 方式二：在HAR包工程中调试，通过修改前缀配置进行attach调试。
  1. 在HAR包工程新建一个entry类型的demo主模块，如果主模块已存在则跳过本步骤。
  2. 在demo主模块的oh-package.json5中配置对字节码HAR包的依赖。
    ```
    // demo主模块的oh-package.json5
    "dependencies": {
      "@ohos/test_stage_ets_library": "file:./lib/test_stage_ets_library.har",
    }
    ```
    如果在demo主模块的oh-package.json5中，配置对字节码HAR模块的依赖，如file:../test_stage_ets_library，调试时可能导致断点无效。
  3. 在HAR包工程主模块中调用HAR模块的接口，确保编译后主模块的sourceMap文件中包含HAR模块的相关信息。
  4. 构建HAR包工程，打开主模块的sourceMap，根据HAR的oh-package.json5中的name进行查找，将Index文件的前缀路径记录为localUrl，例如以下的demo|test_stage_ets_library|1.0.0。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/3GIbCv99RLiOW7GKuQNFvw/zh-cn_image_0000002821822671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2248F0B21EFA05E0014BFF9389E4BAEB3EA0C0516998EDDA8C3475B8D1C3E8EB)
  5. 主工程应用在设备上运行起来后，在HAR包工程中通过attach方式对该应用进行调试，在Debug窗口获取程序加载时的前缀，记录为remoteUrl，例如以下的entry|@ohos/test_stage_ets_library|1.0.0。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/v_Punh7YRzudAgkwB3v-rA/zh-cn_image_0000002821742677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D591634731FFEEE2A250FBE729B45A39419D0908692BDE64CA60103F3EDBDCA)
  6. 点击Run > Edit Configurations > Debugger > ArkTS Source Pairs，点击+，填写前两个步骤获取到的remoteUrl和localUrl。
    - remoteUrl：应用程序加载HAR包的前缀路径。
    - localUrl：本地生成sourceMap中HAR的前缀路径。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/lEBAsme2Qs2gXgp-ZrS95g/zh-cn_image_0000002821822667.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=12CCF10AE9748CBE784B8A3F53FF7DA3EC35381DE6D31A79F9367512D17EC8D4)
  7. 在HAR包工程中重新通过attach方式对主工程应用进行调试，此时可以在HAR模块上添加断点进行调试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/_1k9jHZFTPO5xHnODhs1Vw/zh-cn_image_0000002821742675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=48809D41FC9192FF6471911CE6A4E56FA68613E89EB85BB86C7025DB89DA8837)
  如果在HAR包工程中同时配置[Symbol Directories](#section177418333199)和ArkTS Source Pairs，可同时attach调试ArkTS和C++断点。

#### 源码HAR调试

#### C++代码调试

如果HAP/HSP引用源码HAR包，同时HAR包中包含C++代码，可参考[字节码HAR](#section177418333199)进行调试。

#### ArkTS代码调试

工程中引用源码HAR包，对该HAR包进行调试，根据本地是否有源码，调试方式分别如下：

- 如果HAR包在本地没有对应源码，此时应用构建打包时引用的源码来源是工程级oh_modules目录下的源码，只能针对oh_modules下的源码进行调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/SMVQHEcfT5aF9gM9Vwq0Dg/zh-cn_image_0000002821822675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A4D85313848B729C21EBB5DBF7D2ADEB6B9E3D8DEE51CA27807F38335C8E9E3)
- 如果HAR包在本地有对应源码，调试时可关联本地源码以实现对源码的调试，有两种方式。
  - 方式一：参考字节码HAR调试。
  - 方式二：当Step Into进入oh_modules中的ets代码后，会弹出源码关联的提示时，请点击Choose Sources，选择本地对应ets源码进行关联。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/fZBi3T-4QGq_SDRR9Je7gw/zh-cn_image_0000002793022734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD2F7C30E12F99C7C5F208F9C5A6C2F8F7797517C72EC8167ABFAC718C47C253)

#### HSP源码调试

如果要调试HSP源码，需要将源码置于本地工程模块下，参考[字节码HAR的方式一](#li17359570194)进行调试。
