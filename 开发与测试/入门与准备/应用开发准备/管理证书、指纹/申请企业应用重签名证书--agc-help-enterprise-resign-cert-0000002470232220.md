---
title: "申请企业应用重签名证书"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-resign-cert-0000002470232220
fileName: agc-help-enterprise-resign-cert-0000002470232220
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理证书、指纹"
updated: "2026-11-23 06:36:06"
---
# 申请企业应用重签名证书

对于通过企业MDM应用或者离线安装器分发的企业应用，当前仅使用开发者自身的证书进行签名，存在一定安全风险。为提升企业应用分发的安全性，HarmonyOS 开发者中心提供了企业应用重签名证书，用于对企业应用进行安全检测与签名。

在发布企业应用时，您需要使用企业应用重签名证书对应用包签名。请参考本文档申请并下载企业应用重签名证书。

企业应用重签名证书仅支持企业开发者使用，且每个账号仅可申请2个企业应用重签名证书。

#### 申请开通权限

您需满足如下条件，才可申请企业应用重签名证书：

1. 注册华为开发者账号并完成企业开发者实名认证
2. 申请开通权限，方法如下：
  - 申请须知：权限申请请使用企业邮箱提交，个人邮箱不予受理。
  - 申请邮箱地址：agconnect@huawei.com。
  - 邮件标题：[申请企业应用重签名证书]-[应用名称]-[应用包名]-[APP ID]-[Developer ID]，Developer ID等查询方法可参见查看应用信息。
  - 邮件正文：请说明申请原因。

#### 准备工作

- 请准备好证书请求文件。
- 请确保您的账号角色已获取“访问发布类证书”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 证书”，进入“证书”页面，点击“新增证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/3f7fieSxTtS2AMZX-1Lauw/zh-cn_image_0000002789795888.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F60B3DC3E2D043391EADB0035E2DC6ED4893249D10A9DA59C8FA470F4A2258B)
3. 在弹出的“新增证书”窗口填写要申请的证书信息，点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/xyIO86T1QGyI3b2RJIE4Hw/zh-cn_image_0000002789795890.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0CEB3B8D56D9CA562EA4425ED7B7D7F1B38F86F97521ACD29EF4FDCB2E1664F)
  | 参数 | 说明 |
  | --- | --- |
  | 证书名称 | 自定义证书名称，不超过100个字符。 |
  | 证书类型 | 选择“企业应用重签名证书”。 |
  | 选取证书请求文件（CSR） | 上传准备好的证书请求文件。 |
4. 证书申请成功后，“证书”页面展示证书名称等信息。点击“下载”，将生成的证书保存至本地，供后续发布签名使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/83QjYuafSWS175oc8QUA4Q/zh-cn_image_0000002818955275.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B37A986F05428F8865304E0D7551C06A5E0E1117211158AE8C426D9C209319B)
  - 证书申请成功即为“生效”状态。若证书状态变为“失效”，表示当前证书已不可用，您需要重新申请证书。
  - 证书一旦废除将不可恢复，请谨慎操作。
