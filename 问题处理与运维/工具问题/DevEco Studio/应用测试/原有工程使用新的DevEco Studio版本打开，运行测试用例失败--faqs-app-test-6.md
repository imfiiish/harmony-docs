---
title: "原有工程使用新的DevEco Studio版本打开，运行测试用例失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-6
fileName: faqs-app-test-6
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:39"
---
# 原有工程使用新的DevEco Studio版本打开，运行测试用例失败

**问题现象**

如果工程是在DevEco Studio 3.1.0.400之前版本创建的，升级DevEco Studio至3.1.0.400及以上版本后，原有工程运行测试用例会失败，并提示“A page configured in 'test_pages.json' must have one and only one '@Entry' decorator”。

**图1** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/zmW9qcj9RWinNOoxVo_Qew/zh-cn_image_0000002654798187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FCF5F92AD21154C022BA4E5FA56D186ED8E961764A43874D420B4185A010021)

**解决措施**

将TestRunner、TestAbility目录改为小写testrunner、testability，再次运行测试用例。

**图2** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Ke-XEQRDQ8qjeezt-syFjw/zh-cn_image_0000002624638726.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C46108EAC573A54B3AF31ADF9DA415310F443DB5E8A4BB14E6037D67E13B63C)
