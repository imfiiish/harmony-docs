---
title: "上架测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-releasetest-0000002289646673
fileName: agc-help-cloudtest-releasetest-0000002289646673
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云测试"
updated: "2026-11-03 09:40:16"
---
# 上架测试

上架测试按照应用市场应用上架的标准进行测试，为您的应用上架提供质量保证。上架测试可对应用进行兼容性测试、稳定性测试、性能测试、功耗测试、UX测试和隐私测试。

上架测试通过仅表示相关测试项通过，无法确保该应用审核通过。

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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/e-a5YLYHQrehsFckledm2w/zh-cn_image_0000002764135826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=66F0F1FC52D91637578BF2D4427070F02AAD8BC73B284F3609648F437F6F1708)
5. 进入“配置测试任务”页面，在“测试对象”区域，上传新的应用软件包或选择之前已上传的应用软件包，并配置应用分类。
  - 上传新应用测试
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/K7j057DaTj6oSXbNPJwtfg/zh-cn_image_0000002764135834.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=E74DB78722863620662005924B45EF5D4C76732D35BB8A9D725EE0EA0BF6CC31)
    | 配置项 | **说明** |
    | --- | --- |
    | 选择待测应用 | 选择“上传新应用”。 |
    | 选择应用 | 点击“选择文件”，上传您准备好的应用release包。应用包需满足以下条件才可成功上传： 已配置签名，且打包时选择“release”编译模式。应用包为HAP或APP格式，且大小不超过4GB。 当应用包的包名和版本与已上传的应用包相同，或者为In-house应用时，将不允许上传。如上传应用包时遇到其他错误，请根据弹框提示信息或[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-cloudtest-faq-0000002255036920#section1685818203510)进行问题定位。 每个开发者账号每天最多支持上传500次，上传成功与否均累计计数。 |
    | 应用分类 | 应用类别分三级展示，请根据实际情况配置应用的一级、二级和三级分类。 |
  - 对已上传应用测试
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/23Is_36jQZinAlSnuph5Rw/zh-cn_image_0000002793374479.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF8D4037FC8DA933A82C19A8FEF3679CCAE5C08501EA8E3DC6CDEECB45D21EC6)
    | 配置项 | **说明** |
    | --- | --- |
    | 选择待测应用 | 选择“选择已有应用”。 |
    | 可选应用 | 应用列表分页展示您已经上传的应用软件包，每页展示15个应用。 可以翻页查找待测应用，也可以在搜索框中输入应用的名称、包名或版本号进行筛选，支持模糊查询。 点击应用列表中某个应用“操作”列的“删除”，可以删除该应用软件包。 |
    | 应用分类 | 应用类别分三级展示，请根据实际情况配置应用的一级、二级和三级分类。 |
6. 在“测试任务”区域，配置任务名称、测试场景和测试范围。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/60RaNBATTjCbQT_08fOAqQ/zh-cn_image_0000002764135856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=37FEBA5D5A53F9A9B76574B5D89A85CB0644E03EBBAF8F007EB667E39D2C062E)
  | 配置项 | **说明** |
  | --- | --- |
  | 任务名称 | 系统默认以“应用名称+测试场景”预设了任务名称，您可以按需修改。 最长不超过64个字符，只允许输入中文、字母、数字或下划线。 |
  | 测试场景 | 选择“上架测试”。 说明： 按照应用上架华为应用市场的标准进行测试，为您的应用上架华为应用市场提供质量保证。 |
  | 测试范围 | 取值范围包括：兼容性测试、稳定性测试、性能测试、功耗测试、UX测试、隐私测试。 默认勾选所有测试专项，仅隐私测试支持根据实际需求取消勾选或重新勾选，其它测试专项不支持取消勾选。 说明： 系统暂不支持对儿童教育、游戏类型的应用或元服务进行性能测试和UX测试。隐私测试与设备机型无关，单个隐私测试任务只会下发到一个设备上。 |
  | 单设备测试时长 | 系统根据您选择的应用包格式、测试范围动态预估单个测试设备的测试时长，不支持修改。 当设定的时间消耗完毕或测试任务提前完成时，系统将终止该测试任务。如果测试实际时长低于系统设定的测试时长，将以实际测试时长扣减时长额度。 |
7. 在“预置条件”区域，根据实际情况判断是否需要填写预置条件内容。
  - 如果您的应用需要账号和密码登录后才能正常使用，或者您想在测试过程中自定义某些特定指令，可以参考预置条件进行配置。配置完成后，点击页面右上角的“下一步”。
  - 如果您的应用不需要账号和密码登录，也不需要自定义特定指令，则无需配置预置条件，直接点击页面右上角的“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/4lOJ8HN9QdSjryNamzEOBw/zh-cn_image_0000002793374467.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=64331F567EF70FBA85BEAEA817234ABA974699E57D900050E6243D308621E32F)
8. 在“选择测试设备”页面，您可以在搜索框中输入机型名称筛选机型，也可以根据设备形态、系统版本、API Level以及我的收藏、是否空闲机型、是否优惠机型等维度筛选您所需的机型。选择完成后，点击右上角的“提交”。
  - 系统根据您当前设置的测试场景及测试范围，判断设备是否支持本次测试。仅当设备完全支持您选择的测试场景和测试专项时，该设备卡片才会被高亮显示并支持选择；如果有1类测试专项（如性能测试）不支持，该设备卡片左下角将显示“当前设备不适配”字样，且该设备将被置灰不支持选择。如果无适配设备，您可以点击页面右上角的“上一步”，返回至“配置测试任务”页面，修改测试场景和测试范围后重试。
  - 点亮设备卡片右下角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/y9OlKtkGTUyOQW3ze01mmA/zh-cn_image_0000002763975946.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3EE64A9F264E7849D9436722C3D9A1FFB0A96805081ADD51A21828BED04A0ED)可以收藏该设备。后续创建相同测试场景的测试任务时，通过“其他信息”过滤项中的“我的收藏”即可筛选出已收藏的设备。
  - 当前HarmonyOS 5及以上设备数量有限，为避免排队，建议您错峰在8点~12点期间进行应用软件包测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/YnR-eXEUQy605Ia5or4RIA/zh-cn_image_0000002793454679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=06668BA3E9B2BA590B9446C78D72B7346E86AE2F87B3BF445F97DCBA5F9216AA)
  如果被勾选的机型处于繁忙状态，您将在页面右侧已选择设备区域看到红色的提示信息。建议您根据预计排队时长，合理安排测试时间。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/j5dgF6HCRoeYaGwnEho_8Q/zh-cn_image_0000002793454687.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=055E7D5CE8F3686997B9EC164248949449417BAAC39B730F4AFE9D40D8D9285C)
9. 在弹出的“使用详情确认”提示框中，点击“提交”。
  - 未开通按量付费且余额充足时，您可直接提交测试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/HzDp55mvSpWZTeqtV5PHzA/zh-cn_image_0000002793454669.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=674C0D9DAC61F715F6D26EA3B2515CB2377FFD4685D1FD5A7B114A0F8CEF53DA)
  - 未开通按量付费且余额不足时，建议您点击页面中的“购买套餐包”订购付费套餐，或者点击“开通”升级到付费档。具体请参见订购付费套餐包或升级付费档。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/Eed8iayjTx665mwgNqemlQ/zh-cn_image_0000002793374481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=3005DE303A6D94BD85EB48D99128073F8C4DC25362E39FD227BE915E19874724)
  - 已开通按量付费且余额充足，您可直接提交测试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/Mu1QYLJcSzSe4KKh3m04Jg/zh-cn_image_0000002793374461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB437DDC7480FC9E76EA743EBCA82139D460B8AE5D2B0A67FC5A8667A4D3E556)
10. 系统返回至“测试任务”页签，测试任务列表默认按创建时间倒序排列，最新创建的测试任务展示在列表最上方。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/2NZ_jD1HR9Chg8edx5QCmQ/zh-cn_image_0000002763975936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=87FBD2886A568125E7300505714E9496AFA2CFCF7E2501EF898B885D1E9B400D)

#### （可选）终止测试任务

测试任务状态包括以下七种：排队中、测试中、通过、未通过、执行失败、已终止、终止中。

- 状态为“排队中”或“测试中”的测试任务尚未执行完成，允许在执行过程中终止，但终止后不支持重新测试，需要重新创建测试任务。
- 状态为“通过”、“未通过”或“执行失败”的测试任务已经执行完成，故不支持终止。
- 状态为“已终止”或“终止中”的测试任务已经执行过终止操作，无需再次终止。

#### 终止“排队中”状态的任务

1. 在“测试任务”页签，通过搜索框或测试任务列表中“应用类型”、“测试场景”、“测试状态”右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/UbpAHz8HR9WYIUqpSNjW6g/zh-cn_image_0000002793374487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=E89FCCE230139AE36E210EDAD8357AC15E2AFA3A76AC3D8E65E37607D4F93DC3)筛选出“排队中”状态的目标测试任务，然后点击“操作”列的“终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/lDVCNc8yTK6wQOUcGG5zfw/zh-cn_image_0000002793454685.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5F736E5023D014481712DB0C8C83A21D66015F7324EFE77E8D9A3E6AFCED982)
2. 如确认无误需要终止该测试任务，请在弹出的对话框中点击“确认终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/6x8D2cCLQaKiCOw2jkpaJw/zh-cn_image_0000002793374473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E1EE3E9F7121B9600CE58F04665527D341CC7B0A846F352E5EAD71ED2021016)
3. 测试任务的“测试状态”将立即变更为“已终止”，系统将全额退还本次任务预扣的配额时长。由于“排队中”状态的测试任务尚未开始执行，故排队过程中和被终止后均不提供测试报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/WlikBuppRHaYlg65TOxuww/zh-cn_image_0000002763975958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDDF25DF0600ABBF513829A307E602091396C69949AD9DFA15C3AC1FC2F63119)

#### 终止“测试中”状态的任务

1. 在“测试任务”页签，通过搜索框或测试任务列表中“应用类型”、“测试场景”、“测试状态”右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/CJl-tB5xRBmT9UNrFIXlpg/zh-cn_image_0000002793374493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CB08AB582318D312C9DCD5CD692216DA2905375FD5BA38DDECCED60C2EF96F6)筛选出“测试中”状态的目标测试任务，然后点击“操作”列的“终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/JRatsynFS2OssN4D3Pqo_g/zh-cn_image_0000002793374475.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=230E9E6D218D2658FCE1F0C1E84AF60EC91FEBCA3C01A311AD5CF081FD07F628)
2. 如确认无误需要终止该测试任务，请在弹出的对话框中点击“确认终止”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/PAE2eJBhTQSckwSr3z3qjQ/zh-cn_image_0000002793454671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=425F6A2686A18B53639427C638404CE6403F6A6C68CDF85CF9228CB1C84E9673)
3. 任务的“测试状态”将变更为“终止中”。随后，系统将对下发该测试任务的远程真机进行APP卸载、环境重置和计费结算。
  终止“测试中”状态的测试任务，系统不会全额退还预扣的配额时长，而是根据远程真机实际被占用的时长进行实时结算扣除。不足1分钟的占用时长，将向下取整扣除，例如任务运行11分钟15秒时被终止，则扣除11分钟配额时长。计算方法如下：
  实际扣除的配额时长 = 点击任务“操作”列“终止”按钮的时间 - 各测试专项测试报告详情页中的测试开始时间，然后向下取整相加。例如，任务的测试范围包含兼容性测试、稳定性测试、功耗测试、性能测试和UX测试，20:00:56点击终止按钮时，兼容性测试、性能测试、UX测试尚未启动测试，稳定性测试的测试开始时间为19:37:18，功耗测试的测试开始时间为19:36:16，则实际扣除的配额时长为：[20:00:56 - 19:37:18] + [20:00:56 - 19:36:16] = 47分钟。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/6_D_EcrxTmCxycFRuhCXww/zh-cn_image_0000002764135864.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=44ED5B74EFD73120B64C8CF0B122D17FC2EC15B0DBAA0568FEB942173C8CE43E)
  任务终止过程消耗的时长，系统不会扣减时长额度，终止完成后任务状态将变更为“已终止”，并提供已执行测试专项的测试报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Lqtjbw-YRYKB1kwO4q_Z8Q/zh-cn_image_0000002793454665.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA1CAECD531656660DD80B4D1B70785DB79F96E2B3B65AF614AC910AA23C0B83)

#### 查看测试报告

1. 测试任务创建完成后，非“排队中”状态下，您可以随时进入测试报告页面查看任务执行情况。
  - 测试任务执行过程中查看测试报告
    测试任务未完成时，在云测试主界面，选择“测试任务”页签，点击待查看测试任务“操作”列的“查看报告”，即可进入测试报告页面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/a6uLNcz7RjGyimY5OqzFPA/zh-cn_image_0000002763975948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=8359A8A3AF2C4FB1014C0E85E8639E2F5A962886F576575F9B93B75A1114587A)
  - 测试任务执行完成后查看测试报告
    测试任务执行完成后，系统会发送邮件通知您。您可以点击邮件中的“云测试”链接返回“测试任务”页签，根据邮件中的测试场景、任务名称信息定位到具体的测试任务，然后点击该任务“操作”列的“查看报告”进入测试报告页面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/AMyVDiz9QLei71J5J0eSJg/zh-cn_image_0000002763975952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DE0F94A369C1703D61D290F19EB8EE38645339B8551E1A5278825F8AC3E29F1)
2. 上架测试的测试报告页面默认以总览维度展示被测应用的测试执行情况，包括应用基本信息、各测试专项执行结果以及问题汇总。
  测试报告总览页面的信息分布如下：
  - 测试报告信息区域
    展示测试报告ID、测试时间以及测试时长信息。点击该区域右侧的“下载应用”，可将该被测应用的原始应用软件包下载至本地。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/nbJeIC0kTnCqk8vzV7Av4g/zh-cn_image_0000002793454703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B1DF66704CB5BE379A904CC2783B29263138983B4EBE69448B5CAC2A3337064)
  - 应用与测试信息区域
    展示被测应用的名称、版本、API Level、大小、适配设备等应用基本信息，以及测试设备详情、该测试任务的测试场景和测试结果信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/nXfMyJDZSLyzJ6g9v05Q-Q/zh-cn_image_0000002793374471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=26660D2A534060AEB0A85FC7025B6D8046CC95D4F3A13ABC9E2E6F317AA5C112)
  - 测试总览区域
    展示该测试任务总体执行情况以及所选测试专项的测试结果。当测试任务未完成时，系统会在每个测试专项完成后自动刷新测试总览的统计结果。
    - 左侧采用雷达图展示应用在不同测试专项的达标情况。雷达图中，绿色表示通过，黄色表示通过但存在警告项，红色表示不通过。
    - 中间区域逐行展示各测试专项的统计结果，点击“不通过项”或“警告项”的统计数值可跳转至对应的测试专项页签。
    - 右侧提供问题总体分析与建议。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/PRsZiwFZR2O1AQhllRk3Hw/zh-cn_image_0000002764135868.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=63DC237FE71ADEC97947487B5A3221852D5271AD224B3C5FF5F76CBFCEA1977D)
  - 问题总览区域
    问题总览列表汇总展示各测试专项中的“不通过”和“警告”类问题，并支持通过“测试结果”下拉框进行问题筛选。
    - 点击“影响机型”列的机型名称可打开被测应用在该机型上的测试报告详情页面，重点提供测试发现的问题项、问题详情、问题描述、异常日志和问题截图。
    - 点击“操作”列的“说明文档”可查看该检测项详细的检测标准。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/yPRcpP1mQKydE6-RB7mtGQ/zh-cn_image_0000002793454667.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=306C76862529DA81CBE96EA1D9EE4829563A20133E3B0C80F89CAAAA75BBD3DF)
3. 在测试总览区域，除“总览”页签外，每个测试专项均对应一个TAB页签。每个TAB页签内展示对应测试专项的测试详情（包含测试总项、测试通过率、通过项、不通过项、警告项）、问题类型分布、设备型号分布、系统版本分布和屏幕分辨率分布情况。点击不同测试专项页签，可查看被测应用的测试专项执行情况。各专项的测试报告详情请参见：兼容性测试 | 稳定性测试 | 功耗测试 | 性能测试 | UX测试 | 隐私测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/tC1Su9ITRpOd-mtjsuzJkA/zh-cn_image_0000002793454683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121346Z&HW-CC-Expire=31536000000&HW-CC-Sign=B86D2FEB76F4D06530315A968F5B75FE10AA78DD78741ECCD1710529A3179903)
