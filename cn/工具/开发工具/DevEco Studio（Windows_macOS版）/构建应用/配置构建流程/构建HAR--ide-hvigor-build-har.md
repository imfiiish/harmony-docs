---
title: "构建HAR"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-har
fileName: ide-hvigor-build-har
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 构建应用 > 配置构建流程"
updated: "2026-11-28 01:33:18"
---
# 构建HAR

构建模式：DevEco Studio默认提供debug和release两种构建模式，同时支持开发者自定义构建模式。

产物格式：构建出的HAR包产物分为包含源码的HAR、包含js中间码的HAR以及包含字节码的HAR三种产物格式。

从DevEco Studio NEXT Beta1（5.0.3.800）版本开始，默认构建字节码HAR，用于提升发布产物的安全性。

#### 使用约束

HAR自身的构建不建议引用本地模块，可能导致其他模块依赖该HAR包时安装失败，如果安装失败，需要在工程级oh-package.json5中配置[overrides](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-oh-package-json5#section13977152601510)。

#### 创建模块

1. 新建工程时选择API 10及以上的Stage模型，工程创建完成后，新建“Static Library”模块。模块创建方法可参考[添加模块](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-add-new-module)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/OQHQsjclRxu4D3lEEUcvlA/zh-cn_image_0000002793023164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=770CDD724495CF994959F6A765DCF711A7DDC990EBB2A9A8B95240D9D30D947D)
2. 编写代码。
  ```
    library  // HAR根目录
    ├─libs  // 存放用户自定义引用的Native库，一般为.so文件
    └─src
    │   └─main
    │     ├─cpp
    │     │  ├─types  // 定义Native API对外暴露的接口  
    │     │  │  └─liblibrary  
    │     │  │      ├─index.d.ts
    │     │  │      └─oh-package.json5 
    │     │  ├─CMakeLists.txt  // CMake配置文件  
    │     │  └─napi_init.cpp  // C++源码文件
    │     └─ets  // ArkTS源码目录
    │     │  └─components
    │     │     └─MainPage.ets
    │     ├─resources  // 资源目录，用于存放资源文件，如图片、多媒体、字符串等  
    │     └─module.json5  // 模块配置文件，包含当前HAR的配置信息  
    ├─build-profile.json5  // Hvigor编译构建所需的配置文件，包含编译选项
    ├─hvigorfile.ts  // Hvigor构建脚本文件，包含构建当前模块的插件、自定义任务等
    ├─Index.ets  // HAR的入口文件，一般作为出口定义HAR对外提供的函数、组件等   
    └─oh-package.json5  // HAR的描述文件，定义HAR的基本信息、依赖项等
  ```
3. 在oh-package.json5中“main”字段定义导出文件入口。若不设置“main”字段，默认以当前目录下Index.ets为入口文件，依据.ets>.ts>.js的顺序依次检索。以将ets/components/MainPage.ets文件设置为入口文件为例：
  ```
  {
    "main": "./src/main/ets/components/MainPage.ets",
  }
  ```

#### 字节码HAR

默认产物是包含字节码的HAR包，其中包含abc字节码、资源文件、配置文件、readme、changelog声明文件、license证书文件，提升发布到ohpm中心仓产物的安全性。

字节码HAR包中包含的是编译后的abc字节码，当字节码HAR被其他应用模块(HAP/HSP)依赖时，执行应用模块的编译构建，不需要再对依赖的HAR进行语法检查和编译等操作，相比源码HAR，可以有效提升应用模块的编译构建效率，提高安全性，降低代码泄露的风险。

由于构建字节码HAR需要生成二进制的格式，所以单独构建字节码HAR会比构建非字节码HAR耗时更多。

#### 收益

- 字节码HAR可以降低代码泄露的风险，增加反编译获取代码逻辑的难度。

- 采用ArkTS/TS语言开发的字节码HAR，被HAP/HSP集成时，可以减少语法检查、转换的耗时，提高构建性能。
- 字节码HAR可以减少编译时node的进程占用，有效降低内存占用。
- 通过其他代码生成工具生成的js语言HAR包，编译构建成字节码HAR后，被HAP/HSP集成时，可以减少编译阶段处理的文件和代码数量，降低内存，提高构建性能。

#### 使用场景

从功能上来说所有的源码HAR包都可以按照任意顺序切换成字节码HAR。但是由于字节码HAR编译和集成的特点，按照推荐场景或顺序来逐步切换字节码HAR可能会获得比较好的性能、内存收益。以下场景中推荐切换使用字节码HAR：

- 适用于SDK厂商对外提供SDK，以及高安全的场景，字节码HAR可以降低源码泄露的风险。
- 采用multi-repo的开发模式，在被主工程合并集成时，所有依赖的HAR均可以发布成字节码HAR，从而提高主HAP的构建效率。
- 采用mono-repo的开发模式，工程中含有单个代码文件较大，或通过代码生成工具生成的代码量较大的ArkTS/TS/JS 的二方、三方SDK(HAR包)时，可考虑将这些HAR包构建成字节码HAR。
- 对内存要求较高的场景，可以通过切换字节码HAR，降低内存的占用。
- 通过ArkTS/TS/JS编写的HAR，且在依赖链条中处于较为底层的叶子节点，含有较少的源码依赖时，切换为字节码HAR会有较好的收益。

#### 约束条件

- 字节码HAR使用的依赖需要配置在本模块的oh-package.json5的dependencies或dynamicDependencies中，如果不配置，后续字节码HAR被集成时可能会出现运行时异常。如果出现异常，部分场景可通过在hvigor-config.json5中配置ohos.byteCodeHar.integratedOptimization后重新编译，具体请参考编译行为差异说明。
- 字节码HAR的oh-package.json5中配置的依赖名和依赖包的包名（即包内oh-package.json5中的name）需要保持一致。
- 依赖字节码HAR包时，该工程的build-profile.json5中的useNormalizedOHMUrl必须设置为true。
- HAP/HSP/HAR依赖字节码HAR包时，HAP/HSP/HAR的oh-package.json5中配置的依赖名和字节码HAR包的oh-package.json5中的name需要保持一致。
- HAP/HSP/HAR代码中import使用字节码HAR包时，`import xxx from 'yyy'`的依赖名yyy要和本模块oh-package.json5中配置的依赖名保持一致（包括大小写）。
- 依赖字节码HAR包时，字节码HAR的compatibleSdkVersion不能大于工程的compatibleSdkVersion。

#### 操作步骤

1. 将工程级build-profile.json5的useNormalizedOHMUrl设置为true。
  从DevEco Studio NEXT Beta1（5.0.3.800）版本开始，工程级build-profile.json5中useNormalizedOHMUrl字段默认为true，byteCodeHar缺省默认值为true，无需执行步骤1和2。
  ```
  {
    "app": {
      "products": [
        {
           "buildOption": {
             "strictMode": {
               "useNormalizedOHMUrl": true
             }
           }
        }
      ]
    }
  }
  ```
2. 在HAR模块的build-profile.json5中，将byteCodeHar设置为true。
  ```
  {
    "buildOption": {
      "arkOptions": {
        "byteCodeHar": true
      }
    }
  }
  ```
3. 点击DevEco Studio右上角图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/iUwW1mYFTiiOKEp34V3-MA/zh-cn_image_0000002793023158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA1E19422DD7C9AFF819BD7BC6BCD09933ECBEF73C39A778EC34E91353213852)，选择**Build Mode，**默认为**<Default>**模式：在编译App时使用release模式，编译HAP/HSP/HAR时使用debug模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/q2DfiLHCTxmVJet2dbfySA/zh-cn_image_0000002821823115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC130EC98DE9F24D8A263768C8E001F933ED1CFCED9DD43E7FC6F14F1FA84123)
4. （可选）在编译模式为release时，为保护代码资产，建议开启混淆，在模块级build-profile.json5文件的release的buildOptionSet配置中，将obfuscation/ruleOptions下的enable字段设置为true。混淆相关能力和具体规则请参考[代码混淆](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-build-obfuscation)。
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
    },
    "buildOptionSet": [
      {
        "name": "release",
        "arkOptions": {
          // 混淆相关参数
          "obfuscation": {
            "ruleOptions": {
              // true表示进行混淆，false表示不进行混淆。5.0.3.600及以上版本默认为false
              "enable": true,
              // 混淆规则文件
              "files": [
                "./obfuscation-rules.txt"
              ]
            },
            // consumerFiles中指定的混淆配置文件会在构建依赖这个library的工程或library时被应用
            "consumerFiles": [
              "./consumer-rules.txt"
            ]
          }
        },
      },
    ],
    "targets": [
      {
        "name": "default"
      }
    ]
  }
  ```
5. （可选）如果开发者希望自定义打包到HAR产物中的文件，可在HAR模块的build-profile.json5文件中，配置include或exclude字段，支持glob语法。
  ```
  "buildOption": {
    "packingOptions": {
      "asset": {
        "include": ["./src/router.json5","router.json5"],    // 配置打包到HAR产物中的文件
        "exclude": ["./config/*"]     // 配置不打包到HAR产物中的文件
      }
    }
  }
  ```
  - 配置include字段时，以下目录不生效，即不会被打包到产物中：node_modules、oh_modules、.preview、build、.cxx、.test。
  - 配置exclude字段时，以下文件不生效，默认会打包：oh-package.json5。
6. 选中HAR模块的根目录，点击**Build > Make Module '<module-name>'**启动构建。
  若修改了HAR模块级oh-package.json5文件的version字段，请先执行**Build > Clean Project**操作，再重新进行Build全量构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/-6QQKozoQsSoG1TRkGTPOQ/zh-cn_image_0000002792863198.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACEC6E9A747E90875717259F7EC85FAC05A5A01984DC1701FF31C739190CCC45)
  构建完成后，build目录下生成HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/rV1bvq26TcaYYFwDKYvq6Q/zh-cn_image_0000002793023170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0A7E7378569EF296707A8496FCB00C00312FF25B0180D7A8C0AF57AB584A4A0)
  HAR包产物解压后，结构如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/OJPTjEmxRRKY_gaEPI-D4Q/zh-cn_image_0000002821743127.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7C40E9E2DEACB36CC8D22393C465E03033499E0D63BFD229A8E65FFACAD7307)

#### 源码HAR

#### 以debug模式构建

产物是包含源码的HAR包，其中包含源码、资源文件以及配置文件等，方便开发者进行本地调测，不包含build、node_modules、oh_modules、.cxx、.preview、.hvigor、.gitignore、.ohpmignore、.gitignore/.ohpmignore中配置的文件、cpp工程的CMakeLists.txt。

- 源码HAR包中包含源代码，请谨慎分发，避免造成源代码泄露。
- 如果是native工程，以debug模式构建的native产物中不包含调试信息和符号表，如需调试，请参考三方源码调试。
- 从5.0.3.403版本开始，不再建议使用相对路径跨模块引用代码文件，若历史工程存在此场景的跨模块引用，会出现warning告警，请尝试将该文件移至本模块内，再重新进行编译。
- 从5.0.3.403版本开始，以debug/release模式构建HAR的流程使用相同的语法校验规则，若历史工程出现ArkTS语法报错，请按照报错信息修改代码，以符合ArkTS语言规范。

1. 在HAR模块的build-profile.json5中，将byteCodeHar设置为false。
  ```
  {
    "buildOption": {
      "arkOptions": {
        "byteCodeHar": false
      }
    }
  }
  ```
  使用DevEco Studio NEXT Beta1（5.0.3.800）之前的版本，模块级build-profile.json5的byteCodeHar字段的缺省默认值为false，无需执行本步骤。
2. 点击DevEco Studio右上角图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/FECjr59gSGC4RS8lNPb7Lg/zh-cn_image_0000002793023172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=59CE6A03A76095C068BB2EDC6749EB3FED888F3B10CF2583058F1C131648CA63)，**Build Mode**选择**debug。**默认为**<Default>**模式：在编译App时使用release模式，编译HAP/HSP/HAR时使用debug模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/3QN1sGODQKuC0PMJISSHJw/zh-cn_image_0000002821743111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=686F4AD13EF14A1C5B08E00FDE9770F0331D564B2E07C94A6FBC3862E0103BDE)
3. （可选）若部分工程源文件无需构建到HAR包中，可在模块目录下新建.ohpmignore文件，或者在模块目录下的.gitignore文件中，配置打包时要忽略的文件，.ohpmignore文件中支持正则表达式写法，.gitignore文件中支持glob语法。DevEco Studio构建时将过滤掉.ohpmignore或.gitignore文件中所包含的文件/文件夹。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/nCFVsow4Sti5MP0Ezths-w/zh-cn_image_0000002792863222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=5267D769A58ED0CDCA13C3A7DDC676D0B00700E7097B29D1A29C1C2F51391526)
4. （可选）如果开发者希望自定义打包到HAR产物中的文件，可在HAR模块的build-profile.json5文件中，配置include或exclude字段，支持glob语法。配置include或exclude字段后，.gitignore和.ohpmignore文件将不再生效。
  ```
  "buildOption": {
    "packingOptions": {
      "asset": {
        "include": ["./src/router.json5","router.json5"],    // 配置打包到HAR产物中的文件
        "exclude": ["./config/*"]     // 配置不打包到HAR产物中的文件
      }
    }
  }
  ```
  - 配置include字段时，以下目录不生效，即不会被打包到产物中：node_modules、oh_modules、.preview、build、.cxx、.test。
  - 配置exclude字段时，以下文件不生效，默认会打包：oh-package.json5。
5. 选中HAR模块的根目录，点击**Build > Make Module '<module-name>'**启动构建。
  若修改了HAR模块级oh-package.json5文件的version字段，请先执行**Build > Clean Project**操作，再重新进行Build全量构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/NDPvl3yXScGJT5erJqpyiw/zh-cn_image_0000002821743129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=3666FE9E103E44EA23EB734A4A56974708EDDF05F7AD9A8EAA8CBA9A72E4218F)
  构建完成后，build目录下生成HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/NIDnt5BBSsSghdFjH02b8g/zh-cn_image_0000002821823123.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=DECF152EAA18EA1E1B25FA6FA45247B6F5658E62000FF27F25EDD0C156F21DF1)
  HAR包产物解压后，结构如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/iwglwyDGTSWbHn4wuRgDxA/zh-cn_image_0000002821823111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=D83A00C31C09743E79126C83461B3FD98BF1BA4ABABBF947A1E508E28845CEF6)

#### 以release模式构建

从DevEco Studio NEXT Developer Beta3（5.0.3.600）版本开始，默认不开启混淆，构建产物和debug模式相同，请参考[以debug模式构建](#section197792874110)。

为保护代码资产，建议开启混淆，开启后，构建产物是包含js中间码的HAR包，其中包含源码混淆后生成的js中间码文件、资源文件、配置文件、readme、changelog声明文件、license证书文件，用于发布到ohpm中心仓。

1. 在HAR模块的build-profile.json5中，将byteCodeHar设置为false。
  ```
  {
    "buildOption": {
      "arkOptions": {
        "byteCodeHar": false
      }
    }
  }
  ```
  使用DevEco Studio NEXT Beta1（5.0.3.800）之前的版本，模块级build-profile.json5的byteCodeHar字段的缺省默认值为false，无需执行本步骤。
2. 点击DevEco Studio右上角图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/QYhgoiicR2qZaADQHsjkdQ/zh-cn_image_0000002821743135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F1E252E2217303E9C16AE0B85B0CCBE764DD380CCCA207F9906F3A03B871393)，**Build Mode**中选择**release。**默认为**<Default>**模式：在编译App时使用release模式，编译HAP/HSP/HAR时使用debug模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/wiG9ckYASU68HkgXlcT6cQ/zh-cn_image_0000002821823137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=699E643045F2B1F1693AEC314BA094AF64209179A903445BB4509B18CA711A5C)
3. 在[编译模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section192461528194916)为release时，为保护代码资产，建议开启混淆，在模块级build-profile.json5文件的release的buildOptionSet配置中，将obfuscation/ruleOptions下的enable字段设置为true。混淆相关能力和具体规则请参考[代码混淆](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-build-obfuscation)。
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
    },
    "buildOptionSet": [
      {
        "name": "release",
        "arkOptions": {
          // 混淆相关参数
          "obfuscation": {
            "ruleOptions": {
              // true表示进行混淆，false表示不进行混淆。5.0.3.600及以上版本默认为false
              "enable": true,
              // 混淆规则文件
              "files": [
                "./obfuscation-rules.txt"
              ]
            },
            // consumerFiles中指定的混淆配置文件会在构建依赖这个library的工程或library时被应用
            "consumerFiles": [
              "./consumer-rules.txt"
            ]
          }
        },
      },
    ],
    "targets": [
      {
        "name": "default"
      }
    ]
  }
  ```
4. （可选）如果开发者希望自定义打包到HAR产物中的文件，可在HAR模块的build-profile.json5文件中，配置include或exclude字段，支持glob语法。
  ```
  "buildOption": {
    "packingOptions": {
      "asset": {
        "include": ["./src/router.json5","router.json5"],    // 配置打包到HAR产物中的文件
        "exclude": ["./config/*"]     // 配置不打包到HAR产物中的文件
      }
    }
  }
  ```
  - 配置include字段时，以下目录不生效，即不会被打包到产物中：node_modules、oh_modules、.preview、build、.cxx、.test。
  - 配置exclude字段时，以下文件不生效，默认会打包：oh-package.json5。
5. 选中HAR模块的根目录，点击**Build > Make Module '<module-name>'**启动构建。
  若修改了HAR模块级oh-package.json5文件的version字段，请先执行**Build > Clean Project**操作，再重新进行Build全量构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/WEjNoBWITumPUuHU1yi-EA/zh-cn_image_0000002821823121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F645E116FC1CC3A348B3050C337BF653D148431DDB7C87070293D95ADE3D5D7)
  构建完成后，build目录下生成HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/_7EMpESVRV2WCOGoIl7WFg/zh-cn_image_0000002792863220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EB7F0DE3F86510F5EBBEEAEE32B7320CAF59A90BC2A8D9A18A8DF1671963FB1)
  HAR包产物解压后，结构如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/7TM1czSbQ7y84aA2ZtcaEw/zh-cn_image_0000002821823117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E5BF39EC1C3DEB3D1455FE79D8C39C4C495F960A7E7FD24B87779206C3C5512)

#### 对HAR进行签名

DevEco Studio在构建HAR流程的基础上，支持对HAR进行签名。签名后的HAR包后续可用于接入生态市场，接入流程请参考[上架SDK说明与指南](https://developer.huawei.com/consumer/cn/doc/start/dev-mall-marketplace-sdk-entry-explain-and-guide-0000002411013129)。

1. 该能力只在Compatible SDK 5.0.0(12)及以上版本的SDK中支持。

2. 该能力需开启Hvigor的Daemon能力，请确保当前工程开启了Daemon，打开**File > Settings**（macOS为**DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Build Tools > Hvigor**，勾选字段**Enable the Daemon for tasks**。

1. 在hvigor-config.json5中，开启构建签名HAR开关：
  ```
  {
    "properties": {
      "ohos.sign.har": true
    }
  }
  ```
2. 配置工程签名信息，配置流程请参考[配置签名信息](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app#section793484619307)。
3. 选中HAR模块的根目录，点击**Build > Make Module '<module-name>'**启动构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/8G9w_5GBQnqiPOnzPy2USQ/zh-cn_image_0000002821823125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=B30E1417BE25B5466211DFFC2F4315C9ADCED1D78E339F723AD16563A90B6724)
  构建完成后，build目录下生成签名HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/JFsbexPqRVO1CFdz5-84RQ/zh-cn_image_0000002821823105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=25B44408E47AAAE5E3CB050F86FD8B4E4D6BC864305283FD1055E7C217121C4C)

#### 多HAR合并打包

SDK厂商在对外发布SDK（HAR包）时，有时需要隐藏内部实现细节及依赖，仅暴露必要的接口。从26.0.0版本开始，Hvigor支持将字节码HAR及其所有依赖合并打包，生成一个无外部依赖、可直接使用的独立HAR包。

#### 配置方法

在HAR模块的build-profile.json5文件中，配置bundle字段可以实现多HAR合并打包的能力。bundle下包含bundledDeclare和bundledAllDependencies两个字段，是[bundledDependencies](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile#section8368152412552)的增强版。使用时，不能同时配置bundle和bundledDependencies。

```
// HAR模块build-profile.json5
"buildOption": {
  "arkOptions": {
    "bundle": {
      "bundledDeclare": true,
      "bundledAllDependencies": true
    }
  }
}
```

| 字段名称 | 类型 | 可选/必选 | 含义 |
| --- | --- | --- | --- |
| bundledDeclare | 布尔值 | 可选 | 构建字节码HAR或HSP时，是否生成bundle化的声明文件。 true：生成。false（缺省默认值）：不生成。 说明： bundledDeclare开启后，产物HAR中，默认只会生成oh-package.json5中main字段和oh-exports字段所指向源码文件的声明文件。如未配置oh-exports字段，则只生成main字段源码的声明文件。 |
| bundledAllDependencies | 布尔值 | 可选 | 构建字节码HAR时，是否将所有依赖打包到产物中。 true：打包。false（缺省默认值）：不打包。 |

- bundledAllDependencies会将dependencies和dynamicDependencies所有依赖都打包，而bundledDependencies只会将dependencies和dynamicDependencies依赖的源码HAR打包。
- bundledAllDependencies为true，devDependencies中配置的HAR包的资源/so不会打包。
- bundledAllDependencies为true，bundledDeclare也必须配置为true。
- bundledAllDependencies为true，且hvigor-config.json5的ohos.byteCodeHar.integratedOptimization为true时，工程级oh-package.json5中的本地模块依赖的资源/so不会打包。
- bundledAllDependencies为true，依赖中不支持配置HSP类型的依赖。
- bundledAllDependencies为true，若依赖没有被调用，则最终会被裁剪，不会打包到最终的HAR中。

#### 使用效果说明

关于bundledDeclare字段的使用效果，示例代码如下：

```
// oh-package.json5
"dependencies": {
  "shop": "1.0.0"
}
```

```
// Index.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```

- bundledDeclare不配置，或配置为false时，编译的字节码HAR或者编译HSP生成的HAR中的声明文件如下：
  ```
  // Index.d.ets
  export { live } from './src/main/ets/components/Live';
  export { shop } from 'shop';
  ```
- 配置bundledDeclare为true后编译：
  ```
  // Index.d.ets
  export declare function live(game: string): void;
  export declare function shop(product: string): void;
  ```

关于bundledAllDependencies字段的使用效果，示例代码如下，以live模块为例：

```
// oh-package.json5
"dependencies": {
  "shop": "1.0.0"
}
```

```
// Index.ets
export { live } from './src/main/ets/components/Live';
export { shop } from 'shop';
```

将bundledAllDependencies配置为true（此时bundledDeclare也必须配置为true）编译，除了Index.d.ets会被bundle合并外，依赖的shop源代码文件也会被合并到live的modules.abc中，资源文件/so文件也会合并打包到live包中。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/cpKtWgLvS_CEjB84J6lV3Q/zh-cn_image_0000002793023178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E2D9C4266D7D4ADCFF9FBACE2F6B5CF6775F254DE5D0A80FAC19E9F60B2C77E)

配置bundledAllDependencies为true后，HAR包的oh-package.json5中的dependencies也会被消除：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/1flZfsj9QNqKzHjGPI9KTw/zh-cn_image_0000002793023176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=8280E6F2F7B464A8B3162CC81E407F80CD425B71F712CF4288FE57D314F0C91C)

#### 字节码HAR定制修改部分源码的实践

SDK使用方在使用SDK时，有时希望对SDK进行定制化开发，以满足自身业务诉求。针对该场景，从DevEco Studio 6.0.2 Beta1版本开始，提供替换abc中部分文件的能力。SDK提供方提供SDK（字节码HAR包）和部分源码文件，SDK使用方修改源码文件后，编译时Hvigor会替换掉SDK中的同名文件。

#### 使用约束

SDK使用方修改源码文件时，需要遵循以下约束条件。

**修改范围约束：**

- 从提供方拷贝过来的文件名、资源名、方法名：支持新增，不支持修改、删除。
- 不支持C++源码的修改替换。
- 仅支持HAR的源码修改，不支持HAP和HSP的源码修改替换。

**工程配置约束：**

- hvigor-config.json5文件的properties下不能将ohos.compile.lib.entryfile配置为true。
- 如果工程中存在其他模块引用了提供方SDK，则需要在工程级oh-package.json5文件中配置overrides字段，改成本地依赖方式。
- 不允许额外修改HAR模块的配置文件，包括oh-package.json5和module.json5。

**其他：**

- 使用该功能后，会遍历源码目录，将.d.ets和.d.ts文件打包到HAR产物中，请不要将重要信息存放在.d.ets和.d.ts文件中。

#### 操作步骤

**SDK提供方：**提供SDK（即字节码HAR包），并提供待修改部分的源码文件。

**SDK使用方：**

新增HAR模块A，要求模块A的packageName（oh-package.json5的name字段）和moduleName（module.json5的name字段）与提供方的SDK相同，将模块A中的MainPage.ets源码文件删除，并拷贝提供方SDK中所有的声明文件、需要修改的源码文件、abc文件、和资源相关文件到模块A中，具体如下。

1. 源码：
  1. 声明文件：将src/main/ets目录拷贝到模块A中，保持原目录结构不变。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/lVpUBimCT8qZGuMIKj3VRQ/zh-cn_image_0000002792863196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDC498EF77CC602E4EFC414356E2E56627225525A27853E83773CE2D83594D6B)
  2. 需要修改的源码：按照提供方SDK中的目录层级增加需要修改的源码文件，保持和提供方目录结构一致。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/pzMSUikSRS269EgR1uQKuw/zh-cn_image_0000002821743131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E71E43FD3AEB4DFC3BFDF5E94E2721FF287600F2C1A5A95FF10A458E861EA02)
2. 资源文件：
  使用提供方SDK中的resources目录覆盖模块A中的resources目录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/2QwLJeT9SCyiaXGSxCa2KA/zh-cn_image_0000002793023186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF1C515A8EBFDD209E3F8E76BCE9840D67255B5D3675B73663B64E7D71AA7E98)
3. 配置文件：
  1. 将提供方SDK的依赖配置（oh-package.json5中的dependencies字段）拷贝到模块A的依赖配置中。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/w88pHLZCQSWN6O0dsAb3fg/zh-cn_image_0000002793023168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B546B87463F104341E76EBC95D1068D601FF5F5B1B5E2169939E97B90695E32)
  2. 如果需要修改ability的srcEntry文件，就需要将提供方SDK中module.json对应的ability字段拷贝到模块A的module.json5的abilities中，再对ability的srcEntry文件进行修改。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/hx7arYy4SzKjNqXVXw8BIw/zh-cn_image_0000002821823101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD6FAC99E7C6F6435A3FD5A05C46706E48926A0BEB94581A173C5E91FFB72DF5)
4. abc文件：
  将提供方SDK中的modules.abc文件拷贝到模块A目录下，并在模块A的build-profile.json5文件中新增customizedOptions > basePackage字段，指定abc文件的相对路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/ySYW494HTYmmbG1pvQHnXA/zh-cn_image_0000002821743097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=436B77960F410A0FE4DAB072F790F2C76130D0F2A3F38A55E048AA782180F0CA)
  ```
  "buildOption": {
      "packingOptions": {
        "customizedOptions": {
          "basePackage": "./basePackage/modules.abc"   // 相对路径
        }
      }
    },
  ```
5. 混淆规则：
  模块A的混淆规则需要继承提供方SDK中的混淆规则。建议提供方SDK关闭混淆，如开启，模块A需要配置以下保留选项。
  1. 将MainPage和需要修改的文件名配置保留选项。
  2. 中间自动生成的文件moduleInfo.ts及其父目录均需要配置保留选项。
6. 修改代码后，选中模块A，点击菜单栏Build > Make Module 'xxx'，编译出修改后的字节码HAR。
