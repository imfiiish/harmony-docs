---
title: "自定义测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-customizetest-0000002255036404
fileName: agc-help-cloudtest-customizetest-0000002255036404
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云测试"
updated: "2026-11-26 06:36:08"
---
# 自定义测试

您可以选择您关注的测试专项，例如兼容性、稳定性、性能、功耗、UX或隐私进行测试。系统会默认选择当前最新和热门的机型，帮助您提前发现问题，提升用户侧应用体验。

#### 前提条件

- 在使用云测试服务前必须先创建您的项目。
- 请准备好已配置签名信息且打包时编译模式设置为“release”的应用包，不同格式的应用包大小均不可超过4GB。
- 由于隐私测试需要获取应用的隐私配置信息，在进行隐私测试之前，请确保以下两点：
  - 待检测应用包关联的应用在当前账号下，否则请切换登录账号或加入对应团队后重试。
  - 应用已配置隐私声明和隐私标签。如果尚未配置，请参考配置隐私声明和配置隐私标签完成配置。

#### 创建测试任务

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要测试的项目。
3. 在左侧导航栏选择“质量和运维 > 云测试”，进入云测试主界面。
4. 选择“测试任务”页签，点击“创建测试任务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/c9saGpBOQ2yL5IB1Vh79Xg/zh-cn_image_0000002818835697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=5592444F140204CE7B48A9B5851F6C430778F22D148D54673B9E2F0AAA48B7EA)
5. 进入“配置测试任务”页面，在“测试对象”区域，上传新的应用软件包或选择之前已上传的应用软件包，并配置应用分类。
  - 上传新应用测试
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/mubQAHIETFCS73lPq1jssA/zh-cn_image_0000002818956917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=51968806D4AA2E45E500BBE5C995040DED81682FAE377A23DB925F34BC90CA97)
    | 配置项 | **说明** |
    | --- | --- |
    | 选择待测应用 | 选择“上传新应用”。 |
    | 选择应用 | 点击“选择文件”，上传您准备好的应用release包。应用包需满足以下条件才可成功上传： 已配置签名，且打包时选择“release”编译模式。应用包为HAP或APP格式，且大小不超过4GB。 当应用包的包名和版本与已上传的应用包相同，或者为In-house应用时，将不允许上传。如上传应用包时遇到其他错误，请根据弹框提示信息或[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-faq-0000002255036920#section1685818203510)进行问题定位。 每个开发者账号每天最多支持上传500次，上传成功与否均累计计数。 |
    | 应用分类 | 应用类别分三级展示，请根据实际情况配置应用的一级、二级和三级分类。 |
  - 对已上传应用测试
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/hTk4mJb4STy0TGsi6hT_7g/zh-cn_image_0000002789797552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=98049F2481A334EB4E2A7F62B04EDD64E2678A5D6985C4E980D87049B92B6DAA)
    | 配置项 | **说明** |
    | --- | --- |
    | 选择待测应用 | 选择“选择已有应用”。 |
    | 可选应用 | 应用列表分页展示您已经上传的应用软件包，每页展示15个应用。 可以翻页查找待测应用，也可以在搜索框中输入应用的名称、包名或版本号进行筛选，支持模糊查询。 点击应用列表中某个应用“操作”列的“删除”，可以删除该应用软件包。 |
    | 应用分类 | 应用类别分三级展示，请根据实际情况配置应用的一级、二级和三级分类。 |
6. 在“测试任务”区域，配置任务名称、测试场景和测试范围。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/dKZ4W89UTn6rZ23UWTdSQA/zh-cn_image_0000002789637582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=16649B4FC6137CA1CB20A134C7903FEDD0A134741F44677FA483AADC84106A9E)
  | 配置项 | **说明** |
  | --- | --- |
  | 任务名称 | 系统默认以“应用名称+测试场景”预设了任务名称，您可以按需修改。 最长不超过64个字符，只允许输入中文、字母、数字或下划线。 |
  | 测试场景 | 选择“自定义测试”。 |
  | 测试范围 | 取值范围包括：兼容性测试、稳定性测试、性能测试、功耗测试、UX测试、隐私测试。 默认勾选“兼容性测试”，您可以根据实际需求取消勾选“兼容性测试”或勾选其他测试专项。 说明： 系统暂不支持对儿童教育、游戏类型的应用或元服务进行性能测试和UX测试。隐私测试与设备机型无关，单个隐私测试任务只会下发到一个设备上。 |
  | 单设备测试时长 | 系统根据您选择的应用包格式、测试范围动态预估单个测试设备的测试时长。 选择“测试范围”后，您可以根据需要调整兼容性测试、稳定性测试和UX测试的时长。其中，兼容性测试和稳定性测试的时长需填写10~360之间的整数；UX测试的时长需填写30~360之间的整数。由于系统实现的限制，不建议修改性能测试的时长。功耗测试和隐私测试的时长不支持修改。 点击“恢复默认设置”可将已修改的测试时长恢复到默认值。 当设定的时间消耗完毕或测试任务提前完成时，系统将终止该测试任务。如果测试实际时长低于设定的测试时长，将以实际测试时长扣减时长额度。 |
7. 在“预置条件”区域，根据实际情况判断是否需要填写预置条件内容。
  - 如果您的应用需要账号和密码登录后才能正常使用，或者您想在测试过程中自定义某些特定指令，可以参考预置条件进行配置。配置完成后，点击页面右上角的“下一步”。
  - 如果您的应用不需要账号和密码登录，也不需要自定义特定指令，则无需配置预置条件，直接点击页面右上角的“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/auU-aCmbQ8qpW4xMJz5M6w/zh-cn_image_0000002818956903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=435FCDF4794DD5C232F56AAA3DDC753F0634FB4C03A87038E1F601F16CF86C25)
8. 在“选择测试设备”页面，您可以在搜索框中输入机型名称筛选机型，也可以根据设备形态、系统版本、API Level以及我的收藏、是否空闲机型、是否优惠机型等维度筛选您所需的机型。选择完成后，点击右上角的“提交”。
  - 当您选择多台设备同时进行测试时，测试时长将累加计算。如果实际测试时长低于设定的测试时长，将按照实际测试时长扣减时长额度。
  - 系统根据您当前设置的测试场景及测试范围，判断设备是否支持本次测试。例如，您选择了自定义测试场景和3类测试专项（兼容性测试、稳定性测试和性能测试），仅当设备完全支持这3类测试专项时，该设备卡片才会被高亮显示并支持选择；如果有1类测试专项（如性能测试）不支持，该设备卡片左下角将显示“当前设备不适配”字样，且该设备将被置灰不支持选择。如果无适配设备，您可以点击页面右上角的“上一步”，返回至“配置测试任务”页面，修改测试场景和测试范围后重试。
  - 点亮设备卡片右下角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/m2R46_kmQKmFix15cA9Vvw/zh-cn_image_0000002818837007.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=38798FD6E56D1836D5E424B5AEDF233BCD92F14F6D4299C1460BD18FC4E14A66)可以收藏该设备。后续创建相同测试场景的测试任务时，通过“其他信息”过滤项中的“我的收藏”即可筛选出已收藏的设备。
  - 当前HarmonyOS 5及以上设备数量有限，为避免排队，建议您错峰在8点~12点期间进行应用软件包测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/lCiTXH7lQqW4GLF3JO3AGw/zh-cn_image_0000002818836991.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=94EA3FD2EC7448E80B44C4DC8568734ECC5C36FF20132CDB5D3AE8BDD34C526E)
  如果所选设备处于繁忙状态，您将在页面右侧已选择设备区域看到红色的提示信息。建议您根据预计排队时长，合理安排测试时间。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/TDH7HZS1RD6hMediH_SA3A/zh-cn_image_0000002818836975.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=71845188EBBCBC2EE44AC229105AF0105028855330680F5DC20460FA76C60A83)
9. 在弹出的“使用详情确认”提示框中，点击“提交”。
  - 未开通按量付费且余额充足时，您可直接提交测试。但为防止实际用量超出套餐余额影响测试，建议您点击页面中的“开通”或参考升级付费档开通按量付费。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/xxmQ9bRRT0uvdmDwe5dWUQ/zh-cn_image_0000002818956949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0265AC009F77CA8678A19D5AF86ED0184104569255D18A8BBB893848AA80223)
  - 未开通按量付费且余额不足时，建议您点击页面中的“购买套餐包”订购付费套餐，或者点击“开通”升级到付费档。具体请参见订购付费套餐包或升级付费档。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/MrNIA1tSTVqFtnvfV4VbnA/zh-cn_image_0000002818956877.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE91CE812D768D27DE5F0A2302D9BB267B7AF2615E709B3F537351D59B9703A4)
  - 已开通按量付费且余额充足，您可直接提交测试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/NNzKmRkoS4SeLUooPWc8vQ/zh-cn_image_0000002789637632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6270F0520273C6CFAF63E42462259B3EAC6039EEAC1514FEFE9D857B041A511)
10. 系统返回至“测试任务”页签，测试任务列表默认按创建时间倒序排列，最新创建的测试任务展示在列表最上方。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/6aUSZOw-QOmuXan8hMhA1w/zh-cn_image_0000002789637576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=49CBF5319242A35D940E797072D985E40A2E068E3AF6179EACA140CA651E6D77)

#### （可选）终止测试任务

测试任务状态包括以下七种：排队中、测试中、通过、未通过、执行失败、已终止、终止中。

- 状态为“排队中”或“测试中”的测试任务尚未执行完成，允许在执行过程中终止，但终止后不支持重新测试，需要重新创建测试任务。
- 状态为“通过”、“未通过”或“执行失败”的测试任务已经执行完成，故不支持终止。
- 状态为“已终止”或“终止中”的测试任务已经执行过终止操作，无需再次终止。

#### 终止“排队中”状态的任务

1. 在“测试任务”页签，通过搜索框或测试任务列表中“应用类型”、“测试场景”、“测试状态”右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/AU_HBhKnTTaIX_OefYc8XA/zh-cn_image_0000002789637602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C4428FFE7361B31C812E16EAD2D0C5F93BF5FA3C9FD9908E0EEEE00FF2302B3)筛选出“排队中”状态的目标测试任务，然后点击“操作”列的“终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/TbJIXRvSTXewnBWb06oThg/zh-cn_image_0000002818956897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=F68D6459792F85CDB8CCFCA6F500593F7AFA29C2A2AADFA5680C571826CEF685)
2. 如确认无误需要终止该测试任务，请在弹出的对话框中点击“确认终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/NzBwHkORQRWcPJiPDzMSvg/zh-cn_image_0000002789797508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=33CAB12DDA5C97619F3D9759BF80ADE9A8DC1BE4283EED9117655A7347EDBE8D)
3. 测试任务的“测试状态”将立即变更为“已终止”，系统将全额退还本次任务预扣的配额时长。由于“排队中”状态的测试任务尚未开始执行，故排队过程中和被终止后均不提供测试报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/JRV1G_wdQoe8PEacEceT8g/zh-cn_image_0000002818956933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDE7217FAF16A3A97BE450FA9B2E62E61B2AEEB7C2DD4EA8F47CECEA7A1C85C4)

#### 终止“测试中”状态的任务

1. 在“测试任务”页签，通过搜索框或测试任务列表中“应用类型”、“测试场景”、“测试状态”右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/emVr5OBETm-qcxCqrLXeig/zh-cn_image_0000002789797564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=704997A7D8B581C386A2E6C83FBBD928C77BC974B4915EBCFA56AAE6315BB9AF)筛选出“测试中”状态的目标测试任务，然后点击“操作”列的“终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/BziSEKfXRR6chSGO79s4MQ/zh-cn_image_0000002818956911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DDEDF5DF6D47C99BBBF4AA6660814B23C1F5DE025D89AC6AC404A3A524BF2DF)
2. 如确认无误需要终止该测试任务，请在弹出的对话框中点击“确认终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/mmUeFAz5SpWktPBOgZNmbQ/zh-cn_image_0000002789797500.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6AB1726D36D03575FD764659DF8AFD19CB654490FB4341875E916318668BC8F)
3. 被终止测试任务的状态变化和终止时长取决于您选择的测试范围。
  终止“测试中”状态的测试任务，系统不会全额退还预扣的配额时长，而是根据远程真机实际被占用的时长进行实时结算扣除。不足1分钟的占用时长，将向下取整扣除，例如任务运行11分钟15秒时被终止，则扣除11分钟配额时长。计算方法如下：
  实际扣除的配额时长 = 点击任务“操作”列“终止”按钮的时间 - 各测试专项测试报告详情页中的测试开始时间，然后向下取整相加。例如，任务的测试范围包含兼容性测试、稳定性测试、功耗测试、性能测试和UX测试，20:00:56点击终止按钮时，兼容性测试、性能测试、UX测试尚未启动测试，稳定性测试的测试开始时间为19:37:18，功耗测试的测试开始时间为19:36:16，则实际扣除的配额时长为：[20:00:56 - 19:37:18] + [20:00:56 - 19:36:16] = 47分钟。
  - 若测试任务仅包含隐私测试专项，则任务将立即终止，“测试状态”变更为“已终止”。
  - 若测试任务包含隐私测试之外的其他测试专项，“测试状态”将变更为“终止中”。随后，系统将对下发该测试任务的远程真机进行APP卸载、环境重置和计费结算。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/OXx_Lp7cTWGKCN-Pp6J1yQ/zh-cn_image_0000002818836979.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C0A913428BAF4910FBA9AE989DAB9972E66C93563556E4136F8154DCE86BF1F)
    任务终止过程消耗的时长，系统不会扣减时长额度，终止完成后任务状态将变更为“已终止”，并提供已执行测试专项的测试报告。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/JjK9LHckRrO_FXJQ68oO0Q/zh-cn_image_0000002793687674.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF4A179CB1799E7FDA90CC7293E84A5938BF88E5A3F14EB343CC759A26A59F7F)

#### 查看测试报告

1. 测试任务创建完成后，非“排队中”状态下，您可以随时进入测试报告页面查看任务执行情况。
  - 测试任务执行过程中查看测试报告
    测试任务未完成时，在云测试主界面，选择“测试任务”页签，点击待查看测试任务“操作”列的“查看报告”，即可进入测试报告页面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/J0DOrQOrTEmglj5f9hf4XQ/zh-cn_image_0000002818837023.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8335F686261E6F54B37C08ADC2A0F641648CCB88681E96E85EF430BBFE232182)
  - 测试任务执行完成后查看测试报告
    测试任务执行完成后，系统会发送邮件通知您。您可以点击邮件中的“云测试”链接返回“测试任务”页签，根据邮件中的测试场景、任务名称信息定位到具体的测试任务，然后点击该任务“操作”列的“查看报告”进入测试报告页面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/YiLfymLCTRiFTOi91NASgQ/zh-cn_image_0000002818956923.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFB18A00E46179AD5FE79EDDC4096CBEDFDD9E9C9A2B5E9327D308FF83CF65A6)
2. 自定义测试的测试报告页面默认以总览维度展示被测应用的测试执行情况，包括应用基本信息、各测试专项执行结果以及问题汇总。
  测试报告总览页面的信息分布如下：
  - 测试报告信息区域
    展示测试报告ID、测试时间以及测试时长信息。点击该区域右侧的“下载应用”，可将该被测应用的原始应用软件包下载至本地。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/62-FIpsoS26H56fpoEkhUg/zh-cn_image_0000002818956927.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D3B1A9B7BD915B2E5165318F89AF52E870567896D6A54F4EC969AE7F7C478ED)
  - 应用与测试信息区域
    展示被测应用的名称、版本、API Level、大小、适配设备等应用基本信息，以及测试设备详情、该测试任务的测试场景和测试结果信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/U3TjKmt1QcmSmhhu0O9EQw/zh-cn_image_0000002789797556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CD494EC41A9C522611E1D69A677329F309F59B71811CB90E90CE7686506989A)
  - 测试总览区域
    展示该测试任务总体执行情况以及所选测试专项的测试结果。当测试任务未完成时，系统会在每个测试专项完成后自动刷新测试总览的统计结果。
    - 左侧采用雷达图展示应用在不同测试专项的达标情况。雷达图中，绿色表示通过，黄色表示通过但存在警告项，红色表示不通过。
    - 中间区域逐行展示所选测试专项的统计结果，点击“不通过项”或“警告项”的统计数值可跳转至对应的测试专项页签。
    - 右侧提供问题总体分析与建议。
    测试专项页签，由您创建自定义测试任务时选择的“测试范围”决定。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/QcKCZ5fZQoaawGbD3Ah6qw/zh-cn_image_0000002818836999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=80B91A831708695AB1D794FA633B44B706003CB6B1E0CC5E6E589CE1BE32C8DC)
  - 问题总览区域
    问题总览列表汇总展示所选测试专项中的“不通过”和“警告”类问题，并支持通过“测试结果”下拉框进行问题筛选。
    - 点击“影响机型”列的机型名称可打开被测应用在该机型上的测试报告详情页面，重点提供测试发现的问题项、问题详情、问题描述、异常日志和问题截图。
    - 点击“操作”列的“说明文档”可查看该检测项详细的检测标准。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/dQuX_LbkRHO_Zv8xYndy7w/zh-cn_image_0000002818836995.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=561942E1D81519D6DBB3EB832DD862686B374AF130F3AA59FFCECF9D0E7CADFB)
3. 在测试总览区域，除“总览”页签外，每个测试专项均对应一个TAB页签。每个TAB页签内展示对应测试专项的测试详情（包含测试总项、测试通过率、通过项、不通过项、警告项）、问题类型分布、设备型号分布、系统版本分布和屏幕分辨率分布情况。点击不同测试专项页签，可查看被测应用的测试专项执行情况。各专项的测试报告详情请参见：兼容性测试 | 稳定性测试 | 性能测试 | 功耗测试 | UX测试 | 隐私测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/ubbZ_UouTfKHyo5m3ti5ow/zh-cn_image_0000002789637642.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E52E0E7FD6E3B01A41AEEA63570515D35566E05090104F6349D9F5D3C7784A3)
