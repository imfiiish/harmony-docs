---
title: "端插件权限管控"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/end-plug-in-permissions-0000002763006535
fileName: end-plug-in-permissions-0000002763006535
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 插件 > 端插件"
updated: "2026-11-02 09:09:45"
---
# 端插件权限管控

在Agent或工作流中添加需要配置权限的端插件时，需增加权限用途说明:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/keiAKC1aRgWYhdxdgQ3z2g/zh-cn_image_0000002784841041.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=E46365F0DC2B948A71BE65E4D4FD9ABD1A20AA5E7DAC4CA00134C584DD3A66BE)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/-qnF1fS9TFmX_9BjWTlpCw/zh-cn_image_0000002755281076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=37456ECA9490CAA57944178A60C2DE645791C3709FD85E6E689EA35C9D4B7331)

插件添加成功后，Agent配置中的权限配置会增加权限用途描述配置：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/pUfuplI-QTqJMHMpv-mYpA/zh-cn_image_0000002794415109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=46C04D195C422A05858C529843AF7BC1167383FB624AA70E759BB64DA4E39AEA)

添加工作流后，若工作流中使用到需要权限的插件，会在权限配置页面生成对应的权限：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/HbFFOwzFTjqU6rRVGFFphw/zh-cn_image_0000002733287234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=586C8704D0D87D1953365D0A9B9B4E87F706A611DB706102701E902950B4ACE0)

添加工作流后查看权限配置页面，此时会自动添加所使用的权限：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/YxII-uVOTIWTJIWROTi83g/zh-cn_image_0000002794415379.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=174522356111BED1A6D9F036B415AC744220566043594001C7287362627B6CAC)

注意，此时的权限用途描述为空，需要手动填写用途描述，若没有填写用途描述，无法上架Agent：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/EKOFQCHyQ6apvPQ2kSg3xg/zh-cn_image_0000002763006637.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=61751769A2816A0CBF99435232FE6CADD8D6FEA17623D6EC33556C62FA1A91D7)

填写对应用途描述后可正常上架。

需要增加其他权限配置时，选择权限配置页面的添加权限按钮，选择需要的权限，并填写权限使用用途：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/OzF8E9UNSGejZzpQDtmTfg/zh-cn_image_0000002764976970.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8AF14B7ACB53B0F7EBE02B42DDD2853C7DF7A96B7E702CFB8890BBC8EA4611B)

手机端侧使用需要权限的Agent时，需要用户授权：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/tvBJFjdrSGCb_PpcR6vEgA/zh-cn_image_0000002765194582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=6660D3FFD014608DA3675435E64D53D2CBE80387B357590DA3846F8A72180124)
