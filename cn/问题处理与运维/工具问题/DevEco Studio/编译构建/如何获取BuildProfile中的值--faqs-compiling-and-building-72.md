---
title: "如何获取BuildProfile中的值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-72
fileName: faqs-compiling-and-building-72
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:09"
---
# 如何获取BuildProfile中的值

生成 BuildProfile 文件后，可以通过相对路径在代码中引入该文件。例如，在 HAR 模块的 Index.ets 文件中使用该文件：

```
import BuildProfile from './BuildProfile';
```

获取 BuildProfile 类中的值：

```
const HAR_VERSION: string = BuildProfile.HAR_VERSION;
const BUILD_MODE_NAME: string = BuildProfile.BUILD_MODE_NAME;
const DEBUG: boolean = BuildProfile.DEBUG;
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/b-ZFAEY3QJqWCh8GwXUJSg/zh-cn_image_0000002654837847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE9A7B379385E897AB8D6E4030C0B7015DDE5875C1C5C7DB36ABB81EBAA03CB4)

**参考链接**

[HAR运行时获取编译构建参数](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide#section68146594553)
