---
title: "日志分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-setup-hilog
fileName: ide-hmos-setup-hilog
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析"
updated: "2026-11-28 01:35:21"
---
# 日志分析

鸿蒙电脑DevEco Studio提供了“**日志****>****HiLog**”窗口来查看设备当前所有应用实时打印的日志信息。点击DevEco Studio底部![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/h353JlAvQSClAMH0fxMg_A/zh-cn_image_0000002820720897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B46C6D7EC27B5715BB41C40918548FC136CE91657962092742254DC2F9E182CC)图标打开日志面板并点击**HiLog**，进入HiLog日志面板。

HiLog默认显示的日志为以下6个部分：

| 第一列 | 第二列 | 第三列 | 第四列 | 第五列 | 第六列 |
| --- | --- | --- | --- | --- | --- |
| 时间戳 | 进程ID和线程ID | 日志标签 | 应用包名 | 日志级别 | 日志内容 |

开发者可通过设置包名、日志级别和搜索关键词来筛选日志信息，还可以使用自定义日志显示格式、日志导出、显示最新日志等功能。

HiLog窗口左侧各个按钮的作用为：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/4UIjzxKIQi-VUezm1MloSA/zh-cn_image_0000002792000928.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E71B0EB0030769939471455625D1D326E29096D30A0E217EFE2EE60F9C9C8CA)：当该按钮处于选中状态时，日志自动换行显示，否则日志按行显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/zA4RTVWgQDyj7J5ZVrXOrg/zh-cn_image_0000002820720903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E5C57E533150758B64EEED8398A7B4A3ACE2B8D27CFCC661275FBC83831BB51)：当该按钮处于选中状态时，日志自动滚动到窗口底部，否则停留在当前日志显示处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/BmmDmfA-Spm7a1a1DvzLBg/zh-cn_image_0000002820680887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0A81719AAE8B552A4A05675AD4C98328748680BA1A4512F87EB2269FDC81865)：单击该按钮可以清空窗口日志和设备缓存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/yIQ4GmQGSXOqtKckp1nwEw/zh-cn_image_0000002820680889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=51A11B7DF1A03097BC4B01289B77616D79153735B0FF11DDBB968B761FC51994)：单击该按钮可以对当前选择的设备屏幕进行截屏，并保存在本地。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/qxce-M70TxW5mUB_DVMNYg/zh-cn_image_0000002792000920.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=31227799B1AA5194B4CA3BF2CFA4F1438A41CBF02EFB54424C61197C1A2E375B)：单击该按钮可以保存日志缓存到指定文件。

#### 过滤日志

#### 按关键字过滤日志

在HiLog搜索框中输入需要过滤的信息，即可过滤所有包含此信息的日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/AINM-LbpQvuwF6T7Is9Wrw/zh-cn_image_0000002820720891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1719CB7C27574896C6FACF730422912540B72539D6E84902884447709C6607AB)按钮表示是否区分大小写，![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/mr5ilwlQTkmt83xT4U69qA/zh-cn_image_0000002820720895.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAD8BCC3E9D1B01DD5CE01FB49D5BEA8A5D830E2B7D49FA554775D2C0D082264)按钮表示是否按照正则表达式匹配过滤。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/azDdhDnYSrC6gZxnmP7RmA/zh-cn_image_0000002791840954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C85E9FC286196FF361414C6AD4AA077D8F67E9A4F23CBBBD860912EA5B5AFB4A)

#### 使用默认提供的过滤配置

HiLog提供多种默认的过滤模式，无需反复输入关键字过滤日志信息，只需要切换相应的过滤项，即可快速过滤所需的日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/NQVqBs5dThmv56NcxnlxJg/zh-cn_image_0000002791840970.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAA1AC6889CEC3E0DC2AEF80EFE83849A00ABAF2E69C150845C6619C19E39B63)

- 选中应用的所有日志：按照应用进程过滤日志。
- 选中应用的用户日志：按照应用进程过滤用户输出的日志。

当使用**选中应用的所有日志**或**选中应用的用户日志**时，进程过滤下拉框处于可选状态，可选择相应的选项过滤想查看的进程日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/ahXLIEU6SduVQacAJN5oPg/zh-cn_image_0000002792000922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DB336A8548E4E9855C055C55D59A4A2E60C6E5C81E6F81A0AF4B80B0CDCE908)

#### 按日志级别过滤日志

HiLog提供日志级别过滤，用来过滤一个或多个级别的日志。日志级别分为Debug、Info、Warn、Error、Fatal五个级别。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/y0fmVlcdSr6oSUis25q7qA/zh-cn_image_0000002820720889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A36D140695534DA0AEBE7D17898E1165141B9B1FCBCA6690756EB0DF4B380463)

#### 按自定义过滤项过滤日志

除默认过滤项外，HiLog还提供配置自定义过滤项的途径以供开发者按照实际需求过滤日志，并保存此过滤配置以供重复使用。

点击**新建自定义过滤配置**时将弹出自定义过滤配置窗口。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/9wbqg83KS_u_VFhTrjt5Sw/zh-cn_image_0000002792000924.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED6408032D8538859FABC20B8E39DEC9A924E3E07AE8A79C99810E6374B438BB)

先前介绍的过滤选项此处均可配置，同时增加了**应用包名**和**同步至所有工程**配置项。

- 同步至所有工程：此配置当前工程及其他所有工程均可用。
- 应用包名：按应用包名过滤日志。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/6FH-Fr68TvSoSgxp2vLXBw/zh-cn_image_0000002791840942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2DE0E2A2E72E2E82CC026A66A36119D06BDC5FF4B9E611CF2AD34F6B8138DDB)

当配置完后将自动切换至此过滤配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/rVWbjvtOThCoTjy3wFn1qg/zh-cn_image_0000002792000938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D669D0AFAC733FA7699306121E59746C4EA9D3F47468C3C04CBC11A132E7E89)

切换至此自定义配置时，日志级别过滤窗口和关键字过滤窗口将在此自定义配置过滤出的日志的基础上再进行过滤。

#### 修改日志显示格式

支持开发者修改日志显示的格式。点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/FkZ9RigLQIaY77GfWzqZAA/zh-cn_image_0000002792000916.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=206E06317D0E7011CF57E74C3CD5F168F6CBAEA3E0BA81BEE6515D7222D0A7FF)图标。

- 标准视图：默认显示所有信息。
- 紧凑视图：默认显示日志级别与日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/YtEsMmnSSBa5kPO6pGrg4g/zh-cn_image_0000002820720901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED0EADE57EC27D235DC3AB98FA7EA3C7B44F8B308A2476F59AB42FC2CDC96545)

#### 超长日志自动换行

当单行日志过长时，用户可点击自动换行来使日志信息自适应当前窗口宽度，在末尾自动换行，在当前窗口中完整显示。

当日志消息过长时，日志窗口可能不能完整显示，需要拖动滚动条查看信息。此时开发者可以点击按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/9FZzBkxxRgSOOLWKGuKhhA/zh-cn_image_0000002791840956.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=9412C7D4CC630872C83228DFBBD56747477281B597F54210AA3CE6C4065E5DAF)控制日志消息自动换行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/elCuiFQzRIqCy2pYW69NoQ/zh-cn_image_0000002820680879.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DE34F3CC72301D77D8A97542B1F9AB060B9BA5DDB9B8B5BAC2FA7FADEA1758F)

#### 显示最新日志

设备输出的日志信息会实时刷新到HiLog窗口底部，用户可点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/dkuZAfcJQdC6DyvNC8vDzw/zh-cn_image_0000002820680903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=259603D5A58C1AE378A83E30E05C283307F49FAD5DE7C245DC09DA4304BCC5B7)按钮使HiLog一直显示底部的最新日志信息。当观察到需要的日志时，点击HiLog窗口，即可停止滚动，停留在当前行，以便查看日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/VmhueYyDR92LpDmZkWfhWA/zh-cn_image_0000002820720907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AAB77EA709382C9706FAED73F5FF4561ACCF42958A55EDA1A781E65B214CD0B)

#### 导出日志信息

开发者可将经过过滤后的关键日志信息保存到本地，以便进一步分析。

点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/wEgK6s1_RHu03KCvxko_AA/zh-cn_image_0000002820720885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=E320C7D954AEF8758B5B080D38CEB0E1A29032C7E6617CC6E8F8FF0C144D3071)按钮，在弹出的窗口中选择保存路径。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/zQhdZPDFSL6cAdW7W4hjJg/zh-cn_image_0000002792000940.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=29505F957E5EFB3F0E432BE19B2C696642AF2EC1FBEA658B3805ECD13C23126F)

#### 清除日志缓存

与日志相关的缓存有两个：设备端日志缓存、HiLog窗口缓存。

HiLog显示日志信息的流程为：

1. 应用输出日志信息至设备端日志缓存；
2. 日志组件将设备端日志缓存取出，保存在HiLog窗口缓存中；
3. HiLog窗口根据过滤条件，将HiLog窗口缓存中的消息显示在界面中。

点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/XwdSy8tJREOsZnz81WlsVg/zh-cn_image_0000002820720883.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=53FBBCC583A7BB759C97D6C18313FEB0DCD8F131C9A6A1F22B3F2C61ED11BA01)按钮，将弹出两个选项**：清除控制台日志**、**清除设备日志**。

- 清除控制台日志：清除HiLog窗口日志缓存。日志组件将重新从设备端日志缓存读取日志消息，因而执行清除操作前已保存在设备端日志缓存的日志消息会显示到HiLog窗口中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/RH9SPl34RpKS2NxhWbac6w/zh-cn_image_0000002791840948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAFB2180D1D39C0A1377A62F18DC39FD82B09ADD6698BC8EFA43C360DBE02875)
- 清除设备日志：清除设备端日志缓存。此操作将清除设备端日志缓存和HiLog窗口缓存。HiLog窗口将显示执行清除操作后，新输出至设备端缓存的日志信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/T2amZPsWTaK75vcRUnefTg/zh-cn_image_0000002820720899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0788AF14323B06DB1AFDAA728737F0D3317D2BFD557C94970A888F7CD0168DE)

#### 设置HiLog窗口缓存

HiLog窗口显示的日志信息保存在此窗口的缓存中，缓存的大小决定了当前窗口能显示的日志信息的最大数量，当日志超出缓存上限时，窗口中最早的日志将会被清除，新日志在窗口底部输出。开发者可以自行设置窗口的缓存大小。

进入**文件 > 设置 > 扩展 > HiLog Console**面板，或点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/f7Psk3WfRLyDTlLE5HHUng/zh-cn_image_0000002820680905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=850FA8D87E7691D1D5D6E157A99A913B2A58A5F5A8F6DD6F950B5CCD6BD2BC39)图标，选择控制台设置 > 缓冲区，默认缓存大小为4096KB，变更缓存大小后实时生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/h_LEligaSH-SxVsT6w6h3w/zh-cn_image_0000002820680881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C5CFDAA519E5D17352E58B8700F69299342500DA57F7DDBAF2AAE71F7AF823F)

#### 设置设备端日志缓存

使用hdc shell hilog -g命令可查看当前设备端设置的日志缓存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/X9R0ANE9TZKTS3HLVOx85g/zh-cn_image_0000002792000934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1791256FE42C21B99C1FFAA9B5CE34BCEC6399413A257926D1577E2EE2023264)

使用hdc shell hilog -G命令可更改设备端日志缓存大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/3gCP_7BVTRm1Tn40ovkw0Q/zh-cn_image_0000002792000930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A67E3B933586B0C93B70CFC00F9B05C6F39273B2C241839D29000900A332D28)

配合-t参数可单独设置某一类型的日志缓存大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/6R38fQy-TW6jTtIo1N-TIA/zh-cn_image_0000002792000936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=E07C139097AB2C11637D5808ADDC76F043AA0222E7B8B98BDBD1151307E50777)

超出设备端缓存日志将被落盘于设备data/log/hilog路径下，开发者可在此目录下载历史hilog日志并查看。
