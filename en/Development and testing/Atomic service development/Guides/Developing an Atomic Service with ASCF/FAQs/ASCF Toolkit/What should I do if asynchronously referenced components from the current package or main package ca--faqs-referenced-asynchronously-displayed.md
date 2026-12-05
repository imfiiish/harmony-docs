---
title: "What should I do if asynchronously referenced components from the current package or main package cannot be displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-referenced-asynchronously-displayed
fileName: faqs-referenced-asynchronously-displayed
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:16"
---
# What should I do if asynchronously referenced components from the current package or main package cannot be displayed?

**Symptom**

When a component in the current package or main package is used, a placeholder is added, and the component cannot be displayed at runtime.

**Possible causes**

Components in the main package or ordinary subpackages do not support asynchronous loading.

**Solution**

Remove the placeholder.
