---
title: "申请In-house发布证书"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-inhouse-cert-0000002248337770
fileName: agc-help-inhouse-cert-0000002248337770
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理证书、指纹"
updated: "2026-10-09 13:44:43"
---
# 申请In-house发布证书

在发布In-house应用时，您需要使用In-house发布证书和In-house发布Profile手动签名后，才能编译构建正式发布包。请参考本文档申请并下载In-house发布证书。

每个账号仅可申请1个In-house发布证书。

#### 前提条件

- 您已准备好证书请求文件。
- 账号已完成In-house分发资格申请并审核通过。
- 您的账号角色已获取“访问发布类证书”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 证书”，进入“证书”页面，点击“新增证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/Elfq0IIXRo-nzNJ_v8E6ew/zh-cn_image_0000002725239734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=8467E194E90D03EFD81FE6DDC6B0BF2D6E5A88899A2F6C06F37C436064352425)
3. 在弹出的“新增证书”窗口填写要申请的证书信息，点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/rUEHK6DMQQ22rrO11jP0ow/zh-cn_image_0000002748530383.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=43EC526D34B41071B780E1F1F073FC1744377D16B9E4ACD597F938F6AD7E1814)
  | 参数 | 说明 |
  | --- | --- |
  | 证书名称 | 自定义证书名称，不超过100个字符。 |
  | 证书类型 | 选择“In-house发布证书”。 |
  | 选取证书请求文件（CSR） | 上传准备好的证书请求文件。 |
4. 证书申请成功后，“证书”页面展示证书名称等信息。点击“下载”，将生成的证书保存至本地，供后续发布签名使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/BN7RtLP7S_S2reqCEYfpnw/zh-cn_image_0000002724270458.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=F878417FF5A680B208F20B44CEBA97C7F54D8EC167B7943190AD4A473063FCCB)
  - 证书申请成功即为“生效”状态。若证书状态变为“失效”或“已吊销”，表示当前证书已不可用，且通过此证书申请的Profile也会全部失效或吊销。您需要重新申请证书与Profile。
  - 证书一旦废除将不可恢复，且通过此证书申请的Profile也会全部失效，请谨慎操作。
