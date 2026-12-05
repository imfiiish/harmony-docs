---
title: "ohosTest测试文件引用了启动页的导出方法，测试时报错“Load Page Failed: pages/Index”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-9
fileName: faqs-app-test-9
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:42"
---
# ohosTest测试文件引用了启动页的导出方法，测试时报错“Load Page Failed: pages/Index”

**问题现象**

在测试文件中引用启动页的导出方法并拉起启动页面所在的Ability时，执行测试会抛出jscrash，错误信息为：“Load Page Failed: pages/Index”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/PKp5IA4iTCSsrwHjlRdwxQ/zh-cn_image_0000002624478826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E18F063A0F67C29190AA7B3841568B53A29C9E7424B2DE6E09A364E4675D1161)**解决措施**

拉起启动页面所在Ability时指定当前模块名称，执行测试，用例正常运行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/LKny_8iPRF6EpluQDFw5pw/zh-cn_image_0000002654798191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=630A9EF93514E68098A6B546079EDBC4EC5D49450EB11A14C7FF22A9296E6FA1)
