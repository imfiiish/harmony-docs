---
title: "如何在模拟器访问Mac本地HTTP服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-running-15
fileName: faqs-app-running-15
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用运行"
updated: "2026-10-27 03:14:43"
---
# 如何在模拟器访问Mac本地HTTP服务

可以通过hdc shell ip -r查看映射到PC的IP地址，该地址为 10.0.2.2。

在请求HTTP的URL中，将IP地址替换为10.0.2.2。例如，Mac上的HTTP URL为http://127.0.0.1:8088/api/userinfo，替换后的URL为http://10.0.2.2:8088/api/userinfo。
