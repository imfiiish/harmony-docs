---
title: "What should I do when a crash occurs after I convert a JSON string obtained from rawfile into an object and call the instance method?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-1
fileName: faqs-arkts-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:47"
---
# What should I do when a crash occurs after I convert a JSON string obtained from rawfile into an object and call the instance method?

**Symptom**

"jscrash happened in xxxxxxxxx" is displayed, and the crash log contains "Error message: Unexpected Object in JSON".

**Possible Causes**

The prototype of the object obtained by parsing a JSON string is object. The prototype chain does not contain the instance method. Therefore, the object cannot be called.

**Solution**

To solve this problem, use either of the following methods:

1. Add the prototype to the parsed object, that is, convert the object into an instance.
  The **JSON.parse** method converts functions into strings, which cannot be called. Otherwise, an error occurs and the application may crash. Generally, you can call **eval** to convert these strings back to functions. However, this method is not viable in ArkTS. In this case, you can use the **plainToClass** method of class-transformer.
2. Change the instance method to a static method and call it through the class name.
