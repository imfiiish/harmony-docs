---
title: "申请In-house发布Profile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-inhouse-profile-0000002283340021
fileName: agc-help-inhouse-profile-0000002283340021
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理Profile"
updated: "2026-10-09 13:44:43"
---
# 申请In-house发布Profile

在发布In-house应用时，您需要使用In-house发布证书和In-house发布Profile手动签名后，才能编译构建正式发布包。请参考本文档申请并下载In-house发布Profile。

一个应用下申请的调试Profile和In-house发布Profile总数不得超过100个。

#### 前提条件

- 已申请In-house发布证书。
- 已创建HarmonyOS应用并为应用申请In-house分发权限。
- （如需使用ACL权限）已申请并获取ACL权限。
- 当前账号角色已获取“访问发布类Profile”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > Profile”，进入“Profile”页面，点击右上角“添加”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/dLpkSRvlQTuTL5Q27CWjog/zh-cn_image_0000002725439384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=071864CF269E2ADC66B097DEC1DC8E6DDB89166549FB81F7724D9117019030B2)
3. 在“添加Profile”页面，填写应用名称、Profile名称等必填信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/n8QXM4KnRp2qKvqTRTGSKg/zh-cn_image_0000002748530249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=52A0971764327FF473A034ECCC64769E46498348671B0F1AD29B4BA98F379702)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 选择需要申请Profile的应用名称。 如弹出“当前应用未申请In-house发布，去申请”提示，表示当前应用尚未获取In-house分发权限，请先[完成权限申请与审批](https://developer.huawei.com/consumer/cn/verified/enterpriseDistribute)。 |
  | 包名 | 选择应用名称后自动填充。 |
  | Profile名称 | 不超过100个字符。 |
  | 类型 | 选择“In-house发布”。 |
  | 选择证书 | 点击“选择”，选择In-house发布证书。 |
4. （可选）如果您之前为应用/元服务申请并获取了ACL权限，还需将权限添加至Profile内，才能真正使用权限。若不涉及使用ACL权限，可忽略此步骤。
  选择应用名称后，“添加Profile”页面下方将显示“申请权限”栏。选中“受限ACL权限（HarmonyOS API9及以上）”选项，应用/元服务获取的所有ACL权限都将被添加至Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/HVKDKm8vQaKF27GxEeZvrQ/zh-cn_image_0000002718930426.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=E75B76BBF9E32E8B5EE821F3E85665F8AF011750C559B8D441D1F0F87A0AAAAD)
  点击“查看”，可在弹出的“选择受限ACL权限”窗口查看当前应用/元服务已获取的ACL权限。
  若应用/元服务尚未获取任何ACL权限、或者您想增加更多ACL权限，可点击界面下方的“去申请”，前往“ACL权限”页面申请获取，具体操作请参见[申请ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138#section156171230179)。获取ACL权限后，再参考本文档添加最新权限到Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/e6RKnEoAQx22qv2yAvPrhQ/zh-cn_image_0000002748610327.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE78CE16E1ABEF02854942CAE45571FEB80BE92297D73C2A72FCA3EBFD9DD531)
5. 点击右上角“添加”，In-house发布Profile申请成功，“Profile”页面展示Profile名称、类型等信息。点击“下载”，将生成的Profile保存至本地，供后续发布签名使用。
  Profile申请成功即为“生效”状态。若Profile状态变为“失效”或“已吊销”，表示当前Profile已不可用，您需要重新申请Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/sV1kel4mSXedt_kijK_5Aw/zh-cn_image_0000002755001103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E74B584ED84C64C23B7E76A00C62FBE45678F4C19F7E29A29B63D8B5A9D2AA6)
