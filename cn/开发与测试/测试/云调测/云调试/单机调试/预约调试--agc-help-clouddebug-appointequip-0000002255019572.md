---
title: "预约调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-appointequip-0000002255019572
fileName: agc-help-clouddebug-appointequip-0000002255019572
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云调试 > 单机调试"
updated: "2026-11-18 03:42:15"
---
# 预约调试

当您想在特定时间段进行调试，或是您当前想要调试的设备处于忙碌状态无法申请时，云调试服务支持预约测试设备。您可预约最近72小时内的调试时间。当预约的设备在预约时段空闲时，设备会被锁定10分钟，请您及时上线，并在“我的信息”页面申请使用。每个账号最多在线同时预约2台设备。

#### 前提条件

- 请确保您的账户未欠费，如欠费，您将无法使用云调试服务，请为账户充值。
- 当前HarmonyOS 5及以上机型均为优惠机型，请确保剩余优惠时长不少于15分钟。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的应用列表中点击“切换至项目”，选择需要调试的项目。
3. 在左侧导航栏选择“质量和运维 > 云调试”，进入云调试主界面，点击“单机调试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/C886zcQqQ4iz7_lwA5fmSw/zh-cn_image_0000002821184199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=204F2C030A1540F42A8D2BF1A9C134B20938B38598125F4E2502D0D31C1288AC)

1. 选中“HarmonyOS 5及以上”选框后，鼠标移动至您想要预约的设备上，点击“预约测试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/AWhrOfVZTsK8k4lFwGlkcQ/zh-cn_image_0000002789635776.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC0BC219264B4D610FF9A782974254A980F1B0C0EE94AD485A114434D3FF89F9)
  HarmonyOS 5及以上机型为每个开发者账号提供每天360分钟的免费额度。为防止免费额度用尽无法在预约的时段进行调试，您可以[订购付费套餐包](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-price-0000002255019568#section1554613186493)，并确保套餐内的剩余时长不少于15分钟，或[升级付费档](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-price-0000002255019568#section12857373426)，并确保账户余额大于15元。如果余额不足，请为您的账户[充值](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-topup-0000002277191065)。
  充值后状态变更可能会有一定延迟，请您耐心等待后刷新重试。

1. 在弹出的“预约测试”框中，按照提示信息填写预约使用日期和使用时间段，填写完成后点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/1utFTFJQTeuvs3Ws6DUXUQ/zh-cn_image_0000002789635770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=261B01AF7D5468078A380B7AD1E3E428014A480FDF878E38C11BA009C41442D6)
2. 跳转至“我的信息”界面后，您可在“预约列表”下查看您预约测试时的时间、预约使用时间、设备区域、机型名称等信息。如您想要取消预约的调试，您可在对应设备的“操作”栏下点击“取消预约”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/wKQiezClTV27v_nWXecdqQ/zh-cn_image_0000002789795692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=338F9723AE102F73FC09E00E5D319CB6F7917B3BE4772D1454C2528B430F0494)
3. 当预约的设备在预约时段空闲，设备会被锁定10分钟，系统会通过邮件和短信通知您，请您及时上线，并在“我的信息”页面预约列表下的对应设备的“分配设备”栏中，点击“申请使用”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/fWE8jpZ9S02Z2QDvftPDyA/zh-cn_image_0000002818955071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3C2D2D8FCFA48CF65A328B2B4DFC87C8282F94A02CE4E1DBDF61C3DEC57E948)
4. 在弹出的“提醒”框中确认剩余额度后，点击“确定”，系统将预扣特定的时间额度。
  您可以点击“购买套餐包”订购项目付费套餐或点击“开通按量计费”根据实际使用量付费。
  您可参考[调试应用](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-debugapp-0000002289629821)完成后续调试步骤。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/3FNZzC_dSX2WUg8JMIchoQ/zh-cn_image_0000002818835157.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB9EB02C6E7A0FA7211C1A7D936E300C459180E49E7936884A0BB2CB9E34278E)
