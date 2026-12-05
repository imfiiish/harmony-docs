---
title: "如何定位安全基础质量测试检测不通过问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-security-basic-quality-test-1
fileName: faqs-security-basic-quality-test-1
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 安全基础质量测试"
updated: "2026-10-27 03:15:29"
---
# 如何定位安全基础质量测试检测不通过问题

#### 问题现象

使用DevEco Testing执行[安全基础质量测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/other-test#section2492910181110)，检测报告中部分检测项不通过，可以点击检测失败项后面的“查看”按钮，然后进入详情页中查看具体的报错详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/-ObAzGnMS0qvEqxMGRvgaw/zh-cn_image_0000002631296864.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A6FE3740BEDDEF6F0CFF0D129592D546386B1E1956FE83C36F2EF8C5EF2A574)

问题一：测试报告中“应用权限申请遵循最小化原则”测试结果不通过。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/gApspj-BSSGYJmO9iBdOeg/zh-cn_image_0000002631296866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C24AA6D559DD7409968012778C5D5D58E5409BF148F1368559179F556BE210B1)

问题二：测试报告中“应用所需权限必须在应用的配置文件中严格按照权限开发指导逐个声明”测试结果不通过。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/PcQ9iXt-Qg-R_x1vf5ETAg/zh-cn_image_0000002661496107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E861D2D8FAA34E5243A83F781EB084E58A09B1C24FBCEF06594FE4E098CEA88)

#### 解决方案

问题一解决方案：

1. 查看问题描述中所列的异常权限：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/JvfKlE1TT2C66IdA9ACOgQ/zh-cn_image_0000002631137366.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=44B08337C87C05799F51044DC5D7F9429441905EAEEE0A75BC05053FEFCE1A33)
2. 在module.json5配置文件中requestPermissions字段下面找到问题描述所列的权限，在应用权限列表中查找权限名称：确认是否支持、权限是否废弃、权限拼写是否有误。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/BMzLKegoRKm3Wp1WXrg5jQ/zh-cn_image_0000002661496509.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=A89C2B4D490FA8529B6D048F702562BFD00412CF9D4A5AE25ECF0290DCC4016B)

问题二解决方案：

1. 查看问题描述中报错原因（以下为举例）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/q72JrVAbQeGHu-aDvwcTzw/zh-cn_image_0000002631137422.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=7001442E230637AB7EAE06AF296C1B05DDFA140263DB099780DE36C6513CD73D)
2. 在module.json5配置文件中查找该权限，因为ohos.permission.ACCESS_BLUETOOTH是UserGrant权限，所以usedScene是必填项，需要补充usedScene属性。参考文档声明权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/3LnNb9F6RiSorrPn-OvoOA/zh-cn_image_0000002661376615.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=14D5F2E208A25783DBCA2C9109A6F60A362C6302E89230AB09BD009934BE317A)
  权限类型确认可查看[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permissions)。
