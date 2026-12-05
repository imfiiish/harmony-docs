---
title: "展示广告时显示白屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ads-publisher-service-faq-4
fileName: ads-publisher-service-faq-4
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Ads Kit（广告服务） > 流量变现服务开发 > 流量变现服务常见问题"
updated: "2026-11-30 07:08:56"
---
# 展示广告时显示白屏

展示广告时出现白屏可能原因为展示的广告样式与UI展示页面不匹配，横幅广告使用[AutoAdComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-autoadcomponent)组件展示；原生广告、开屏广告、贴片广告使用[AdComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-adcomponent)组件展示；激励广告、插屏广告调用[showAd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-advertising#advertisingshowad)方法展示。

建议排查步骤：

1. 获取请求广告时返回的广告数据并记录。
2. 打印展示广告时入参的广告数据，对比两者是否一致。
3. 检查请求的广告类型与使用的展示组件是否匹配。
