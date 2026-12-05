---
title: "What should I do if a performance dip occurs while obtaining the length of the string passed from ArkTS on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-1
fileName: faqs-ndk-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:47"
---
# What should I do if a performance dip occurs while obtaining the length of the string passed from ArkTS on the native side?

**Symptom**

The **NAPI_AUTO_LENGTH** macro can be used to calculate the length of the string passed from ArkTS. However, frequent use of NAPI_AUTO_LENGTH in the conversion of an ArkTS string into a C char[] array increases the memory overhead and affects the performance.

**Solution**

You can use the fifth parameter **napi_get_value_string_utf8()** to obtain the length of the string passed from ArkTS. The fifth parameter is a pointer to a variable of the size_t type. It holds the length of the string when the function is called successful. You can allocate a char array of a proper size based on this value.

The procedure is as follows:

1. Call **napi_get_value_string_utf8** to obtain the length of the string.
2. Allocate memory space for the char array based on the length obtained.
  When allocating the memory, increase the length by 1 to allow a terminator **\0** to be added to the end of the string.
3. Call **napi_get_value_string_utf8** again to obtain the content of the string.

Sample code:

```
static napi_value TestFunc(napi_env env, napi_callback_info info) 
{ 
    size_t argc = 1; 
    napi_value args[1] = {nullptr}; 
    napi_get_cb_info(env, info, &argc, args , nullptr, nullptr); 
     
    size_t len = 0; 
    napi_get_value_string_utf8(env, args[0], nullptr, 0, &len);    // Get string length to len 
    char* buf = new char[len+1];                                   // Allocate a char array of appropriate size
    napi_get_value_string_utf8(env, args[0], buf, len + 1, &len);  // get string 
    // ... 
}
```
