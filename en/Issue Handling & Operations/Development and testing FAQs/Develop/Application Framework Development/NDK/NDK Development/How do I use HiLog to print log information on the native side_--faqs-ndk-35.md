---
title: "How do I use HiLog to print log information on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-35
fileName: faqs-ndk-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:57"
---
# How do I use HiLog to print log information on the native side?

1. Add the link to **libhilog_ndk.z.so** in **CMakeLists.txt**.

```
target_link_libraries(entry PUBLIC libhilog_ndk.z.so)
```

2. Include the **hilog** header file in the source file, and define the **domain** and **tag** macros.

```
#include "hilog/log.h"
#undef LOG_DOMAIN
#undef LOG_TAG
#define LOG_DOMAIN 0x3200 // Global domain macro, identifying the business domain
#define LOG_TAG "MY_TAG"  // Global tag macro, identifying module log tags
```

3. Print logs, for example, print ERROR logs.

Note that the printed content can be displayed only after {public} is added. If {public} is not added, {private} is used by default.

```
int a = 5, b = 10;
OH_LOG_ERROR(LOG_APP, "Pure a:%{public}d b:%{private}d.", a, b);
```

Result:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/USOVqNHcSd-RQ1YIFC24LQ/en-us_image_0000002194318320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130707Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACCEA27D3716BD143AA9023FF0BD032A28BF0D9DCDC51AD8D3639B14A6350771)

**Reference**

[Using HiLog (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-guidelines-ndk)
