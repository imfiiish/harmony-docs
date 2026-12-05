---
title: "app.js"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/js-framework-js-file
fileName: js-framework-js-file
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (兼容JS的类Web开发范式) > 框架说明"
updated: "2026-11-30 07:11:04"
---
# app.js

#### 应用生命周期

每个应用可以在app.js自定义应用级[生命周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/js-framework-lifecycle)的实现逻辑，以下示例仅在生命周期函数中打印对应日志：

```
// app.js
export default {
    onCreate() {
        console.info('Application onCreate');
    },

    onDestroy() {
        console.info('Application onDestroy');
    },
}
```

#### 应用对象6+

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| getApp | Function | 提供getApp()全局方法，可以在自定义js文件中获取app.js中暴露的对象。 |

示例如下：

```
// app.js
export default {
    data: {
        test: "by getApp"
    },
    onCreate() {
        console.info('AceApplication onCreate');
    },
    onDestroy() {
        console.info('AceApplication onDestroy');
    },
}
```

```
// test.js 自定义逻辑代码
export var appData = getApp().data;
```
