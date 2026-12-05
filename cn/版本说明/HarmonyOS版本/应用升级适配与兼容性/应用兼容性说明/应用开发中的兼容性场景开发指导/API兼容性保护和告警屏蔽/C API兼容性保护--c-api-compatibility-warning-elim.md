---
title: "C API兼容性保护"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/c-api-compatibility-warning-elim
fileName: c-api-compatibility-warning-elim
lang: cn
section: "版本说明 > HarmonyOS版本 > 应用升级适配与兼容性 > 应用兼容性说明 > 应用开发中的兼容性场景开发指导 > API兼容性保护和告警屏蔽"
updated: "2026-11-30 09:44:42"
---
# C API兼容性保护

#### 通过dlopen加载动态库，调用dlsym接口查询的方式，判断API兼容性

示例如下：

```
void *handle = NULL; // 库的句柄
Location_ResultCode (*OH_Location_StartLocating_Test)(const Location_RequestConfig *); // 函数指针
OH_Location_StartLocating_Test = NULL;
handle = dlopen("liblocation_ndk.so", RTLD_LAZY);
if (handle != NULL) {
    OH_Location_StartLocating_Test =
        (Location_ResultCode(*)(const Location_RequestConfig *))dlsym(handle, "OH_Location_StartLocating");
    if (OH_Location_StartLocating_Test != NULL) {
        OH_LOG_INFO(LOG_APP, "OH_Location_StartLocating != NULL");
    } else {
        OH_LOG_INFO(LOG_APP, "OH_Location_StartLocating = NULL");
    }
} else {
    OH_LOG_INFO(LOG_APP, "handle = NULL");
}
```
