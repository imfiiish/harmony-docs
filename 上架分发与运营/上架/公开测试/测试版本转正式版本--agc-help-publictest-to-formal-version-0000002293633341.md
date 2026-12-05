---
title: "测试版本转正式版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-publictest-to-formal-version-0000002293633341
fileName: agc-help-publictest-to-formal-version-0000002293633341
lang: cn
section: "上架分发与运营 > 上架 > 公开测试"
updated: "2026-10-09 13:45:21"
---
# 测试版本转正式版本

公开测试版本在经过充分测试后，若已达到正式发布的标准，您可以直接将该版本推进为正式版本。推进版本会自动上架，无需重复提交华为审核。

#### 约束限制

- 只有公开测试阶段的版本，才支持推进为正式版本。
- 公开测试版本必须处于“正在测试”状态。
- 公开测试版本选择的软件包使用场景必须是“测试和正式上架”。
- 公开测试版本的VersionCode必须大于当前在架的正式版本的VersionCode。
- 当前应用不能有处于“待上架”或“待审核”状态的正式版本。
- 公开测试版本发布国家必须包含中国大陆地区。
- 同时有分阶段发布版本和全网版本在架时，不支持推进版本。
- 公开测试版本转正式版本后，不再受设置的下载安装人数上限的约束。

#### 测试版本推进为全网版本

1. 在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面。
2. 找到需要推进的公开测试版本，点击“操作 ”列的“推进版本”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/Hk2wVwFfRZ2eE2ZNSj9wzg/zh-cn_image_0000002743406378.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEB6EBA65AA287AF6E08D27137243226D803370E6E35735327E543CEE96A5B90)
3. 在弹出的“推进版本”窗口，发布类型选择“全网发布”，“上架时间”选择“审核通过立即上架”或者“指定时间”，点击“确认”。
  指定时间是您的本地时间。在您设置时间之后，系统会自动转换成UTC标准时间并显示在后面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/cAsRcVfsTxauwYrL8aKtWw/zh-cn_image_0000002748609037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=E03B74FF7BB41EA23C777845FEFA6DFF15B972B95624EE9BFF5A55D5E8667B9E)
4. 测试版本转为全网版本，并处于“正在审核”状态。您可前往“应用上架 > 版本信息”页面查看。
  等待大约几分钟后，全网版本状态将自动变为“已上架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/mBv9tMfJTb2L2iTtPK7LCg/zh-cn_image_0000002763345503.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=62DD650CD324E59CC96FBF1B7F8A5C7D02E6D1B3D39F7269BCEE7AFE71AD8CB1)

#### 测试版本推进为分阶段发布版本

若应用当前存在全网在架版本，且您的公开测试的VersionCode大于等于在架版本的VersionCode，则支持将公开测试版本推进为分阶段发布版本。

1. 在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面。
2. 找到需要推进的公开测试版本，点击“操作 ”列的“推进版本”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/gmtju7ruRD2WqHRaGd2cJw/zh-cn_image_0000002772925705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC954779FBDFDDEBB63024B09A1A29C02D3C8E6F40DB2D6A7ECD2B2A011F62AD)
3. 在弹出的“推进版本”窗口，填写发布信息后，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/1-XpgqEKTDiLTjkuSzmyHA/zh-cn_image_0000002718929138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C38BBD21C2512A689CCE5A10AC2890B1C240D4DB8154F37AC0212D097A35E0F)
  | 参数 | 说明 |
  | --- | --- |
  | 发布类型 | 选择“分阶段发布（7天内自动更新）”。 |
  | 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |
  | 上架时间 | 支持选择“审核通过立即上架”或“指定时间”。 指定时间：此处选择的为本地时间，如果您的应用被审核通过，则会在您设定的时间自动进行上架。 |
4. 测试版本转为分阶段发布版本，并处于“正在等待审核”状态。您可前往“应用上架 > 版本信息”页面查看。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/6fa1ZmMjSi6d1sCG4bYb7w/zh-cn_image_0000002733629546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=0605FD2B346B8C0B31F5559005CB1001BBC7454C0FBA2D74558EAFFB5CA67B2C)
  若上架时间选择“审核通过立即上架”，审核通过后，分阶段发布版本状态将自动变为“已上架（分阶段）”。
  若上架时间选择“指定时间”，审核通过后，当前本地时间未到设定“指定时间”，分阶段发布版本状态将自动变为“待上架”；当前本地时间已到设定“指定时间”，分阶段发布版本状态将自动变为“已上架（分阶段）”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/bKJBFuUQSUi3m-oLk6CJ7A/zh-cn_image_0000002763345673.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=697AFCCC17CFC3540B3A00DED1870014DFFCA6900408D78A9FE114C213DB0B58)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/r_HQ-IVjTLeHnplJURpcaA/zh-cn_image_0000002733626312.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=303DB218A17802099D467B44A4BB28F658720CB4E51A9BCA314801A95AD89A49)
