---
title: "ArkTS/TS代码检查工具（codelinter）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codelinter
fileName: ide-command-line-codelinter
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 命令行工具"
updated: "2026-11-28 01:32:27"
---
# ArkTS/TS代码检查工具（codelinter）

codelinter同时支持使用命令行执行代码检查与修复，可将codelinter工具集成到门禁或持续集成环境中。

codelinter命令行格式为：

```
codelinter [options] [dir]
```

options：可选配置，请参考[表1](#table25697717185)。

dir：待检查的工程根目录；为可选参数，如不指定，默认为当前上下文目录。

| 指令 | 说明 |
| --- | --- |
| --config/-c *<filepath>* | 指定执行codelinter检查的规则配置文件，*<filepath>*指定执行检查的规则配置文件位置。 |
| --fix | 设置codelinter检查同时执行QuickFix。 |
| --format/-f | 设置检查结果的输出格式。目前支持default/json/xml/html四种格式；不指定时，默认是default格式（文本格式）。 |
| --output/-o *<filepath>* | 指定检查结果保存位置，且命令行窗口不展示检查结果。*<filepath>*指定存放代码检查结果的文件路径，支持使用相对/绝对路径。不使用--output指令时，检查结果默认会显示在命令行窗口中。 |
| --version/-v | 查看codelinter版本。 |
| --product/-p *<productName>* | 指定当前生效的product。 <productName> 为生效的product名称。 |
| --incremental/-i | 对Git工程中的增量文件（包含新增/修改/重命名的文件）执行codelinter检查。 |
| --language/-l <language> | 设置codelinter语言为cn或en。默认为en。 |
| --help/-h | 查询codelinter命令行帮助。 |
| --exit-on/-e <levels> | 指定哪些告警级别需要返回非零退出码，告警级别包括：error、warn和suggestion。若需要指定多个告警级别，级别间需要用英文逗号分开。 退出码的计算方式为：用一个3位的二进制数从高到低分别表示error、warn、suggestion告警级别。若在命令行中配置告警级别，并且代码检查结果中也包含该告警级别，则该二进制值为1，否则均为0。将二进制数转换为十进制数，则是退出码。 例如： 命令配置为--exit-on error，代码检查结果包括error、warn、suggestion三类告警，则退出码的二进制数为100，十进制数为4。命令配置为--exit-on error，代码检查结果包括warn、suggestion两类告警，则退出码的二进制数为000，十进制数为0。 |

1. 进行codelinter代码检查与修复。若您的工程存在多个product，请使用--product/-p指令，指定生效的product和执行检查的工程根目录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/sCtLHZHNRriDjdmoWXQSFw/zh-cn_image_0000002821823877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E551074CC179BC4FA45387CB43E219146FBF677CF5CD5AA94BBD6645645E8B45)
  - 在工程根目录下使用命令行工具：
    1. 直接执行 codelinter 指令。此时根据默认codelinter检查规则，对该工程中的TS/ArkTS文件进行代码检查。默认的规则清单可在检查完成后，根据命令行提示，查看相应位置的code-linter.json5文件。
      ```
      codelinter // 进行codelinter检查
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/yJFOpV91SYqKZFuSNGumtQ/zh-cn_image_0000002793023930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=25DFD75C7F67F2535B5905D86CD655B6066A6224DD45E717F7E1C73280FC1138)
    2. 执行如下命令，指定codelinter检查所使用的code-linter.json5规则配置文件，并进行代码检查。
      ```
      codelinter -c filepath // 指定执行检查的规则配置文件位置
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/iZlOZrVRQM2PhY5LIA9l6A/zh-cn_image_0000002793023928.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE0EBF5B0DA52246694569346FA549ED2A0CE8E631637A17100917ABA020C9F4)
    3. 执行如下命令，对指定工程将根据指定的规则配置文件执行codelinter检查，并对部分支持修复的告警信息进行自动修复。
      ```
      codelinter -c filepath --fix // 对工程中的告警进行修复
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/8VQbtL5NSNqra-rmiNNQvA/zh-cn_image_0000002793023926.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE3300F90D7AF71041D64949DE1071FBFAFFE85046E97FC16FB279E20BDF53C6)
  - 在非工程根目录下使用命令行工具：
    1. 执行如下命令，指定需要进行检查的工程目录或文件路径。此时根据默认codelinter检查规则，对该工程中的TS/ArkTS文件进行代码检查。默认的规则清单可在检查完成后，根据命令行提示，查看相应位置的code-linter.json5文件。
      ```
      codelinter dir [filepath] [dir1] // 指定执行检查的工程目录或文件路径。支持同时配置多个文件/文件夹路径。 filepath为待检查的文件所在位置，dir、dir1指定待检查的工程目录
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/YC3iDO7jTVeIV4gUwAUlhQ/zh-cn_image_0000002821823881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=D972D1415D4246EFEABA9E0199957195DB506B8D9EC294FE59B5F444F32FF9B9)
    2. 在指定的工程目录下，根据指定的codelinter规则配置文件进行代码检查。
      ```
      codelinter -c filepath dir // filepath为指定的规则配置文件所在位置，dir指定执行检查的工程根目录
      ```
    3. 执行如下命令，对指定工程重新执行codelinter检查，并对部分支持修复的告警进行自动修复。
      ```
      codelinter -c filepath dir --fix // 对指定工程中的告警进行修复。支持配置同时多个工程路径
      ```
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/hlDG9AR3RJiFnLc48elVgg/zh-cn_image_0000002821823879.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=9602B4E43A9FE2487097B057C4DEF4E050B2A6416C2D211D1DFAAB29BDAE24DD)
2. 如需指定检查结果输出格式（以json格式为例），执行如下指令。检查结果将在命令行窗口展示。
  ```
  codelinter [dir] -f json  //[dir]为待检查的工程根目录
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/2Xadru0aRhSfs4HVTbUhww/zh-cn_image_0000002793023932.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CA8B770CE69C42C65790A745E8A4C41CD11EECD116892A0C43FF649110CE09B)
3. 执行如下指令，指定代码检查输出格式及结果保存位置。此时将不在命令行窗口中打印检查结果，可在指定的文件存放路径下查看。
  ```
  codelinter [dir] -f json -o filepath2     // [dir]为待检查的工程根目录，filepath2为指定存放代码检查结果的文件路径
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/mgQa1tjfT2C3pLFUE4_08Q/zh-cn_image_0000002792863976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=4089D79CBF17BB2DC28D23298323BD6853069D757255DF8FCF1DEB68C8E52DFE)
