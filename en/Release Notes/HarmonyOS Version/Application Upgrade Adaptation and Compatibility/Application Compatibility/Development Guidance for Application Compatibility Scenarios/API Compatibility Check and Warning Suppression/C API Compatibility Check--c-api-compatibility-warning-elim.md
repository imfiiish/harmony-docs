---
title: "C API Compatibility Check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/c-api-compatibility-warning-elim
fileName: c-api-compatibility-warning-elim
lang: en
section: "Release Notes > HarmonyOS Version > Application Upgrade Adaptation and Compatibility > Application Compatibility > Development Guidance for Application Compatibility Scenarios > API Compatibility Check and Warning Suppression"
updated: "2026-09-14 03:12:16"
---
# C API Compatibility Check

#### Loading Dynamic Library Through dlopen and Checking API Compatibility Through dlsym

The sample code is as follows:

```
void *handle = NULL; // Library handle
Location_ResultCode (*OH_Location_StartLocating_Test)(const Location_RequestConfig *); // Function pointer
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
