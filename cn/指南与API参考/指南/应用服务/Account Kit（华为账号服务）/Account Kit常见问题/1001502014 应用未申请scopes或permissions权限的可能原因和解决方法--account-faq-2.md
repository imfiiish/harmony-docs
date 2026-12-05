---
title: "1001502014 应用未申请scopes或permissions权限的可能原因和解决方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-faq-2
fileName: account-faq-2
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Account Kit（华为账号服务） > Account Kit常见问题"
updated: "2026-11-30 07:07:26"
---
# 1001502014 应用未申请scopes或permissions权限的可能原因和解决方法

**问题现象**

调用接口报错1001502014 应用未申请scopes或permissions权限。

**可能原因**

1. 没有申请对应的账号权限。
2. 权限申请成功后，最迟会在25小时后生效。
3. 使用[获取风险等级](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-get-risklevel-introduction)能力，但未申请获取风险等级权限。

**解决措施**

1. 申请对应权限，请见[申请账号权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-config-permissions)章节。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Q_jTUkCiRPGhXoQBcnWKZA/zh-cn_image_0000002826512477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7D2EBF03AB40BF28D5A4A49C3DAF5A820A4A973EABF3F4F44C2C3C8888860C7)
2. 权限申请通过后，您可通过修改应用工程 > app.json5中的versionCode触发权限生效。
  **图1** 修改前
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/HIDwLanaT6uWrNRFcLvTDw/zh-cn_image_0000002797992552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3A875948F402B63C502354814AC2B0424970190E0AD05D93E960EED77372841)
  **图2** 修改后
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/gH-3amg9RnmI__tIbcWofQ/zh-cn_image_0000002826632419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ACC51CD142660FC42E25F5B9E392B53DD7C0AFDF1E01EEE80D26DDCF05D2F8F)
3. 确认是否需要使用获取风险等级能力，如需使用，请参考[获取风险等级](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-get-risklevel-introduction)申请对应权限。
