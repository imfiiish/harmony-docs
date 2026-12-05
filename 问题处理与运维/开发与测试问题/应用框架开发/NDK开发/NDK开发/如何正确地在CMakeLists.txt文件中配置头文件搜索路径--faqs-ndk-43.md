---
title: "如何正确地在CMakeLists.txt文件中配置头文件搜索路径"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-43
fileName: faqs-ndk-43
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:33"
---
# 如何正确地在CMakeLists.txt文件中配置头文件搜索路径

请按照以下示例进行配置：

**例1****：**

目录结构：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/ZD_6m9VRQpKuy1ncEMjpbA/zh-cn_image_0000002654835209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=A34194190A42DF526706AC6DD1124F0E4A72BBDC994C8C8D4C4460819189CC92)

CMakeLists.txt配置头文件搜索路径：

include_directories(${NATIVERENDER_ROOT_PATH}/include)

cpp文件中引用头文件:

#include 'test.h'

**例2****：**

目录结构：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/YQWMO5yyQY2Qf_tiZU7xJg/zh-cn_image_0000002654795275.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=C83BF13F2B06BFA37EB9F07D2E696BE0EF6A57FE18692F45C46DFC6A48C16213)

CMakeLists.txt配置头文件搜索路径：

include_directories(${NATIVERENDER_ROOT_PATH})

cpp文件中引用头文件:

#include 'include/test/test.h'

**例3：**

目录结构：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/Xg8ZYJ4HQKG4hDhYX4jKtg/zh-cn_image_0000002624635808.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=66317D0B1F3CFB3116A169B427E722160D09729F3DCB2381A5DE11C24FAD7169)

CMakeLists.txt配置头文件搜索路径：

include_directories(${NATIVERENDER_ROOT_PATH}/include)

cpp文件中引用头文件:

#include 'test/test.h'

**例4:**

目录结构：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/ojYbNuT9RTO-fBNmdoDbnA/zh-cn_image_0000002624475906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=231FD5A560E2CED6D6DCF30E3E8294EE52E0BE4532717715EEC0857D19CDDCCF)

CMakeLists.txt配置头文件搜索路径:

include_directories(${NATIVERENDER_ROOT_PATH}/include/test)

cpp文件中引用头文件:

#include 'test.h'
