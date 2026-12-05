---
title: "uniapp调试生成sourcemap的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-uniapp-sourcemap-generation
fileName: faqs-uniapp-sourcemap-generation
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:59"
---
# uniapp调试生成sourcemap的问题

**问题现象：**

uniapp编译运行没有sourcemap，无法调试。

**解决措施：**

CLI编译，可以增加环境变量，参考：

```
（win32）：set UNI_SOCKET_HOSTS=0.0.0.0 && set UNI_SOCKET_PORT=9876 && set UNI_SOCKET_ID=1
（mac）：export UNI_SOCKET_HOSTS=0.0.0.0 && set UNI_SOCKET_PORT=9876 && set UNI_SOCKET_ID=1
```

编译产物如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/VfcV9gq6QkSm1Yg1HmOovA/zh-cn_image_0000002825519565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC614CBDBB8E7D90FC2C86E68BEC1FF957337206EE7480FBD867BC0DE1570EB3)

HBuildX编译运行，建议更新最新的IDE版本。
