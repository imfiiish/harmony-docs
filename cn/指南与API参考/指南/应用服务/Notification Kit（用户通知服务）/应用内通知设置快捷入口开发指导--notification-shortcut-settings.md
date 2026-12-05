---
title: "应用内通知设置快捷入口开发指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-shortcut-settings
fileName: notification-shortcut-settings
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Notification Kit（用户通知服务）"
updated: "2026-11-30 07:06:54"
---
# 应用内通知设置快捷入口开发指导

#### 使用场景

应用的通知设置页面属于3层页面，用户查找难度较大，导致应用的通知关闭率上升。

为改善这一情况，我们在通知消息的左滑菜单和系统的应用通知设置页面中，添加了快速进入应用内通知设置功能页面的入口，直接引导用户跳转至应用内的通知分类管理页面，提升用户通知管理的体验，降低应用通知关闭率。

“设置 > 通知和状态栏 > XX应用”页面

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/FG0HRATfQHmyTzJwA1Mdrg/zh-cn_image_0000002826512823.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C51BEDF5C2725B38D46B895225EC7D43FD2C45C4AD6D64C1D52E0ADFB777655)

通知中心页面

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/XNro_MNKQvOcCgwE_o9JGQ/zh-cn_image_0000002798152828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=91E9B6BDCF865A9A690B07F56175C82657C1639ADF88CD7A895487BD532AC00B)

#### 开发准备

详情请参考[应用链接说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config)，其中[linkFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config#linkfeature标签说明)使用AppNotificationMgmt即可。

#### 功能验证

- 场景1
  1. 在手机的“设置 > 通知和状态栏”页面，选择当前应用，进入应用详情页。
  2. 点击“前往XX应用管理”的选项，即可跳转至应用内对应的通知设置页面。
- 场景2
  1. 在手机通知中心页面，左滑应用已发布的通知。
  2. 点击“前往XX应用管理”的选项，即可跳转至应用内对应的通知设置页面。
