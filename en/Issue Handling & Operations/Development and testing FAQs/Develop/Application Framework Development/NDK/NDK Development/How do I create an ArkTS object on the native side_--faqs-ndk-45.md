---
title: "How do I create an ArkTS object on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-45
fileName: faqs-ndk-45
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:00"
---
# How do I create an ArkTS object on the native side?

1. Use napi_create_object to create an object.
  ```
  // Create object arg_order in the native layer
  napi_value arg_object;
  napi_create_object(env, &arg_object);
  ```
2. Use napi_set_named_property to assign values to this object.
  ```
  napi_value testNum, testString;
  // Set the property testNum and assign a value of 123 to the arg_order object created above
  napi_create_int32(env, 123, &testNum);
  napi_set_named_property(env, arg_object, "testNum", testNum);
  // Set the property testString and assign 'Pure' to the arg_order object created above
  napi_create_string_utf8(env, "Pure", NAPI_AUTO_LENGTH, &testString);
  napi_set_named_property(env, arg_object, "testString", testString);
  ```
