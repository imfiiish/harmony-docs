---
title: "在沙盒环境进行测试，但是实际需要真实支付是为什么？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-faq-16
fileName: iap-faq-16
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > IAP Kit（应用内支付服务） > IAP Kit常见问题"
updated: "2026-11-30 07:08:53"
---
# 在沙盒环境进行测试，但是实际需要真实支付是为什么？

有可能是debug包切换为release包之后，手机进程缓存没有失效导致。切换debug包和release包后，要保证进程缓存失效，比如锁屏5分钟或者重启。
