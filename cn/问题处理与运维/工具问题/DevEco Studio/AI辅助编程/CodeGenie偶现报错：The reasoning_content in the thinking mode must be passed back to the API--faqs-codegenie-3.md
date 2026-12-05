---
title: "CodeGenie偶现报错：The reasoning_content in the thinking mode must be passed back to the API."
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-codegenie-3
fileName: faqs-codegenie-3
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > AI辅助编程"
updated: "2026-10-27 03:14:37"
---
# CodeGenie偶现报错：The reasoning_content in the thinking mode must be passed back to the API.

**问题现象**

DevEco Studio 6.1.0 Release（6.1.0.850）及以上版本，在CodeGenie中通过URL方式配置deepseek-v4模型后，过程中界面提示“The reasoning_content in the thinking mode must be passed back to the API.”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/uVUDTN2wQvGdmJkGjTEneg/zh-cn_image_0000002624478830.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3478FB629B347771333F642765C73464847B314DB5E473DF843137586964C037)

**解决措施**

使用Service Provider（服务提供商）方式配置模型，并在使用过程中打开深度思考。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Y6HldpvjR5-m1afD2iISqw/zh-cn_image_0000002654798195.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E560AAF144A250107A30E682D611F53158983B841D128500A2022ADC443AB979)
