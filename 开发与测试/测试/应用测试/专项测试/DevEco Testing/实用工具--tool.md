---
title: "实用工具"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/tool
fileName: tool
lang: cn
section: "开发与测试 > 测试 > 应用测试 > 专项测试 > DevEco Testing"
updated: "2026-11-24 09:18:12"
---
# 实用工具

#### 应用图谱管理工具

**应用图谱管理工具：**支持从探索测试执行报告导入和创建空白图谱等多种方式创建图谱，支持通过屏幕录制和从图谱选择方式创建场景，支持对场景路径进行调试对比。

#### 应用图谱特性管理

打开DevEco Testing客户端，在左侧菜单栏选择“实用工具”，点击“应用图谱管理工具”卡片进入工具界面。

**创建图谱**

点击“创建图谱”，有以下选项：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/yF2drCXDTOis_gUIoMvQ6A/zh-cn_image_0000002663932239.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B39B956B8B57F4F338F109608E08EE6460779D8FCB36C8C59B67A3FBFEC6122A)

探索测试报告：选择相应的探索测试任务，输入待创建的图谱名称和说明。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/txvWhX-rSHu9qpg0zwvpKw/zh-cn_image_0000002663932223.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E151AAE0D3C746DE462DED353BAB45F385C37C0450C111289F00CE93657196B4)

从现有图谱文件：复用已有的图谱文件。

在用户的DevEco Testing数据路径（DevEco Testing客户端->设置中可查看数据路径）中找到“graphTool”文件夹，找到相应图谱文件夹后；将其中所有打包成zip文件。

打包后zip文件，需要打开后直接是图谱文件，不能多一层目录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/B0ADZMhVSouAVC5bIMQRCw/zh-cn_image_0000002664012325.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D2AA73FC7FECD27E2B032E50F38AA17498CC9E96576655E5C6C61C401CE91EC)

空白图谱：选择对应的应用创建空白图谱。

图谱名：图谱名称。

图谱说明：增加图谱说明。

设备列表：选择连接的设备。

应用包名：选择设备已安装的应用。

应用描述：对应用增加描述。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/AH5_bMHVTfSl4PczvSGNaQ/zh-cn_image_0000002664012319.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B58E87270E000337AFF37CFCAC91CB606DCC29192547A43D3B40B4FF0F3DF65)

在客户端设置->基本设置页面的数据路径下，“graphTool”文件夹存放所有图谱数据。

**特性管理**

新增特性：点击新增特性按钮，输入特性名称和特性描述（非必填），点击提交按钮新增特性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/BqhchiRXRy6B8a7jvMOihg/zh-cn_image_0000002645251092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DB9427F0E4B4A9D57C6F6068C5089BFFA76CAF51D03140DED9067EE71D8C96D)

删除特性：勾选特性后，点击删除特性按钮，勾选待删除特性，出现删除确认框，点击确定按钮完成删除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/ECoM-79dSDKE5ibSnuQjKA/zh-cn_image_0000002645251734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CE0CD06BC06EB030C54CF00735E99658EC8390322B2E4C215470CF48F2E1904)

编辑特性：鼠标右键点击特性名称，选择修改特性按钮，修改特性名称、特性描述信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/dGQliJoxSfWih3NYG7R0kw/zh-cn_image_0000002633693092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2E5BA048F0859F034E269111C941CB7DE63CCF00D73C1CB806E6B3CCB442FD8)

#### 应用图谱工具场景路径管理

**新建场景路径**

步骤1：选择已有特性，点击新建场景路径按钮或鼠标右键选择新建场景路径，进入场景路径编辑页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/k8aE2SSHSDWpAz7fDEWN9g/zh-cn_image_0000002645224958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEFDF6F0DDF49FEC65AA500E3D15EE3F7D40D6574CC3C34D670B888C749CE841)

步骤2：“编辑模式”窗口中的首个页面为设备桌面截图。点击窗口中的“➕”号创建场景路径，支持“通过屏幕录制添加”和“从已有图谱事件选择添加”两种方式。

步骤3：添加场景路径。

（1）通过屏幕录制添加

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/uMbsgBciRzmkEE6RSBp_Ww/zh-cn_image_0000002675384643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=498351F67E8E28E3495DF38BB8412E7BFA7ED4801794A7FEC2B60A505289B9C3)

在点击“➕”号之后，选择“通过屏幕录制添加”。

通过在左侧投屏设备的区域内，执行点击、滑动或者右键弹窗输入文本动作，添加相应的场景步骤，点击保存按钮完成场景创建。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/w2ebGSDHQPe0l9M8opRpAQ/zh-cn_image_0000002645380782.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=19700AE81E2348E4A860F54BAE3B5ED981086ABE8532C8A7F924BDF271C17817)

将鼠标移动到设备投屏上，右键单击后会出现以下功能选项：

在此控件上输入内容并回车：用于搜索场景，输入文本并搜索。

在此控件上仅输入内容：用于搜索和文本框场景，仅输入文本。

重新获取当前页面控件：当页面控件识别不准确，或未识别到预期控件时，重新获取当前界面的控件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/Idlbyn00TRWezcetc-HWkg/zh-cn_image_0000002645220930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D9B8E190D496DA83C3374544FB4D8C3E2FEBF268DC0F2E3172E6714EDC208AE)

（2）从已有图谱事件选择添加

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/xDt1gMPlRZWT6j3DMZyrZA/zh-cn_image_0000002675260835.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=94359A006E762FD4D0FFB3450574E1627CBF579B47AA6DE27A31A6134674795C)

如下图所示：展示对应选框点击前后的页面。

点击“➕”号之后，选择“从已有图谱事件选择添加”，将出现图谱中记录的事件，选择图谱事件创建路径。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/sYmXQDPSQLmtPcKevwylzg/zh-cn_image_0000002645381166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFAF1612961606C87954997CB8DD327E1EEEBDB585566B1A59F5E2E17C94595B)

步骤4：调试场景路径。

场景路径创建完成后，支持对其进行调试，验证创建的场景路径能否在设备上运行正确。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/ncSv2qY-QySb6fuX3WGh2w/zh-cn_image_0000002675381513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D23F083C21A29315653139819D4F223C88E7E17F5F332AC782EE122A7ADC9F0A)

**编辑场景路径**

选择已有的场景路径，点击鼠标右键或点击窗口右上角的按钮进行编辑。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/GYV3GoWAQ6yJ1tBv-udHLA/zh-cn_image_0000002675261781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D75716D6C3B57816BDDA763AD54867DE5FE91D3027542FD3ABEB86AA3735E2B1)

屏幕录制场景路径编辑：支持删除、刷新旧页面和“插入新节点”（注意：需手动将测试设备保持在所需页面）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/YdjsiBOtTpWT9WIMRBBI5g/zh-cn_image_0000002675263185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6351118DDF6FBBC86C12F1CDF8391940947A125089BEA5FB363E540063D1ECA6)

**场景路径压测**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/0bVNDTcZT42jAKMlvmopBg/zh-cn_image_0000002633693094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CC87B3EF6260CDE651702FF0FF71B7BB1C46D50FC4A33EEB8D793DD5C9E2C35)

探索测试服务创建场景压测任务**：**

选择测试服务：打开DevEco Testing客户端，在左侧菜单栏选择“测试服务”，点击“探索测试”卡片，进入探索测试服务创建页面。

选择应用：选择应用图谱对应的应用。

选择图谱测试的路径：选择所需的测试时长、模式类型等配置信息。

模式类型：场景压测模式会出现场景选择选项。

图谱选择：选择编辑的图谱。

场景选择：选择已创建的场景路径。

创建任务：点击创建任务按钮，探索测试将在设定时间里循环对该路径进行压测。

#### 应用图谱工具黑名单控件管理

新建控件黑名单

步骤1：选择已有特性，点击新建控件黑名单或鼠标右键选择新控件黑名单，进入黑名单控件编辑页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/8jIoaQ3KRjOwmMNKZVIKUg/zh-cn_image_0000002675267229.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A706657D3F438C15554F6D1C9CE978A9CF816FB7F3EC4DC1C783A0767F8B71E)

步骤2：进入编辑窗口后根据右边灰色字体提示右击屏幕上的控件选择添加关键字和XPath；现提供关键字以及XPath两种方式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/cpjO9MojTrSnYcAYtXeZbA/zh-cn_image_0000002645387578.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=858C65648D3CB1600BD6BC5CA78244B1774961B2CA58795BA4F26FA39E8656BB)

步骤3：将鼠标移动到设备投屏上，右键单击后会出现以下功能选项：

添加控件XPath黑名单：用于添加控件的XPath作为黑名单。

添加控件关键字黑名单：用于添加控件的text属性值作为黑名单。

重新获取当前页面控件：当页面控件识别不准确，或未识别到预期控件时，重新获取当前界面的控件。

步骤4：添加黑名单控件。

（1）关键字

选择关键字控件后，会展示所选控件text属性值以及图片，点击图片可查看所选控件在整个屏幕中的位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/TN-MOv6UQA2LpKQLNTdu-g/zh-cn_image_0000002675388793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=558B4436730F00771C059C2C41A575AC9FCB7F5CF44373B45213AB5174C5CA65)

（2）XPath

选择XPath控件后，会展示所选控件的XPath路径以及图片，点击图片可查看所选控件在整个屏幕中的位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/KQUsk_i8QVKzQRTKiv30Wg/zh-cn_image_0000002675393627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F6D8608B0C0AA9213C0574BFEB485BF8C4BF4F4EADC8DD8F0EBECCA6F2E2921)

步骤5：选择控件黑名单后点击保存即可保存控件黑名单。

步骤6：查看所选黑名单信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/l9tTnKg0ScSXzimpW54AqA/zh-cn_image_0000002645393570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D565AF59CEC63776186B96D37FDB8DE8792605173653539D4DD69D1FAAC8801)

保存黑名单后展示了所选关键字以及XPath控件黑名单信息。点击图片放大可查看对应控件在整个屏幕中的位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/0z4Q34LRSrmXGW5y8n9DxA/zh-cn_image_0000002645235614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9F06B4F159DEE1621A32B7BB8D124E671E4B1A1764B753345DE3FD9C8B04693)

**编辑控件黑名单**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/okBp-urqRVKu3BYDrIS0eA/zh-cn_image_0000002645235976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB4B69692476D309580B15B0CEC6E9C279E51300414341133A3B326B37C18DA)

选择已有的黑名单，点击鼠标右键或点击窗口右上角的按钮进行编辑。

#### 性能测试报告对比

**性能测试报告对比：**提供同类性能测试服务的报告对比分析，涵盖场景化性能测试、性能基础质量测试及性能指标监控测试三大服务。

**选择测试报告**

按需选择同类性能测试服务报告对比分析，支持按任务名、备注信息或任务状态筛选。点击开始对比，即可一键生成对比报告。

性能测试报告对比有两个任务创建通道。

（1）从实用工具创建任务

步骤1：进入工具任务创建页面。

点击导航栏的实用工具，点击“性能测试报告对比”进入任务创建页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/fPRof-lVRLCH3Hqi7bJuCg/zh-cn_image_0000002663932269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=896A2B04FEC6CB2974D98D9790819DE77BCFA85B2B05C2BC81C47EF79E0C2295)

步骤2：点击选择需要分析的测试任务报告，再点击开始对比即可。

性能测试报告对比只支持场景化性能测试、性能基础质量测试和性能指标监控测试生成的报告。

（2）从性能报告页面创建任务

步骤1：在场景化性能测试和性能基础质量测试执行分析结束后，以性能基础质量测试为例，报告页面上会有“报告对比”按钮，点击后跳转至性能测试报告对比工具。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/3s1P1ypcTyW36gmchcGBXQ/zh-cn_image_0000002663932219.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F92C8E86AFE04825422E57E2714D7CF641A4313834E27F15E3EFCDF6880654C6)

步骤2**：**跳转到性能测试报告对比创建任务界面后，会自动选中刚执行完的任务；选择基线报告后，点击开始对比。

**查看对比报告**

性能基础质量测试报告对比样例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/9-RopF9TS2quLLIyIwozQA/zh-cn_image_0000002663932231.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BECFED326CDF2FEFAE79890F39B887724C8D7AD09B914BA3CA2255A03EAF69D)

场景化性能测试报告对比样例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/rRPJOaHBT9WxSZIQ-MNelA/zh-cn_image_0000002633693098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=565D2E634936039D38306136BD836106C1C951A122F332DBE83F1B6CDC9E8056)

性能指标监控测试报告对比样例：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/WWG5jqqUQjmY99QapMLHAQ/zh-cn_image_0000002664012299.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A75EEA66529E35B53B367E0D698E9BE13FB2A4E3F3DB630207BCF4277A76DB8)

#### 性能报告自动分析

**性能报告自动分析：**工具通过自动化手段深入分析测试数据，运用高级算法和技术自动识别异常情况，并尝试定位问题的根本原因，帮助用户快速找到影响应用性能的关键因素。该工具支持分析场景化性能测试和性能基础质量测试两种服务生成的报告。

**工具使用场景：**用户在日常测试开发中遇到场景化性能测试或性能基础质量测试检测出的问题时，可使用本工具进一步分析问题原因。

性能报告自动分析会将检测指标分为以下几类，仅支持对部分指标进行诊断，具体如下：

|  |  |
| --- | --- |
| **指标大类** | **指标名称** |
| 时延 | 响应时延 |
| 完成时延 |  |
| 卡顿 | 最大连续丢帧数 |
| 卡顿率 |  |

**任务创建**

性能报告自动分析测试服务有两个创建通道。

（1）从实用工具创建任务

步骤1：进入工具任务创建页面，点击导航栏的实用工具，点击“性能报告自动分析卡片”进入任务创建页。

步骤2：点击选择需要分析的测试任务报告，再点击创建任务即可。

性能报告自动分析只支持场景化性能测试服务和性能基础质量测试服务生成的报告。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/ukx22J_kRbSUQNyC4TaixA/zh-cn_image_0000002633533154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=51DD8B2F90802666F0A9E2E6BC9DF92F60D5E1A9D69D465D884462031583C953)

（2）从性能报告页页面创建任务

步骤1：在场景化性能测试和性能基础质量测试执行分析结束后，以性能基础质量测试为例，报告页面上会有“性能报告自动分析”按钮，点击后跳转至性能报告自动分析工具。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/lfW0VA3EThi0blubWf9HEA/zh-cn_image_0000002633533162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AEBC23FB0C47CAE2A21ECBC32EA7736973254C203067589AA60AA81729DA3C2)

步骤2：跳转到性能报告自动分析创建任务界面后，会自动选中跳转前的任务；点击创建任务开始分析。

**报告解读**

**基础信息**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/thI1aK1CRrGX34kLVfQXpw/zh-cn_image_0000002663932263.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4E4914D7840AAFE9A932056CF87D285DA36CE982029087999E2EAAA267A8155)

报告基础信息中主要包括如下部分**：**

- 任务信息：任务名称、开始时间、持续时间、执行人。
- 工程路径：分析的测试任务所在位置。
- 备注：备注信息支持自定义修改。
- 环境参数：支持查看任务下发的参数。
- 执行日志：支持查看任务执行过程中的日志，支持日志级别的筛选。
- 打开目录：点击打开任务数据文件夹。

**概览**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/ZEyGvc9mSW6PNuobB_0O9A/zh-cn_image_0000002664012317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FE5916EDAD1178F73E48D5DE7DF87572A0929AFD3398CD4384CA3B75C128BB7)

测试服务：分析的任务类型。

测试报告名称：分析的任务名称，点击可跳转至该报告。

支持问题分析数/问题总数：如上文介绍，部分问题不支持分析，因此分析数会存在小于总数的情况。

根因统计：所有分析问题的根因统计列表，由于一个问题可能存在多个根因，因此总数可能大于问题数。

分析结果导出：将所有支持分析的问题步骤打包归类在导出目录下，并生成excel文件存储每个文件对应的分析结论，每个问题步骤会打包成zip文件，每个 zip 文件包含 perfdata，视频和帧图片集。

导出的目录内容结构如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/_rp7iWNsQu6ERIlb8cEhUw/zh-cn_image_0000002633533178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BB94FAC93EA7C41534C69D0AF48BE93CF3B7E14E6DE5844352641A47515954E)

**分析详情**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/DDlzuBGQQ9iqo1HIx1ryuA/zh-cn_image_0000002633693062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=98FE8A3352CCA38FB9658A591F92F4A3E8142065C167FE30C27307B378C386D1)

用例场景：测试用例名称。

操作步骤：测试步骤名称。

指标类型：不达标的问题类型。

根因：导致不达标的主要原因。

指标值：指标具体的测试值。

分析结果：成功表示存在分析结论详情，失败表示该任务未分析出具体结果。

维测数据：点击打开按钮可以跳转到问题步骤对应的资源文件目录。

分析详情：点击展开可以看到对应问题的详细分析结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/VMuAlkb6T_eXL_ipI251og/zh-cn_image_0000002664012323.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6E5716B17E533DA3DFE97676E3C2935A549F9F70B47DA2BB3B2A7ACA426AAAD)

根因归属：导致此问题的主要原因在于应用还是系统。

根因描述：问题产生的原因描述，从上到下根因归类更细。

分析详情：详细的分析结果，如哪段函数耗时异常、节点创建过多等问题。

耗时分段拆解：自顶向下逐步分解性能问题，聚焦真正影响性能的问题。橙色区块代表影响性能的主要原因，需要重点关注；蓝色区块代表耗时拆解的次要原因，对性能问题影响较小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/b6tahESeTrazM0KQR8G3JA/zh-cn_image_0000002633693090.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A83668C514DA61FCD7BB37FCD20C57BFA5EE4E71147DA3695FCBCB4C1FEEBF2)
