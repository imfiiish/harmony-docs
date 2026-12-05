---
title: "button组件width和实际不一致问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-button-width-problem
fileName: faqs-button-width-problem
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > 其他问题"
updated: "2026-11-27 07:14:57"
---
# button组件width和实际不一致问题

button存在max-width默认样式，值为448px，若button组件宽度需要超过448px，可设置max-width为none或把值设足够大覆盖默认样式。

**示例：**

```
<!-- hxml -->
<button class="myButton">按钮</button>
```

```
/* css样式 */
.myButton {
  width: 100%;
  max-width: none; /* 移除最大宽度限制 */
}
```
