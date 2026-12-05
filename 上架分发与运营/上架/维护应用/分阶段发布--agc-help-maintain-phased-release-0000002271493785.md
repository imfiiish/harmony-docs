---
title: "分阶段发布"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-phased-release-0000002271493785
fileName: agc-help-maintain-phased-release-0000002271493785
lang: cn
section: "上架分发与运营 > 上架 > 维护应用"
updated: "2026-10-09 13:45:40"
---
# 分阶段发布

本文档所述功能即将下线，当前页面仅作历史存档。新功能请参考[《分阶段发布（7天内自动更新）》](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-phased-release-7day-0000002279615726)。

在当前上架版本为全网发布时，您可以采用分阶段发布的方式进行应用升级。采用分阶段发布，您可以先向一定比例的用户发布更新的版本，然后再逐步提升用户比例，最终实现全网发布。通过小范围的版本更新，您可以快速获取用户对新版本的反馈意见，降低全网发布后版本出现问题的风险。

#### 前提条件

- 分阶段发布的应用/元服务必须存在全网在架的版本。
- 元服务仅支持在中国大陆地区进行分阶段发布。
- 分阶段发布支持的设备类型为：手机、平板、PC/2in1、智慧屏、运动手表、智能手表。

#### 提交分阶段发布申请

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在应用列表选择待升级应用或者元服务，进入应用详情页面。

1. 选择“应用上架 > 版本信息”，在页面右上角点击“升级”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/KSzVDxZqQ-awNSJo83a6OQ/zh-cn_image_0000002765114303.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B44B07B9FD89A405AE906FF1016C1C03603B923150A790315A94F9AC70F674AF)
2. 左侧导航栏新增“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/uua8lP6fTZyeXQkDfCLvUA/zh-cn_image_0000002764954621.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A70E3AA96A2D71C5AFDE9A47B8490889BBDEF12B9211FB9C5619C92C44A4B621)

1. 如需修改应用信息，点击左侧导航栏“应用信息”或者右侧“应用信息”进行编辑，完成后点击“下一步”，将再次跳转至“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/y_Ryd0SMRqiQMOe33lW_-w/zh-cn_image_0000002735251908.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2A129950819461A423D6FA1475FADB86D35B78C69A3B3B701AC736A8C4A8F4E)

1. 在“软件版本”区域点击“去选择”，在弹出的窗口中上传或者选取软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/wuIXRsWYTpmNwMmUUDb2Eg/zh-cn_image_0000002764771999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=14082B9882F597FB25EFA2CB88CB7CF5DC5D6122C38940CF84927FF1B889F640)
  - 如需更新软件包，您可以点击“上传新版本”，上传本地软件包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/GJOZthxyQE6FXHrHodnz4Q/zh-cn_image_0000002764772049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD07FA1DC20106C4E08FD2631D05AE7EE7C2948F220D3A01EDB8A6EF833FCDCE)
  - 若无需更新软件包，您可以直接在软件包列表中选择，点击“确认选取”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/deuALDWLQxiJWEeyc_D0Ng/zh-cn_image_0000002764932279.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D711F11E1EF75ACFB70C442F99510C089C6721747F27CE778E6CAF346FC82499)
    请确保您上传的软件包versionCode不低于当前在架版本的versionCode，否则将无法选择使用，您可点击“上传”重新提交正确的软件包。

1. 在“发布类型”区域下设置相关参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/Lc7mY-B_RNKbHC2NgRkuJw/zh-cn_image_0000002718929182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=07FA123204115E897343AC3F778F69FCFCA9896E76C2E3DA7FA52088399DEE0D)
  | 参数 | 说明 |
  | --- | --- |
  | 发布类型 | 选择“分阶段发布”。 |
  | 生效时间 | 分阶段发布的生效周期。 分阶段发布开始时间不得早于当前时间，结束时间必须大于开始时间，生效周期最大365天。达到生效结束时间后，分阶段发布版本将自动转全网发布。暂停状态下，不会自动转全网发布。 |
  | 发布百分比 | 版本发布后可获取该版本的设备数占总数的比例。设置完成，在版本生效时间开始时立即按此比例进行随机分配。例如设置为50%，那么在版本生效时间段内，始终只能在50%的设备上获取该版本，该比例不会发生变化。 请输入整数或小数，数值必须大于0且小于100。如果输入小数，则最多保留小数点后两位。对于同一个分阶段发布版本，每修改一次发布范围的百分比，建议大于上一次的百分比数值。 |
  | 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |

1. 完善其他相关信息后，点击“提交审核”，确认版本号无误后点击“确认”。提交成功后，应用版本状态更新为“正在审核”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/Bm9piccvQJmhg5VymibPvw/zh-cn_image_0000002735413026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6FD1D4B0A5F6E99C9E62F0A6164C6D07C9A5B8B473F76E8170EED1A46FEE8CC)

#### 分阶段发布申请审核通过

分阶段发布审核通过但尚未达到生效时间：

- 左侧导航栏的“版本信息”变更为“待上架”状态。
- “版本信息”页面右上角显示“更新分阶段发布”和“取消分阶段发布”按钮。
- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/YhchVfMdRS2lBMxHEv4kTQ/zh-cn_image_0000002735253498.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=C848AEBA726CD5EBE6C1D550579050094A1827AA1A2B7ABFDF0849E1223A6006)

在分阶段发布生效期间：

- 左侧导航栏的“版本信息”变更为“已上架”状态。
- “版本信息”页面右上角显示“更新分阶段发布”、“暂停分阶段发布”、“取消分阶段发布”和“升级”按钮。
- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/i9_prgPTQU61mmY_nM9xtg/zh-cn_image_0000002748529013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB00E8A266E9712DD5BCEC3331781CE588E8420E9F34B645645D5F169D98D6ED)

#### 暂停分阶段发布

在分阶段发布生效期间，您可以执行如下操作暂停分阶段发布：

1. 在“版本信息”页面右上角，点击“暂停分阶段发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/B_0iqdIuRIaw5JBVtf4H3g/zh-cn_image_0000002764773303.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F522A852D2137A11FF795960708D8003DCF4C5F79BEE57E615F9245443DD881)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/lvgmOOOuSum1x2k5mmjsng/zh-cn_image_0000002764934129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=30C065487490E5D830C1FB13F4A6A2F248E25FAAFBE728D0CB68CC47CFF7C066)
  - 暂停分阶段发布的申请无需人工审核。
  - 暂停分阶段发布后，发布范围内的所有用户均无法在华为应用市场搜索到该版本的应用。

#### 恢复分阶段发布

暂停分阶段发布后，您可以执行如下操作恢复分阶段发布：

1. 在“版本信息”页面右上角，点击“恢复分阶段发布”。
2. 在弹出的对话框中修改参数后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/UKjpbX-UQ_GomihJSzQM6A/zh-cn_image_0000002765094077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DBE368A1D612626554C6D6D540F6E75423269BD9B9007ED0AC3808E246586F2)
  | 恢复分阶段发布参数 | 说明 |
  | --- | --- |
  | 发布类型 | 您可以选择如下任一类型： “全网发布”：根据发布国家或地区全网发布应用。完成选择后，后面三个参数不显示。“分阶段发布”：继续以分阶段发布的方式上架应用。 |
  | 生效时间 | 起始时间：不支持修改。结束时间：支持修改。您需要保证整个分阶段发布的生效周期不超过365天。 |
  | 发布百分比 | 支持修改。对于同一个分阶段发布版本，每修改一次发布范围的百分比，建议大于上一次的百分比数值。 |
  | 分阶段发布说明 | 支持修改。要求1-500个字符。 |
  - 恢复分阶段发布的申请无需人工审核。
  - 恢复分阶段发布后，发布范围内的用户可以在华为应用市场搜索到该版本的应用。

#### 更新分阶段发布

#### 适用场景

您可以在如下场景中更新分阶段发布：

- 分阶段发布的申请审核通过但尚未达到生效时间。
- 在分阶段发布生效期间。

#### 操作步骤

您可以执行如下操作更新分阶段发布：

1. 在“版本信息”页面右上角，点击“更新分阶段发布”。
2. 在弹出的对话框中修改参数后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/PVmy818oRo2gPq-h2NB8_g/zh-cn_image_0000002735415668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D64FA11B07D5FFBF9DD51D2A865FEEBF18AA82DC56688AEC2A975BE681D4DD3)
  | 更新分阶段发布参数 | 说明 |
  | --- | --- |
  | 发布类型 | 您可以选择如下任一类型： “全网发布”：根据发布国家或地区全网发布应用。完成选择后，后面三个参数不显示。“分阶段发布”：继续以分阶段发布的方式上架应用。 |
  | 生效时间 | 起始时间：若起始时间已生效，则不支持修改，置灰显示。若起始时间未生效，则支持修改。您需要保证整个分阶段发布的生效周期不超过365天。 结束时间：支持修改。您需要保证整个分阶段发布的生效周期不超过365天。 |
  | 发布百分比 | 支持修改。对于同一个分阶段发布版本，要求发布百分比数值逐渐变大。 |
  | 分阶段发布说明 | 支持修改。要求1-500个字符。 |
  - 更新分阶段发布的申请无需人工审核。
  - 更新分阶段发布后，在发布范围内新增的用户也可以在华为应用市场搜索到该版本的应用。

#### 取消分阶段发布

分阶段发布审核通过后，您可以执行如下操作取消分阶段发布：

1. 在“版本信息”页面右上角点击“取消分阶段发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/rJP-HNkkQBisDuU-nAAaPw/zh-cn_image_0000002765095255.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9CD99BC19A501A02E39DF5A922F86D2FD9439AA4A5661E3E2A6FD806014CCC1)
  - 取消分阶段发布的申请无需人工审核。
  - 取消分阶段发布后，发布范围内的所有用户均无法在华为应用市场搜索到该版本的应用。

#### 查看分阶段发布历史操作记录

您可以在“发布类型”区域下查看“分阶段发布历史记录”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/EehS5Y2DS5KjR7WC4g7a3A/zh-cn_image_0000002719089112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE6A1EA607B150C71D2D2F8979384EC6BA1F19B8C6E19F737C7DE6BB68B9189F)

#### 分阶段发布版本转全网版本

#### 自动转全网版本

分阶段发布的生效周期结束后，将自动转全网发布版本。

#### 手动转全网版本

点击“恢复分阶段发布”或“更新分阶段发布”，“发布类型”选择“全网发布”，即可将分阶段发布版本转为全网版本。

分阶段发布版本转为全网版本后，账号持有者、管理员和应用管理员会收到邮件和短信通知，海外开发者仅收到邮件通知。

#### 升级分阶段发布版本

在分阶段发布版本页面中，您可以点击右上角的“升级”，进行分阶段版本的升级，请勿点击全网版本进行升级。“发布类型”区域下的信息填写与[提交分阶段发布申请](#section1252218167912)时一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/SUuY3nXWSgGTK4ZcQa4qLA/zh-cn_image_0000002735256138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=28834EB0EB73D809BC15A842EA3157CD5413E96DA1F9B7FF754ADC383EBEBBED)

- 一个应用只能有一个在架的分阶段发布版本。
- “分阶段发布”版本只能升级为更高的“分阶段发布”版本。“全网发布”版本可以升级为更高的“分阶段发布”版本或“全网发布”版本。
- 如需升级全网版本，请先将当前在架的分阶段版本提前全网发布，或取消分阶段发布。

#### 回退分阶段发布版本

分阶段发布版本不支持回退功能。

#### 下架分阶段发布版本

- 取消分阶段发布后，分阶段发布版本会立即下架，无需人工审核。

- 全网版本下架审核通过后，分阶段发布版本也将随之下架。
