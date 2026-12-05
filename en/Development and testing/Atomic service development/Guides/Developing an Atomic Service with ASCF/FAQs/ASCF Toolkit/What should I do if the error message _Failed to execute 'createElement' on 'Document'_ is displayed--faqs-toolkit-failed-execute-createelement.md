---
title: "What should I do if the error message 'Failed to execute 'createElement' on 'Document'' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-toolkit-failed-execute-createelement
fileName: faqs-toolkit-failed-execute-createelement
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:15"
---
# What should I do if the error message "Failed to execute 'createElement' on 'Document'" is displayed?

**Symptom**

The error message Uncaught InvalidCharacterError: Failed to execute 'createElement' on 'Document': The tag name provided ('components/custom/index') is not a valid name. is displayed when **createElement** is run.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/H6AODVdLQcKKDFwPmLgeQA/en-us_image_0000002818315059.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=E55DAC1B08843AD02C68B9C26B7701E63CF298B4E5A768BF7FB090293189B540)

**Possible causes**

The **is** attribute does not support the component path. The value must comply with the [HTML Standard](https://html.spec.whatwg.org/multipage/custom-elements.html#valid-custom-element-name): starting with a letter and containing hyphens (-), dots (.), digits, underscores (_), and lowercase letters.

**Solution**

Use the explicit component name and ensure the component is registered. For mini-program conversion scenarios, the **skeleton** component supports direct tag usage, so the **is** attribute can be omitted.
