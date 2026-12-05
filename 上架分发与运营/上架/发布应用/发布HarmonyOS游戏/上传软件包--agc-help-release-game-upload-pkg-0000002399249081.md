---
title: "上传软件包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-game-upload-pkg-0000002399249081
fileName: agc-help-release-game-upload-pkg-0000002399249081
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布HarmonyOS游戏"
updated: "2026-10-09 13:45:27"
---
# 上传软件包

您需要先上传待发布的正式版本，以便在发布时能选择到对应的版本。上传时，HarmonyOS 开发者中心会对上传的包进行合法性检测，同时还提供了上架自检功能来助您提高应用审核通过率。

#### 前提条件

确保游戏软件包已符合上架要求。软件包要求请参见[准备游戏软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-game-prepare-0000002406557837#section24731651195720)。

#### 提交软件包

1. 登录HarmonyOS 开发者中心，点击“应用管理”，左上角筛选待发布的游戏。
2. 左侧导航栏选择“分发 > 应用上架 > 软件包管理”，在右侧页面点击“上传”。
3. 在弹出的“上传包”窗口中，先选择使用场景，再点击“+”上传游戏软件包。
  - 若上传的游戏软件包用于全网正式发布，请选择“测试和正式上架”。
  - 若上传的游戏软件包仅用于测试发布，请选择“仅测试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/ttOoHOtwQZehU0IAnltmeA/zh-cn_image_0000002748609857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E665365030CCFE85B3FC7A7AC9A8F320B9E9371A811F50D555297BD6465731B)

#### 检测软件包的合法性

HarmonyOS 开发者中心会对每个上传的软件包进行合法性检测，检测不通过的游戏软件包不允许发布。

游戏软件包上传成功后，软件包管理页面会生成一条记录，您可以在“分发 > 应用上架 > 软件包管理”的“合法性”列查看合法性检测结果。

主要有如下3种检测结果。

#### 已达标

表示游戏软件包满足规范要求，可以用于正式上架。

您可以点击“报告”查看详细的检测指标。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/BzQud3XBTQ6QrnTkbB4DQQ/zh-cn_image_0000002718929946.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=3611A73A3C42E967E764CDE4FEB01071339C60CFABCB20B66264FB53ECE1CE3E)

如下图示例，已达标的软件包各个检查项结果均为“通过”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/UVm7bAugQdSUyjZeAWGcSw/zh-cn_image_0000002719089856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F8B922A650952D0124B28D872D3138D3F59F0681F97EEB618F7502E0ED67AFA)

#### 待优化

表示游戏软件包可以用于正式上架，但仍存在一些问题可能导致后续审核被驳回，或者影响游戏体验。

建议点击“报告”查看详细的检测报告。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/RU1I4aR7R7qv8S1ZIsIR9g/zh-cn_image_0000002748529771.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=17F2450CA882067B24C208E9A06E8BDDA115B087D3792AB63B0954BDBB8894AF)

如下图所例，“结果”列显示“告警”的检查项即为可优化项，“修改意见”列提供了解决措施。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/a8WAQS1ZQLS1PHBv4nXVxg/zh-cn_image_0000002719089860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DE5649C042CDE2DE6A9EFA9B29A8BD24D19B13FCD50B5D6FB4A4942B51887E0)

以“鸿蒙生态规则检测”项为例，按“修改意见”列提示，点击“详情”链接，打开错误详情报告页，根据建议修改即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/YGiZJFWcRuCy9h4HNg4N0g/zh-cn_image_0000002748529773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FA23DB5A68200EBDDEA017795C8D21E6E249BEDEB5F081A397758130EBDAFCB)

#### 不通过

表示游戏软件包不满足上架要求，不允许用于正式上架。

- 情况一：“不通过”后展示错误码，请点击错误码查看对应FAQ，并根据FAQ提供的原因与建议进行修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/fURaBVFcS0mL2JWIQQroIA/zh-cn_image_0000002718929944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=784085777F770EF1FB96048AEC3F9BC072BBE638C9578A97F9064621820DD816)
- 情况二：“不通过”后展示“报告”，请点击“报告”查看详细的检测报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/y_P3iGfWSimjCNrVEz2mhA/zh-cn_image_0000002748609837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=84D2EC64E79697672F1D903F4350F67530E982CEAACA52CE0C6B6DD7AB58B1DC)
  如下图所示，根据检测报告进一步修改游戏软件包，并在修改后重新上传游戏软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/7rZoMN2aTByS8Xcn6beoIQ/zh-cn_image_0000002719089862.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=05DC6D61BB08A646468D2E7941880BD18C874070A84D9588817A2BDA7D80C644)

#### （推荐）使用上架自检功能

为了提高游戏审核的通过率，建议使用“上架自检”检测功能，该功能按照华为应用市场的上架标准，在热门移动终端设备上测试游戏软件包的兼容性、稳定性、性能、功耗、UX等，可帮助游戏软件包提前发现问题。

每个游戏同时只能进行1个自检任务。若您在启动自检后删除了软件包，该自检任务依旧计入次数额度，直至自检任务结束。

1. 点击“操作”列的“启动自检”，执行“上架自检”检测功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/w_liN3lIRgOBavCGUR3hPg/zh-cn_image_0000002748529785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=B086F946E0656B4D2F9476FF7EF7EEA967262D2D97EFD25F0067D2A4318C99E3)
2. 启动检测后，可在“上架自检”列查看检测进度与结果。
  - 检测中
    表示正在检测游戏软件包。检测时长可能受终端设备数量和排队情况影响，请耐心等待。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/haYRDQi2RZyudtUXRaYSDg/zh-cn_image_0000002719089876.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=6263C1A5D5F19E416F18B08687027A57A8A05D6340E84F60E186BF3D107D202F)
  - 通过
    表示游戏软件包检测通过，可以用于正式上架。
    您可以点击“报告”查看详细的检测报告。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/fHyt1ugoT9SHxn433kDx3A/zh-cn_image_0000002718929952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEA0A38E130FC1B6B73616B97FE4C6B141C06364858E2D11FF12B28E4971FA4E)
  - 待优化
    表示检测未通过。
    若“合法性”检测通过，但“上架自检”检测未通过，该游戏软件包可以用于正式上架，但存在审核被驳回的风险。
    建议点击“报告”查看详细的检测报告，进一步优化游戏软件包，并在优化后重新上传软件包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/VCKruoYlQ-qecXM8MVKc-g/zh-cn_image_0000002719089858.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F38EC1E54256A0245F433DFC29A4B02149E7EFFAEBAF6E69D18B0948C7871D3)
  - 系统异常
    表示系统发生错误。
    您可以点击“报告”查看详细原因。若不展示“报告”，请点击“启动自检”重试。若还有疑问请[联系客服](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/interactive/feedback/1/)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/z-qbkwctTdeui0CEUyShbg/zh-cn_image_0000002748609839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=C50CBEBA7D98E57E25FA614F695C590ABA85A762D3B1BA6A9137F747D4ED76BC)
