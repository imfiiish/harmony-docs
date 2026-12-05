---
title: "申请二进制证书"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-binary-cert-0000002408063605
fileName: agc-help-binary-cert-0000002408063605
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理证书、指纹"
updated: "2026-11-24 09:10:10"
---
# 申请二进制证书

二进制程序需使用华为颁发的二进制证书签名，才能在鸿蒙PC上正常运行。

二进制证书仅支持企业开发者使用，且每个账号最多可申请3个二进制证书。

#### 申请开通权限

二进制证书目前为受限开放，如需体验可通过[在线工单系统](https://developer.huawei.com/consumer/cn/support/feedback/#/)与我们联系。

工单“问题分类”请选择“开发者中心 > 开发者管理 > 证书、APP ID和Profile”，并在“问题描述”中提供如下信息：

- 企业名称及开发者ID
- 应用名称及APP ID
- 应用的业务场景与用途
- 申请的证书类型：二进制证书

#### 准备工作

- 请准备好证书请求文件。
- 请确保您的账号角色已获取“访问发布类证书”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 证书”，进入“证书”页面，点击“新增证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/S3xxUjl6S9aVvA1kwM_QHA/zh-cn_image_0000002818835315.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C98CA617DA360C52361FE6940C62FE28D3B7BF013AC68FFC16776535E80568D)
3. 在弹出的“新增证书”窗口填写要申请的证书信息，点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/47IyJS6ERuu6gb7B4FmAJw/zh-cn_image_0000002818955241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=76347D686B4BA95672C418C08CA95E34EE00A96D6DDFD3294F059365E0A1ECB8)
  | 参数 | 说明 |
  | --- | --- |
  | 证书名称 | 自定义证书名称，不超过100个字符。 |
  | 证书类型 | 选择“二进制证书”。 |
  | 选取证书请求文件（CSR） | 上传准备好的证书请求文件。 |
4. 证书申请成功后，“证书”页面展示证书名称等信息。点击“下载”，将生成的证书保存至本地，供后续发布签名使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/0VEHqZ7lRtqVarstVDgZHw/zh-cn_image_0000002789795852.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9DA20E860B80D79E6AA00EBFC6B76EAC612A20031CE23B41C0E12E781DEA2BF)
  - 证书申请成功即为“生效”状态。若证书状态变为“失效”或“已吊销”，表示当前证书已不可用，您需要重新申请证书。
  - 证书一旦废除将不可恢复，请谨慎操作。
