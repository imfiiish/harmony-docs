---
title: "如何在Native侧构建一个ArkTS对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-45
fileName: faqs-ndk-45
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:34"
---
# 如何在Native侧构建一个ArkTS对象

1. 调用接口napi_create_object创建对象。
  ```
  // Create object arg_order in the native layer
  napi_value arg_object;
  napi_create_object(env, &arg_object);
  ```
2. 调用接口napi_set_named_property给对象属性赋值。
  ```
  napi_value testNum, testString;
  // Set the property testNum and assign a value of 123 to the arg_order object created above
  napi_create_int32(env, 123, &testNum);
  napi_set_named_property(env, arg_object, "testNum", testNum);
  // Set the property testString and assign 'Pure' to the arg_order object created above
  napi_create_string_utf8(env, "Pure", NAPI_AUTO_LENGTH, &testString);
  napi_set_named_property(env, arg_object, "testString", testString);
  ```
