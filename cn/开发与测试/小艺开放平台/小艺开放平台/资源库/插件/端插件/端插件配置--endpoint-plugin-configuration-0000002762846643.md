---
title: "端插件配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/endpoint-plugin-configuration-0000002762846643
fileName: endpoint-plugin-configuration-0000002762846643
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 插件 > 端插件"
updated: "2026-11-02 09:09:37"
---
# 端插件配置

#### 工具基本信息

新建工具后填写工具名称：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/vk7Ui6MkS0WfzBy2KBO_dQ/zh-cn_image_0000002733287210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=A89A4427818E021647E885D2C081963CF6EC93E65C1C66593F11D8F17CE41C15)

添加版本-填写工具版本号、工具描述、执行方式、选择涉及端侧app页面操控开或关

工具描述：填写该工具的功能，用于大模型更好地理解，精准匹配与之对应的业务场景下调用该工具。

执行方式：前台执行、后台执行、卡片执行。

1、前台执行：拉起端侧应用到前台页面；

选择前台执行时，配置工具选择实现方式有三种：标准实现、Applink实现、Deeplink实现。

① 标准实现：标准实现需要进行意图声明和意图调用相关代码开发。意图声明开发者需要编辑对应的意图配置insight_intent.json文件实现意图注册。具体实现参考[插件工具的对应代码实现](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/corresponding-code-implementation-of-plug-in-tools-0000002733287138)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/rpWZRMgzRUCdtfhqm0B6IQ/zh-cn_image_0000002762846723.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=85328368437CB60E87E523B67A3B04D543EC0AF6EF24450E763A2AD6286EF65E)

② Applink实现：[可以通过App Linking应用链接拉起指定应用](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startupapp)，实现应用间跳转。当应用已安装时，优先通过应用展示内容；若应用未安装，则通过系统浏览器展示网页版内容。已经实现了Applink的应用可以直接配置成端插件使用，Applink携带的参数要以端插件入参的形式呈现，需要配置支持app的最小版本号，长短链接最少填一个。

实现参照：[参考文档](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-linking-startup)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/QeU-qM-hTfCGkth3IxvdZw/zh-cn_image_0000002763006613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA0294561AF1DF02C0E191F8D4A0D9DF050C5E0F709A1EE7241C0A3B682C474C)

③ Deeplink实现：采用Deeplink进行跳转时，系统会根据接口中传入的uri信息，在本地已安装的应用中寻找到符合条件的应用并进行拉起。已经实现了Deeplink的应用可以直接配置成端插件使用，Deeplink携带的参数要以端插件入参的形式呈现，需要配置支持的app最小版本号，跳转链接必填。

实现参照：[参考文档](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/deep-linking-startup)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/Irt4Qu5MQ3O3ZM2GsJd7mA/zh-cn_image_0000002733447090.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=498D749528DC66B026CAD9C1492CF8C77C16BC4B7B1BE4E97629EA3310A689DD)

2、后台执行：后台执行该工具，后续使用该工具的时候，可以绑定卡片把返回的数据以卡片形式呈现出来；

3、卡片执行：调用端侧应用渲染卡片。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/iIvFtCLLS928ocXPrfr2qw/zh-cn_image_0000002733287212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6C5A70FCA9C4A437860F532D3CCFCB8C216D904FFEE0CDD58FD34FCA6FB9BE9)

涉及端侧app页面操控：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/kserg_eWRLOUFGA6vkn35A/zh-cn_image_0000002755118316.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAB5C0B6D1FEC657C1855AD2E3A6C9AE4E82D8482D7DEA88FC088B14E0B5F42D)

样例效果：

#### 输入输出参数配置

输入参数：大模型会根据用户输入的词和参数描述进行匹配，在调用插件时传入参数；

输出参数：返回数据必须包含code和result字段，code用于表示业务状态码， result用于承载具体业务数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/YTgB-e_OTXqjfc2IPh9J1Q/zh-cn_image_0000002733447094.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ECC307B56FAA0AC650F4B160492162B18572CBB0571A85932E4D3D6F563EE04)

某些插件参数值较为稳定，不需要动态传入参数值，建议为参数设置默认值，并关闭开启开关（参数对模型不可见），减少Agent中的大模型调用插件时的流程，提高调用效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/gs_rPkboQGqYt3IcUKzaGA/zh-cn_image_0000002733287220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6644F0F81D1D4ECBDDF30860D4D4E25BA98CF94C71D33D11889EA23665F6F13)

但对于必填的输入参数，如果想关闭开启开关，则需要填写缺省值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/n4axuSi-S0uxjqe41zpsGw/zh-cn_image_0000002762846733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4DB6E689796D2DE0492A83F3A7505658A6AAC2F8B13E1F769F990AFB41A3C77)
