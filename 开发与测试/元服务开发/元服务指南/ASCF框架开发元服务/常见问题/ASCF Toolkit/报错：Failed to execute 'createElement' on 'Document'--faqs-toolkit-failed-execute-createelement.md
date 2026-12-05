---
title: "报错：Failed to execute 'createElement' on 'Document'"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-toolkit-failed-execute-createelement
fileName: faqs-toolkit-failed-execute-createelement
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:57"
---
# 报错：Failed to execute 'createElement' on 'Document'

**问题现象：**

运行报错：Uncaught InvalidCharacterError: Failed to execute 'createElement' on 'Document': The tag name provided ('components/custom/index') is not a valid name.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/8jXuerSeTfmFLgcWT1XXkA/zh-cn_image_0000002825599529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A3F022A6BFB11FC2874C1AAB48020203563FE8D5B908D615E3A415A8B878D7C)

**可能原因：**

ASCF的组件is属性不支持组件路径。需要遵循[HTML Standard](https://html.spec.whatwg.org/multipage/custom-elements.html#valid-custom-element-name)规范要求：字母开头，后续有多个[连字符|点号|数字|下划线|小写字母]。

**解决措施：**

改为具体的组件名称，并且确保组件已经注册好了。对于小程序转换过程来的场景中，skeleton会采取这种写法，可以去掉is属性。
