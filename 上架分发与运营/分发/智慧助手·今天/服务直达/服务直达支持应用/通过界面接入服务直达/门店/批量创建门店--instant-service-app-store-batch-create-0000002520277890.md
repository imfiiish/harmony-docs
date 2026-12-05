---
title: "批量创建门店"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/instant-service-app-store-batch-create-0000002520277890
fileName: instant-service-app-store-batch-create-0000002520277890
lang: cn
section: "上架分发与运营 > 分发 > 智慧助手·今天 > 服务直达 > 服务直达支持应用 > 通过界面接入服务直达 > 门店"
updated: "2026-10-30 09:06:14"
---
# 批量创建门店

1. 在服务直达主界面，选择“门店”页签，点击“批量新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/X4cdAexiQliEuq3IkhVkow/zh-cn_image_0000002722801452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB33AAA7EFF97DA2D7F8D46E331A1823E28CA38C7C861EAD8BF96E33F4AB34E7)
2. 点击“下载导入模板”。
  开发者需按照导入模板要求填写信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/SdmLIDp8TougpO9Xo72a7g/zh-cn_image_0000002752481251.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=39F61D04B54569091A68FC1B34C81D4AA7E829D5481BA999690BA043CB662E9E)
  | 字段 | 是否必选 | 定义 |
  | --- | --- | --- |
  | 门店名称 | 必选 | 最长100个字符 |
  | 省市区信息 | 必选 | 下拉选择，请不要直接输入 |
  | 详细地址 | 必选 | 最长200个字符 |
  | 分类标签 | 必选 | 取自[应用分类标签](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-apptype-0000002271160689#section4726145020263)。 |
  | 门店编码 | 必选 | 商家填写，方便商家自管理，最多64个字符 |
  | 门店备注 | 可选 | 对门店的备注信息，对用户不可见，最多32个字符 |
  | 品牌方 | 可选 | 如果有品牌名则输入，最多32个字符 |
  | 客服电话 | 必选 | 门店联系电话，遵循固定电话和移动电话长度即可。 |
  | 营业时间 | 可选 | 门店营业时间。如果是线下门店，建议填写以增加推送的精准性。 |
  | 经度 | 必选 | 采用GCJ02坐标系，填写经度信息。 |
  | 纬度 | 必选 | 采用GCJ02 坐标系，填写纬度信息。 |
  | 关联商户号 | 可选 | 选择一个已发布的元服务开通华为支付的商户号 |
  | 门店头图 | 可选 | 1.门店或产品精美图url链接，需保障外部可访问。 2.上传规格为宽高比 1:1。 3.图片文件大小为200-500K。 4.图片像素宽高300-1000px。 5.文件格式：png、jpeg 、jpg 3种格式，推荐使用png格式，效果将更加沉浸。 |
  | 链接类型 | 可选 | 如果是应用可支持Deeplink和APP Linking，开发者任选一种类型。 |
  | url链接 | 可选 | 如果是应用，按所选择链接类型，输入相应类型的链接。 |
  | 链接支持的最小应用版本号 | 可选 | 如果您的应用对于以支持的Deeplink和App Linking有应用版本号限制，请在此输入最小版本版号。 应用版本号查看路径： 登录HarmonyOS开发者中心选择要配置的应用，点击“应用上架-版本信息”选择已发布版本号 |
3. 点击“选择文件”。
  选择保存后的表格文件。点击“上传”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/5wkTO3fbTBOFHo5J-SudSg/zh-cn_image_0000002752561151.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8B70B426B5D50FA40A21E84C57F780117A94023A364216F5F5B3804D5CEEA01)
4. 上传完成后，可在导入弹窗中稍等片刻，查看导入结果。
  此页面可查看导入成功数、导入失败数，并可点击“下载结果文件”下载以查询导入失败的原因。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/3Xzm9lZbRZSjQMKZzBpKeg/zh-cn_image_0000002752481253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AAC13CCE1A9FDCAABD7C54B6E49A2EDF7CF19103A0D01B601AAA1F051423C08)
5. 导入完成后，可在门店列表中查看门店状态。
  | 门店状态 | 说明 |
  | --- | --- |
  | 录入成功 | 商家提交门店信息后，若平台审核通过，门店状态变更为“录入成功”。 |
  | 录入失败 | 商家提交门店信息后，若平台审核不通过，门店状态变更为“录入失败”。 |
  | 待审核 | 商家提交门店信息后，若平台尚未完成审核，门店状态变更为“待审核”。 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/HaMdeKU7QPOm09VkFz5BGw/zh-cn_image_0000002752561155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=81003264B58F1B5D81861A52AD02C56A8CB9D9E118B92ED2CFEFE6FAFF7A2626)
