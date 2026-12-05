---
title: "Can I dynamically add fields for ValuesBucket?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-48
fileName: faqs-local-database-management-48
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:47:01"
---
# Can I dynamically add fields for ValuesBucket?

**Solution**

**ValuesBucket** is implemented as follows:

```
export type ValuesBucket = Record<string, ValueType | Uint8Array | null>;
```

To dynamically add fields, refer to the code snippet below:

```
function set(): void {

  let value : ValuesBucket={};
  let name : string ='NAME';
  value[name]= 'cxx';
  value['AGE']=18;
  value['SALARY']=20000;
}
```
