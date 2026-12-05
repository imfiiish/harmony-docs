---
title: "DevEco Studio上使用生成NAPI功能时， 提示“Could not find usage of napi_module_register in napi_init.cpp.”错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-coding-15
fileName: faqs-coding-15
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 代码编辑"
updated: "2026-10-27 03:14:44"
---
# DevEco Studio上使用生成NAPI功能时， 提示“Could not find usage of napi_module_register in napi_init.cpp.”错误

**问题现象**

右键单击函数， 在弹出的菜单中依次选择 Generate... > NAPI， 生成胶水代码报错。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/yH4_1npaT5C9HmR0L6f2gg/zh-cn_image_0000002624478448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC244BC46E362A1EE2B38FCA17A5AFAE6B5D178870D201B1C25ED2C2F904A0ED)

**解决措施**

检查napi_init.cpp文件的RegisterEntryModule函数中是否调用了napi_module_register函数。napi_module_register的参数类型为napi_module*, napi_module初始化示例代码如下图所示。然后重新生成NAPI。

字段含义：

nm_version: N-API模块版本

nm_flags: 模块的属性标志

nm_filename: N-API模块的文件名

nm_register_func: 注册函数

nm_modname: 模块名称

nm_priv: 私有数据指针

reserved: 保留字段

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/EHqWdD3_T3CVzRGE_Nmp_w/zh-cn_image_0000002654797815.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8220DC8E16612A5B5A66BC4BF86518513E453850F680DA174CF5C4E0DB0DA36)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/1HNi9hhGRx60lpRcN8ieWw/zh-cn_image_0000002624638356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=18CCFC8B3C07791A410125D18C5C7DB5978DA13FB422360A7CE93ED6B3F1B3F9)
