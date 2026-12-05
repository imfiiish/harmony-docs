---
title: "日志分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-setup-hilog
fileName: ide-setup-hilog
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 日志与故障分析"
updated: "2026-11-28 01:32:47"
---
# 日志分析

打印日志请查看[使用HiLog打印日志](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog-guidelines-arkts)。

DevEco Studio提供了“Log > HiLog”窗口查看设备当前所有应用实时打印的日志信息。HiLog默认显示的日志为以下6个部分。

| 第一列 | 第二列 | 第三列 | 第四列 | 第五列 | 第六列 |
| --- | --- | --- | --- | --- | --- |
| 时间戳 | 进程ID和线程ID | 日志标签 | 应用包名 | 日志级别 | 日志内容 |

开发者可通过设置包名、日志级别和搜索关键词来筛选日志信息，还可以使用自定义日志显示格式、日志导出、显示最新日志等功能。

HiLog窗口左侧各个按钮的作用为：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/hgTJBrjpRlCi-csqm1NLnw/zh-cn_image_0000002793023874.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA187644A885FEF91D2A6CB2FCF4C6EAE2C550629261E15E92C7F87511F875A2)：单击该按钮可以向上翻页，日志窗口取消自动滚动。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/j5XnbdRUSii0O8PLBpRKHQ/zh-cn_image_0000002821743815.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E38796A4517AF3D2BDF9E886A4C6163E27F7392B994C2E887ECF80D0F9DEEAD8)：单击该按钮可以向下翻页，日志窗口取消自动滚动。如果翻页已到底部，日志窗口自动滚动。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/LfAqEmWETgSjhkXNAF9liA/zh-cn_image_0000002821743805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDB4822A6056E32ED83DC16A42A84121DA4EE93EEC1CE856009524F876690673)：当该按钮处于选中状态时，日志自动换行显示，否则日志按行显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/sNys9X5kRaGKY3s6k5m8DA/zh-cn_image_0000002792863904.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3538133288803A0028EB34BC015CBFC40BCC917C1A84A4C0BB78F252C3F5A3E)：当该按钮处于选中状态时，日志自动滚动到窗口底部，否则停留在当前日志显示处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/-8gXf2R3S-uECMSjZnyVKQ/zh-cn_image_0000002821823805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FAE859E0BD577E5CB9A6BFE2C1A0C23EDEFB419DFC18575CF7496F6DEB9F044)：单击该按钮可以重新开启日志接收，会重新加载设备缓存日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/eiPaBzEsS4GKdWnEP7SRog/zh-cn_image_0000002792863894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=602065915F8A125A4A38F35FBE65BAFC956DB0C97436713E7C218D95956A1366)：单击该按钮可以清空窗口日志和设备缓存。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/JCKbnDemS3mrRT6owbzpaw/zh-cn_image_0000002792863910.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=75CED1A10A0DF7395CA1C44DC03E8A3A1D33D0B089A4AB1EE1AC84FB63018382)：单击该按钮可以对当前选择的设备屏幕进行截屏，并保存在本地。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/gr3r6PPERnK4OqVlgECPnw/zh-cn_image_0000002821823807.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC63EC3237CD39914DDE9E84C04CB5B328465397696C6258B7C06C7557A55521)：单击该按钮可以对当前选择的设备进行录屏，并保存在本地。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/o-cDoED6RKy1asrOEZ93cQ/zh-cn_image_0000002792863896.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F9B69AC9816CF927D1F2088ADF12A092027F118FE45C1EC11EF1DCFD8E6A039)：单击该按钮可以保存日志缓存到指定文件（在线日志）或保存离线日志文件（离线日志）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/SO-QRZDbSby_SlSu-Vd5zg/zh-cn_image_0000002793023872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=64E8FD0094B0FEC81E7AC532854EB32BB4D8E54F249C97DC1D4FA05662315D4C)：单击该按钮可以自动选择和切换已连接的设备。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/5IAoS9qAQ9qr01CzfYHhgQ/zh-cn_image_0000002821823795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8D716699F5FDFD6191EBBAE37B39304BDBBF426633A4B1C09946CECA9D6BE33)：单击该按钮可以切换日志视图以及自定义日志格式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/FmDbPPZsTkyDU_N-Qlajiw/zh-cn_image_0000002792863898.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD6330EE8911841F519629CB56D5DDF41C441C6E2E9AC130254879686395594C)：单击该按钮可以关闭当前日志窗口。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/J68s4DWMT0m_hASzZiTSQg/zh-cn_image_0000002793023830.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2856B2BCA5997C60A10B40719CB03D71B5DCDCB115AAC3FA147162B12194945)：单击该按钮可以跳转到HiLog日志相关的在线帮助文档。

#### 过滤日志

#### 按关键字过滤日志

在HiLog搜索框中输入希望过滤的信息，即可过滤显示所有包含此信息的日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/reBvrWHBQLSyNO9qk0rB-Q/zh-cn_image_0000002821823815.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CED7D8A8DB733002E8ABAEE685D30751E4A296B023C114E05F7201F5DDE9C970)按钮表示是否区分大小写，![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/q4gXt8O1QJOYjS186dZKqw/zh-cn_image_0000002821823831.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=42CB5278CBE97D16C40CAE829778840A941AB1516837A53F8C80E81B5A636CF1)按钮表示是否按照正则表达式匹配过滤，![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/CVdXVMoAR2OlILRj2IILBQ/zh-cn_image_0000002793023834.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=27F52E8F7AE9385E8D0016851C398E739416E456319567F07874ACE99146CB7B)按钮表示关键字是否高亮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/q5pBgk_VRuKnBC4IGu2-cQ/zh-cn_image_0000002792863872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=87738C4A187CF7909972E4F6DA71D310587C5897DD1ED4EBA7FFBD72C30429F1)

从DevEco Studio 6.0.2 Beta1版本开始，支持使用逻辑运算符&拼接多个关键字，精准搜索日志，&字符前后要有空格。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/K23Bmei9R7iQUaHHkCgAew/zh-cn_image_0000002792863912.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EECCF4634FADEBFB679FE4D4791221EC08BB8E693EC71CB920AC339E3082F0D)

#### 使用默认提供的过滤配置

HiLog提供多种默认的过滤模式，开发者不需要反复输入关键字过滤日志信息，只需要切换相应的过滤项，即可快速过滤所需的日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/ql6jaNRtSjqeOVJ83d-Vng/zh-cn_image_0000002792863870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C49EF0BCB389C8DD32C76F4ED3E1A3CDC31D469727107B96C8215ED0AC2387F)

- All logs of selected app：按照应用进程过滤日志。
- User logs of selected app：按照应用进程过滤用户输出的日志。

当选择All logs of selected app或User logs of selected app时，进程过滤下拉框处于可选状态，可选择相应的选项过滤想查看的进程日志。

由于设备启动时，USB调试开关没有开启，部分系统应用没注册上，HiLog进程列表无法显示未注册上的系统应用，如需查看此部分的日志，可以[按关键字过滤](#section1264082914019)查看，或者保持USB调试开关打开的状态，重启设备。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/l7WlK0AiQrW4rFaQ0JeK0A/zh-cn_image_0000002792863908.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDA49E78AFD2189963D91A28A65C1EB7D59C816AB0A1F052FF4D3A5AB009D8DB)

进程选择窗口可输入PID或应用名的关键字搜索要过滤的进程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/Wr7XVdhPRw6h17Bqpnb1-Q/zh-cn_image_0000002793023846.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=04BD9B2E1CFEC9F93BDEC782A1F9F72B7B8058D79D8B979BED3ECB55885530D8)

#### 按日志级别过滤日志

HiLog提供日志级别过滤，用来过滤某一级别及以上的日志。日志级别分为Debug、Info、Warn、Error、Fatal五个级别。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/f_KjbEndRe-qio16kkWJUA/zh-cn_image_0000002821823803.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=04EB59699377C6B37819FA65B9A7A194A65380E6D240E09A062A9EE969C00EF4)

如选择Warn级别，则过滤展示Warn级别与Warn级别以上的日志信息，即展示Warn、Error、Fatal三个级别。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/_a1CZ4HfSQS0ShrzH-U-Fg/zh-cn_image_0000002821743821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3705EF6825D70D33AFC975F5863DC9F8CA1FA91CEA7B54610B18EEB8005328DB)

#### 按日志标签过滤日志

从26.0.0版本开始，支持根据日志标签过滤日志，可输入多个标签，不同标签之间使用英文逗号分隔。如包含特殊字符，标签需要添加引号。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/OMtuANJDR-G8hxSIyGCvIg/zh-cn_image_0000002821823783.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0361732613FBC44F417436BC7472A5B170C11FC28E4CC1AFE4BDFF65E2254DFD)

#### 按自定义过滤项过滤日志

除默认过滤项外，HiLog还提供配置自定义过滤项的途径以供开发者按照实际需求过滤日志，并保存此过滤配置以供重复使用。

点击**Config custom filter**时将弹出自定义过滤配置窗口。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/8hg-eNdKRpuJnijUxr6SEA/zh-cn_image_0000002821743813.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0398E912EBC1A55099290D482613016FD14DE789424148A6AA6A93AC61D6E9AD)

先前介绍的过滤选项此处均可配置，同时增加了Package name和Set to all projects配置项。

- Set to all projects：此配置当前工程及其他所有工程均可用。
- Package name：按应用包名过滤日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/jCRG1g4eTeuBrmBDKsOP4Q/zh-cn_image_0000002821743787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=33F46ABD89EA0F7E04180DF22E762D7CD48F62C142A0A62AB64865DD38BE6E64)

当配置完后将自动切换至此过滤配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Ury38I2wR7GIYyi3GZ2IRg/zh-cn_image_0000002821743795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6609C1C43CF1CC263CA31CC1C177F9848A9D4F26FAD4754DC652A1479B434B31)

切换至此自定义配置时，日志级别过滤窗口和关键字过滤窗口将在此自定义配置过滤出的日志的基础上再进行过滤。

#### 自定义日志显示格式

开发者可以通过配置自定义格式，限制每条日志只显示用户关注的信息。

点击左侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/NuH4WtgIR-eiVTtW8MPv0w/zh-cn_image_0000002792863892.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D696A879C79B4CE5750E9B55ED98ADF3EF752E803AFF98CC917860208E69EC1)图标，将弹出自定义格式窗口。

- Standard Views：默认显示所有信息。
- Compact Views：默认显示日志级别与日志信息。
- Modify Views：进入“Hilog Format”窗口后，可以按照需要自定义日志格式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/n8QZUDwGT1yeoIE0vq6odQ/zh-cn_image_0000002793023856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE3B3A808EEBCD9B0FA6AE0E0330E8E2FC6F4E0B29AD8899AEE812B65CA90DFB)

在“Hilog Format”中自定义日志格式：

- Use as default view for new windows：新建的HiLog窗口以Standard模式显示还是以Compact模式显示，新建后开发者可再自行切换其显示模式。
- Show timestamp：是否显示日期时间 。
  Format：Datetime/Time 显示日期时间/只显示时间。
- Show process id：是否显示PID-TID 。
  Include thread id：是否显示TID。
- Show domain/processname/tags：可以勾选以下三个选项决定是否显示domain、processname、tag。
  Show domains：是否显示domain。
  Show processnames：是否显示processname。
  Show tags：是否显示tag。
  Total column width：domain/processname/tags列的最大宽度，超长信息将会缩略显示并以ToolTip形式显示以上勾选内容的完整信息。
- Show package names：是否显示应用包名。
  Package column width：包名列的最大宽度，超长信息将会缩略显示并以ToolTip形式显示完整信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/u2kcLKK7Rs6_HihGiAfcSw/zh-cn_image_0000002792863902.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D2E1A9E872D511DF7F68889DEC8909426FB68516604236370FF6211E735160A)

#### 超长日志自动换行

当日志的消息过长时，日志窗口可能不能完整显示日志消息，需要拖动滚动条查看信息。此时开发者可以点击**Soft-Wrap**按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/5robV1lfRsqTmvw9W7-4wA/zh-cn_image_0000002821823781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=81D9CBD981D052A1BBC3386C2A8E339651D1A67089B5D79A10D57EEDAD013666)控制日志消息自动换行。

**图1**未开启自动换行 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/JwyzD79dTRyG0DoaOU0fgw/zh-cn_image_0000002792863920.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=665E793F17C40FFAE2DB5F2A6FD77E9C382A435635DDA4B84160CD3AFA22EB24)

**图2**开启自动换行 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/wuVrihgVSQKZU7zV2Sb1gg/zh-cn_image_0000002821823787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F41CFA9DDA3DB4CC15890822C1408DE79AC99C2D565833B3D00C697E330BEE9)

#### 显示最新日志

设备输出的日志信息会实时刷新到HiLog窗口底部，用户可点击**Scroll to End**按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/iFP89vjLRxCb8PaVpskpaw/zh-cn_image_0000002821823809.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BDD5750D097A9A36B192783C6B5037FF1F7EAFBC32D3C578B956E3D8D1FF3F8)使HiLog一直显示底部的最新日志信息。当观察到需要的日志时，点击HiLog窗口，即可停止滚动，停留在当前行，以便查看日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/OY6v-x0CQya4qxF38s7yaw/zh-cn_image_0000002792863888.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C07E5E9DEC67FD6AF84F511D09D1FCB564ADD9F6366699AF3B098AC4E367812)

#### 导出日志信息

用户可将经上述步骤过滤后的关键日志信息保存到本地，以便进一步分析。

点击**Export HiLog**按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/1QgFPNs7SvWKvPFsOfoC-g/zh-cn_image_0000002793023838.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A7A0F31C6EB0CF0949F7D90B0789B2851808BF309303CDBA9680542CBED9017)，在弹出的Export HiLog To窗口中选择保存路径。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/M38PpgYIQdy2XMLsUXIjZA/zh-cn_image_0000002821743785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C35FE1A25F577123F5BB90D2D6418B3FB2B8AAA2C167B96712DD3EF7EC93FC65)

#### 清除日志缓存

与日志相关的缓存有两个：设备端日志缓存、HiLog窗口缓存。

HiLog显示日志信息的流程为：

1. 应用输出日志信息至设备端日志缓存；
2. Log组件将设备端日志缓存取出，保存在HiLog窗口缓存中；
3. HiLog窗口根据过滤条件，将HiLog窗口缓存中的消息显示在界面中。

点击**Clear All**按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/FtGqXzGwQUSS4GUBrgkH6Q/zh-cn_image_0000002821743781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B05AD50235ECFEA56F9429CBB41D1A89980E7A2AFEF9383800DF9C7539D91B55)，将同时清除设备日志缓存和HiLog窗口日志缓存，以及当前已经打印的日志。HiLog窗口将显示执行清除操作后，新输出至设备端缓存的日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/LiJGuXSNT224wCDM4hqBwA/zh-cn_image_0000002793023842.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F130DC44BD2B1888A47A2DC3B2C90512298C139BAB21063DC05454A60FE3323)

#### 设置HiLog窗口缓存

HiLog窗口显示的日志信息保存在此窗口的缓存中，缓存的大小决定了当前窗口能显示的日志信息的最大数量，当日志超出缓存上限时，窗口中最早的日志将会被清除，新日志在窗口底部输出。开发者可以自行设置窗口的缓存大小。

点击**Settings > Buffer**，进入缓存设置窗口。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/O7Ljwrr0StCsp-OvQrxJ_w/zh-cn_image_0000002793023868.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=95C2F818C1441A706C37EF63E7837167FF0A7A5598771314B9A7E571917F279D)

默认缓存大小为4096K，变更缓存大小需重启HiLog窗口后生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/E1AUPzasRXSdF-rZGutZOg/zh-cn_image_0000002793023852.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA8938DBFDF49237552A3FDE0E72B7F67C0E5BCBC091239A5DBB4B3F1940378E)

重启HiLog窗口操作：先点击下方的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/n-XQcm0sQbOEqoxWhYrVfw/zh-cn_image_0000002821743797.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB8AA99C1667D8081C5AF3815C026FB194528C2EF6C79E687A226F1D6DDAA1A0)按钮，再点击上方的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/FFEISAUCRmiRAjENdefpjw/zh-cn_image_0000002793023832.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA6FEF02BF1955726E9FB7746A458636BA81413C35352EF360AA80FDEEB0CD98)按钮中的Online Log即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/PsML2exTSBayzl184duodA/zh-cn_image_0000002821743773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E65F7B46CBB0CB9F1CF61E0BD776F0646E14206A7E815A0272C663AA5171A09)

当日志量超出缓存时，顶部的旧日志不断被清除，因而顶部日志信息处于不停滚动的状态。此时若想查看此处的日志信息，可在日志滚动时，点击右键，勾选**Pause Output**暂停窗口打印，查看完后再取消勾选，重新开始打印日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/8_OfVAF0Tu69teL5KEB4Mw/zh-cn_image_0000002792863914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3FE1C666BE4C6CF2E93CB2CC12FF019F649BB797374F924769336A5C7387419)

#### 设置设备端日志缓存

使用hdc shell hilog -g命令可查看当前设备端设置的日志缓存，默认为256K。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/6XXj2WuPQfSqqG3HPzSLEw/zh-cn_image_0000002821743811.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=98152910807AB365081FFAE4255E10277CF128DF1AE05F3174854FEE5F304C83)

使用hdc shell hilog -G命令可更改设备端日志缓存大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/NHHzw0c1TPWFWB1031Kw4w/zh-cn_image_0000002793023878.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BDDE1C8A259AA6C60E6A8DFE7EACC4BE2E589B4969A14D319261493A80EA045)

配合-t参数可单独设置某一类型的日志缓存大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/XsFfkeXiS2CtBy-6UFEeOw/zh-cn_image_0000002821743799.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E2C9B655C787A2E68F06F41C5753C68853A7072116776714AEE8915740FBBD3)

超出设备端缓存日志将被落盘于设备data/log/hilog路径下，开发者可在此目录下载历史hilog日志并查看。

#### 查看/导出设备离线日志

DevEco Studio提供查看设备离线日志的功能，支持查看设备中/data/log/hilog路径中的日志，离线日志窗口中展示的是经过解析和DevEco Studio格式化之后的日志。

点击HiLog窗口左上角New，随后点击Offline Log即可打开离线日志窗口。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/XSPDO2_sTB2SijB4pdBiCQ/zh-cn_image_0000002793023862.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2CC89618688D6C37851C6919C66317AE800B222C077169AA21745536B45225E)

离线日志窗口左边工具栏中的按钮、日志级别下拉框和搜索框和在线日志的功能一致，设备下拉框仅支持选择真机和模拟器。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/IGjSzmq9SWuwbUmSzNmwjQ/zh-cn_image_0000002821743801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F922D2C4141AF7C675F8CFBD597F5ACA1BF4E043B9F2444305022CB024EDCABB)

离线日志支持通过时间筛选设备上的日志文件，默认时间范围为打开窗口时的前三十分钟，除显示格式外，也支持通过键入yyyyMMddHHmm后回车进行时间输入。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/WeyAVbQ8RrSUpILBvukZdA/zh-cn_image_0000002821823785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=526864A3AFD36DD0FC5DDF7E5E6B033C8D0EC20E44D36328C7176040952A841D)

在输入时间之后，日志文件下拉框会进行刷新，点击文件会从设备端下载并自动解析后输出到离线日志窗口。

由于最新的日志文件内容还在更新中，在达到设定的大小前，内容会不断增多。如果重新打开离线日志窗口或者修改时间，日志文件列表都会刷新，会从设备端重新下载最新的日志文件，解析的内容会更多。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/jszd0AjaTvavrrcmIkyDqg/zh-cn_image_0000002821743793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D05051645DF0062A7874CE8CD8D85447AFED7DB1AB943A708EF5EAEB95B5DB7)离线日志窗口能输出的文本量可参考[设置HiLog窗口缓存](#section106741332995)进行设置，设置较小可能无法显示选择文件的所有日志，推荐设置6M(6144K)。

通过设置窗口的缓存大小可能无法展示完整的日志，可点击左侧工具栏的保存按钮导出离线日志，支持导出解析后未经DevEco Studio格式化的原始日志文件，导出的文件可以看到完整日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/PO84WDakRSKAqs06qjit8w/zh-cn_image_0000002793023840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FCEEEF77D2956CFAA8EDCC0347597109D64C21E9DE82A50A25C0CDA4A705BD0)

#### 终止应用

从DevEco Studio 6.0.0 Beta5版本开始，在日志窗口点击**右键 > Force Stop App**，可以终止该日志所属进程的应用，不支持系统应用和release签名的应用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/C6bVf2mpSea6V1vkstMxLQ/zh-cn_image_0000002821823825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6616A64FF72CAD75964FAF6A94F348E05ABD73185EFAD9D0CCB47E8A59018377)
