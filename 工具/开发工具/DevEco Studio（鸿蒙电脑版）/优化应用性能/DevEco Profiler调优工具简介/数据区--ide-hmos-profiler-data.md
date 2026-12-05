---
title: "数据区"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-profiler-data
fileName: ide-hmos-profiler-data
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 优化应用性能 > DevEco Profiler调优工具简介"
updated: "2026-11-28 01:35:49"
---
# 数据区

在数据区域，DevEco Profiler提供了对性能数据的可视化呈现结果。由于每个场景化模板所提供的可视化能力各不相同，本章节对所有模板的通用能力展开介绍。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/V3gahS3XTGKABqNmBmn0FQ/zh-cn_image_0000002791840880.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF693E79B44C5CC7E0416CA052A2E962ECCB270CFF59856915A2BEB8AC314476)

整个数据区可以分为五个区域：

① 工具控制栏：提供收藏、离线符号导入、泳道过滤和数据全量展示等辅助功能的管理能力。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/0V7bdM61QomDv_cRPQ-chQ/zh-cn_image_0000002820680817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=048213D802F2FC2A4E79D0B65CB06C6D936D7760D2F8D8AA2A4D5E8178A77258)：离线符号导入按钮。点击后可以导入带有调试符号表的Native库，对应的Native函数栈符号将被还原。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/_KqrpUFlSp67rvysPbmXvQ/zh-cn_image_0000002820720841.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=691048CE50BA1B6E804BB5307B6DBC258E3B37509E01F6D1D9D47DBDF206DFBE)：收藏泳道的隐藏/折叠按钮。激活后会隐藏/折叠收藏的泳道，高亮时展示收藏的泳道。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/isa2V39jQKG4tlPYHKwaxA/zh-cn_image_0000002820680827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAA6941D83292E707D2A7819DCF2ACC6B5550854B0F1CC7453A280C1B7705952)：泳道筛选按钮。点击可选择泳道进行过滤。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/XQvLmIpATgaUX2VTZ-wFRA/zh-cn_image_0000002791840896.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1D98A157C155C2035501A882C6A3417320B9395D13189837A99E8C610864A0D)：数据全量展示按钮。点击后时间轴尺度自动调整，将展示会话完整时间范围内的数据。

② 时间轴：提供横向时间轴，用于显示数据时间戳。

③ 标记栏：用于放置标记，能够帮助开发者标记时间点或时间段。

④ 泳道区：泳道图区域。每个场景化模板都会预置一系列泳道单元（例如上图的**Memory**便是一个泳道单元）。泳道单元是整个DevEco Profiler工具内，数据组织的最小独立单元，用于剖析应用某一特定维度的运行数据，每个场景化模板均是由一系列泳道单元组成，每个泳道单元都会呈现某一维度的性能数据。开发者可以查看数据随时间变化的特征，发现数据异常的时间段，支持框选时间段后在详情面板查看对应的细节。

- 每个场景化模板的泳道单元，遵循Top-Down分析原则，越接近顶部的泳道单元，所观测的性能维度越抽象，越顶层；越底部的泳道单元观测的性能维度则越接近于系统底层，建议按照自顶而下的顺序去分析泳道单元呈现的数据内容。
- 同一个泳道单元中，泳道区中主要展示时间维度的性能变化，帮助开发者首先定位出有问题的时间段；进而通过详情区查看该时段各维度的详细数据，分析具体影响性能的参数或属性。

⑤ 详情区：展示详细的数据细节。开发者在泳道区域选择数据之后，以各类表格的形式呈现该时间段内各项详细数据。More面板将对左侧详情区中选中数据进行补充描述。

#### 基本操作

#### 开启/关闭会话控制

可以开启和结束会话的录制，点击工具栏的首个按钮即可，如下图所示分别对应开启录制、结束录制功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/9Xamv9rRSb-o4k0Ou8mUxg/zh-cn_image_0000002791840882.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F17F5CA91D8AF5CDC4128E7B2954B90D217D1507F7517A1E9BBBA6C7F0C6DA1)

#### 时间轴控制

DevEco Profiler工具提供了各种丰富的时间轴操作功能：

- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/n29akBAfQgKACqcSKYYtmw/zh-cn_image_0000002792000868.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3A0A6191BAE5BEFE4B39E6B562FA7E87A62ECE251FCFD8682AB446C989ED9D3)按钮展示全量数据，时间轴尺度会自动调整，展示会话完整时间范围内的数据。
- 鼠标单击右侧泳道数据区后，使用快捷键A/D或使用Shift+鼠标滚轮，可以调整时间轴所示的时间范围；通过快捷键W/S或使用Ctrl+鼠标滚轮，可以调整时间轴所示的时间范围的大小。
- 拖动泳道右侧滑条或者滑动鼠标滚轮，可以控制泳道上下滚动。

更多快捷键使用方式请参见[快捷键](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-shortcut-key)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/dXy_mmxoQe63Xg5IpyIRGA/zh-cn_image_0000002791840898.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=32F21596AB3F842460AADA19478ACE1F41C37A52DCCD137721BAB73E2BB88425)

使用W/A/S/D等纯键盘的快捷键操作，仅在已激活的泳道区域生效。泳道区域中存在亮蓝色的选中边框即为激活状态。

#### 添加/编辑时间标记

为了便于开发者记录分析出的关键时间点，DevEco Profiler工具提供了两种时间标记功能供开发者使用。

- 方式一：单点时间标记。单击需要关注的时间点，添加的时间标记显示为![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/cnN976h-SlOQbCevHSFxHQ/zh-cn_image_0000002820680821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8FF04F05084E1F1AADEF54D96DFDBB504FD5050ED256FD3DFA9D3811F53E60C)（快捷键为M，颜色可自定义）。
- 方式二：时间段时间标记。鼠标框选要关注的时间段，单击该时间段右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/N2gJ5PBoTA-le2YIxyYLEw/zh-cn_image_0000002791840888.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=80EDBD8FF7C5A7B3F2BB768609D1598B045C79B83F11714337622E05EC5D6AB2)添加时间段起始标记（快捷键为Shift+M，颜色可自定义），如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/Mn-VjN4GSTOmZnuBnMkN8g/zh-cn_image_0000002792000866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EC311343360524384F57C0F74CA9AF6F4EE10D7506D4AEC1D1C5E6F281E89A0)

标记放置完成后，支持使用**C****trl+**，向前选中单个标记，**C****trl+.**向后选中单个标记；**Ctrl+[**向前选中时间段的标记，**Ctrl+]**向后选中时间段时间标记。同时，支持通过单击鼠标右键点击**编辑****标记**，在弹出的标记属性框中修改标记的描述和颜色信息，或者**删除标记**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/ueK0E3GdTqq5rHjlTWm29A/zh-cn_image_0000002820680831.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EDA54205672DCD095C436AEF20E5730AB6DAC2C5B742FE1DDE962ACFBC1A026)

#### 收藏泳道单元

在使用工具分析，可能会遇到泳道单元过多，导致想分析的泳道单元间隔过远、分析低效的情况，使用收藏功能，可以帮助开发者将关注的泳道单元提拉到泳道区域的顶端。将鼠标悬停在想要收藏的泳道单元之上，出现收藏图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/qHzpqU1wQiWWMVMKSX49lQ/zh-cn_image_0000002820680823.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=669DE2AB8D766D5FEDB8D184E70C345F3DDA08101F6715147F049162E3F817AC)，点击该按钮即可完成收藏，再次点击该按钮则取消收藏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/wUfVtWSQRWq3U_fy17uLeg/zh-cn_image_0000002791840890.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FE3C19EE6B3F702AC22429F598D963E8F1743210EB25DF58D96E849FF40B346)

此外，由于顶部区域空间有限，工具还提供了压缩泳道的能力，点击泳道中![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/lUl9idrGSemNDPWO4J9Ebw/zh-cn_image_0000002820720831.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D6E260A0883B3313BF186EE5965232FDFA55BAF28F4D5735A7409768B914DD2)图标，可以将收藏的泳道单元进行折叠。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/WJ8nGLPDSt6zrmyNMAPZNg/zh-cn_image_0000002791840902.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B3C4FE5A327877A222E927808705641E50A001CC3E27A137E60D53EE4430234)

如果收藏的是父泳道，且泳道标题展示不完整，当鼠标悬浮到泳道标题区，会提示该泳道的泳道标题信息。

如果收藏的是子泳道，当鼠标悬浮到收藏的子泳道标题区，会提示该泳道的父泳道和子泳道标题信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/ZQ6sFbl5QNmOwG3LinCrKQ/zh-cn_image_0000002820680833.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EB9C42131737CBD66FA211D204F894A393A8DF28D8F1002A16BC2198288D7DB)

#### 离线符号解析

为便于开发者分析Native的函数热点，工具提供了符号导入的能力，开发者可以点击工具控制栏的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/fZ2h8IR_TlqKbEOMCJSGzw/zh-cn_image_0000002792000864.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0FCB4ABB788B6F91203C67E70A8A9529B9EB2B08EBE1DEDA882F3EA06EE8B5B)按钮，选择带有调试信息的so库导入，之后工具会利用此信息，将采集到的函数偏移信息转换为对应的源码符号（包括系统so库、用户自编译的so库、三方库）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/5sXIbX82QJGUvYkIfodtyA/zh-cn_image_0000002820720829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=D20B6E445D53AE3BC8239950E716888C9202C76FECAA35F3C9C4848C328EC0A5)

- 离线导入携带符号表信息的so库，需要严格保证与release版本的so库保持同一优化等级（如-O1, -O2, -O3等），可以在CMakeLists.txt文件中查看或配置编译优化等级。
- 离线导入携带符号表信息的so库，需要尽可能与release版本的so库编译选项保持一致，防止so库起始地址不一致，影响解析正确性。
