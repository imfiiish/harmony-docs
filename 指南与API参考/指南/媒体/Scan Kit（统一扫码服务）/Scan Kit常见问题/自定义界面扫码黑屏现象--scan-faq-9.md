---
title: "自定义界面扫码黑屏现象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-faq-9
fileName: scan-faq-9
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Scan Kit（统一扫码服务） > Scan Kit常见问题"
updated: "2026-11-30 07:06:03"
---
# 自定义界面扫码黑屏现象

**问题现象**

自定义界面扫码启动相机却显示黑屏现象。

**解决措施**

- 权限校验错误码：201，没有申请相机权限，[向用户申请授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/request-user-authorization)。
- 参考ArkTS API错误码[1000500001](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-scan#section1000500001-内部错误)：如首次未调用[customScan.init()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scan-customscan-api#customscaninit)初始化，直接调用[customScan.start()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/scan-customscan-api#customscanstart)启动扫码相机流，请参考自定义界面扫码的[业务流程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-customscan#业务流程)。
