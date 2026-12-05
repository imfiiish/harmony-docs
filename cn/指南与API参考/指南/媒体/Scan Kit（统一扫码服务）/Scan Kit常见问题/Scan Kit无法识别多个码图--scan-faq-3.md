---
title: "Scan Kit无法识别多个码图"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-faq-3
fileName: scan-faq-3
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Scan Kit（统一扫码服务） > Scan Kit常见问题"
updated: "2026-11-30 07:05:55"
---
# Scan Kit无法识别多个码图

**问题现象**

实时扫描多个码图时，只返回一个码图结果。

**解决措施**

1. 检查[ScanOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scan-scanbarcode-api#scanoptions)的enableMultiMode参数是否设置为true，开启多码扫描。
2. 检查ScanOptions的scanTypes参数是否已设置相应的码类型。
3. 检查码图类型是否在Scan Kit所定义支持的码图类型内。
4. 目前实时扫描多个码图时，最多仅支持返回4个码图。
5. 如还未解决，请通过[在线提单](https://developer.huawei.com/consumer/cn/support/feedback/#/)提交问题，华为支持人员会及时处理。
