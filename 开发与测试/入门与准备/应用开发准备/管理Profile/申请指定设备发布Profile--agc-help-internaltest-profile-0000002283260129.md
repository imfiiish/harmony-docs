---
title: "申请指定设备发布Profile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-internaltest-profile-0000002283260129
fileName: agc-help-internaltest-profile-0000002283260129
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理Profile"
updated: "2026-10-09 13:44:45"
---
# 申请指定设备发布Profile

在进行指定设备发布时，您需要使用发布证书和指定设备发布Profile手动签名后，才能编译构建包。请参考本文档申请并下载指定设备发布Profile。

一个应用最多可申请100个Profile文件。

#### 前提条件

- 已创建HarmonyOS应用。
- 已申请发布证书，并注册测试设备。
- （如需使用ACL权限）已申请并获取ACL权限。
- 当前账号角色已获取“访问发布类Profile”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > Profile”，进入“Profile”页面，点击右上角“添加”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/31ok_ixdQgeh1NhdBMDP9A/zh-cn_image_0000002725439384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=70EF4BAB6A0F4CFA800B9ADCB4311A17E59F7F2044C28CABB78611D3DEA5ECB4)
3. 在“添加Profile”页面，填写应用名称、Profile名称等必填信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/b09phx5kSOaoq6c5xEE2xQ/zh-cn_image_0000002748530175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FE2BD031C8D5AA412DF53A6BD0DFCDD2348FDFFB4E58207AEA697ABB6C225B7)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 选择需要申请指定设备发布Profile的应用名称。 |
  | 包名 | 选择应用名称后自动填充。 |
  | Profile名称 | 不超过100个字符。 |
  | 类型 | 选择“指定设备发布”。 |
  | 选择证书 | 点击“选择”，选择一个发布证书。 说明： 企业开发者（In-house应用分发）可以选择[In-house发布证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-inhouse-cert-0000002248337770)。 |
  | 选择设备 | 点击“选择”，选择一个或多个测试设备。最多可选择100个设备，已删除的设备不可选。 说明： 指定设备发布功能当前仅支持手机、PC/2in1或平板设备。 |
4. （可选）如果您之前为应用/元服务申请并获取了ACL权限，还需将权限添加至Profile内，才能真正使用权限。若不涉及使用ACL权限，可忽略此步骤。
  选择应用名称后，“添加Profile”页面下方将显示“申请权限”栏。选中“受限ACL权限（HarmonyOS API9及以上）”选项，应用/元服务获取的所有ACL权限都将被添加至Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/OxmVhx5oSxqigufKwcIQLA/zh-cn_image_0000002718930354.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=C141857A748068DE977481D1451CA510B6E6266EAF37E9DB7A24BA2FB4AC5223)
  点击“查看”，可在弹出的“选择受限ACL权限”窗口查看当前应用/元服务已获取的ACL权限。
  若应用/元服务尚未获取任何ACL权限、或者您想增加更多ACL权限，可点击界面下方的“去申请”，前往“ACL权限”页面申请获取，具体操作请参见[申请ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138#section156171230179)。获取ACL权限后，再参考本文档添加最新权限到Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/-3YfsrmJTceCZd13xy6TZg/zh-cn_image_0000002719090270.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=20CD14593800D74EFEBC58E6B1E611E288570ADD405B2C10E022110237D41C7E)
5. 点击右上角“添加”，指定设备发布Profile申请成功，同时Profile关联的发布证书对应的指纹已自动添加到当前应用。
  如果应用集成的华为开放能力依赖公钥指纹，后续您**无需**再为其手动配置公钥指纹。如不涉及指纹配置，请忽略此提示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/-C5JP8KYQGqcAP0ReaakKg/zh-cn_image_0000002748530179.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8B0BBD085C1097B6081ED6BE9D68E62BFA73779B92E18A106FEAD54B259F073)
  如提示当前应用添加的证书指纹数量达到上限，则请先[删除部分不需要的公钥指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-fingerprint-0000002278002933#section459617810019)，再[手动配置公钥指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-fingerprint-0000002278002933#section7398154810570)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/s4U27gy6SZOUWzxPl5pcGQ/zh-cn_image_0000002725441550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC09CABC0D0B45E4C98CB4A0E20B9AC4E4E449185318BA812BCA49474875C11A)
6. 点击“下载”，将生成的Profile保存至本地，供后续签名使用。
  Profile申请成功即为“生效”状态。若Profile状态变为“失效”或“已吊销”，表示当前Profile已不可用，您需要重新申请Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/TcHox6kPT7WzrUom8OrhLw/zh-cn_image_0000002748530177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CDFD1A6821E85FFFB1133D1C8BF9676A2B1DA8AA63E26DE460E6A46AFF223F8)
7. （可选）“生效”状态的指定设备发布Profile还支持修改Profile绑定的测试设备。点击“编辑设备”，重新选择测试设备即可。
  - 修改测试设备后，会生成新的指定设备发布Profile，请在生效后重新下载新Profile。
  - 如后续需添加新的测试设备，请先参考注册设备将新设备添加到设备列表，再点击“编辑设备”新增选择该设备，之后重新下载指定设备发布Profile即可。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/2kd9E85eSIaeEPFICRTinw/zh-cn_image_0000002718930356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE3EC0A6F5B71F6A5B0B5901DC443A4A6B35A3BD9CDC3BB055B6DEBD178DEC88)
