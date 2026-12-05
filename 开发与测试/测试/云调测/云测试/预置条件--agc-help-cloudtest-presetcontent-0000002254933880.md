---
title: "预置条件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-presetcontent-0000002254933880
fileName: agc-help-cloudtest-presetcontent-0000002254933880
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云测试"
updated: "2026-11-03 09:40:19"
---
# 预置条件

在云测试自动化遍历测试过程中，您的应用可能需要登录才可以进入，或者您希望在测试过程中能够通过云测试点击某些控件、对某些控件执行文本输入，或者直接忽略掉某些控件，因此，云测试在创建测试任务时增加了预置条件的选项，以实现以上场景。您可以在创建测试任务的过程中新增预置条件，也可通过云测试主界面的“预置条件”页签新增预置条件，在需要时直接使用已预置的条件，省去反复输入的不便。

#### 在创建测试任务的过程中预置条件

#### 前提条件

- 您准备的必须是已配置签名信息且打包时编译模式设置为“release”的应用包，不同格式的应用包大小均不可超过4GB。
- 您准备的应用需要账号和密码登录，且准备好了账号和密码。或者您获取到了需要自定义指令的应用包名和应用包内对应的控件ID。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要测试的项目。
3. 在左侧导航栏选择“质量和运维 > 云测试”，进入云测试主界面。
4. 选择“测试任务”页签，点击“创建测试任务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/T9ZaW-A6Tu6HFgUFHQxZ0g/zh-cn_image_0000002764135826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C0BA89075206656D0997401A0EA8BFB06872FE001447A3ABC6BB474B8D45BF9)
5. 进入“配置测试任务”页面，在“测试对象”和“测试任务”区域进行基础信息配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/XLU2QMRWSjGAoq0_ZBYi4g/zh-cn_image_0000002793455907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D8DF164BD07D5C8ED37BB675B2B4AD1C8281D375B0D84657BBE05CA95CF5D76)
6. 在“预置条件”区域，您可以新增预置条件，也可以复用历史预置条件。
  - 新增预置条件
    如果您之前没有设置过预置条件，请参考以下步骤操作：
    1. 填写登录信息。在“xPath”后的两个方框内分别输入账号控件路径和密码控件路径。在“登录凭据”后的两个方框内分别输入账号和密码，点击“新增”可预置多个账号和密码。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Nl6Aa1vJT9GibLEcGKXYHQ/zh-cn_image_0000002764137056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF16424B8818206A3A039884AB2B2644B94D157494280154730F7DD3A1FC0362)
      | **参数** | **说明** |
      | --- | --- |
      | 账号xPath | 账号控件路径。输入内容限长255字符，只允许大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] 说明： xPath可以使用[DevEco Testing](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/get-familiar)自带的UIViewer工具查看。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/6H0ndf4oQSe-rTh6csQDeQ/zh-cn_image_0000002793375697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=0158B772E0F97A1FBCAA8DDA0DBBFA819EAC01105428726F59B848EC0EB7B7E5) |
      | 密码xPath | 密码控件路径。输入内容限长255字符，只允许大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
      | 账号 | 应用注册的账号。限长32字符，不允许有空格。 |
      | 密码 | 应用注册账号设置的密码。限长32字符，不允许有中文和空格。 |
    2. 填写自定义指令。点击“新增”可预置多个自定义指令。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/4k11BgouStiewJkS8IiQkQ/zh-cn_image_0000002764137066.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=D654E242ACC9C761AAE9DFFEBD62E5E0A1AB48C7A13E6A0EAE144B2F7922947D)
      | **指令** | **说明** |
      | --- | --- |
      | 点击 | 控件路径。某个或某些点击操作控件的控件ID。限长255个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
      | 输入文字 | 控件路径。某个或某些输入文字控件的控件ID。限长255个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
      | 输入值。限长512个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |  |
      | 忽略 | 控件路径。某个或某些忽略控件的控件ID。限长255个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
    3. 您可以打开“存为新预置条件”开关，并填写预置条件名称（只能包含中英文、数字、+ @ /_ . : [ ]）和预置条件说明。
      此步骤为可选。如果您打开了“存为新预置条件”开关，填写的登录信息将被保存，以便下次直接使用。如果未打开此开关，此次编辑的信息将不会被保存。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Jj-wcOeeTjC-PgWsnNqsVg/zh-cn_image_0000002763977162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=576DD6F530885567856692F236BC60B35684B97F02D08774FACEDFBBB459346D)
      保存的预设条件可在“预置条件”页签中查看和编辑。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/9XvmTxhwQOGmMiYfrWnJKg/zh-cn_image_0000002763977172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6D412A146F2137EB8A77382A34FA73F0F478CCF50ECCC9D013643D0DC26559D)
    4. 完成相关信息填写后，点击页面右上角的“下一步”，继续进行测试设备的配置。
  - 复用历史预置条件
    如果您之前在创建测试任务过程中保存过预置条件，或是在“预置条件”页签中创建过预置条件，则可选择复用历史预置条件。
    1. 点击“可选择已有预置条件”下拉框，选择对应的预置条件，登录信息区域将自动填充预置的条件信息。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/bTx_4xFYQ5OEqzfqsC9aDg/zh-cn_image_0000002793455903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA36445F57FF29D593B2137C7CF4CFAE5FE6020A7C69EA3CD17002476EF4652F)
    2. 完成相关信息填写后，点击页面右上角的“下一步”，继续进行测试设备的配置。
7. 在“选择测试设备”页面，您可以在搜索框中输入机型名称筛选机型，也可以根据设备形态、系统版本、API Level以及我的收藏、是否空闲机型、是否优惠机型等维度筛选您所需的机型。选择完成后，点击右上角的“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/NrjsQltrTGyddMfD7Xct6g/zh-cn_image_0000002763977166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA7B7A364A1C493B97BF1A27F4C8558549AC9050BF80E641B99D181BE3EA2D71)

#### 管理预置条件

您可在“预置条件”页签下创建、编辑和删除预置条件。

#### 创建预置条件

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要测试的项目。
3. 在左侧导航栏选择“质量和运维 > 云测试”，进入云测试主界面。
4. 选择“预置条件”页签，点击右上角的“新增预置条件”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/lSuTzbBCSKyvALPzD0Ac2w/zh-cn_image_0000002793455905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EB6BB4331E7AE2CC6C6165083181D435CE1737E5A50B158616840B03B401FC6)
5. 填写预置条件相关内容。
  - 一个预置条件中登录信息和自定义指令可二选一填写，也可全部填写。
  - 登录凭据最多支持设置5个账号信息。
  - 自定义指令最多支持设置10个指令。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/bga7oDwXT4OQIRDxEtUUvQ/zh-cn_image_0000002764137068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=A31E60537A08FB502DFECE650CCF98CC2971EBC0E0E41FB558D3777584671321)
  - 填写预置条件名称（只能包含中英文、数字、+ @ /_ . : [ ]）和预置条件说明。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/vE5rG6MzQtW_jPOaoPlTzg/zh-cn_image_0000002764137072.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=0657F659DF3427D2CB68A64C3CD73F7E0CF9732AB9C352557F007B1FA35F94BB)
  - 填写登录信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/GYQX1X4LQwK86vEjIaq8Dg/zh-cn_image_0000002764137064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E645BCC84AEE81CF1192DB0241D2CBFF03F4E3525A02D063609A21FABC78F0F)
    | **参数** | **说明** |
    | --- | --- |
    | 账号xPath | 账号控件路径。输入内容限长255字符，只允许大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] 说明： xPath可以使用[DevEco Testing](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/get-familiar)自带的UIViewer工具查看。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/nZc9_n3wTGOMG07LKRzviw/zh-cn_image_0000002793455911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=30E175A1ABA0B298AA4D0466B8A5D1FA815E9BE08B32F0A4DAE19BD194E34F19) |
    | 密码xPath | 密码控件路径。输入内容限长255字符，只允许大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
    | 账号 | 应用注册的账号。限长32字符，不允许有空格。 |
    | 密码 | 应用注册账号设置的密码。限长32字符，不允许有中文和空格。 |
  - 填写自定义指令。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/URTXaVJ9QEOx205P-RHm8w/zh-cn_image_0000002763977164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C9AAD077EF80A0D19BA0C508C8DB534A9A4BFBF92C3DA65BBEB8C7D731679F4)
    | **指令** | **说明** |
    | --- | --- |
    | 点击 | 控件路径。某个或某些点击操作控件的控件ID。限长255个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
    | 输入文字 | 控件路径。某个或某些输入文字控件的控件ID。限长255个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
    | 输入值。限长512个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |  |
    | 忽略 | 控件路径。某个或某些忽略控件的控件ID。限长255个字符，支持大小写字母（区分大小写）、数字和特殊字符+ @ / _ . : [ ] |
6. 完成配置后，点击页面右上角的“保存”，预置条件列表中会出现新增的预置条件。

#### 编辑和删除预置条件

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要测试的项目。
3. 在左侧导航栏选择“质量和运维 > 云测试”，进入云测试主界面。
4. 选择“预置条件”页签，点击预置条件列表“操作”列的“编辑”或“删除”对某个预置条件进行编辑或删除操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/uBEXEyxqSECEnGzCWlwyNQ/zh-cn_image_0000002793375693.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=413E722FEA375F1800CFB6580A0E026D30BE7C2D7ACFA737CB9C949B3C6035D0)
