---
title: "FAQ"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-faq-0000002271373129
fileName: agc-help-apms-faq-0000002271373129
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS"
updated: "2026-10-09 13:46:53"
---
# FAQ

#### 为什么应用触发了崩溃，但是在APMS页面未查询到崩溃数据

请从以下几个方面进行排查：

- 检查手机系统版本。
  当前APMS服务仅支持HarmonyOS 5.0.0 Release及以上版本。
- 发生崩溃的应用包名需要和HarmonyOS 开发者中心上查看崩溃数据的应用包名保持一致。
  应用包名的查询方法，请参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。
- 应用创建完成时间是否未达到6小时。
  如果是刚创建的应用，后台需要6小时准备资源，请等待6小时后再前往APMS查看应用崩溃情况。后续产生的崩溃数据将可实时在APMS查看。

如果排除了上述3个原因之后，还是未在APMS页面查询到崩溃数据，则可查看Hilog日志。使用“C04707”过滤日志，搜索“report”，或直接通过正则表达式“C04707.*report\s(error|success)”过滤日志，如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/V0VSABr6TuCcFlMeO9etdg/zh-cn_image_0000002748529757.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3D4FD315A4AD2170A2533511ACE30434AA1798BD1F949E8C1CE24CE485A3071)

一般崩溃发生后1分钟之内会触发日志上报，在日志中查看tags中包含“APMS”的数据是否显示report success：

- 如果显示report success，则表示崩溃数据已经成功上报。
- 如果显示report error, statusCode: 12, errMsg: Rcp error:1007900006，则表示网络连接异常，网络不通，请检查公网访问权限。
- 如果显示report error, statusCode: 12, errMsg: Rcp error:1007900028，则表示网络连接超时，网络不通，请检查公网访问权限。
- 如果APMS页面仍然没有查询到崩溃数据，可通过在线工单系统将日志中携带的“reqId”值反馈给华为技术人员进行问题定位。

#### APMS符号表上传失败问题自检步骤

1. 请尝试强制刷新页面或更换其他浏览器重新上传。
2. 请核实登录HarmonyOS 开发者中心的华为账号是否有“开发”角色操作权限，没有请联系APP管理员配置。
3. 请检查办公网络是否存在禁止上传文件等网络限制情况，如存在限制可尝试连接手机热点进行上传。

如以上方法均无法解决，请提供页面浏览日志，以便核查问题原因。
