---
title: "Exporting and Importing a Key in Ciphertext (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-wrap-key-ndk
fileName: huks-wrap-key-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Other Operations > Exporting and Importing a Key in Ciphertext"
updated: "2026-12-02 11:53:33"
---
# Exporting and Importing a Key in Ciphertext (C/C++)

Since API version 20, keys can be exported and imported in ciphertext.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libhuks_ndk.z.so)
```

#### How to Develop

1. Initialize the key property set and set [OH_HUKS_TAG_IS_ALLOWED_WRAP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_tag) to allow the key to be exported.
2. Call [OH_Huks_GenerateKeyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_generatekeyitem) to generate a key. For details, see [Key Generation Overview and Algorithm Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-overview).
3. Call [OH_Huks_WrapKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_wrapkey) to export a key in ciphertext.
4. Call [OH_Huks_UnwrapKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_unwrapkey) to import a key in ciphertext.

#### Development Cases

```
#include "huks/native_huks_api.h"
#include "huks/native_huks_param.h"
#include "napi/native_api.h"
#include <string.h>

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

struct OH_Huks_Param g_testGenerateKeyParam[] = {
    {
        .tag = OH_HUKS_TAG_ALGORITHM,
        .uint32Param = OH_HUKS_ALG_ECC
    }, {
        .tag = OH_HUKS_TAG_PURPOSE,
        .uint32Param = OH_HUKS_KEY_PURPOSE_AGREE
    }, {
        .tag = OH_HUKS_TAG_KEY_SIZE,
        .uint32Param = OH_HUKS_ECC_KEY_SIZE_256
    }, {
        .tag = OH_HUKS_TAG_DIGEST,
        .uint32Param = OH_HUKS_DIGEST_NONE
    }, {
        .tag = OH_HUKS_TAG_IS_ALLOWED_WRAP,
        .boolParam = true
    }
};

struct OH_Huks_Param g_wrapKeyParam[] = {
    {
        .tag = OH_HUKS_TAG_KEY_WRAP_TYPE,
        .uint32Param = OH_HUKS_KEY_WRAP_TYPE_HUK_BASED
    }
};

static napi_value GenerateKey(napi_env env, napi_callback_info info)
{
    /* 1. Set the key alias.*/
    const char *alias = "test_generate";
    struct OH_Huks_Blob aliasBlob = { .size = (uint32_t)strlen(alias), .data = (uint8_t *)alias };
    struct OH_Huks_ParamSet *testGenerateKeyParamSet = nullptr;
    struct OH_Huks_ParamSet *wrapKeyParamSet = nullptr;
    struct OH_Huks_Result ohResult;
    do {
        /* 2. Initialize the key property set.*/
        ohResult = InitParamSet(&testGenerateKeyParamSet, g_testGenerateKeyParam,
            sizeof(g_testGenerateKeyParam) / sizeof(OH_Huks_Param));
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
        
        /* 3. Generate a key.*/
        ohResult = OH_Huks_GenerateKeyItem(&aliasBlob, testGenerateKeyParamSet, nullptr);
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
        
        /* 4. Initialize the key property set for exporting and importing the key in ciphertext.*/
        ohResult = InitParamSet(&wrapKeyParamSet, g_wrapKeyParam,
            sizeof(g_wrapKeyParam) / sizeof(OH_Huks_Param));
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
        
        /* 5. Export the key in ciphertext.*/
        uint8_t WrappedData[2048] = {0};
        struct OH_Huks_Blob wrappedKey = {2048, WrappedData};
        ohResult = OH_Huks_WrapKey(&aliasBlob, wrapKeyParamSet, &wrappedKey);
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
        
        /* 6. Import the key in ciphertext.*/
        ohResult = OH_Huks_UnwrapKey(&aliasBlob, wrapKeyParamSet, &wrappedKey);
    } while (0);
    OH_Huks_FreeParamSet(&testGenerateKeyParamSet);
    OH_Huks_FreeParamSet(&wrapKeyParamSet);
    napi_value ret;
    napi_create_int32(env, ohResult.errorCode, &ret);
    return ret;
}
```
