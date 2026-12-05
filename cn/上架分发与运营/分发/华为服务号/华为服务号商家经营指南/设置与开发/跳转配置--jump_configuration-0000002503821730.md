---
title: "跳转配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/jump_configuration-0000002503821730
fileName: jump_configuration-0000002503821730
lang: cn
section: "上架分发与运营 > 分发 > 华为服务号 > 华为服务号商家经营指南 > 设置与开发"
updated: "2026-11-11 01:50:40"
---
# 跳转配置

在自定义菜单、画廊模式主页背景图/商品图/Banner、服务Tab菜单、关联元服务列表、模板消息、文章内容、会话消息等位置都支持设置跳转目标。

#### 跳转元服务

打开元服务时，目标元服务以独立的APP界面打开，用户可以手动切换到目标元服务，跟用户操作打开元服务体验一致。

在模板消息、欢迎消息、会话消息、文章等位置，支持在服务号内跳转打开元服务落地页。

步骤1：选择元服务，只有操作关联过的元服务才会出现在选择列表中，可以进入”[关联元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/association_service-0000002508947051)”栏目操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/9NBYv3c-SnGNGFQNsZpNcA/zh-cn_image_0000002793364883.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A4F55F76B4E448CF2C0585D47F627180D86632E8C92D1F83E8FA50C4AAEC503)

步骤2：设置自定义参数

参数可选，如不填参数默认跳转到元服务首页；如果已选元服务已实现打开目标页功能，请联系对应元服务开发负责人提供具体参数，样例：{"demo.result":1234 }。

#### 跳转文章详情

在主页装修、自定义菜单、文章内等位置，跳转目标支持设置跳转文章详情。您可以根据条件搜索到文章素材，在列表中选中文章素材，只有正常审核通过的素材才会出现在列表中。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/LS9DjYKiTC-ADm_Kc9Hi1Q/zh-cn_image_0000002558680544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6753A30CFD440E2C612FBC734097665ADA8982E0E91DE31A11D29A4BC588DDB)

#### 跳转H5网站

前提条件：服务号通过服务号认证后可开通跳转H5权限，没有权限时，不会出现配置H5类型的跳转入口。

在主页装修、自定义菜单、文章、模板消息等位置，支持配置跳转到开发者对应的网站。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/cb9yoLaaQzi2Qzkxa2jvbA/zh-cn_image_0000002663307547.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=03102560476E0E08C70C770DC782D94CE3A33ADBA3E24DB52BA069B93D23CE85)

配置步骤：

1. 跳转类型选择打开H5

2. 确认链接的对应的域名是否已经录入配置和通过验证。如果没有配置过， 点击界面上的“配置域名”，弹出录入域名弹框。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/2VZIjQFcTIKDPWm-lwhsvw/zh-cn_image_0000002663433273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F9C8B9EEC521EFDD8DB7659CF35D359FA87C32AA6323C4A881450864576510A)

3. 配置域名前，需要联系您的开发或者运维人员，将所对应的服务器根目录下需要建一个服务号对应的验证文件。文件名需要跟您服务号界面上的文件名提示保持一致，否则无法正常配置保存域名。注意：验证文件内容不可为空，请填入服务号ID。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/mh6zugVcRZOqRXyCKDhrAg/zh-cn_image_0000002633116236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=249C15FD1BC2DD5033A987F81F7959C38729AD41487070401518B8828866F39E)

4. 在界面输入域名，需要带https://前缀。验证通过才能正常保存。

5. 保存成功后，需要到手机上检查一遍跳转是否正常。如果H5网站页面内又存在跳转到其他未验证过的域名，将影响用户正常访问。所以需要检查网站下会访问到的域名，所有域名都要配置。

#### 跳转APP应用

前提条件：服务号通过服务号认证后可开通跳转APP应用权限，没有权限时，不会出现配置APP类型的跳转入口。

在主页装修、自定义菜单、文章、模板消息等位置，支持配置跳转到开发者对应的APP页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/rfTyFypQQMCAaqv2Y05fRg/zh-cn_image_0000002792145187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121352Z&HW-CC-Expire=31536000000&HW-CC-Sign=031A9CE124A3A7326205891589A822ABF21AEFF4E16CC8DE78C3EF14F536DA50)

配置步骤：

1. 请通过邮件（联系邮箱：atomicservice@huawei.com）提供相关信息申请APP域名，由服务号平台运营人员进行处理和回复。

- 邮件申请模板：

*邮件标题：【xxxx】服务号申请跳转APP应用域名*

*邮件内容*：

*服务号名称：xxxx*

*服务号id：xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx （在服务号管理台界面可查看）*

*跳转目标应用包名：xxxx.xxxxx.xxxxxxxx*

*跳转目标应用名称：[实际在华为应用市场上架的系统中文语言下的应用名称]*

*跳转目标应用链接前缀：*Scheme://<package>/[path]

*相关APP截图**示意：[图片]*

2. 跳转类型选择打开APP，链接类型选择DeepLink或AppLink方式，在跳转链接字段中填写已邮件申请的“跳转目标应用链接”，确保链接前缀与申请一致，否则无法正常打开。

3. “APP未安装时打开”字段，是指如果用户设备上未安装此APP时的兜底跳转策略，建议选择“元服务”、“H5”或“文章详情”进行兜底跳转，H5配置请参考[跳转H5网站](#section1254155123910)章节 先进行H5域名的配置才能生效。如果没有以上兜底链接跳转，请选择“未安装提示弹窗”，则系统会默认提示“设备未安装xxx应用，请先前往应用市场下载”的弹窗。
