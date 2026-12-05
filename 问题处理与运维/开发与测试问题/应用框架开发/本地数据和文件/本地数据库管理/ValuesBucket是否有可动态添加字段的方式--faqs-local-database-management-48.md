---
title: "ValuesBucket是否有可动态添加字段的方式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-database-management-48
fileName: faqs-local-database-management-48
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理"
updated: "2026-10-27 10:01:21"
---
# ValuesBucket是否有可动态添加字段的方式

**解决措施**

ValuesBucket的实现如下：

```
export type ValuesBucket = Record<string, ValueType | Uint8Array | null>;
```

若要动态添加字段，可以参考以下方法。

```
function set(): void {

  let value : ValuesBucket={};
  let name : string ='NAME';
  value[name]= 'cxx';
  value['AGE']=18;
  value['SALARY']=20000;
}
```
