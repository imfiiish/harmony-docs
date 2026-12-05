---
title: "非公开发布"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-non-public-release-0000002278016482
fileName: agc-help-non-public-release-0000002278016482
lang: cn
section: "上架分发与运营 > 上架 > 发布应用"
updated: "2026-10-09 13:45:22"
---
# 非公开发布

#### 简介

对于不适合面向所有用户公开分发的应用，您可以通过非公开发布的方式在华为应用市场上发布。非公开发布的应用不会出现在华为应用市场的任何类别、推荐、排行榜、搜索结果或其他列表中，仅通过分发链接被用户发现、下载和更新，且任何获取到分发链接的用户均可以下载应用。

非公开发布方式上架的应用，无法再更改为公开发布方式。

**使用非公开发布功能必须满足以下条件**：

- 账号类型：企业开发者账号
  查看[个人开发者与企业开发者的区别](https://developer.huawei.com/consumer/cn/doc/start/dbiae-0000001336403980)
- 您的操作账号必须是对应用拥有“提交版本”权限的账号持有者、管理员、APP管理员角色。
  关于账号角色与权限的详细信息，可参考[角色与权限](https://developer.huawei.com/consumer/cn/doc/app/agc-help-rolepermission-0000002271930352)。
- 应用类型：API Level ≥ 10的HarmonyOS应用
- 应用不存在分阶段发布和公开测试版本。
- 您需要填写报名申请，审核通过后方可使用非公开发布。申请完成后，可在华为开发者联盟官网“我的 > 我的活动”模块查看您的报名状态、审核结果以及其他相关信息。

#### 未上架应用申请非公开发布

未上架应用可以直接上架为非公开发布应用。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 选择要发布的应用，参考发布HarmonyOS应用完成应用信息和版本信息配置。
  按照法律法规要求，应用非公开上架同样需要提供相应的资质文档，具体要求请参见：[应用资质](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50104#section12801034120)、[配置备案信息](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-record-0000002319594705)。
3. 选择软件包后，“应用上架 > 版本信息”页面会展示“发布类型”区域，选择“非公开发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/BQPYgnzMQHixnbH-pdzymg/zh-cn_image_0000002748610413.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B08917A87C56EADAE27004D669DC3761F37252AFBA98668FB96D6EB1DA194600)
4. 阅读弹框提示，确认无误后点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/nx62K4V9TgqJ8aqb7lDNpg/zh-cn_image_0000002748530333.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D746A09F08D4FA0435E600CE0FB92F12BF06E3F98950FBE6AF7CF2FB24B325C)
5. 点击“提交审核”，将应用提交至华为方进行发布审核。
  审核通过上架后，版本信息页面的“发布类型”区域展示应用分发链接，链接形式为：https://appgallery.huawei.com/app/detail?id=*包名*。
  此后您便可将该分发链接分享给目标用户进行下载、安装或者更新了。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/1PNukV5OSOe-9mC-Lj86Kg/zh-cn_image_0000002719090426.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE32D66D6893B8E2462E966F849A6D22D8ECBDF22CEB216D6278AC16F7F83A91)

#### 全网在架应用申请非公开发布

已全网上架的应用，也可以通过升级版本的方式更新为非公开发布应用。非公开发布版本上架后，全网版本自动下架，后续也不支持再次转为全网发布版本。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 选择要申请非公开发布的应用，参考升级版本完成应用信息和版本信息配置。
3. 在版本信息页面的“发布类型”区域，选择“非公开发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/fRmjGDfRSE6S_1Jw1VQdRQ/zh-cn_image_0000002748610411.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB0104C6DEE29116E8FA6151C0FE51F250E61753BD31CCFC88A4A4FFF5A5CE2E)
4. 阅读弹框提示，确认无误后点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/IBAclyDOTbGZfSuI2OLOWA/zh-cn_image_0000002718930512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=E08984E8125F436E645C2C11D497351012A7BE82348729EB2D7C9DE03AF4895D)
5. 点击“提交审核”，将应用提交至华为方进行发布审核。
  审核通过上架后，版本信息页面的“发布类型”区域展示应用分发链接，链接形式为：https://appgallery.huawei.com/app/detail?id=*包名*。
  此后您便可将该分发链接分享给目标用户进行下载、安装或者更新了。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/kwR4fnC7Sbulnuzi8UjDIA/zh-cn_image_0000002719090428.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4BF0B60586C58ADCBA2292EC3B5E813D1065A55038F0D0B33228E8BE24E06D1)

#### FAQ

#### 应用提交了非公开发布之后，能否再更改为公开发布？

一旦申请为非公开发布，无法再次更改为公开发布，请您务必谨慎操作。

#### 非公开发布是否需要工信部备案？

需要备案。

#### 非公开发布是否需要安全评估报告？

不需要安全评估报告。

#### 非公开发布应用委托第三方上传时，需要提供什么材料？

1. 为了帮助您尽快顺利地通过审核，请您在提交上线前，提前准备好授权书及相关证明文件，具体请参考应用资质审核要求。
2. 为保障用户体验，请补充提供客户的确认邮件，发送至developer@huawei.com。邮件中需包含应用名称，并需由实际使用该应用的企业客户发出，明确声明“认可该应用当前版本功能完整、可正常使用”，以证明鸿蒙版本的功能已通过实际使用方的验证，满足客户对体验的期待。
