---
title: "ohresmgr.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h
fileName: capi-ohresmgr-h
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Header Files"
updated: "2026-12-02 11:56:21"
---
# ohresmgr.h

#### Overview

Provides the capability of obtaining resources at the native layer of resource management.

**File to include**: <resourcemanager/ohresmgr.h>

**Library**: libohresmgr.so

**System capability**: SystemCapability.Global.ResourceManager

**Since**: 12

**Related module**: [resourcemanager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager)

#### Summary

#### Callback

| Name | Description |
| --- | --- |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64(const NativeResourceManager *mgr, uint32_t resId, char **resultValue, uint64_t *resultLen, uint32_t density = 0)](#oh_resourcemanager_getmediabase64) | Obtains the Base64-encoded string of the corresponding media resource by specifying the resource ID and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64Data(const NativeResourceManager *mgr, uint32_t resId, char **resultValue, uint64_t *resultLen, uint32_t density)](#oh_resourcemanager_getmediabase64data) | Obtains the Base64-encoded string of the corresponding media resource by specifying the resource ID and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64ByName(const NativeResourceManager *mgr, const char *resName, char **resultValue, uint64_t *resultLen, uint32_t density = 0)](#oh_resourcemanager_getmediabase64byname) | Obtains the Base64-encoded string of the corresponding media resource by specifying the resource name and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64DataByName(const NativeResourceManager *mgr, const char *resName, char **resultValue, uint64_t *resultLen, uint32_t density)](#oh_resourcemanager_getmediabase64databyname) | Obtains the Base64-encoded string of the corresponding media resource by specifying the resource name and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMedia(const NativeResourceManager *mgr, uint32_t resId, uint8_t **resultValue, uint64_t *resultLen, uint32_t density = 0)](#oh_resourcemanager_getmedia) | Obtains the binary data of the corresponding media resource by specifying the resource ID and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaData(const NativeResourceManager *mgr, uint32_t resId, uint8_t **resultValue, uint64_t *resultLen, uint32_t density)](#oh_resourcemanager_getmediadata) | Obtains the binary data of the corresponding media resource by specifying the resource ID and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaByName(const NativeResourceManager *mgr, const char *resName, uint8_t **resultValue, uint64_t *resultLen, uint32_t density = 0)](#oh_resourcemanager_getmediabyname) | Obtains the binary data of the corresponding media resource by specifying the resource name and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetMediaDataByName(const NativeResourceManager *mgr, const char *resName, uint8_t **resultValue, uint64_t *resultLen, uint32_t density)](#oh_resourcemanager_getmediadatabyname) | Obtains the binary data of the corresponding media resource by specifying the resource name and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptor(const NativeResourceManager *mgr, uint32_t resId, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density = 0, uint32_t type = 0)](#oh_resourcemanager_getdrawabledescriptor) | Obtains the DrawableDescriptor object corresponding to the icon resource by specifying the resource ID, screen density, and icon type. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptorData(const NativeResourceManager *mgr, uint32_t resId, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density, uint32_t type)](#oh_resourcemanager_getdrawabledescriptordata) | Obtains the DrawableDescriptor object corresponding to the icon resource by specifying the resource ID, screen density, and icon type. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptorByName(const NativeResourceManager *mgr, const char *resName, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density = 0, uint32_t type = 0)](#oh_resourcemanager_getdrawabledescriptorbyname) | Obtains the DrawableDescriptor object corresponding to the icon resource by specifying the resource name, screen density, and icon type. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptorDataByName(const NativeResourceManager *mgr, const char *resName, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density, uint32_t type)](#oh_resourcemanager_getdrawabledescriptordatabyname) | Obtains the DrawableDescriptor object corresponding to the icon resource by specifying the resource name and screen density. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetSymbol(const NativeResourceManager *mgr, uint32_t resId, uint32_t *resultValue)](#oh_resourcemanager_getsymbol) | Obtains the Unicode encoding of the Symbol icon corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetSymbolByName(const NativeResourceManager *mgr, const char *resName, uint32_t *resultValue)](#oh_resourcemanager_getsymbolbyname) | Obtains the Unicode encoding of the Symbol icon corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetLocales(const NativeResourceManager *mgr, char ***resultValue, uint32_t *resultLen, bool includeSystem = false)](#oh_resourcemanager_getlocales) | Obtains the list of languages supported by the application. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetLocalesData(const NativeResourceManager *mgr, char ***resultValue, uint32_t *resultLen, bool includeSystem)](#oh_resourcemanager_getlocalesdata) | Obtains the list of languages supported by the application. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetConfiguration(const NativeResourceManager *mgr, ResourceManager_Configuration *configuration)](#oh_resourcemanager_getconfiguration) | Obtains the configuration information of the device, such as screen orientation, language region, device type, screen density, and color mode. (Deprecated since API 20) |
| [ResourceManager_ErrorCode OH_ResourceManager_GetResourceConfiguration(const NativeResourceManager *mgr, ResourceManager_Configuration *configuration)](#oh_resourcemanager_getresourceconfiguration) | Obtains the configuration information of the device, such as screen orientation, language region, device type, screen density, and color mode. |
| [ResourceManager_ErrorCode OH_ResourceManager_ReleaseConfiguration(ResourceManager_Configuration *configuration)](#oh_resourcemanager_releaseconfiguration) | Releases the memory allocated by [OH_ResourceManager_GetConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getconfiguration) or [OH_ResourceManager_GetResourceConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getresourceconfiguration). |
| [ResourceManager_ErrorCode OH_ResourceManager_GetString(const NativeResourceManager *mgr, uint32_t resId, char **resultValue, ...)](#oh_resourcemanager_getstring) | Obtains the plain string or format string corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetStringByName(const NativeResourceManager *mgr, const char *resName, char **resultValue, ...)](#oh_resourcemanager_getstringbyname) | Obtains the plain string or format string corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetStringArray(const NativeResourceManager *mgr, uint32_t resId, char ***resultValue, uint32_t *resultLen)](#oh_resourcemanager_getstringarray) | Obtains the string array corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetStringArrayByName(const NativeResourceManager *mgr, const char *resName, char ***resultValue, uint32_t *resultLen)](#oh_resourcemanager_getstringarraybyname) | Obtains the string array corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_ReleaseStringArray(char ***resValue, uint32_t len)](#oh_resourcemanager_releasestringarray) | Releases the memory of the string array. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetPluralString(const NativeResourceManager *mgr, uint32_t resId, uint32_t num, char **resultValue)](#oh_resourcemanager_getpluralstring) | Obtains the plural string corresponding to the specified resource ID. In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html). In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types. (Deprecated since API 16) |
| [ResourceManager_ErrorCode OH_ResourceManager_GetPluralStringByName(const NativeResourceManager *mgr, const char *resName, uint32_t num, char **resultValue)](#oh_resourcemanager_getpluralstringbyname) | Obtains the plural string corresponding to the specified resource name. In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html). In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types. (Deprecated since API 16) |
| [ResourceManager_ErrorCode OH_ResourceManager_GetIntPluralString(const NativeResourceManager *mgr, uint32_t resId, uint32_t num, char **resultValue, ...)](#oh_resourcemanager_getintpluralstring) | Obtains the corresponding plural string and formats it by specifying the resource ID, integer quantity value, and variable arguments. In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html). In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetIntPluralStringByName(const NativeResourceManager *mgr, const char *resName, uint32_t num, char **resultValue, ...)](#oh_resourcemanager_getintpluralstringbyname) | Obtains the corresponding plural string and formats it by specifying the resource name, integer quantity value, and variable arguments. In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html). In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetDoublePluralString(const NativeResourceManager *mgr, uint32_t resId, double num, char **resultValue, ...)](#oh_resourcemanager_getdoublepluralstring) | Obtains the corresponding plural string and formats it by specifying the resource ID, floating-point number quantity value, and variable arguments. In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html). In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetDoublePluralStringByName(const NativeResourceManager *mgr, const char *resName, double num, char **resultValue, ...)](#oh_resourcemanager_getdoublepluralstringbyname) | Obtains the corresponding plural string and formats it by specifying the resource name, floating-point number quantity value, and variable arguments. In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html). In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetColor(const NativeResourceManager *mgr, uint32_t resId, uint32_t *resultValue)](#oh_resourcemanager_getcolor) | Obtains the color resource value corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetColorByName(const NativeResourceManager *mgr, const char *resName, uint32_t *resultValue)](#oh_resourcemanager_getcolorbyname) | Obtains the color resource value corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetInt(const NativeResourceManager *mgr, uint32_t resId, int *resultValue)](#oh_resourcemanager_getint) | Obtains the integer resource value corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetIntByName(const NativeResourceManager *mgr, const char *resName, int *resultValue)](#oh_resourcemanager_getintbyname) | Obtains the integer resource value corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetFloat(const NativeResourceManager *mgr, uint32_t resId, float *resultValue)](#oh_resourcemanager_getfloat) | Obtains the floating-point resource value corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetFloatByName(const NativeResourceManager *mgr, const char *resName, float *resultValue)](#oh_resourcemanager_getfloatbyname) | Obtains the floating-point resource value corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetBool(const NativeResourceManager *mgr, uint32_t resId, bool *resultValue)](#oh_resourcemanager_getbool) | Obtains the boolean resource value corresponding to the specified resource ID. |
| [ResourceManager_ErrorCode OH_ResourceManager_GetBoolByName(const NativeResourceManager *mgr, const char *resName, bool *resultValue)](#oh_resourcemanager_getboolbyname) | Obtains the boolean resource value corresponding to the specified resource name. |
| [ResourceManager_ErrorCode OH_ResourceManager_AddResource(const NativeResourceManager *mgr, const char *path)](#oh_resourcemanager_addresource) | Dynamically loads overlay resources at application runtime to implement theme switching or resource overriding. |
| [ResourceManager_ErrorCode OH_ResourceManager_RemoveResource(const NativeResourceManager *mgr, const char *path)](#oh_resourcemanager_removeresource) | Removes the specified overlay resources at application runtime and restores the resources before being overridden. |

#### Function Description

#### OH_ResourceManager_GetMediaBase64()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64(const NativeResourceManager *mgr, uint32_t resId, char **resultValue, uint64_t *resultLen, uint32_t density = 0)
```

**Description**

Gets the Base64-encoded string of the corresponding media resource by specifying the resource ID and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| char **resultValue | Output parameter. Pointer to the Base64-encoded string, which is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the Base64 string, in bytes. |
| density | Input parameter, optional. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_devicetype). The default value is 0, which indicates the current system screen density. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetMediaBase64Data()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64Data(const NativeResourceManager *mgr, uint32_t resId, char **resultValue, uint64_t *resultLen, uint32_t density)
```

**Description**

Gets the Base64-encoded string of the corresponding media resource by specifying the resource ID and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| char **resultValue | Output parameter. Pointer to the Base64-encoded string, which is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the Base64 string, in bytes. |
| uint32_t density | Input parameter. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_devicetype). The value 0 indicates the current system screen density. If no specific density is required, set this parameter to 0. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetMediaBase64ByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64ByName(const NativeResourceManager *mgr, const char *resName, char **resultValue, uint64_t *resultLen, uint32_t density = 0)
```

**Description**

Gets the Base64-encoded string of the corresponding media resource by specifying the resource name and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| char **resultValue | Output parameter. Pointer to the Base64-encoded string, allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the Base64 string, in bytes. |
| density | Input parameter, optional. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The default value is **0**, which indicates the current system screen density. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetMediaBase64DataByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaBase64DataByName(const NativeResourceManager *mgr, const char *resName, char **resultValue, uint64_t *resultLen, uint32_t density)
```

**Description**

Gets the Base64-encoded string of the corresponding media resource by specifying the resource name and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| char **resultValue | Output parameter. Pointer to the Base64-encoded string, which is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the Base64 string, in bytes. |
| uint32_t density | Input parameter. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_devicetype). The value 0 indicates that the current system screen density is used. If a specific density is not required, set this parameter to 0. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification failed. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_OUT_OF_MEMORY if the memory is insufficient. |

#### OH_ResourceManager_GetMedia()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMedia(const NativeResourceManager *mgr, uint32_t resId, uint8_t **resultValue, uint64_t *resultLen, uint32_t density = 0)
```

**Description**

Gets the binary data of the corresponding media resource by specifying the resource ID and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| uint8_t **resultValue | Output parameter. Pointer to the media data. The memory is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the returned data, in bytes. |
| density | Input parameter, optional. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The default value is 0, which indicates the current system screen density. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. Incorrect parameter type; 2. Parameter verification failed. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. Returns ERROR_CODE_OUT_OF_MEMORY if the memory is exhausted. |

#### OH_ResourceManager_GetMediaData()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaData(const NativeResourceManager *mgr, uint32_t resId, uint8_t **resultValue, uint64_t *resultLen, uint32_t density)
```

**Description**

Gets the binary data of the corresponding media resource by specifying the resource ID and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| uint8_t **resultValue | Output parameter. Pointer to the returned media data. The memory is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the returned data, in bytes. |
| uint32_t density | Input parameter. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The value 0 indicates the current system screen density. If no specific density is required, set this parameter to 0. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter validation fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. Returns ERROR_CODE_OUT_OF_MEMORY if the memory is insufficient. |

#### OH_ResourceManager_GetMediaByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaByName(const NativeResourceManager *mgr, const char *resName, uint8_t **resultValue, uint64_t *resultLen, uint32_t density = 0)
```

**Description**

Gets the binary data of the corresponding media resource by specifying the resource name and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| uint8_t **resultValue | Output parameter. Pointer to the returned media data. The memory is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the returned data, in bytes. |
| density | Input parameter, optional. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The default value is 0, which indicates the current system screen density. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. incorrect parameter type; 2. parameter verification failed. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetMediaDataByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetMediaDataByName(const NativeResourceManager *mgr, const char *resName, uint8_t **resultValue, uint64_t *resultLen, uint32_t density)
```

**Description**

Gets the binary data of the corresponding media resource by specifying the resource name and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| uint8_t **resultValue | Output parameter. Pointer to the returned media data. The memory is allocated by malloc() and must be released by free() after use. |
| uint64_t *resultLen | Output parameter. Length of the returned data, in bytes. |
| uint32_t density | Input parameter. Screen density. For the value range, see [ScreenDensity](capi-resmgr-common-h.md#screendensity. The value **0** indicates the current system screen density. If no specific density is required, set this parameter to 0. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetDrawableDescriptor()

```
ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptor(const NativeResourceManager *mgr, uint32_t resId, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density = 0, uint32_t type = 0)
```

**Description**

Gets the DrawableDescriptor object corresponding to the icon resource by specifying the resource ID, screen density, and icon type.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor) **drawableDescriptor | Output parameter. Pointer to the DrawableDescriptor object. |
| density | Input parameter, optional. Screen density. For the value range, see[ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The default value is 0, which indicates the current system screen density. |
| type | Input parameter, optional. Icon type. The default value is 0. 0: application icon. 1: application theme icon. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. |

#### OH_ResourceManager_GetDrawableDescriptorData()

```
ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptorData(const NativeResourceManager *mgr, uint32_t resId, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density, uint32_t type)
```

**Description**

Gets the DrawableDescriptor object corresponding to the icon resource by specifying the resource ID, screen density, and icon type.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor) **drawableDescriptor | Output parameter. Pointer to the DrawableDescriptor object. |
| uint32_t density | Input parameter. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The value 0 indicates the current system screen density. If no specific density is required, set this parameter to 0. |
| uint32_t type | Input parameter. Icon type. If no specific icon type is required, set this parameter to 0. 0: the application's own icon. 1: the application's theme icon. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. Incorrect parameter type; 2. Parameter verification failed. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. |

#### OH_ResourceManager_GetDrawableDescriptorByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptorByName(const NativeResourceManager *mgr, const char *resName, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density = 0, uint32_t type = 0)
```

**Description**

Gets the DrawableDescriptor object corresponding to the icon resource by specifying the resource name, screen density, and icon type.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor) **drawableDescriptor | Output parameter. Pointer to the DrawableDescriptor object. |
| density | Input parameter, optional. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The default value is 0, which indicates the current system screen density. |
| type | Input parameter, optional. Icon type. The default value is 0. 0: application icon. 1: application theme icon. 2: application dynamic icon. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. Incorrect parameter type; 2. Parameter verification failed. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. |

#### OH_ResourceManager_GetDrawableDescriptorDataByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetDrawableDescriptorDataByName(const NativeResourceManager *mgr, const char *resName, ArkUI_DrawableDescriptor **drawableDescriptor, uint32_t density, uint32_t type)
```

**Description**

Gets the DrawableDescriptor object of the corresponding icon resource by specifying the resource name and screen density.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor) **drawableDescriptor | Output parameter. Pointer to the DrawableDescriptor object. |
| uint32_t density | Input parameter. Screen density. For the value range, see [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity). The value 0 indicates the current system screen density. If no specific density is required, set this parameter to 0. |
| uint32_t type | Input parameter. Icon type. If no specific icon type is required, set this parameter to 0. 0: application icon. 1: theme icon. 2: dynamic icon. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. |

#### OH_ResourceManager_GetSymbol()

```
ResourceManager_ErrorCode OH_ResourceManager_GetSymbol(const NativeResourceManager *mgr, uint32_t resId, uint32_t *resultValue)
```

**Description**

Gets the Unicode encoding of the Symbol icon corresponding to the specified resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| uint32_t *resultValue | Output parameter. Returns the Unicode encoding of the Symbol icon. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetSymbolByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetSymbolByName(const NativeResourceManager *mgr, const char *resName, uint32_t *resultValue)
```

**Description**

Gets the Unicode encoding of the Symbol icon corresponding to the specified resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| uint32_t *resultValue | Output parameter. Unicode encoding of the returned Symbol icon. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetLocales()

```
ResourceManager_ErrorCode OH_ResourceManager_GetLocales(const NativeResourceManager *mgr, char ***resultValue, uint32_t *resultLen, bool includeSystem = false)
```

**Description**

Gets the list of languages supported by the application.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| char ***resultValue | Output parameter. Pointer to the array of language lists. The memory is allocated by this function and must be released through [OH_ResourceManager_ReleaseStringArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_releasestringarray) after use. |
| uint32_t *resultLen | Output parameter. Pointer to the length of the language list. |
| includeSystem | Input parameter, optional. Whether to include system resources. The value true means to include system resources, and false means not to include system resources. The default value is false. When the system resource manager object is used to obtain the language list, the system resource language list is always returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetLocalesData()

```
ResourceManager_ErrorCode OH_ResourceManager_GetLocalesData(const NativeResourceManager *mgr, char ***resultValue, uint32_t *resultLen, bool includeSystem)
```

**Description**

Gets the list of languages supported by the application.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| char ***resultValue | Output parameter. Returns a pointer to the array of the language list. The memory is allocated by this function and must be released through [OH_ResourceManager_ReleaseStringArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_releasestringarray) after use. |
| uint32_t *resultLen | Output parameter. Returns the length of the language list. |
| bool includeSystem | Input parameter. Whether to include system resources. The value true indicates that system resources are included, and false indicates that they are not included. When the system resource manager object is used to obtain the language list, the system resource language list is always returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. Incorrect parameter type; 2. Parameter verification failed. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetConfiguration()

```
ResourceManager_ErrorCode OH_ResourceManager_GetConfiguration(const NativeResourceManager *mgr, ResourceManager_Configuration *configuration)
```

**Description**

Gets the device configuration information, including screen orientation, language region, device type, screen density, and color mode.

**Since**: 12

**Deprecated from**: 20

**Replacement API:** [OH_ResourceManager_GetResourceConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getresourceconfiguration)

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| [ResourceManager_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager-resourcemanager-configuration) *configuration | Output parameter. Returns the device configuration information, where screenDensity is the device screen density (dpi) divided by 160 and rounded down. The locale string in configuration is allocated by this function. After use, release locale through [OH_ResourceManager_ReleaseConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_releaseconfiguration). If the configuration pointer is allocated by malloc(), release it through free() after use. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_SYSTEM_RES_MANAGER_GET_FAILED if accessing system resources fails. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetResourceConfiguration()

```
ResourceManager_ErrorCode OH_ResourceManager_GetResourceConfiguration(const NativeResourceManager *mgr, ResourceManager_Configuration *configuration)
```

**Description**

Gets the device configuration information, including screen orientation, language region, device type, screen density, and color mode.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| [ResourceManager_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager-resourcemanager-configuration) *configuration | Output parameter. Returns the device configuration information, where the value of screenDensity is the device screen density (dpi). The locale string in configuration is allocated by this function. After use, release locale through [OH_ResourceManager_ReleaseConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_releaseconfiguration). If the configuration pointer is allocated by malloc(), it must be released by free() after use. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_SYSTEM_RES_MANAGER_GET_FAILED if accessing system resources fails. Returns ERROR_CODE_OUT_OF_MEMORY if the memory is insufficient. |

#### OH_ResourceManager_ReleaseConfiguration()

```
ResourceManager_ErrorCode OH_ResourceManager_ReleaseConfiguration(ResourceManager_Configuration *configuration)
```

**Description**

Releases the memory allocated by [OH_ResourceManager_GetConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getconfiguration) or [OH_ResourceManager_GetResourceConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getresourceconfiguration).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ResourceManager_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager-resourcemanager-configuration) *configuration | Input parameter. Pointer to the [ResourceManager_Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager-resourcemanager-configuration) object whose memory needs to be released. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification failed. |

#### OH_ResourceManager_GetString()

```
ResourceManager_ErrorCode OH_ResourceManager_GetString(const NativeResourceManager *mgr, uint32_t resId, char **resultValue, ...)
```

**Description**

Gets the corresponding plain string or format string by specifying the resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| char **resultValue | Output parameter. Returns a string pointer. The memory is allocated by malloc() and must be released by free() after use. |
| ... | Input parameter, optional. Indicates a variable argument list used to format the string. It supports three types: const char*, int, and float. When obtaining a plain string, this parameter is not required. When obtaining a format string, it is mandatory. The variable arguments of the corresponding types must be passed in sequence according to the placeholders in the string, and the number and types of arguments must be consistent with the placeholders in the string. For example, if the string contains three placeholders %d, %s, and %f, the call is OH_ResourceManager_GetString(mgr, resId, resultValue, 10, "format", 10.10). |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetStringByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetStringByName(const NativeResourceManager *mgr, const char *resName, char **resultValue, ...)
```

**Description**

Gets the corresponding plain string or format string by specifying the resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| char **resultValue | Output parameter. Pointer to the returned string, which is allocated by malloc() and must be released by free() after use. |
| ... | Input parameter, optional. Indicates a variable argument list used to format the string, supporting three types: const char*, int, and float. When obtaining a plain string, this parameter is not required. When obtaining a format string, it is mandatory, and variable arguments of the corresponding types must be passed in sequence according to the placeholders in the string. The number and types of arguments must be consistent with the placeholders in the string. For example, if the string contains three placeholders %d, %s, and %f, the call is OH_ResourceManager_GetStringByName(mgr, resName, resultValue, 10, "format", 10.10). |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has circular references. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetStringArray()

```
ResourceManager_ErrorCode OH_ResourceManager_GetStringArray(const NativeResourceManager *mgr, uint32_t resId, char ***resultValue, uint32_t *resultLen)
```

**Description**

Gets the corresponding string array by specifying the resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| char ***resultValue | Output parameter. Pointer to the string array returned. The memory is allocated by this function and must be released through [OH_ResourceManager_ReleaseStringArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_releasestringarray) after use. |
| uint32_t *resultLen | Output parameter. Length of the string array returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetStringArrayByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetStringArrayByName(const NativeResourceManager *mgr, const char *resName, char ***resultValue, uint32_t *resultLen)
```

**Description**

Gets the corresponding string array by specifying the resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| char ***resultValue | Output parameter. Pointer to the returned string array. The memory is allocated by this function and must be released through [OH_ResourceManager_ReleaseStringArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_releasestringarray) after use. |
| uint32_t *resultLen | Output parameter. Length of the returned string array. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if the memory overflows. |

#### OH_ResourceManager_ReleaseStringArray()

```
ResourceManager_ErrorCode OH_ResourceManager_ReleaseStringArray(char ***resValue, uint32_t len)
```

**Description**

Releases the memory of the string array.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| char ***resValue | Input parameter. Pointer to the string array to be released. |
| uint32_t len | Input parameter. Length of the string array. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. |

#### OH_ResourceManager_GetPluralString()

```
ResourceManager_ErrorCode OH_ResourceManager_GetPluralString(const NativeResourceManager *mgr, uint32_t resId, uint32_t num, char **resultValue)
```

**Description**

Gets the corresponding plural numeric string by specifying the resource ID.

In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language singular and plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html).

In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types.

**Since**: 12

**Deprecated version**: 16

**Substitute**: [OH_ResourceManager_GetIntPluralString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getintpluralstring)

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| uint32_t num | Input parameter. Quantity value, used to get the corresponding plural string based on the plural rules of the current language. |
| char **resultValue | Output parameter. Pointer to the returned string. The memory is allocated by malloc() and must be released by free() after use. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetPluralStringByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetPluralStringByName(const NativeResourceManager *mgr, const char *resName, uint32_t num, char **resultValue)
```

**Description**

Gets the corresponding plural numeric string by specifying the resource name.

In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language singular and plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html).

In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types.

**Since**: 12

**Deprecated version**: 16

**Substitute**: [OH_ResourceManager_GetIntPluralStringByName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohresmgr-h#oh_resourcemanager_getintpluralstringbyname)

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| uint32_t num | Input parameter. Quantity value, used to obtain the corresponding plural string based on the plural rules of the current language. |
| char **resultValue | Output parameter. Returns a string pointer. The memory is allocated by malloc() and must be released by free() after use. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetIntPluralString()

```
ResourceManager_ErrorCode OH_ResourceManager_GetIntPluralString(const NativeResourceManager *mgr, uint32_t resId, uint32_t num, char **resultValue, ...)
```

**Description**

Gets the corresponding plural string and format it by specifying the resource ID, an integer quantity value, and variable parameters.

In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language singular and plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html).

In English, German and other languages, plural types include cardinal (such as 1, 2, 3) and ordinal (such as 1st, 2nd, 3rd). This function only supports cardinal numeral types.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| uint32_t num | Input parameter. Quantity value (integer), used to get the corresponding plural string based on the plural rules of the current language. |
| char **resultValue | Output parameter. Pointer to the returned string. The memory is allocated by malloc() and must be released by free() after use. |
| ... | Input parameter, optional. Variable argument list used to format the string, supporting three types: const char*, int, and float. When obtaining a formatted string, pass the variable arguments of the corresponding types in the order of the placeholders in the string. The number and types of the arguments must be consistent with the placeholders in the string. For example, if the string contains three placeholders %d, %s, and %f, call OH_ResourceManager_GetIntPluralString(mgr, resId, 10, resultValue, 10, "format", 10.10). |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. incorrect parameter type; 2. parameter validation failure. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetIntPluralStringByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetIntPluralStringByName(const NativeResourceManager *mgr, const char *resName, uint32_t num, char **resultValue, ...)
```

**Description**

Gets the corresponding plural string and formats it by specifying the resource name, integer quantity value, and variable parameters.

In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html).

In English, German, and other languages, plural types include cardinal (for example, 1, 2, 3) and ordinal (for example, 1st, 2nd, 3rd). This function only supports cardinal numeral types.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| uint32_t num | Input parameter. Integer quantity used to get the corresponding plural string based on the plural rules of the current language. |
| char **resultValue | Output parameter. Pointer to the returned string. The memory is allocated by malloc() and must be released by free() after use. |
| ... | Input parameter, optional. Indicates a variable argument list used to format the string, supporting three types: const char*, int, and float. When obtaining a formatted string, pass the variable arguments of the corresponding types in the order of the placeholders in the string. The number and types of the arguments must be consistent with the placeholders in the string. For example, if the string contains three placeholders %d, %s, and %f, call OH_ResourceManager_GetIntPluralStringByName(mgr, resName, 10, resultValue, 10, "format", 10.10). |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has circular references. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetDoublePluralString()

```
ResourceManager_ErrorCode OH_ResourceManager_GetDoublePluralString(const NativeResourceManager *mgr, uint32_t resId, double num, char **resultValue, ...)
```

**Description**

Obtains the corresponding plural string and formats it by specifying the resource ID, a floating-point value for the quantity, and variable arguments.

In Chinese, strings do not distinguish between singular and plural; in other languages, strings distinguish between singular and plural. For details, see [Language Plural Rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html).

In languages such as English and German, plural types include cardinal numbers (for example, 1, 2, 3) and ordinal numbers (for example, 1st, 2nd, 3rd). This function only supports use with cardinal number types.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| double num | Input parameter. Quantity value (floating-point number), used to obtain the corresponding plural string based on the plural rules of the current language. |
| char **resultValue | Output parameter. Returns the string pointer. The memory is allocated by malloc() and must be released by free() after use. |
| ... | Input parameter, optional. Indicates a variable argument list used to format the string, supporting three types: const char*, int, and float. When obtaining a formatted string, pass the variable arguments of the corresponding types in the order of the placeholders in the string. The number and types of the arguments must be consistent with the placeholders in the string. For example, if the string contains three placeholders %d, %s, and %f, call it as OH_ResourceManager_GetDoublePluralString(mgr, resId, 1.1, resultValue, 10, "format", 10.10). |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if the memory is insufficient. |

#### OH_ResourceManager_GetDoublePluralStringByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetDoublePluralStringByName(const NativeResourceManager *mgr, const char *resName, double num, char **resultValue, ...)
```

**Description**

Gets the corresponding plural string by specifying the resource name, floating-point quantity value, and variable parameters, and formats the string.

In the Chinese environment, the string does not distinguish singular and plural; in other languages, the string distinguishes singular and plural. For specific rules, see [language plural rules](https://www.unicode.org/cldr/charts/45/supplemental/language_plural_rules.html).

In English, German, and other languages, plural types include cardinal (for example, 1, 2, 3) and ordinal (for example, 1st, 2nd, 3rd). This function only supports cardinal numeral types.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| double num | Input parameter. Quantity value (floating-point number), used to get the corresponding plural string based on the plural rules of the current language. |
| char **resultValue | Output parameter. Returns a string pointer. The memory is allocated by malloc() and must be released by free() after use. |
| ... | Input parameter, optional. Indicates a variable argument list used to format the string. It supports three types: const char*, int, and float. When obtaining a formatted string, pass the variable arguments of the corresponding types in the order of the placeholders in the string. The number and types of arguments must be consistent with the placeholders in the string. For example, if the string contains three placeholders %d, %s, and %f, call OH_ResourceManager_GetDoublePluralStringByName(mgr, resName, 1.1, resultValue, 10, "format", 10.10). |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. Returns ERROR_CODE_OUT_OF_MEMORY if memory overflow occurs. |

#### OH_ResourceManager_GetColor()

```
ResourceManager_ErrorCode OH_ResourceManager_GetColor(const NativeResourceManager *mgr, uint32_t resId, uint32_t *resultValue)
```

**Description**

Gets the color resource value corresponding to the specified resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| uint32_t *resultValue | Output parameter. Pointer to the color resource value returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetColorByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetColorByName(const NativeResourceManager *mgr, const char *resName, uint32_t *resultValue)
```

**Description**

Gets the color resource value corresponding to the specified resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| uint32_t *resultValue | Output parameter. Pointer to the color resource value returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetInt()

```
ResourceManager_ErrorCode OH_ResourceManager_GetInt(const NativeResourceManager *mgr, uint32_t resId, int *resultValue)
```

**Description**

Gets the integer resource value corresponding to the specified resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| int *resultValue | Output parameter. Pointer to the integer resource value returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetIntByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetIntByName(const NativeResourceManager *mgr, const char *resName, int *resultValue)
```

**Description**

Gets the integer resource value corresponding to the specified resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| int *resultValue | Output parameter. Pointer to the integer resource value returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetFloat()

```
ResourceManager_ErrorCode OH_ResourceManager_GetFloat(const NativeResourceManager *mgr, uint32_t resId, float *resultValue)
```

**Description**

Gets the floating-point resource value corresponding to the specified resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| float *resultValue | Output parameter. Floating-point resource value returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found by the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetFloatByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetFloatByName(const NativeResourceManager *mgr, const char *resName, float *resultValue)
```

**Description**

Gets the floating-point resource value corresponding to the specified resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *resName | Input parameter. Resource name. |
| float *resultValue | Output parameter. Pointer to the floating-point resource value. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetBool()

```
ResourceManager_ErrorCode OH_ResourceManager_GetBool(const NativeResourceManager *mgr, uint32_t resId, bool *resultValue)
```

**Description**

Gets the boolean resource value corresponding to the specified resource ID.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| uint32_t resId | Input parameter. Resource ID. |
| bool *resultValue | Output parameter. Returns the boolean resource value. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. incorrect parameter type; 2. parameter verification failed. Returns ERROR_CODE_RES_ID_NOT_FOUND if the resource ID is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_ID if no matching resource is found based on the resource ID. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_GetBoolByName()

```
ResourceManager_ErrorCode OH_ResourceManager_GetBoolByName(const NativeResourceManager *mgr, const char *resName, bool *resultValue)
```

**Description**

Gets the boolean resource value corresponding to the specified resource name.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager). |
| const char *resName | Input parameter. Resource name. |
| bool *resultValue | Output parameter. Pointer to the parameter used to return the boolean resource value. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. Incorrect parameter type; 2. Parameter verification failed. Returns ERROR_CODE_RES_NAME_NOT_FOUND if the resource name is invalid. Returns ERROR_CODE_RES_NOT_FOUND_BY_NAME if no matching resource is found by the resource name. Returns ERROR_CODE_RES_REF_TOO_MUCH if the resource has a circular reference. |

#### OH_ResourceManager_AddResource()

```
ResourceManager_ErrorCode OH_ResourceManager_AddResource(const NativeResourceManager *mgr, const char *path)
```

**Description**

Dynamically loads overlay resources at application runtime to implement theme switching or resource overriding.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *path | Input parameter. Pointer to the absolute path of the HSP or HAP resource package to be loaded. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. The parameter type is incorrect; 2. Parameter verification fails. Returns ERROR_CODE_OVERLAY_RES_PATH_INVALID if the overlay path is invalid. |

#### OH_ResourceManager_RemoveResource()

```
ResourceManager_ErrorCode OH_ResourceManager_RemoveResource(const NativeResourceManager *mgr, const char *path)
```

**Description**

Removes the specified overlay resources at application runtime to restore the resources before being overridden.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object, which is obtained through the [OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager) function. |
| const char *path | Input parameter. Absolute path of the HSP or HAP resource package to be removed. |

**Returns**

| Type | Description |
| --- | --- |
| [ResourceManager_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_errorcode) | Result code. Returns SUCCESS if the operation is successful. Returns ERROR_CODE_INVALID_INPUT_PARAMETER if the input parameter is invalid. Possible causes: 1. Incorrect parameter type; 2. Parameter verification failed. Returns ERROR_CODE_OVERLAY_RES_PATH_INVALID if the overlay path is invalid. |
