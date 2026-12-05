---
title: "In addition to pending exceptions, are there any other exceptions when napi_call_function is called?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-69
fileName: faqs-ndk-69
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:03"
---
# In addition to pending exceptions, are there any other exceptions when napi_call_function is called?

An exception may occur when a Node-API is called. For critical service processes, you need to add the processing logic to check the return value and determine whether an exception occurs. Sample code:

```
napi_status status = napi_create_object(env, &object); 
if (status != napi_ok) { 
    napi_throw_error(env, nullptr, "Error"); 
return; 
}
```
