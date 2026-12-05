---
title: "预览功能使用过程中，可能无法使用帮助菜单压缩日志按钮收集日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-previewer-operating-2
fileName: faqs-previewer-operating-2
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 界面预览"
updated: "2026-10-27 03:14:35"
---
# 预览功能使用过程中，可能无法使用帮助菜单压缩日志按钮收集日志

**问题现象**

当同时预览多个工程时，点击帮助菜单中的“压缩日志”按钮，可能会因日志文件被占用而无法压缩。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/BnE-qz8yT6O5RjWcHc42GA/zh-cn_image_0000002654837765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E2F6A5465A577FCEC97B8DD1840C304B060C0F4A44B4F0B255191D5D2247C8C)

此时右下角会出现压缩失败的提示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/PUOz7HU_QminQc7zNLx1dA/zh-cn_image_0000002624478454.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=3000A95C86F02D269DA86644D9F3D346FDFAF2CF53E384A7174E5781DBB2A274)

**解决措施**

请关闭预览过的工程，或者重启DevEco Studio后不要打开预览器，即可再次压缩收集日志。
