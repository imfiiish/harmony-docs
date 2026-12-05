---
title: "How do I exchange map data between ArkTS and native?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-6
fileName: faqs-ndk-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:50"
---
# How do I exchange map data between ArkTS and native?

Currently, there is no API for converting **map** data between ArkTS and native. To implement interaction of **map** (2D array) data, you need to read data from **map** and pass the obtained data to the native side for reassembly.

Sample code:

Declare **HashMap** in ArkTS, obtain data, and pass the obtained data to the native side.

```
let hashmap: HashMap<string, number> = new HashMap()
hashmap.set("Abc", 123)
hashmap.set("Bcd", 234)
hashmap.set("Cde", 345)
for (let key of hashmap.keys()) {
  testNapi.mapDemo(key, hashmap.get(key))
  console.info(`key is ${key}, value is ${hashmap.get(key)}`)
}
```

Obtain data and reassemble the **map** data.

```
#define LOG_DOMAIN 0x3200 // Global domain macro, identifying the business domain
#define LOG_TAG "MY_TAG"  // Global tag macro, identifying module log tag 
#include "NativeMap.h"
#include "hilog/log.h"
#include <map>
#include <string>
std::map<std::string, int> testmap;
napi_value NativeMap::MapDemo(napi_env env, napi_callback_info info) {
    size_t requireArgc = 2;
    size_t argc = 2;
    napi_value args[2] = {nullptr};

    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    char str1[1024];
    size_t str1_len;
    napi_get_value_string_utf8(env, args[0], str1, 100, &str1_len);
    int num;
    napi_get_value_int32(env, args[1], &num);
    testmap.insert(std::make_pair(str1, num));
    for(auto e: testmap){
        OH_LOG_ERROR(LOG_APP, "key is: %{public}s, value is  %{public}d", (e.first).c_str(), e.second);
    }
    
    return nullptr;
}
```
