---
title: "如何使用DevEco Testing进行应用安装/卸载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-deveco-testing-faq-11
fileName: faqs-deveco-testing-faq-11
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing"
updated: "2026-10-27 03:15:27"
---
# 如何使用DevEco Testing进行应用安装/卸载

#### 问题现象

DevEco Testing安装应用支持哪些种类的安装包？如何进行应用安装/卸载？

#### 背景知识

DevEco Testing是一款专项集成测试工具，提供了多项测试能力。DevEco Testing将测试能力以测试服务卡片的形式呈现给用户，无需复杂的配置，即可一键执行测试任务，同时提供了测试报告和分析，辅助开发者发现应用和产品问题，提升应用质量。

#### 解决方案

DevEco Testing目前支持安装hap、zip类型的[调试证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-cert-0000002283256797)签名安装包。

1. 应用安装：
  - 连接设备，DevEco Testing选择实用工具-设备投屏。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/GqZ5OgBSRO6dWZlb6zQqqQ/zh-cn_image_0000002628404180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=D337501B8F3F9F2B3DBB1DD9FA8E218433E585B97395D3EFDD2157CE3A514339)
  - 点击开始投屏，然后工具栏点击安装应用。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/bXCAy5N5Q46X3_ATElm-RA/zh-cn_image_0000002628564082.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=31EBC42A205B49BC58DADADC47FD1800AB68A4F1F710D899076A25D342640CFB)
  - 本地文件路径点击选择，弹框可选择应用包的类型。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/NWAb0QE1RouhbQ2XmPMQiA/zh-cn_image_0000002658923393.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7840FDF49DEAA313ABA24A9D4103146D2224868CA2638C9D602F370C564942A)
  - 选择安装包，点击确定，执行日志可以看到安装成功，如果安装失败，可以看到报错信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/ADDn4uCBQW--mLCvQW6DPA/zh-cn_image_0000002658803445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=342A88A0AE8DF3A28B7A22D06DF25DF674E709082869A8AC04C96FF45A07DF7A)
2. 应用卸载：
  - 连接设备，DevEco Testing选择实用工具-设备投屏，工具栏点击卸载应用。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/hHOS9C-LSOCiYNdhSAyFvQ/zh-cn_image_0000002628404182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF1924B25682B6D333EACCE193D0CB5806775104A3CDC76B2031332ABC6DB0D0)
  - 下拉框选择对应的应用，点击确定。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/nDPRINfVRECkI8gYAte-fA/zh-cn_image_0000002628564084.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=D503DDD87E84BC9944D48AAC6597873B52385C1ABC8C6C9CCC0EED98211352B6)
  - 弹出的对话框，点击确定卸载。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/XzbqfuczSoCecteLDRyKxg/zh-cn_image_0000002658923397.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4998C4E7987037948D9302447056781D935BF601D6C6675CD570575C9D23DA2C)
  - toast提示应用卸载成功。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/h8O_wWILRvW-X-SqZiH5dA/zh-cn_image_0000002658803447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=53FCAC314C32F1820353FC439CE7279115163C72B55569647665CAEBD2BDEF05)

#### 常见FAQ

Q：DevEco Testing是否支持安装.app类型的安装包？

A：DevEco Testing暂不支持安装.app类型的安装包。

Q：DevEco Testing如何安装多包？

A：将hap、hsp包打包成zip格式文件，安装应用时文件类型选择*.zip，即可安装。
