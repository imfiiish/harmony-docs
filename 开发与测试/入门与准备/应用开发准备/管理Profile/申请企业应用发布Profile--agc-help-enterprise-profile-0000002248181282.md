---
title: "申请企业应用发布Profile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-profile-0000002248181282
fileName: agc-help-enterprise-profile-0000002248181282
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理Profile"
updated: "2026-10-09 13:44:46"
---
# 申请企业应用发布Profile

在发布企业应用时，您需要使用企业应用发布证书和企业应用发布Profile手动签名后，才能编译构建正式发布包。请参考本文档申请并下载企业应用发布Profile。

一个应用最多可申请100个Profile文件。

#### 前提条件

- 已创建HarmonyOS应用。
- 已申请企业应用发布证书。
- （如需使用ACL权限）已申请并获取ACL权限。
- 当前账号角色已获取“访问发布类Profile”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > Profile”，进入“Profile”页面，点击右上角“添加”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/nAE_UUWiRvWpOWdUUjA_GA/zh-cn_image_0000002725439384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=44446177149B2265B160C5F940040AFF3DA42D819CBB0387132C332561F61F7E)
3. 在“添加Profile”页面，填写应用名称、Profile名称等必填信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/xnL15dc_Sa2Au2WOKPEQUA/zh-cn_image_0000002748609445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A51948D5012B792994DC5D2712DD3706F8826A9CDDAF18B78C3E563860446DE)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 选择需要申请企业应用发布Profile的应用名称。 |
  | 包名 | 选择应用名称后自动填充。 请核对此处选择的是用于企业应用发布的应用包名。 |
  | Profile名称 | 不超过100个字符。 |
  | 类型 | 选择“企业应用发布”。 |
  | 选择证书 | 点击“选择”，选择企业应用发布证书。 |
4. （可选）如果您之前为应用/元服务申请并获取了ACL权限，还需将权限添加至Profile内，才能真正使用权限。若不涉及使用ACL权限，可忽略此步骤。
  选择应用名称后，“添加Profile”页面下方将显示“申请权限”栏。选中“受限ACL权限（HarmonyOS API9及以上）”选项，应用/元服务获取的所有ACL权限都将被添加至Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/7-d0-fd1TUecQsyEp5Ad7A/zh-cn_image_0000002718929546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=4802F4DE9D82D37F795AD2890E1404552510DD77FDE51DA2CF1FC985B844E694)
  点击“查看”，可在弹出的“选择受限ACL权限”窗口查看当前应用/元服务已获取的ACL权限。
  若应用/元服务尚未获取任何ACL权限、或者您想增加更多ACL权限，可点击界面下方的“去申请”，前往“ACL权限”页面申请获取，具体操作请参见[申请ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138#section156171230179)。获取ACL权限后，再参考本文档添加最新权限到Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/zS6X6DQRQy-4ouappzB_DQ/zh-cn_image_0000002718929542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=73A972A13E82404945184C4FD4527D3795C68EB235CAD9DEDB879C9E610235C4)
5. 点击右上角“添加”，企业应用发布Profile申请成功，“Profile”页面展示Profile名称、类型等信息。点击“下载”，将生成的Profile保存至本地，供后续发布签名使用。
  Profile申请成功即为“生效”状态。若Profile状态变为“失效”或“已吊销”，表示当前Profile已不可用，您需要重新申请Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/aEWqqHGSRSqBkbZhqeSnCA/zh-cn_image_0000002727616028.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=52C72A3C822B96A888D6E9A45232ED6180677BA4C8AADB3454AA707500B2A78E)
