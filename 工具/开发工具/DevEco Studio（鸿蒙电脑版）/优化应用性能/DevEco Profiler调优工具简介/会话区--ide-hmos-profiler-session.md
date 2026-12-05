---
title: "会话区"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-profiler-session
fileName: ide-hmos-profiler-session
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 优化应用性能 > DevEco Profiler调优工具简介"
updated: "2026-11-28 01:35:43"
---
# 会话区

DevEco Profiler左侧为会话区，分为两个部分：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/B9mr6BVYSoaNr5ABIYjwuQ/zh-cn_image_0000002820680955.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4F096C16F41AC78A5D7D3623C3341A4BCDA40571570A014ECE048295C9E5542)

① 调优目标选择区域：选择被调优的设备、应用包及应用进程作为后续调优会话的分析对象。

② 会话列表区域：记录当前已创建的调优分析会话，每一个会话都会包含：会话的名称、会话当前状态、会话对应的录制时长信息。单击列表中的会话后，界面右侧数据区将显示其数据内容。

会话录制完成出现![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/EzJ2CQ1JSyuSd-4lIVfv6g/zh-cn_image_0000002820720959.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF6F25D8AB82ADED2CA43BC0B9D75728BBF4CC1E514D6662111CAC846AD88444)图标，表示数据处于解析状态，请耐心等待解析完成。

- 创建会话：点击会话列表![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/RBz_lUh7QGC-QCbVh6IpNA/zh-cn_image_0000002791841022.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DBA218A66B07E1A152150003CD1E3189E1981FC4DB50FB4AFEE95E0428AA29D)图标，在弹窗中选中任意模板，点击下方新建会话按钮，即可创建出一个全新的会话。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/tX_spJ5kRT2MPvnBCfQl7Q/zh-cn_image_0000002820720957.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8F99CC94D16F9A08B05C149851B4BA801CADF1465143859B0E52D4134337762)
- 数据导入：单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/rEFQ-P7TR9iI-vNCJ3ek-Q/zh-cn_image_0000002792000996.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=72B39F2D3C75C0DE17598ED1518097E46074F41DC9A48C095DE6B5D90EC08749)图标选择.insight文件，即可导入历史数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/zR968sazQ8iM5dAic4H4Dg/zh-cn_image_0000002820720961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=C968A562704045B9487380DE5A5C61DC7FFA79B812647498B738B75136222070)
- 数据导出：待数据解析完成后，会话便会进入数据展示状态，将数据可视化展示到右侧的数据区中。此时可以点击会话面板中出现的数据导出按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/OVE9pigPRJSHCG6e9aK9HA/zh-cn_image_0000002792000992.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3076D93227E95198FC3B7656571C944A76CBF18F0ADE717EF3B6F1E4BB1FDBF)，将录制到的数据导出到本地进行保存，借助这个能力，开发者可以方便地在团队内共享录制到的性能数据，也可以防止采集到的性能数据丢失。
