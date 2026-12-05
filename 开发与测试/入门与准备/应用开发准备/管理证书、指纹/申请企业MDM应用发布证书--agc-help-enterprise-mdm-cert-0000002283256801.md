---
title: "申请企业MDM应用发布证书"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-mdm-cert-0000002283256801
fileName: agc-help-enterprise-mdm-cert-0000002283256801
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理证书、指纹"
updated: "2026-11-23 06:36:05"
---
# 申请企业MDM应用发布证书

企业MDM（Mobile Device Management）应用从移动端设备管控应用延伸而来，是一种企业级的IT应用解决方案，用于管理并保护公司设备上的数据和应用程序。在HarmonyOS中表示对1+8设备提供高级管控能力的应用，包括对设备、应用、外设等的管理，如禁止连接Wi-Fi、禁止使用USB设备。企业MDM应用仅支持在企业场景下使用，设备需在[华为HEM平台](https://developer.huawei.com/business/cn/support)进行注册管理或者为搭载[鸿蒙电脑专业版、企业版](https://qingyun.huawei.com/harmonyos-computer/harmonyos-enterprise/)的PC设备。

企业MDM应用支持格式为.hap或者.app。如果包含多个HAP、HSP文件，需[打包为.app格式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/packing-tool#app打包指令)，且在[工程级build-profile.json5文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app)中将[packOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section03812484215)的appWithSignedPkg属性配置为true，确保.app里的HAP/HSP包均被签名。

企业MDM应用无法上架华为应用市场进行公开或非公开发布，您可通过如下任意一种方式安装：

- 设备注册纳管到华为HEM平台，在首次开机时通过HEM平台批量部署。
- 在搭载鸿蒙电脑专业版、企业版的PC设备上，开启离线应用安装开关后本地直接安装。
- 通过上架企业私有应用商店（企业MDM应用）在企业内部进行统一分发安装。

在发布企业MDM应用时，您需要使用企业MDM应用发布证书和企业MDM应用发布Profile手动签名后，才能编译构建正式发布包。请参考本文档申请并下载企业MDM应用发布证书。

#### 申请开通权限

您需满足如下条件，才可申请企业MDM应用发布证书和发布Profile：

1. 注册华为开发者账号并完成企业开发者实名认证
2. 申请成为企业MDM应用开发者
3. 申请将应用加入企业MDM应用受邀名单

权限2和3可向华为运营人员申请开通。在收到您的申请后，华为运营人员将在1-3个工作日内为您安排对接人员。申请方法如下：

- 申请须知：权限申请请使用企业邮箱提交，个人邮箱不予受理。
- 申请邮箱地址：agconnect@huawei.com。
- 邮件标题：[申请企业MDM应用发布证书和发布Profile]-[应用名称]-[应用包名]-[APP ID]-[Developer ID]-[支持设备]，支持设备可参考配置支持设备查询，Developer ID等查询方法可参见查看应用信息。
- 邮件正文：请说明申请原因，并附上您应用的支持设备截图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/33Q-DcJMQ_q4P5JW1I51yg/zh-cn_image_0000002818955575.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A428C99968CEE2CB33FBCC73969395DE4F3637988711DB2030DC86FA3E5D053)
- 邮件请抄送华为应用生态对接人员或硬件设备销售对接人员。

#### 准备工作

- 请准备好证书请求文件。
- 请确保您的账号角色已获取“访问发布类证书”权限。

#### 操作步骤

申请企业MDM应用发布证书步骤如下：

每个账号最多申请1个企业MDM应用发布证书。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 证书”，进入“证书”页面，点击“新增证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/G4_3IwcxT0OLWNlAR_y8Hg/zh-cn_image_0000002818835655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE45F1703FBF3E709A7753477ACE677A4BB1C4274E21D23D12B71ADC5005CC05)
3. 在弹出的“新增证书”窗口填写要申请的证书信息，点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/iuGMJkZTRaWOZDtuNHUg6w/zh-cn_image_0000002789636258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E83697B458229627B39C1A7AE95EBC828A33EA98B33DC5FDCD99E04ED651349)
  | 参数 | 说明 |
  | --- | --- |
  | 证书名称 | 自定义证书名称，不超过100个字符。 |
  | 证书类型 | 选择“企业MDM应用发布证书”。 |
  | 选取证书请求文件（CSR） | 上传准备好的证书请求文件。 |
4. 证书申请成功后，“证书”页面展示证书名称等信息。点击“下载”，将生成的证书保存至本地，供后续发布签名使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/9tKh-QkCS1S3rVxkyMkZrw/zh-cn_image_0000002789796194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2B3A2FCD5AB0025055DC32A3FD5A78FEF280C234A5A5C4D77F377EE244F7FC0)
  - 证书申请成功即为“生效”状态。若证书状态变为“失效”或“已吊销”，表示当前证书已不可用，且通过此证书申请的Profile也会全部失效或吊销。您需要重新申请证书与Profile。
  - 证书一旦废除将不可恢复，且通过此证书申请的Profile也会全部失效，请谨慎操作。
