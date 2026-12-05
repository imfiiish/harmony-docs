---
title: "隐私测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-privacytest-0000002465035109
fileName: agc-help-cloudtest-privacytest-0000002465035109
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云测试 > 查看专项测试报告"
updated: "2026-10-09 13:45:13"
---
# 隐私测试

云测试提供应用或元服务在真机设备上的隐私测试能力，支持检测隐私政策的选择和同意、隐私保护能力、隐私通知、向第三方披露和收集等方面隐私问题，从而规范应用全生命周期的隐私行为。

#### 前提条件

您已成功创建测试任务，且配置的“测试范围”包含“隐私测试”。

#### 查看测试报告

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要查看测试报告的项目。
3. 在左侧导航栏选择“质量和运维 > 云测试”，进入云测试主界面。
4. 选择“测试任务”页签，您可以通过搜索框或测试任务列表中“应用类型”、“测试场景”、“测试状态”右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/rsQTuP9QRvSyhm6INr9aeA/zh-cn_image_0000002748609185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA0B13F2CFF28CA968393360B43866130D648F25A035C10E8B3284551F3C85BC)筛选出您要查看的测试任务，然后点击“操作”列的“查看报告”进入测试报告页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/3OBh-cC1RdOOQek2VKkdYw/zh-cn_image_0000002718929286.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=30D589732A6AFF85D14CD85415CDDE84A14CDB4D8612E3FC799404D8491AAC6B)
5. 在总览与测试专项区域，点击“隐私”页签，可查看被测应用或元服务在隐私方面相关指标项的检测结果是否满足要求。
  隐私测试支持的检测项和检测标准见下表。
  | **检测项** | **说明** |
  | --- | --- |
  | 选择和同意 | 检测被测应用或元服务在如下方面是否满足要求： 访问、收集、使用或披露个人信息，需获取用户同意或具有其他法律基础。应用权限申请遵循最小化原则。权限申请需告知权限使用目的，禁止诱导欺骗用户授权。应用向用户申请权限的弹窗中，应用名需要与应用实际名称保持一致。应用向用户申请权限，不应该在系统权限申请弹窗前进行自定义弹窗，对用户体验造成影响。禁止提前、批量申请敏感权限。 若全部符合要求，则通过；若某一项不符合要求，则判断为不通过。 |
  | 隐私保护能力 | 检测被测应用或元服务在如下方面是否满足要求： 个人信息标签与应用实际收集的数据保持一致。访问图库时应合理使用Picker。访问联系人时应合理使用Picker。访问音频文件时应合理使用Picker。隐私政策网址需能正常打开。应用内隐私政策内容需与使用标准化隐私托管服务生成的隐私政策一致。 若全部符合要求，则通过；若某一项不符合要求，则判断为不通过。 |
  | 通知 | 检测被测应用或元服务在如下方面是否满足要求： 隐私政策应描述收集个人信息的目的、方式和范围。隐私政策提供收集个人信息清单、向第三方共享信息清单。 若全部符合要求，则通过；若某一项不符合要求，则判断为不通过。 |
  | 向第三方披露 | 检测被测应用或元服务的隐私政策是否包括嵌入的SDK列表。若包括，则判断为通过；反之，则判断为不通过。 |
  | 收集 | 检测被测应用或元服务在如下方面是否满足要求： 禁止超频次收集个人信息。禁止以特定频率收集个人信息。禁止过度收集和使用个人信息。 若全部符合要求，则通过；若某一项不符合要求，则判断为不通过。 |
  | 设置错误图标图片格式 | 禁止应用或元服务设置错误或不支持的图标图片格式。 |
  | 名称清晰准确 | 应用或元服务名称应该清晰准确。 |
  | 账号规范性检查 | 检测应用或元服务是否集成第三方账号Kit。若已集成第三方账号Kit，则必须同时集成华为账号Kit（即[Account Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-kit-guide)）。若符合要求，则通过；反之则不通过。 |
  | 广告规范性检查 | 禁止元服务使用第三方广告Kit。 |
  | 输入法检查 | 若应用或元服务的任意HAP包中存在inputMethod类型的ExtensionAbility，则该应用或元服务的分类必须为“应用 > 实用工具 > 输入法”。 |
  | web内核检查 | 禁止应用自带浏览器内核。若应用需渲染打开网页，建议使用[ArkWeb](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/web-component-overview)组件。 |
  | 元服务API集检测 | 禁止元服务使用非“[元服务API集](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-apis-intro)”的API ，建议改造为元服务支持的接口。 |
  | webview组件检测 | 禁止元服务使用ArkWeb组件，建议使用[AtomicServiceEnhancedWeb组件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomicserviceweb-guidelines#atomicserviceenhancedweb)。 |
  | 初始化接口 | 检测游戏是否集成Game Service Kit的[init](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit)接口。若已集成，则通过；反之则不通过。 |
  | 获取玩家信息 | 暂不支持。 |
  | 上报角色 | 暂不支持。 |
  | 绑定玩家 | 暂不支持。 |
  | 联合登录 | 检测游戏是否集成Game Service Kit的[unionLogin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin)接口。若已集成，则通过；反之则不通过。 |
  | 认证授权 | 暂不支持。 |
  | 玩家变化事件监听 | 暂不支持。 |
  | 设备合规 | 检测游戏是否集成Game Service Kit的[verifyLocalPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer)接口。若已集成，则通过；反之则不通过。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/fjcl_Z2sRtCQ73BqicJUUQ/zh-cn_image_0000002719090298.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=992712D528740DF2E8ABFC587D5F64E105C7A76ACA9BF505F182A4F8C88C62CE)
  测试通过率的计算公式如下：
  测试通过率 = 通过项/测试总项。其中，测试总项包括通过项、警告项和不通过项，测试结果表格中显示“--”的未检测项不计入测试总项。
6. 点击问题汇总区域的“按问题”页签，可查看被测应用存在的功耗问题列表，并支持通过“测试结果”、“问题类型”下拉框进行问题筛选。点击对应问题“操作”列的“说明文档”可查看该检测项详细的检测标准。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/KcoyFbq7RRq_gop8flmuGg/zh-cn_image_0000002748610281.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=00A1C1E82AE8C1D1024AC70BA4ED72ED9BC7ECBF196103DF95002BB9F6D3C859)
7. 点击问题汇总区域的“按机型”页签，可查看被测应用在所选测试设备上各检测项的具体执行情况，并支持通过“测试结果”、“系统版本”或“设备类型”下拉框进行筛选。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ibDK0wgySh2ESmPHjw0aVw/zh-cn_image_0000002719090296.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8675567C3260029CF5BC4C70446B34DD7073B6562C3814410E4A4CEAE60AA0AD)
8. 点击测试设备“操作”列的“查看详情”，将打开被测应用在这款机型上执行的测试详情。该测试报告详情中包含隐私测试时间、测试时长、被测应用信息、运行被测应用的测试设备、测试结果等信息，同时重点提供测试发现的问题项、问题详情、问题描述和问题截图。
  当检测到应用存在隐私问题时，“问题详情”页签左侧会列出所有发现的错误及警告。点击这些错误或警告，可查看对应的问题描述和问题截图。
  - 隐私测试与设备机型无关，单个隐私测试任务只会下发到一个设备上。
  - “日志文件”页签不提供隐私测试日志。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/F9atoo0FTqu7TJUsuswn_g/zh-cn_image_0000002748610279.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DDBA5283BC815A29B848675728C5BC214713ED9BF8BDCD40A710ED1F50FC906)
