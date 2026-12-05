---
title: "如何获取router.back传递的参数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-164
fileName: faqs-arkui-164
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:32"
---
# 如何获取router.back传递的参数

在 onPageShow 回调方法中使用 Router模块的getParams方法来获取传递过来的参数。参考代码如下：

```
class InfoTmp {
  age: number = 0
}

class RouTmp {
  id: object = () => {
  }
  info: InfoTmp = new InfoTmp()
}

const context = AppStorage.get("context") as UIContext;
const params: RouTmp = context.getRouter().getParams() as RouTmp; // Get the parameter object passed
const id: object = params.id // Get the value of the id property
const age: number = params.info.age // Get the value of the age property
```

**参考链接**

[页面跳转](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-routing#页面跳转)
