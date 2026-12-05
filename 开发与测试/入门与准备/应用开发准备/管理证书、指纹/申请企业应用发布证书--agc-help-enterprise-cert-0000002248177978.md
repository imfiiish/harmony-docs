---
title: "申请企业应用发布证书"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-cert-0000002248177978
fileName: agc-help-enterprise-cert-0000002248177978
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理证书、指纹"
updated: "2026-11-23 06:36:05"
---
# 申请企业应用发布证书

企业应用是指企业内部自研应用或者采购的三方应用，由于信息安全、网络保护等原因，无法上架华为应用市场，只能在企业内部通过企业私有应用商店或者本地离线安装等方式进行分发安装。

企业应用支持格式为.hap或者.app。如果包含多个HAP、HSP文件，需[打包为.app格式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/packing-tool#app打包指令)，且在[工程级build-profile.json5文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app)中将[packOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section03812484215)的appWithSignedPkg属性配置为true，确保.app里的HAP/HSP包均被签名。

企业应用无法上架华为应用市场进行公开或非公开发布，您可通过如下任意一种方式安装：

- 通过上架企业私有应用商店（企业MDM应用）在企业内部进行统一分发安装。
- 在搭载鸿蒙电脑专业版、企业版的PC设备上，开启离线应用安装开关后本地直接安装。
- 设备注册纳管到华为HEM平台，在首次开机时通过HEM平台批量部署。

企业应用仅支持在搭载了[鸿蒙电脑专业版](https://qingyun.huawei.com/harmonyos-computer/harmonyos-enterprise/)、企业版的[擎云系列](https://qingyun.huawei.com/products-and-solutions/)设备上分发安装。

在发布企业应用时，您需要使用企业应用发布证书和企业应用发布Profile手动签名后，才能编译构建正式发布包。请参考本文档申请并下载企业应用发布证书。

#### 申请开通权限

您需满足如下条件，才可申请企业应用发布证书和发布Profile：

1. 注册华为开发者账号并完成企业开发者实名认证
2. 为企业应用发布单独创建一个新的应用。
3. 申请开通权限，方法如下：
  - 申请须知：权限申请请使用企业邮箱提交，个人邮箱不予受理。
  - 申请邮箱地址：agconnect@huawei.com。
  - 邮件标题：[申请企业应用发布证书和发布Profile]-[应用名称]-[应用包名]-[APP ID]-[Developer ID]，Developer ID等查询方法可参见查看应用信息。
    应用包名是HarmonyOS应用的唯一标识，同一款应用若使用不同类型的证书签名打包，需创建不同的应用包名。此处提供的“应用包名”为[步骤2](#ZH-CN_TOPIC_0000002818834341__li297391993410)创建的应用包名。
  - 邮件正文：请说明申请原因，并复制以下内容至邮件正文：
    “我已明确知悉：企业应用无需上架华为应用市场，只可通过企业MDM应用以及离线安装器分发安装，仅支持鸿蒙电脑擎云系列设备。”
  - 邮件请抄送华为应用生态对接人员或鸿蒙电脑擎云系列销售对接人员。如无生态对接人请在邮件注明：暂无生态对接人。

#### 准备工作

- 请准备好证书请求文件。
- 请确保您的账号角色已获取“访问发布类证书”权限。

#### 操作步骤

申请企业应用发布证书步骤如下：

每个账号仅可申请1个企业应用发布证书。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 证书”，进入“证书”页面，点击“新增证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/O8ZpQj4xTAWSEl7e158rFQ/zh-cn_image_0000002789636624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=58B9B5A01F3D302985C8E36B21BB9546F53AB2A5DC5EDAB37D6EB9809FE90014)
3. 在弹出的“新增证书”窗口填写要申请的证书信息，点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/f1C_m6k4RW2Hx9mcmUaqJw/zh-cn_image_0000002789636628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=D64C4060BBADF45805B8DA9049A2C82B6C918AFBFBC47650E85733B416D15933)
  | 参数 | 说明 |
  | --- | --- |
  | 证书名称 | 自定义证书名称，不超过100个字符。 |
  | 证书类型 | 选择“企业应用发布证书”。 |
  | 选取证书请求文件（CSR） | 上传准备好的证书请求文件。 |
4. 证书申请成功后，“证书”页面展示证书名称等信息。点击“下载”，将生成的证书保存至本地，供后续发布签名使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/yDxeZpKfSmyoU88vm6ppLw/zh-cn_image_0000002818836023.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=46D980C3FF1C7B4F6D0C523FCB5340BD88A71A3625A66292E3DCD86997AF0F52)
  - 证书申请成功即为“生效”状态。若证书状态变为“失效”或“已吊销”，表示当前证书已不可用，且通过此证书申请的Profile也会全部失效或吊销。您需要重新申请证书与Profile。
  - 证书一旦废除将不可恢复，且通过此证书申请的Profile也会全部失效，请谨慎操作。
