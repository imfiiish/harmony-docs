---
title: "Do ArkTS APIs support overloading?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-45
fileName: faqs-arkts-45
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:53"
---
# Do ArkTS APIs support overloading?

ArkTS supports overloading in TS, that is, multiple overload signatures and an implementation signature. Function signatures are used only for type check during build. They are not retained at runtime.

ArkTS does not support overloading of multiple function bodies. The sample code is as follows:

```
// declare 
function test(param: User): number; 
function test(param: number, flag: boolean): number; 
// implement 
function test(param: User | number, flag?: boolean) { 
  if (typeof param === 'number') { 
    return param + (flag ? 1 : 0) 
  } else { 
    return param.age 
  } 
}
```
