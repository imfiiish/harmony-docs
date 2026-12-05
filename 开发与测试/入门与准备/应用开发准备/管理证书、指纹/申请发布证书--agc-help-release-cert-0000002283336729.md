---
title: "申请发布证书"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-release-cert-0000002283336729
fileName: agc-help-release-cert-0000002283336729
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理证书、指纹"
updated: "2026-10-09 13:44:42"
---
# 申请发布证书

在发布阶段，您需要使用发布证书和发布Profile重新手动签名后，才能编译构建正式发布包。请参考本文档申请并下载发布证书，手动签名的完整操作请参考[配置签名信息](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app#section945904791115)。

每个账号最多可申请3个发布证书。

#### 前提条件

- 您已准备好证书请求文件。
- 您的账号角色已获取“访问发布类证书”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > 证书”，进入“证书”页面，点击“新增证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/OGUpyD9dRiOCnFYmO_teog/zh-cn_image_0000002723940160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9E674DD829DD2E59C44501610B44645A2A15236A0CB2107FA9749F1E132DC84)
3. 在弹出的“新增证书”窗口填写要申请的证书信息，点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/BNSV4OZjQkSykeDcqaIZOw/zh-cn_image_0000002719089796.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=33D89B478E20E94C657214E3622EB5BDFE808FA19807980AE3A807B21E0F535C)
  | 参数 | 说明 |
  | --- | --- |
  | 证书名称 | 自定义证书名称，不超过100个字符。 |
  | 证书类型 | 选择“发布证书”。 |
  | 选取证书请求文件（CSR） | 上传准备好的证书请求文件。 |
4. 证书申请成功后，“证书”页面展示证书名称、状态、失效日期等信息。
  证书申请成功即为“生效”状态。目前实名认证开发者的发布证书有效期为3年。证书到期目前暂不影响在架应用，但更新版本时若上传过期证书签名的软件包会失败，建议您及时更换证书与Profile。
  若证书状态变为“失效”或“已吊销”，表示当前证书已不可用，且通过此证书申请的Profile也会全部失效或吊销。您需要重新申请证书与Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/JnrjLXOPS9aFoHljKpeeew/zh-cn_image_0000002748609777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=24C2A19A2AE89E79E5DDDDB679B7DE7639DC44020F7F3061C955EEFA37A0991B)
  - 点击“下载”，可将生成的证书保存至本地，供后续发布签名使用。
    - 在发布阶段，如果您更新发布证书，则需要同步更新发布Profile。
    - 更新版本时您需要使用同一个CSR文件生成的证书，并使用新证书更新Profile文件。
  - 点击“废除”，可删除证书。证书一旦废除将不可恢复，且通过此证书申请的Profile也会全部失效，请谨慎操作。废除证书目前暂不影响在架应用。
  - 点击“备案信息”，可获取证书的公钥和指纹，方便您完成备案。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/8Lksnk05SAiZyyAp7me0-w/zh-cn_image_0000002719089800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=59CE1F2298D8062D62162D33EBDE93507751CC6531D0EA959D7091E0B273079A)
5. （可选）如您之前使用调试证书配置过公钥指纹，上架前需要将调试证书指纹更新为发布证书指纹。申请发布Profile时，HarmonyOS 开发者中心会自动将Profile关联的发布证书对应的指纹添加到应用/元服务，无需您再手动配置，建议您在上架前确认指纹已更新。
