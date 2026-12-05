---
title: "自定义组件未定义properties属性，传参为空"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-runtime-properties-not-defined
fileName: faqs-runtime-properties-not-defined
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF运行时"
updated: "2026-11-27 07:14:46"
---
# 自定义组件未定义properties属性，传参为空

**问题现象：**

当开发者未定义properties属性时，在attached中打印的数据将不会包含父组件传递的属性。

问题样例如下所示。

```
Component({
  data: {
    id: 100,
  },
  lifetimes: {
    attached () {
      console.info('Component', this.properties)
    },
    detached () {
      console.info('[Component] detached');
    }
  },
});
```

**解决措施：**

开发者在自定义组件时，需在properties中添加相应的属性名称。

```
properties:{
  compName: {
    type: String,
    value: ''
  },
},
```
