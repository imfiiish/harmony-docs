---
title: "代码检查工具（codelinter）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-command-line-codelinter
fileName: ide-hmos-command-line-codelinter
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 命令行工具"
updated: "2026-11-28 01:35:14"
---
# 代码检查工具（codelinter）

codelinter同时支持使用命令行执行代码检查与修复，可将codelinter工具集成到门禁或持续集成环境中。

执行命令前，需要先[配置环境变量](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-commandline-get#section14891106103319)。

codelinter命令行格式为：

```
codelinter [options] [dir]
```

options：可选配置，请参考[codelinter命令行配置](#table25697717185)。

dir：待检查的工程根目录；为可选参数，如不指定，默认为当前上下文目录。

| 指令 | 说明 |
| --- | --- |
| --config/-c *<configPath>* | 指定执行codelinter检查的规则配置文件，*<configPath>*指定执行检查的规则配置文件位置。 |
| --fix | 设置codelinter检查同时执行QuickFix。 |
| --format/-f <outputFormat> | 设置检查结果的输出格式。<outputFormat>：必须参数，指定输出格式，支持值：default（文本，默认）、json、xml、html。 |
| --output/-o *<reportFile>* | 指定检查结果保存位置，且命令行窗口不展示检查结果。*<reportFile>*指定存放代码检查结果的文件路径，支持使用相对/绝对路径。不使用--output指令时，检查结果默认会保存在命令行工具的result文件夹下。 |
| --version/-v | 查看codelinter版本。 |
| --product/-p *<productName>* | 当项目中存在多个product时，使用-p指定当前生效的product。 <productName> 为生效的product名称。 |
| --help/-h | 查询codelinter命令行帮助。 |

1. 进行codelinter代码检查与修复。若您的工程存在多个product，请使用--product/-p指令，指定生效的product和执行检查的工程根目录。
  - 在工程根目录下使用命令行工具：
    1. 直接执行 codelinter 指令。此时根据默认codelinter检查规则，对该工程中的TS/ArkTS文件进行代码检查。默认的规则清单可在检查完成后，根据命令行提示，查看相应位置的code-linter.json5文件。
      ```
      codelinter // 进行codelinter检查
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/OnnwDLMMQl-D3Zl9mag5Ew/zh-cn_image_0000002820721001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=81C5DB37F33FEBCD1B9ED10DF2B9BA080597F2FC7CCEE2B47C682EBFE6066480)
    2. 执行如下命令，指定codelinter检查所使用的code-linter.json5规则配置文件，并进行代码检查。
      ```
      codelinter -c filepath // 指定执行检查的规则配置文件位置
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/ShlNB_6ATDuG_ZNEJB_V7Q/zh-cn_image_0000002792001034.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4FA2F45FAAE7044E265F9D55FBA942A89BFDBC2B31A4382EE67F564BE9A1CEC)
    3. 执行如下命令，对指定工程将根据指定的规则配置文件执行codelinter检查，并对部分支持修复的告警信息进行自动修复。
      ```
      codelinter -c filepath --fix // 对工程中的告警进行修复
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/NyYXsXNFSTqnnikJeDMd6Q/zh-cn_image_0000002820721003.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=5547B93943646AC6381F8E15213DBF1301943ABBE9D9B70652BB0ABFD966A052)
  - 在非工程根目录下使用命令行工具：
    1. 执行如下命令，指定需要进行检查的工程目录或文件路径。此时根据默认codelinter检查规则，对该工程中的TS/ArkTS文件进行代码检查。默认的规则清单可在检查完成后，根据命令行提示，查看相应位置的code-linter.json5文件。
      ```
      codelinter dir [filepath] [dir1] // 指定执行检查的工程目录或文件路径。支持同时配置多个文件/文件夹路径。 filepath为待检查的文件所在位置，dir、dir1指定待检查的工程目录
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/KlhJa1GdTOSc2k3f2q7X8g/zh-cn_image_0000002792001032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EDA3EDAB860BE1CC5B0C8E53D1C00607ACF78445954F35A8CDEE5FB68ECB5B9)
    2. 在指定的工程目录下，根据指定的codelinter规则配置文件进行代码检查。
      ```
      codelinter -c filepath dir // filepath为指定的规则配置文件所在位置，dir指定执行检查的工程根目录
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/70W-SqDEQUuolla4kd3b2Q/zh-cn_image_0000002792001028.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9980813FE5E6D715B8DA78B9A01033507B0DEE7EED21EBCF14ED13CCBF01940)
    3. 执行如下命令，对指定工程重新执行codelinter检查，并对部分支持修复的告警进行自动修复。
      ```
      codelinter -c filepath dir --fix // 对指定工程中的告警进行修复。支持配置同时多个工程路径
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/KtPBn-UrQoCJ0Yuk427msg/zh-cn_image_0000002820720997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=82765D96AFB8A08012A864907D14852D281BCCFC9DB24A5C694B37A8A643BA58)
2. 如需指定检查结果输出格式（以json格式为例），执行如下指令。检查结果将在命令行窗口展示。
  ```
  codelinter [dir] -f json  //[dir]为待检查的工程根目录
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/Zb1bMa_AS2-fUQkIz5PZnw/zh-cn_image_0000002820680997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=04BACF4511799B53EFCCB6A6AD86F6474621B6A2CE09590192E5905E087CE14B)
3. 执行如下指令，指定代码检查输出格式及结果保存位置。检查结果不在命令行窗口打印，可在指定的文件存放路径下查看。
  ```
  codelinter [dir] -f json -o filepath2     // [dir]为待检查的工程根目录，filepath2为指定存放代码检查结果的文件路径
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/CsdY63rRQ_KSN6Amcp5DaQ/zh-cn_image_0000002820720993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=645D5C0C12180B156E8C70C60067623E70636805B720427A1A716466D154CEE4)
