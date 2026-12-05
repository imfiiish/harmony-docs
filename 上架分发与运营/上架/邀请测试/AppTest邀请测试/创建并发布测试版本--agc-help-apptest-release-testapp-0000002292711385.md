---
title: "创建并发布测试版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-apptest-release-testapp-0000002292711385
fileName: agc-help-apptest-release-testapp-0000002292711385
lang: cn
section: "上架分发与运营 > 上架 > 邀请测试 > AppTest邀请测试"
updated: "2026-10-30 09:56:07"
---
# 创建并发布测试版本

#### 版本号格式要求

- VersionName：A.B.C格式，允许数字和小数点
- VersionCode：正整数
- buildVersion：可以是A/A.B/A.B.C格式，必须纯数字

#### 版本号规范

- 测试版本的VersionCode必须高于发布过的全网版本的VersionCode。
- 测试版本的VersionCode不能低于发布过的测试版本的VersionCode。
- 不允许两个在架测试版本的VersionName、VersionCode和构建版本完全一致。
  - 若您配置了buildVersion，首个构建版本需要经过邀请测试标准审核，后续的构建版本只修改buildVersion，则通常只需经过分钟级的快速审核，您需要按序排列您每个构建版本的buildVersion。构建版本通过审核后即可开始测试。
    以版本号1.0.0（2026_1）为例，VersionName=1.0.0，VersionCode=2026，buildVersion=1
    首个构建版本1.0.0（2026_1）已经过邀请测试标准审核，此时再提交1.0.0（2026_2）、1.0.0（2026_3）…后续的构建版本则只需要经过分钟级的快速审核。
    如何配置buildversion请参见：[app.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/app-configuration-file)
  - 若用户已安装测试版本，支持直接安装更低VersionCode的测试版本与正式版本，无需卸载高版本后重新安装，应用数据亦不会被清除。因此，请您确保用户在降级安装时，不同版本数据相互兼容。

#### 发布测试版本

您可创建并发布测试版本，并选择您要分发的测试群组。邀请测试最多允许100个版本同时在架，邀请测试和公开测试的总计版本数量不超过100个。

1. 在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面，点击右上角“创建测试版本”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/rJudZZaSTB6iaPVAlYucnQ/zh-cn_image_0000002763976012.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=52F4093A7190D526FC15FD2E2F8823938583EB3A434E385A38204ECF19AC1CB1)
2. 在弹出的“创建测试版本”窗口，选择“邀请测试”，填写“版本描述”，点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/lda_qox3RSansHJFquHuwA/zh-cn_image_0000002793454765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=A13F6316476DB7CF6373E23A1D6C4BAC3D436B60FC4744FE19A6BF8580D31FF5)
  | 参数 | 说明 |
  | --- | --- |
  | 版本描述 | 自定义测试版本描述，以便于您区分不同的测试版本，不会向AppTest用户展示。不超过30个字符。 |
3. 系统自动进入“版本信息配置”页面，您可以开始配置版本基础信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/JkZvrk1OSfGeU6IHTzWbbA/zh-cn_image_0000002793454731.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=442E7BE841BA446CD88CAD3420AF0A184C7BAC9EEA1AEEF79AA5D7335B976686)
  | 参数 | 说明 |
  | --- | --- |
  | 测试阶段 | 创建版本时选择，不可修改。 |
  | 测试时间 | 邀请测试版本的开始时间和结束时间，只有当前时间到达开始时间时，测试用户才能通过兑换邀请码或公开链接下载邀请测试版本。测试时间到期后，未下载的测试用户将无法参与该版本的邀请测试。 邀请测试的测试时间当前最大有效期为90天。 测试时间到期后，已参与测试的用户仍可以继续测试，直至安装时间超过90天，90天后应用将无法启动。 |
  | 支持设备 | 默认勾选创建应用时选择的设备类型，支持在此处增加设备类型。 选择“手机”时，即便包里未声明平板或PC设备，测试版本也会默认兼容分发到平板或PC设备。 选择“平板”时，即便包里未声明PC设备，测试版本也会默认兼容分发到PC设备。 |
4. 配置软件版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/IrDHVulGSqW43RPpIIfXvw/zh-cn_image_0000002793374563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=88D27FD48C90A193549BF196E6DF30233702DA83ECAE6A1142342A32A2D0916C)
  | 参数 | 说明 |
  | --- | --- |
  | 发布版本 | 点击“版本选取”，选择您之前在“软件包管理”菜单上传的软件包，点击“选取”。一个测试版本只允许选取一个软件包。具体操作可参考[选择待发布软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-choose-pkg-0000002278981434)。 |
  | 版本描述 | 创建测试版本时自定义的版本描述，支持修改。不超过30个字符。 |
5. 配置测试信息。
  测试信息默认继承全网版本信息或最近一个测试版本填写的信息。如需调整，请在当前测试版本提交前重新审视并修改，测试信息配置不影响全网版本的应用信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/ZONfc0ZqS9Kk99lSzw7tMw/zh-cn_image_0000002793454763.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D49F5B3F47E2C3679E7CC250CE0DBC14EA88AA86426C370260CC6314D82FC88E)
  | 参数 | 说明 |
  | --- | --- |
  | 语言 | 配置语言信息，支持5种语言。 |
  | 应用图标 | 上传应用图标，各设备类型的图标规范请参见[素材规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976)。 |
  | 应用名称 | 创建应用时填写的名称，支持更改。 |
  | 应用介绍 | 简单描述该应用的功能、产品定位等，不超过8000字符。 |
  | 测试说明 | 介绍此测试版本的功能和特性，不超过1000字符。 |
6. 配置隐私声明。
  HarmonyOS应用支持选择自定义隐私政策或者使用隐私声明托管服务生成隐私声明，元服务仅支持使用隐私声明托管服务生成隐私声明。
  - 自定义隐私政策
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/HAN3hFZpRce1qrjF8KDrPw/zh-cn_image_0000002793454735.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5F626A89E00FD8C5908CEC0B7E662FAC8CA48366D3E462BEB35F01BD19204FC)
    - 隐私政策网址：该网站将供用户访问，从而了解服务是如何处理敏感的用户数据和设备数据。
    - 隐私权利：提供用户实施其权利的相关网站，例如：删除、修改、导出个人数据的入口。
  - 使用隐私声明托管服务生成隐私声明
    使用隐私声明托管服务，可基于HarmonyOS 开发者中心提供的标准化模板生成隐私政策和用户协议。请先点击“协议服务”前往对应菜单生成隐私政策或者用户协议，具体操作可参见[管理隐私声明](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-privacy-policy-overview-0000002316881805)。隐私政策或者用户协议生成后，您才可在“隐私政策”或者“用户协议”下拉框中选择到。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/lXdWbmQzSd-eXJ1G7sK85g/zh-cn_image_0000002793454749.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=434D408AF4A51BBEDE1F2AA988DC6869F789E652F9C39EABD00BF423EEBFB68D)
7. 配置是否向测试用户展示当前最新在架版本的应用截图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/hM61YaJZRoq9lDwlEvyeYQ/zh-cn_image_0000002764135904.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=17048BF1974CE421DA935F8BE0273E4484DAFF58CD1A5E0567092C294D889731)
8. 填写联系方式。
  账号归属地为中国大陆地区的开发者，还需预留应用负责人的姓名和联系方式，以便于华为审核人员与您联系沟通。我们将通过电话、邮箱、企业微信等渠道，为您解答应用审核问题、告知上架审核结果、通知应用整改或下架事宜。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/DJ1XkQuXSxu8PTquzdybYg/zh-cn_image_0000002763975990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=377598559BDAACB79211A41EDD109B2E74F40D3DFE7047E4B236CF5F41550836)
9. 补充应用审核信息。
  如果您的应用需要对用户进行身份验证，请提供测试账号信息，以便华为审核人员可以使用该账号完成相关功能的审核。
  如果您的应用需要对用户进行身份验证，请提交有效的账号信息，若应用内的功能需要连接设备或需要特殊的运行环境等场景才能使用，请提供演示视频或文件，以便华为审核人员完成相关功能的审核。
  - 需要登录进行审核：如果存在需要登录后才可使用的功能，需要勾选，并提供测试账号和密码。
  - 备注：提供有助于审核人员更准确、高效测试您应用的额外信息，比如在审核时需要的特别设置等。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/LvxbNJZFTK28sBQaRrnM8g/zh-cn_image_0000002764135898.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A0AA1A09B9B7D95E8F7417FFFA7BB2CF0923B0B6AA589E32282193DCBE2BB46)
10. 配置是否上架自检信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/Q1lM26VdQ-6fXTQ4u0D-ww/zh-cn_image_0000002793374557.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=85430DD77908E7B2984C1F13F958BC7D76F581E64E067156C16FF897F15BF58C)
  若您具有自检报告通知功能，可勾选发送自检报告通知，若自检不通过将通过邮件和互动中心向您发送自检报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/R28NI1Z5Sdm9vRQQXro9yg/zh-cn_image_0000002764135914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADB369F0AA93D0DE7A019FF9F1503D87D301F14E9774F0B5108A176D863FDF37)
  | 参数 | 说明 |
  | --- | --- |
  | 上架自检 | 选择“是”，将提交邀请测试并按照正式上架的审核要求自检，上架自检预计1天完成。选择“否”，将仅提交邀请测试审核，不进行上架自检。上架自检不影响您邀请测试的上架结果。一个应用仅支持同时存在一个上架自检中的任务，已存在上架自检任务时，再次创建邀请测试将不会展示上架自检选项。 |
  | 自检报告通知 | 仅自检不通过时有报告。 |
11. “配置测试版本信息”完成，点击右上角“下一步”进入“选择测试用户”步骤。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/IhDafbNSST6kPGsL-rIY-w/zh-cn_image_0000002776914044.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=6074A1380937F2065C9A302C35111D5C03FCC30B02C14C37861378BD5A6BE00B)
  | 参数 | 说明 |
  | --- | --- |
  | 测试用户 | 选择需要参加邀请测试的测试群组。内部测试群组不超过100个，外部测试群组不超过300个，参与的测试用户不超过10000个。 点击“管理测试用户”，还可快捷前往“测试用户”菜单新增、修改或删除测试群组。 |
  | 发送测试通知 | 若您选择“是”，系统会向您选中的测试用户群组发送通知（华为账号通知或邮箱）。选择“否”则不发送。您也可以在测试版本发布后，前往“测试用户>管理>重新邀请”指定用户通知。 |
12. 选择外部群组，点击“提交审核”进入“发布测试版本”页面。若您为企业开发者，首个构建版本需要经过全面审核，后续的构建版本通常只需经过基本审核。构建版本通过审核后即可开始测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/8WXbkWWLTvqBzZ0zksjbzg/zh-cn_image_0000002793374533.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=40CF14565E0DDD3E374C1480A09843491ACDD5EC8E50970C7FBAB14DECE75A7B)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/gh_cYMFDTL69dsGiRJXx2g/zh-cn_image_0000002764135928.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=86C768E9663681203C82DEFB8B34FDADE9B8E8BAAB7A4FE4AE1D69264997F88E)
  若仅选择了内部群组，点击“保存”进入“发布测试版本”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/tpFl9MrdSDKCYO0dDMKIsw/zh-cn_image_0000002793454771.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=13302DED27F41E26CC23E403371D538B0E19FE0571B0010667C4D4727479CDE6)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/FFgZVLkLRGi75oXZbTi2WQ/zh-cn_image_0000002764135894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=80ED8FF8CAAB37F909364E0AF3E16A982A4E89F998BA57C4A177DED7D29BAF51)
  | 参数 | 说明 |
  | --- | --- |
  | 版本状态 | 显示当前版本状态。 |
13. 提交成功后，可在“测试版本列表”页面查看版本审核状态和上架自检结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/wler4uqDSkiVl0HDO-pttA/zh-cn_image_0000002763976010.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2F860B7521C6C92BEF6EC5925C689810875DBC1B253ACC99AB4DB006C6CBA01)
  版本状态共包含以下几种：
  - 正在审核：测试版本提交成功之后的状态。您可以撤销审核，撤销审核后，版本状态变为“准备提交”。
  - 等待生效：审核通过后，还没到测试时间，状态为“等待生效”，下方展示测试时间。您可以手动停止测试，停止测试后，状态变为“已失效”。
  - 正在测试：审核通过后，到达测试时间，状态为“正在测试”，下方展示测试时间。您可以主动停止测试，停止测试后，状态变为“已失效”。
  - 审核不通过：测试版本审核驳回后，状态为“审核不通过”，状态旁会显示审核不通过的原因。
  - 已失效：开发者手动停止测试、复测不通过、或者到达测试截止时间时，状态会变为“已失效”，状态旁会显示已失效的原因。
  上架自检结果共包含以下几种：
  - 自检中
  - 测试完成：自检存在中等问题，可能影响正式上架，建议修改
  - 上架自检不通过：自检存在严重问题，影响正式上架，必须修改
  - 上架自检通过
  当上架自检结果为“测试完成”或“上架自检不通过”时，您可点击“上架报告”按钮，查看详细自检报告。（只提交预审检测的报告按钮为“查看报告”）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/W3HKHIc1QuqrLjieI98jxg/zh-cn_image_0000002764135942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0A4CC6CB30606EC9A167F8CD946C1C020B22CC8F5C07ABADAD7FCA1D696C78A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/a_YJi9zjRymjM442ICB4Pw/zh-cn_image_0000002793454739.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=027BFB09339AB8D0FA8BFF08E1C3FBAF5F2F8A5F3AD8E258D8E2A75E960AA214)
  当创建了多个测试版本时，“测试版本列表”页面会将各测试版本按VersionName归类展示。
  - 未上传软件包的测试版本全部归类在“VersionName 未知”栏。
  - 上传软件包之后，HarmonyOS 开发者中心根据包VersionName将测试版本归类到对应的“VersionName”栏。例如，包VersionName为3.0.0的测试版本展示在“VersionName 3.0.0”栏。
  - 每个“VersionName”栏下展示各个测试版本的VersionCode和构建版本。不允许两个在架测试版本的VersionName、VersionCode和构建版本完全一致。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/KOrpilCwQ-KjMq6hGME75Q/zh-cn_image_0000002793374523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=B876B319531CB8D7F8F8A03F7474B2F0BB7253133E3BFDDE736D44A06416DE2C)
  已失效状态的测试版本可批量删除，勾选需要删除的邀请测试版本后点击“批量删除”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/wGfy3iXBTEKvGYa4M-TNig/zh-cn_image_0000002763976008.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB6AA6620DA8FADA1A2C3A10C5926B96875BA815C1E41175D7F07EBDEAD754EA)

#### （可选）修改测试时间

当您的测试版本的状态为“等待生效”或“正在测试”时，您还可修改测试时间，如提前启动测试，延长测试时间等。

1. 在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“版本列表”页面，点击需要修改测试时间的测试版本。
2. 在“基础信息”栏，点击“测试时间”后的“修改”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/Z2xbODpWSFyctWq3-yM4PQ/zh-cn_image_0000002763976000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=81131B9A3A0F1E121CF5085BCE25880C143F530A6A365D814927BC328E3B56AF)
3. 在弹出的“修改测试时间”窗口，选择新的测试开始时间和测试结束时间，点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/W636A0NxS0e6TyKxU2oq1g/zh-cn_image_0000002793454759.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B7B7BEFCA8B431EA42E73B1AAF17BA69BEA2B0EE114B55E43B820C3248632B8)
  - “正在测试”状态的测试版本不支持修改测试开始时间。
  - 若将“等待生效”状态的测试版本的测试开始时间修改为当前时间之前，点击“保存”后，测试版本的状态会立即变为“正在测试”。
  - 邀请测试最大有效期为90天，若测试时间已达90天，则无法再延长。

#### （可选）增加测试群组

在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面，进入对应测试版本“选择测试用户”页，点击添加按钮选择新增群组。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/T9DIxMIfQfWrTJerPnqeOg/zh-cn_image_0000002764135910.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F028BC28400A8CC53933CAD0B723BC9B4D82F8E143CF5AC56E4ECC6542AA59A)

- “审核不通过”和“已失效”状态的测试版本不允许添加测试群组。
- 群组只支持新增，不支持去除。
