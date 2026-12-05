---
title: "申请调试Profile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-profile-0000002248181278
fileName: agc-help-debug-profile-0000002248181278
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理Profile"
updated: "2026-10-09 13:44:41"
---
# 申请调试Profile

在调试阶段，如果您需要使用手动签名，必须配置调试Profile。请参考本文档申请并下载调试Profile，手动签名的完整操作请参考[手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

一个应用最多可申请100个Profile文件。

#### 前提条件

- 已创建HarmonyOS应用 | 创建元服务。
- 已申请调试证书，并注册调试设备。
- （如需使用ACL权限）已申请并获取ACL权限。
- 当前账号角色已获取“访问调试类Profile”权限。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > Profile”，进入“Profile”页面，点击右上角“添加”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/CemEFZyORwyHHFtYtk6Y5A/zh-cn_image_0000002725439384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED404F6D47B8407112EE11FA94BC873D74E59C8A2654FFEE1D387EC36CF699B)
3. 在“添加Profile”页面，填写应用名称、Profile名称等必填信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/Mzcdk22kRDKYRT862ks0sg/zh-cn_image_0000002748609303.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAE55C0A52F945EE843686E87A7909CD24E6ADA508A041BF4B85AEB1E38B5A52)
  | 参数 | 说明 |
  | --- | --- |
  | 应用名称 | 选择需要申请调试Profile的应用名称。 |
  | 包名 | 选择应用名称后自动填充。 |
  | Profile名称 | 不超过100个字符。 |
  | 类型 | 选择“调试”。 |
  | 选择证书 | 点击“选择”，选择一个调试证书。 注意： 调试Profile不支持选择发布证书。 |
  | 选择设备 | 点击“选择”，选择一个或多个调试设备。最多可选择100个设备，已删除的设备不可选。 |
4. （可选）如果您之前为应用/元服务申请并获取了ACL权限，还需将权限添加至Profile内，才能真正使用权限。若不涉及使用ACL权限，可忽略此步骤。
  选择应用名称后，“添加Profile”页面下方将显示“申请权限”栏。选中“受限ACL权限（HarmonyOS API9及以上）”选项，应用/元服务获取的所有ACL权限都将被添加至Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/MlWLeYCCSj6k9XQ7T7lKcg/zh-cn_image_0000002719089326.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=19FFBE9537CB2D60EB099E4C237C41A6FAB66E7A3721E8B0215F92FDC4D944E0)
  点击“查看”，可在弹出的“选择受限ACL权限”窗口查看当前应用/元服务已获取的ACL权限。
  若应用/元服务尚未获取任何ACL权限、或者您想增加更多ACL权限，可点击界面下方的“去申请”，前往“ACL权限”页面申请获取，具体操作请参见[申请ACL权限](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-apply-acl-0000002394212138#section156171230179)。获取ACL权限后，再参考本文档添加最新权限到Profile内。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/FvXYHaH_Q3mXN9ktWMVfLg/zh-cn_image_0000002719089320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=90E731A7D01CE83F22314BD1BFC70876CB67D2A9C2AAA37B9AF0AB22501B60FF)
5. 点击右上角“添加”，调试Profile申请成功。
  如果当前应用/元服务尚未配置Profile关联的调试证书对应的指纹，还会提示您进行配置，具体操作可参考[配置公钥指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-fingerprint-0000002278002933)。此操作只有应用/元服务集成了依赖公钥指纹的华为开放能力时才需执行，如不涉及请忽略。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/K_HRoyz1SUaiKmkf5Vy4EA/zh-cn_image_0000002725440718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=43B641AE1B3C48188C49EAFFDEBFB3CAB4171F805FA95C607485EDC44EB29F07)
6. 点击“下载”，将生成的Profile保存至本地，供后续签名使用。
  - Profile申请成功即为“生效”状态。若Profile状态变为“失效”或“已吊销”，表示当前Profile已不可用，您需要重新申请Profile。
  - 如果您在创建Profile后再次修改了ACL权限，需重新创建新的Profile。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/2P6f3MOKRbOsMZTFz4V3bQ/zh-cn_image_0000002725280786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=D523734EFB9CE7393FA3572784823E7AEDBEFB3292208D51414B3D8FB278772C)
7. （可选）“生效”状态的调试Profile还支持修改Profile绑定的调试设备。点击“编辑设备”，重新选择调试设备即可。
  - 修改调试设备后，会生成新的调试Profile，请在生效后重新下载调试Profile。
  - 如后续需添加新的调试设备，请先参考注册设备将新设备添加到设备列表，再点击“编辑设备”新增选择该设备，之后重新下载调试Profile即可。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/qoWCPu7uTUWWB0c2Ek4lNA/zh-cn_image_0000002748529229.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=88F153A2E7E08D1BA6D42900D07E705ACF43E14E5B0D30F5ECE3DE00EA388C15)
