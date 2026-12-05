---
title: "Generating a Key (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-ndk
fileName: huks-key-generation-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Generation and Import > Key Generation"
updated: "2026-12-02 11:53:33"
---
# Generating a Key (C/C++)

This topic walks you through on how to randomly generate a key with the ECC algorithm. For details about the scenarios and supported algorithms, see [Supported Algorithms](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-overview#supported-algorithms).

Key aliases must not contain sensitive information, such as personal data.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libhuks_ndk.z.so)
```

#### How to Develop

1. Specify the key alias. For details about the naming rules, see [Key Generation Overview and Algorithm Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-overview).
2. Initialize the key property set. Construct **paramSet** using [OH_Huks_InitParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-param-h#oh_huks_initparamset), [OH_Huks_AddParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-param-h#oh_huks_addparams), and [OH_Huks_BuildParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-param-h#oh_huks_buildparamset).
  The key property set must contain the [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg), [OH_Huks_KeySize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keysize), and [OH_Huks_KeyPurpose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keypurpose) properties. Note that a key can have only one purpose, and the purpose specified during key generation must match the key purpose during usage. Otherwise, an exception occurs.
3. Call [OH_Huks_GenerateKeyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_generatekeyitem) and pass in the key alias and key property set to generate a key.

If the service uses the same key alias to call the HUKS API to generate a key again, HUKS will generate a new key and overwrite the historical key file.

```
/* Generate an ECC key. */
#include "huks/native_huks_api.h"
#include "huks/native_huks_param.h"
#include "napi/native_api.h"
#include <cstring>

OH_Huks_Result InitParamSet(struct OH_Huks_ParamSet **paramSet, const struct OH_Huks_Param *params,
                            uint32_t paramCount)
{
    OH_Huks_Result ret = OH_Huks_InitParamSet(paramSet);
    if (ret.errorCode != OH_HUKS_SUCCESS) {
        return ret;
    }
    ret = OH_Huks_AddParams(*paramSet, params, paramCount);
    if (ret.errorCode != OH_HUKS_SUCCESS) {
        return ret;
    }
    ret = OH_Huks_BuildParamSet(paramSet);
    if (ret.errorCode != OH_HUKS_SUCCESS) {
        return ret;
    }
    return ret;
}

struct OH_Huks_Param g_testGenerateKeyParam[] = {{.tag = OH_HUKS_TAG_ALGORITHM, .uint32Param = OH_HUKS_ALG_ECC},
                                                 {.tag = OH_HUKS_TAG_PURPOSE, .uint32Param = OH_HUKS_KEY_PURPOSE_AGREE},
                                                 {.tag = OH_HUKS_TAG_KEY_SIZE, .uint32Param = OH_HUKS_ECC_KEY_SIZE_256},
                                                 {.tag = OH_HUKS_TAG_DIGEST, .uint32Param = OH_HUKS_DIGEST_NONE}};

static napi_value GenerateKey(napi_env env, napi_callback_info info)
{
    /* 1. Set the key alias. */
    const char *alias = "test_generate";
    struct OH_Huks_Blob aliasBlob = {.size = (uint32_t)strlen(alias), .data = (uint8_t *)alias};
    struct OH_Huks_ParamSet *testGenerateKeyParamSet = nullptr;
    struct OH_Huks_Result ohResult;
    do {
        /* 2. Initialize the key property set. */
        ohResult = InitParamSet(&testGenerateKeyParamSet, g_testGenerateKeyParam,
                                sizeof(g_testGenerateKeyParam) / sizeof(OH_Huks_Param));
        if (ohResult.errorCode != OH_HUKS_SUCCESS) {
            break;
        }
        /* 3. Generate a key. */
        ohResult = OH_Huks_GenerateKeyItem(&aliasBlob, testGenerateKeyParamSet, nullptr);
    } while (0);
    OH_Huks_FreeParamSet(&testGenerateKeyParamSet);
    napi_value ret;
    napi_create_int32(env, ohResult.errorCode, &ret);
    return ret;
}
```
