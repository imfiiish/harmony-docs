---
title: "Querying Key Aliases (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-list-aliases-ndk
fileName: huks-list-aliases-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Other Operations > Querying Key Aliases"
updated: "2026-12-02 11:53:32"
---
# Querying Key Aliases (C/C++)

This topic walks you through on how to query key aliases.

Lite wearables do not support query of key aliases.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libhuks_ndk.z.so)
```

#### How to Develop

1. Initialize the key property set to query the tags of key aliases. Only the tag [OH_HUKS_TAG_AUTH_STORAGE_LEVEL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_tag) is supported.
2. Call [OH_Huks_ListAliases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_listaliases) to query key aliases.

```
/* Query key aliases. */
#include "huks/native_huks_api.h"
#include "huks/native_huks_param.h"
#include "napi/native_api.h"

OH_Huks_Result InitParamSet(
   struct OH_Huks_ParamSet **paramSet,
   const struct OH_Huks_Param *params,
   uint32_t paramCount)
{
   OH_Huks_Result ret = OH_Huks_InitParamSet(paramSet);
   if (ret.errorCode != OH_HUKS_SUCCESS) {
       return ret;
   }
   ret = OH_Huks_AddParams(*paramSet, params, paramCount);
   if (ret.errorCode != OH_HUKS_SUCCESS) {
       OH_Huks_FreeParamSet(paramSet);
       return ret;
   }
   ret = OH_Huks_BuildParamSet(paramSet);
   if (ret.errorCode != OH_HUKS_SUCCESS) {
       OH_Huks_FreeParamSet(paramSet);
       return ret;
   }
   return ret;
}

struct OH_Huks_Param g_testQueryParam[] = {
   {
       .tag = OH_HUKS_TAG_AUTH_STORAGE_LEVEL,
       .uint32Param = OH_HUKS_AUTH_STORAGE_LEVEL_DE
   },
};

static napi_value ListAliases(napi_env env, napi_callback_info info)
{
   struct OH_Huks_ParamSet *testQueryParamSet = nullptr;
   struct OH_Huks_KeyAliasSet *outData = nullptr;
   struct OH_Huks_Result ohResult;
   do {
       /* 1. Initialize the key property set. */
       ohResult = InitParamSet(&testQueryParamSet, g_testQueryParam,
           sizeof(g_testQueryParam) / sizeof(OH_Huks_Param));
       if (ohResult.errorCode != OH_HUKS_SUCCESS) {
           break;
       }
       /* 2. Query key aliases. */
       ohResult = OH_Huks_ListAliases(testQueryParamSet, &outData);
   } while (0);

   OH_Huks_FreeParamSet(&testQueryParamSet);
   OH_Huks_FreeKeyAliasSet(outData);
   napi_value ret;
   napi_create_int32(env, ohResult.errorCode, &ret);
   return ret;
}
```
