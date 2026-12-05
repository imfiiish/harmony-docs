---
title: "构建HAR"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-har
fileName: ide-hmos-hvigor-build-har
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 构建应用 > 配置构建流程"
updated: "2026-11-28 01:35:55"
---
# 构建HAR

构建模式：鸿蒙电脑DevEco Studio默认提供debug和release两种构建模式，同时支持开发者自定义构建模式。

产物格式：构建出的HAR包产物分为包含源码的HAR、包含js中间码的HAR以及包含字节码的HAR三种产物格式。

DevEco Studio默认构建字节码HAR，用于提升发布产物的安全性。

#### 使用约束

HAR自身的构建不建议引用本地模块，可能导致其他模块依赖该HAR包时安装失败，如果安装失败，需要在工程级oh-package.json5中配置[overrides](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-oh-package-json5#zh-cn_topic_0000001792256137_overrides)。

#### 创建模块

1. 新建工程，工程创建完成后，新建“Static Library”模块。模块创建方法可参考[添加模块](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-add-new-module)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Wx3BMimlQNiEDYYeGNzEvA/zh-cn_image_0000002820721257.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB29B684A49EF3232F8CAC4F7904B602955BCE53C54ECD95883345A44CD8B252)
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
  工程级build-profile.json5中useNormalizedOHMUrl字段默认为true，byteCodeHar缺省默认值为true。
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
3. 点击DevEco Studio界面上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/4k2YNghGQP6oJ74shjI7IQ/zh-cn_image_0000002792001284.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5EC818A59EEF6C280595DCDECF4660E54989ED815DEEA06A0C7C9BE6CA1D332)右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/dpkdvuIsQpOeBElgQah7Kg/zh-cn_image_0000002791841312.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D58EFFB4D964748A8FC01625C16572F9388305A382F687C61D3BC9653E4FE88)，选择**Product配置** **> 构建模式**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/9p9Fxk71RmWpK1t0MQX17Q/zh-cn_image_0000002820721265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EC2950F79AE9B1E7ED20072ABC7928A00EFAECA33F8F0F9B17B57C615E0AF57)
4. （可选）在构建模式为release时，为保护代码资产，建议开启混淆，在模块级build-profile.json5文件的release的buildOptionSet配置中，将obfuscation/ruleOptions下的enable字段设置为true。混淆相关能力和具体规则请参考[混淆加固](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-build-obfuscation)。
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
              // true表示进行混淆，false表示不进行混淆。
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
6. 选中HAR模块的根目录，点击鼠标右键**> 构建模块**启动构建。
  若修改了HAR模块级oh-package.json5文件的version字段，请先执行**构建 > 清理项目**操作，再重新进行构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/1mHRHXWwTZel2_eOC3-e5Q/zh-cn_image_0000002820681259.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=078D87C7823961BD11A89E4CB8AEAC01CBBDDB6CEECE1CF8EB0955AE0B290EDF)
  构建完成后，build目录下生成HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/UwHMT5J2TzKg0X7FJ4HPSg/zh-cn_image_0000002820721263.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C8628608411EACE9090ABC827FF75DCB426B33A2AF0BC3FEA755B0C494771DB)
  HAR包产物解压后，结构如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/5iI9dr8URAqS17OJnf4K_g/zh-cn_image_0000002792001292.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8733C9C49D30871022900A7DA8872C0633424B3EA8292A8D1AD2AFC6C007DF7)

#### 源码HAR

#### 以debug模式构建

产物是包含源码的HAR包，其中包含源码、资源文件以及配置文件等，方便开发者进行本地调测，不包含build、node_modules、oh_modules、.cxx、.preview、.hvigor、.gitignore、.ohpmignore、.gitignore/.ohpmignore中配置的文件、cpp工程的CMakeLists.txt。

- 源码HAR包中包含源代码，请谨慎分发，避免造成源代码泄露。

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
2. 点击DevEco Studio界面上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/XW1nGy9PRR6sy1bu36Wnlg/zh-cn_image_0000002820681255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D861DA61C8B6C536BD3A96BA6552A2B294BBC05146901CBF28F4BC946474D220)右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/9QG3q2DLQ9ij2-iP9KfuVQ/zh-cn_image_0000002791841322.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D73667202DAC345E0D9C014C34AA8198AA532C181AEE223F56FB0C182CDA34)，选择**Product配置**，**构建模式**选择**debug**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/U_rAe3jjTR6CEqzQPdXvLg/zh-cn_image_0000002791841314.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EBDF27CF19A4E514BD181F05EB0605743843E3AF036D0A9737C32C8C44D274E)
3. （可选）若部分工程源文件无需构建到HAR包中，可在模块目录下新建.ohpmignore文件，或者在模块目录下的.gitignore文件中，配置打包时要忽略的文件，.ohpmignore文件中支持正则表达式写法，.gitignore文件中支持glob语法。DevEco Studio构建时将过滤掉.ohpmignore或.gitignore文件中所包含的文件/文件夹。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/YZyhRAoWTrmPgNLPw4WyQQ/zh-cn_image_0000002820681247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3536B546740A8FB3989AF16D138D5C368FCA5B501E310F1187F4F8275E4C8443)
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
5. 选中HAR模块的根目录，点击**鼠标右键 > 构建模块**启动构建。
  若修改了HAR模块级oh-package.json5文件的version字段，请先执行**构建 > 清理项目**操作，再重新进行构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/PNNMqxmKS4Wx6eKXUWn4Pw/zh-cn_image_0000002791841310.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB7E35FE827EFA07268EC3C4BAE91FCE14D56DCD4B660487A64DB9FFB1FD57E5)
  构建完成后，build目录下生成HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/dxGGqrQ9S-KKHXazfDr_-A/zh-cn_image_0000002820721255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DF7ED6B65F37FEF503BD58453D9F3E47BE89467D0DEA6850B5B8BF83B57B660)
  HAR包产物解压后，结构如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/_qW8ihw6QhyVLzOF3kTErw/zh-cn_image_0000002791841318.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=72593C95FB5DBD0FE6CF6C084B1F15CE5A29E79281757F09758F77769EE36F45)

#### 以release模式构建

DevEco Studio默认不开启混淆，以release模式构建时，构建产物和debug模式相同，请参考[以debug模式构建](#section197792874110)。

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
2. 点击DevEco Studio界面上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ZJ8j7eyPSDmKsnMmT5s0dg/zh-cn_image_0000002792001298.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=257F66EC9461288D2D9BAC40C8A6023158D41CD852597ADDC8BA3BEA61E34789)右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/TpSTsUCrSqS76iVErconrg/zh-cn_image_0000002791841320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBC1B358A0DF9E760172BE9CCE530BC18C7A7CB7B1150804DBB408163109903A)，选择**Product配置**，**构建模式**选择**release**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/hAVGw0Q3T02RG28F2qL6mw/zh-cn_image_0000002820721259.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=241CB5998653FD32BD2145AC57E6AC5F909C1D5E3811E6780F09544FC3FEAABC)
3. 在构建模式为release时，为保护代码资产，建议开启混淆，在模块级build-profile.json5文件的release的buildOptionSet配置中，将obfuscation/ruleOptions下的enable字段设置为true。混淆相关能力和具体规则请参考[混淆加固](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-build-obfuscation)。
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
              // true表示进行混淆，false表示不进行混淆。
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
5. 选中HAR模块的根目录，点击鼠标右键**> 构建模块**启动构建。
  若修改了HAR模块级oh-package.json5文件的version字段，请先执行**构建 > 清理项目**操作，再重新进行构建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/oNh_hlv2SESuvA-6yt229A/zh-cn_image_0000002792001294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=08AD80E0A9CDDE30C544726E5E4677A29B22C44E137ED0891C72076F9A014CFB)
  构建完成后，build目录下生成HAR包产物。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/kUtUjPzpSUOPYz8oZZYhjg/zh-cn_image_0000002820681249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1EBD15991CD44F95E6111E169FA5C05F3BAE9E1218FA7DF485770A5C4D1B922)
  HAR包产物解压后，结构如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/PJjo-A2ZRb-FjQGFexgoug/zh-cn_image_0000002792001290.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=17C9CEE568A312A10A4ED563D6A761834D2C1C3B9473D653010112A18AB83786)

#### 多HAR合并打包

SDK厂商在对外发布SDK（HAR包）时，有时需要隐藏内部实现细节及依赖，仅暴露必要的接口。Hvigor支持将字节码HAR及其所有依赖合并打包，生成一个无外部依赖、可直接使用的独立HAR包。

#### 配置方法

在HAR模块的build-profile.json5文件中，配置bundle字段可以实现多HAR合并打包的能力。bundle下包含bundledDeclare和bundledAllDependencies两个字段，是[bundledDependencies](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-profile#section8368152412552)的增强版。使用时，不能同时配置bundle和bundledDependencies。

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/pnQkGBcWRy6AKddzb3PhRQ/zh-cn_image_0000002820681253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=06ABFF8338CB2525F677025E4CAF28421CBFA8EDAA179EDB5E94286CE23CCD58)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/rpXZWAwXQ5mQ7DozN4-9Tg/zh-cn_image_0000002792001288.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=614125F937EDE7819D79253E3A52DF16A7BBD384B18C33786333D064346F3528)

配置bundledAllDependencies为true后，HAR包的oh-package.json5中的dependencies也会被消除：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/ahE36CUQT86q6lwdQ1KAxw/zh-cn_image_0000002820681257.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=03FBCD537BF5DD3A008B2EDC6C1C1847AA96535A62CE3AC7E6F29A96F267CCA2)
