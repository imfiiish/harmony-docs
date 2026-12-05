---
title: "What should I do if the input parameter is empty due to undefined properties when customizing a component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-runtime-properties-not-defined
fileName: faqs-runtime-properties-not-defined
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Runtime"
updated: "2026-11-19 02:50:13"
---
# What should I do if the input parameter is empty due to undefined properties when customizing a component?

**Symptom**

If **properties** is undefined, the data printed in **attached** will not contain the properties passed from the parent component.

The following code is an example.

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

**Solution**

Add the corresponding property name to **properties**.

```
properties:{
  compName: {
    type: String,
    value: ''
  },
},
```
