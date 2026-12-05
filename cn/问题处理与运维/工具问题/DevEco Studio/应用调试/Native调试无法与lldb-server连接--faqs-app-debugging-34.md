---
title: "Native调试无法与lldb-server连接"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-34
fileName: faqs-app-debugging-34
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:14:52"
---
# Native调试无法与lldb-server连接

**问题现象：**Native调试长时间没有启动，最后DevEco Studio超时报错"Attach request timeout after 600000 milliseconds"或Native调试启动后报错"Failed to connect port"。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/mvwJoZARSpONk5kpK_zZ4A/zh-cn_image_0000002654838119.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EAF70F2D3A731A21506EFB18CC8B63DBEB413ED8B8223A2AAD11C866943D355)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/CJ4dcJYYSJ6jP5V7UlEtuA/zh-cn_image_0000002624478800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EBC0982A28488D57679B520B9C7A6966C036B87CF59F033E8EF84D807B3FC10)

**可能原因：**

linux或MacOS 下 /etc/hosts文件被修改。

**解决措施：**

1. 在/etc/hosts文件后添加如下内容：
  ```
  127.0.0.1 localhost
  255.255.255.255 broadcasthost
  ::1 localhost
  ```
2. 重启电脑使修改生效。
