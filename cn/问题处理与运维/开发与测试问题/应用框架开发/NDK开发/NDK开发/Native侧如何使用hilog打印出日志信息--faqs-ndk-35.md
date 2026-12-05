---
title: "Native侧如何使用hilog打印出日志信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-35
fileName: faqs-ndk-35
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:32"
---
# Native侧如何使用hilog打印出日志信息

1.在CMakeLists.txt中新增libhilog_ndk.z.so链接：

```
target_link_libraries(entry PUBLIC libhilog_ndk.z.so)
```

2.在源文件中包含hilog头文件, 并定义domain、tag宏：

```
#include "hilog/log.h"
#undef LOG_DOMAIN
#undef LOG_TAG
#define LOG_DOMAIN 0x3200 // Global domain macro, identifying the business domain
#define LOG_TAG "MY_TAG"  // Global tag macro, identifying module log tags
```

3.打印日志，以打印ERROR级别的日志为例：

注意，需要加上{public}才会显示打印内容，不添加默认是{private}

```
int a = 5, b = 10;
OH_LOG_ERROR(LOG_APP, "Pure a:%{public}d b:%{private}d.", a, b);
```

结果展示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/qClshGSgRpCZYIYwAQy7Lg/zh-cn_image_0000002624475902.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B72314D525D6193058E3070C251146136E41F963815CD33ED2524E2618CFD19)

**参考链接：**

[使用HiLog打印日志(C/C++)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog-guidelines-ndk)
