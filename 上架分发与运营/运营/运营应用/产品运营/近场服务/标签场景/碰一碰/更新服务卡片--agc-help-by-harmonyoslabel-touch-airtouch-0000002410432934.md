---
title: "更新服务卡片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-by-harmonyoslabel-touch-airtouch-0000002410432934
fileName: agc-help-by-harmonyoslabel-touch-airtouch-0000002410432934
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 标签场景 > 碰一碰"
updated: "2026-10-09 13:46:33"
---
# 更新服务卡片

1. 在标签服务页面，点击“更新服务卡片”跳转到AirTouch服务页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/9XhSYDsjSBqMBxpW_UTPAQ/zh-cn_image_0000002748609483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EBDAA9A0DF8BF29AC24243B6ECEC44D2E6C038A64F5E975EDFA1CDFD46CDAA7)
2. 在AirTouch服务页面，点击“申请直达服务”进入“直达服务列表”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/ZfK3CeRcQuSUB6UL67Ryfw/zh-cn_image_0000002748609485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE918545C97C42D47488EEE68E625E714105E93224EF0A6F7BFC52D3A624C4BE)
3. 从“直达服务列表”中找到需要修改的服务，点击“修改”，进入“修改商家服务”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/1W8xiazqT--WLulX61PjPw/zh-cn_image_0000002748609487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A906C46630626F87DF507BAD5829F19F0C7EBC74E3CC9F3C3EEF939D71162900)
4. 在“修改商家服务”页面，“设置安全校验方式”步骤直接点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/Au3GBr4aT7GfLMAdofmCDw/zh-cn_image_0000002719089506.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C60BCD87C41E7EC7CDD3E2D4D0AE9B6E58842CF9A662F775B5030C1E5B43ACB)
5. 设置AirTouch Card样式 ，并查看预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/r01otO-ES8-dEqNh1Mj4qg/zh-cn_image_0000002718929586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=395C6BA21E764DA0730FE5A5A8845D81D58646A74B53A542A188E1B702E24B8B)
  **服务跳转地址设置**
  | 链接类型 | 配置项 | 填写说明 |
  | --- | --- | --- |
  | 普通链接跳转 | 鸿蒙元服务 | 输入元服务跳转地址，长度为0~256个字符。 地址为Want类型的json格式，示例如下： {"bundleName":"xxx","abilityName":"xxx","moduleName":"xxx","parameters":"{"xxx":"xxx"}"} |
  | 鸿蒙app | 输入应用跳转地址，长度为0~256个字符。 地址为Want类型的json格式，示例如下： {"bundleName":"xxx","abilityName":"xxx","moduleName":"xxx","parameters":"{"xxx":"xxx"}"} |  |
  | Applinking跳转 | 鸿蒙AppLinking(应用或元服务均适用) | 输入应用链接域名或元服务链接网址。 |
  | 服务路径 | 如果您需要实现碰一碰该标签，打开应用或元服务内指定页面，可以在此输入自定义域名路径，长度为0~256个字符。 例如：/path1/path2/path3 |  |
  | 自定义参数 | 如果您需要实现碰一碰该标签，打开应用或元服务内指定页面，可以在此输入自定义参数，长度为0~256个字符。 需要按key=value的键值对形式输入，多个键值对之间以“&”分隔。 例如：key1=value1&key2=value2&key3=value3 |  |
6. 完成服务卡片修改后，点击“提交”等待审核。审核通过后，即可碰一碰体验更新后的服务，无需再次烧录标签。
