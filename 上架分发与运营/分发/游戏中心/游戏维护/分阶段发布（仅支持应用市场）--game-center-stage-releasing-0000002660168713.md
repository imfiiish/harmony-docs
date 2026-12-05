---
title: "分阶段发布（仅支持应用市场）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-stage-releasing-0000002660168713
fileName: game-center-stage-releasing-0000002660168713
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心 > 游戏维护"
updated: "2026-11-05 12:42:11"
---
# 分阶段发布（仅支持应用市场）

在当前上架版本为全网发布时，您可以采用分阶段发布的方式进行应用升级。采用分阶段发布，您可以先向一定比例的用户发布更新的版本，然后再逐步提升用户比例，最终实现全网发布。通过小范围的版本更新，您可以快速获取用户对新版本的反馈意见，降低全网发布后版本出现问题的风险。

#### 前提条件

- 分阶段发布的应用/元服务必须存在全网在架的版本。
- 元服务仅支持在中国大陆地区进行分阶段发布。
- 分阶段发布支持的设备类型为：手机、平板、PC/2in1、智慧屏、运动手表、智能手表。

#### 提交分阶段发布申请

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在应用列表选择待升级应用或者元服务，进入应用详情页面。

1. 选择“应用上架 > 版本信息”，在页面右上角点击“升级”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/LE_IwIRMRLGllMLIjLVZvA/zh-cn_image_0000002764174682.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBE45641ECF888E159054ADE61A735B5D7B85807BD21B6489E8F6D5507811F26)
2. 左侧导航栏新增“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/S0kuSlA2QWCpHf5yMS9DhA/zh-cn_image_0000002764014760.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=52291F839B2A5CDA8B8819D58C890F6FA9D58623AA92C4F9ADE21F0BBD77D01A)

1. 如需修改应用信息，点击左侧导航栏“应用信息”或者右侧“应用信息”进行编辑，完成后点击“下一步”，将再次跳转至“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/tw6jqPrqTW-jm_pqr-ECRQ/zh-cn_image_0000002764174690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A64657E023C90450B7B608135AD285B1E78BB398754E488F496337A092EC3B)

1. 在“软件版本”区域点击“去选择”，在弹出的窗口中上传或者选取软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/pUODoFJQTLCjAMSsWo955g/zh-cn_image_0000002764014764.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=38F72C2393F5C619CF16BCA518B4ACC0D42A0CC32D8E4F1EC6FA1D926E38D469)
  - 如需更新软件包，您可以点击“上传新版本”，上传本地软件包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/n2M7WsXqTCm74whRk6GuWQ/zh-cn_image_0000002764174692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A60C82AC81089676213F82BFC1C2552C9C4D1C52B1A62F616504CF0EF6DDC88)
  - 若无需更新软件包，您可以直接在软件包列表中选择，点击“确认选取”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Kru1Qv9XTCWX5kWf1Xrtaw/zh-cn_image_0000002764014766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5168776FDFB3D64ACBEA9015325D6378ECC6CA03ACACD92531DC3E5994BB2C7)
    请确保您上传的软件包versionCode不低于当前在架版本的versionCode，否则将无法选择使用，您可点击“上传”重新提交正确的软件包。

1. 在“发布类型”区域下设置相关参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/vvLL20sJQfS5NtDLvCDl5A/zh-cn_image_0000002764174696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DE17ECECB2F8B042A104742EC6F033F6CFC254F83E80DE8360114D22FA4B302)
  | 参数 | 说明 |
  | --- | --- |
  | 发布类型 | 选择“分阶段发布”。 |
  | 生效时间 | 分阶段发布的生效周期。 分阶段发布开始时间不得早于当前时间，结束时间必须大于开始时间，生效周期最大365天。达到生效结束时间后，分阶段发布版本将自动转全网发布。暂停状态下，不会自动转全网发布。 |
  | 发布百分比 | 版本发布后可获取该版本的设备数占总数的比例。设置完成，在版本生效时间开始时立即按此比例进行随机分配。例如设置为50%，那么在版本生效时间段内，始终只能在50%的设备上获取该版本，该比例不会发生变化。 请输入整数或小数，数值必须大于0且小于100。如果输入小数，则最多保留小数点后两位。对于同一个分阶段发布版本，每修改一次发布范围的百分比，建议大于上一次的百分比数值。 |
  | 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |

1. 完善其他相关信息后，点击“提交审核”，确认版本号无误后点击“确认”。提交成功后，应用版本状态更新为“正在审核”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/zaSQhQOEQfmsSxYb0pmeAQ/zh-cn_image_0000002764014768.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D1BEB3C6A9E11C18A50B16854984A3B43D0648BA12FA006D48E2517B09B95B6)

#### 分阶段发布申请审核通过

分阶段发布审核通过但尚未达到生效时间：

- 左侧导航栏的“版本信息”变更为“待上架”状态。
- “版本信息”页面右上角显示“更新分阶段发布”和“取消分阶段发布”按钮。
- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/5RZc3twOSe6VpKIK06OCnw/zh-cn_image_0000002764174698.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3C9C7C3744AB44DEF7FDCCB4FE3612C07A8AD574486B5A0E71ED102D7F8B742)

在分阶段发布生效期间：

- 左侧导航栏的“版本信息”变更为“已上架”状态。
- “版本信息”页面右上角显示“更新分阶段发布”、“暂停分阶段发布”、“取消分阶段发布”和“升级”按钮。
- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/xHySGR1YRtmLkL_yP7Y8qA/zh-cn_image_0000002764014772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=A415F65FEEA0509AAF6D942D237A4DB511BDB13456A2D2DFE7485721B38AA081)

#### 暂停分阶段发布

在分阶段发布生效期间，您可以执行如下操作暂停分阶段发布：

1. 在“版本信息”页面右上角，点击“暂停分阶段发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/L3CwVl_kQ3Gw5_Sio_ePkQ/zh-cn_image_0000002764174700.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=A57033F20136847E1FE38B7D0C92B573017D5E3F03A28C1CE275DF00A4B3CDC8)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/t2yySZuISVGefOuoULmZ0Q/zh-cn_image_0000002793413313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=49918E42A6C11D821ED745E5B79785AF2CA55FA2807445EF31E010CFF1635FB6)
  - 暂停分阶段发布的申请无需人工审核。
  - 暂停分阶段发布后，发布范围内的所有用户均无法在华为应用市场搜索到该版本的应用。

#### 恢复分阶段发布

暂停分阶段发布后，您可以执行如下操作恢复分阶段发布：

1. 在“版本信息”页面右上角，点击“恢复分阶段发布”。
2. 在弹出的对话框中修改参数后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/wRosCCJ4SkWEdm3pVpL5Iw/zh-cn_image_0000002793493531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B86FDB1FE974DD08A39D7B727FB093BFB44563826FADA28D809CE3EDCCA42F7)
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/fVA90DZ8Tqefg1HlWZP2-Q/zh-cn_image_0000002793413315.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=02FBDDA3AE8E422C37B649D79335482AFDF4CE89C5C70D65CBDCE7A5F930249B)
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/qrz-tXJ_SrGtLWTdBxgO_w/zh-cn_image_0000002793493533.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=8645C4726859375693D75A2AC26B9F430B132674EC7BC65D8468CB942FA8C9A0)
  - 取消分阶段发布的申请无需人工审核。
  - 取消分阶段发布后，发布范围内的所有用户均无法在华为应用市场搜索到该版本的应用。

#### 查看分阶段发布历史操作记录

您可以在“发布类型”区域下查看“分阶段发布历史记录”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/x_rB8x3iQfOnu4a0BUazbQ/zh-cn_image_0000002793413319.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=207F88E06B1B1209548945907146FB830D981E9CF22927F91DFE4CE5AA710309)

#### 分阶段发布版本转全网版本

#### 自动转全网版本

分阶段发布的生效周期结束后，将自动转全网发布版本。

#### 手动转全网版本

点击“恢复分阶段发布”或“更新分阶段发布”，“发布类型”选择“全网发布”，即可将分阶段发布版本转为全网版本。

分阶段发布版本转为全网版本后，账号持有者、管理员和应用管理员会收到邮件和短信通知，海外开发者仅收到邮件通知。

#### 升级分阶段发布版本

在分阶段发布版本页面中，您可以点击右上角的“升级”，进行分阶段版本的升级，请勿点击全网版本进行升级。“发布类型”区域下的信息填写与[提交分阶段发布申请](#section1252218167912)时一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/UNnzjqCUSz-uMu0Zh5gNhQ/zh-cn_image_0000002793493537.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DA06B36091EFF8317CC0C874DF185161758C059E6A0D17950B2FBF428510A6C)

- 一个应用只能有一个在架的分阶段发布版本。
- “分阶段发布”版本只能升级为更高的“分阶段发布”版本。“全网发布”版本可以升级为更高的“分阶段发布”版本或“全网发布”版本。
- 如需升级全网版本，请先将当前在架的分阶段版本提前全网发布，或取消分阶段发布。

#### 回退分阶段发布版本

分阶段发布版本不支持回退功能。

#### 下架分阶段发布版本

- 取消分阶段发布后，分阶段发布版本会立即下架，无需人工审核。

- 全网版本下架审核通过后，分阶段发布版本也将随之下架。
