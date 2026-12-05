---
title: "单元测试如何创建ArkTS测试用例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-39
fileName: faqs-app-test-39
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:15:04"
---
# 单元测试如何创建ArkTS测试用例

#### 问题现象

在代码内部使用Show Context Actions创建单元测试用例时，提示No context actions available at this location。

#### 背景知识

- Instrument Test的测试用例存放在ohosTest测试目录下，需要运行在设备或模拟器上。
- Local Test的测试用例存放在test测试目录下，不需要运行在设备或模拟器上。

#### 问题定位

- 如果创建的是Instrument Test用例：
  1. 排查工程中是否存在“src/ohosTest”路径；
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/ho4RjWKWR06Lpd1gFcP6dg/zh-cn_image_0000002628569540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D66B44AFC71646C4F091DE42091A83CAD71989DCDCFC19D1A553211C3828DA7)
  2. 点击Settings->Editor->Intentions->JavaScript，查看是否勾选“Create Instrument Test”；
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Ljrs8t9ZRiq9Rlhug9d5YA/zh-cn_image_0000002658928865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1381B5FFB7E04474B73AD914EA0DFFBD420A2EDFEA937D038E298B7AF41449E6)
- 如果创建的是Local Test用例：
  1. 排查是否存在代码测试中Local Test的相关约束与限制；
  2. 排查工程中是否存在“src/test”路径；
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/BZCWF70ES2ihUSDDn9ad-A/zh-cn_image_0000002628409650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8F8C46DB69B240E3C94E4AA4080D5FF4FFD9CAFC7B59E409D033D7A3924048E)
  3. 点击Settings->Editor->Intentions->JavaScript，查看是否勾选“Create Local Test”；
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/n17cMpYjRje_-pYXab-PCA/zh-cn_image_0000002658808911.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C8D33D4C598FA5E7A31F5D8A8375B1C3BD38944F6B8E2BFA34566325D9EEF02)

#### 分析结论

IDE中未设置允许创建“Create Instrument Test”或“Create Local Test”。

#### 修改建议

打开IDE，点击Settings->Editor->Intentions->JavaScript，勾选“Create Instrument Test”和“Create Local Test”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/_X_cSnH9RAuWIOGKrcRLvA/zh-cn_image_0000002628569542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C3BC91B46ABAD77BB57F0966F0A6EB6D207603773A7F4800A470BC6890797CA)

#### 总结

在创建Local Test用例时需要关注约束与限制；IDE中需要设置允许创建“Create Instrument Test”或“Create Local Test”。
