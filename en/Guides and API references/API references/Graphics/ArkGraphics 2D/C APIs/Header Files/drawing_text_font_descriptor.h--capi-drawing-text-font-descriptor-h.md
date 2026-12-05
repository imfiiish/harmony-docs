---
title: "drawing_text_font_descriptor.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h
fileName: capi-drawing-text-font-descriptor-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:47"
---
# drawing_text_font_descriptor.h

#### Overview

This file declares the capabilities of font information, such as obtaining font information and searching for a font.

**File to include**: <native_drawing/drawing_text_font_descriptor.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 14

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Enumerated value

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Drawing_SystemFontType](#oh_drawing_systemfonttype) | OH_Drawing_SystemFontType | Defines an enum for the system font types. |
| [OH_Drawing_FontFullDescriptorAttributeId](#oh_drawing_fontfulldescriptorattributeid) | OH_Drawing_FontFullDescriptorAttributeId | Enumerates font descriptor attributes. You can use the corresponding APIs to obtain the attributes of different font descriptor types. For example, if the font descriptor attribute **FULL_DESCRIPTOR_ATTR_I_WEIGHT** is of the int type, use the [OH_Drawing_GetFontFullDescriptorAttributeInt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_getfontfulldescriptorattributeint) API to obtain the attribute value. |
| [OH_Drawing_FontVariationAxisAttributeId](#oh_drawing_fontvariationaxisattributeid) | OH_Drawing_FontVariationAxisAttributeId | Enumerates font variable axis attributes. |
| [OH_Drawing_FontVariationInstanceAttributeId](#oh_drawing_fontvariationinstanceattributeid) | OH_Drawing_FontVariationInstanceAttributeId | Enumerates font variable instance attributes. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_FontDescriptor* OH_Drawing_MatchFontDescriptors(OH_Drawing_FontDescriptor* desc, size_t* num)](#oh_drawing_matchfontdescriptors) | Obtains all system font descriptors that match a font descriptor. In the [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) struct, the **path** field is not used for matching, and other fields are valid only when they are not set to their default values. If all fields in **desc** are set to their default values, all system font descriptors are returned. If no matching is found, NULL is returned. Call [OH_Drawing_DestroyFontDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroyfontdescriptors) to release this pointer when the object is no longer needed. |
| [void OH_Drawing_DestroyFontDescriptors(OH_Drawing_FontDescriptor* descriptors, size_t num)](#oh_drawing_destroyfontdescriptors) | Releases an array of [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) objects. |
| [OH_Drawing_FontDescriptor* OH_Drawing_GetFontDescriptorByFullName(const OH_Drawing_String* fullName,OH_Drawing_SystemFontType fontType)](#oh_drawing_getfontdescriptorbyfullname) | Obtains a font descriptor based on the font name and type. System fonts, style fonts, and user-installed fonts are supported. A font descriptor is a data structure that describes font features. It contains details of the font appearance and properties. |
| [OH_Drawing_Array* OH_Drawing_GetSystemFontFullNamesByType(OH_Drawing_SystemFontType fontType)](#oh_drawing_getsystemfontfullnamesbytype) | Obtains an array of font names by font type. |
| [const OH_Drawing_String* OH_Drawing_GetSystemFontFullNameByIndex(OH_Drawing_Array* fullNameArray, size_t index)](#oh_drawing_getsystemfontfullnamebyindex) | Obtains the font name with the specified index in the font name array. |
| [void OH_Drawing_DestroySystemFontFullNames(OH_Drawing_Array* fullNameArray)](#oh_drawing_destroysystemfontfullnames) | Releases the memory occupied by the font name array obtained by font type. |
| [OH_Drawing_Array* OH_Drawing_GetFontFullDescriptorsFromStream(const void* data, size_t size)](#oh_drawing_getfontfulldescriptorsfromstream) | Obtains the font descriptor array based on the original binary data. |
| [OH_Drawing_Array* OH_Drawing_GetFontFullDescriptorsFromPath(const char* path)](#oh_drawing_getfontfulldescriptorsfrompath) | Obtains an array of font descriptors based on the font file path. |
| [const OH_Drawing_FontFullDescriptor* OH_Drawing_GetFontFullDescriptorByIndex(OH_Drawing_Array* descriptorArray, size_t index)](#oh_drawing_getfontfulldescriptorbyindex) | Obtains the font descriptor from the font descriptor array based on the index. |
| [void OH_Drawing_DestroyFontFullDescriptors(OH_Drawing_Array* descriptorArray)](#oh_drawing_destroyfontfulldescriptors) | Releases the memory occupied by the font descriptor array. |
| [void OH_Drawing_DestroyFontFullDescriptor(const OH_Drawing_FontFullDescriptor* descriptor)](#oh_drawing_destroyfontfulldescriptor) | Releases the memory occupied by the font descriptor pointer. This function can be used to release the font descriptor pointer obtained by calling [OH_Drawing_GetFontFullDescriptorByFullName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_getfontfulldescriptorbyfullname). |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontFullDescriptorAttributeInt(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id, int* value)](#oh_drawing_getfontfulldescriptorattributeint) | Obtains the attributes of a font descriptor of the int type. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontFullDescriptorAttributeBool(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id, bool* value)](#oh_drawing_getfontfulldescriptorattributebool) | Obtains the attributes of the font descriptor of the bool type. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontFullDescriptorAttributeString(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id, OH_Drawing_String* str)](#oh_drawing_getfontfulldescriptorattributestring) | Obtains the attributes of the font descriptor of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontUnicodeArrayFromFile(const char* fontSrc, uint32_t index, int32_t** unicodeArray, int32_t* arrayLength)](#oh_drawing_getfontunicodearrayfromfile) | Obtains a Unicode array from a font file. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontUnicodeArrayFromBuffer(uint8_t* fontBuffer, size_t length, uint32_t index, int32_t** unicodeArray, int32_t* arrayLength)](#oh_drawing_getfontunicodearrayfrombuffer) | Obtains a Unicode array from a font buffer. |
| [uint32_t OH_Drawing_GetFontCountFromFile(const char* fontSrc)](#oh_drawing_getfontcountfromfile) | Obtains the number of fonts contained in a font file. |
| [uint32_t OH_Drawing_GetFontCountFromBuffer(uint8_t* fontBuffer, size_t length)](#oh_drawing_getfontcountfrombuffer) | Obtains the number of fonts contained in a font buffer. |
| [OH_Drawing_String* OH_Drawing_GetFontPathsByType(OH_Drawing_SystemFontType fontType, size_t* pathCount)](#oh_drawing_getfontpathsbytype) | Obtains all font file paths of the specified font type. |
| [OH_Drawing_Array* OH_Drawing_GetFontFullDescriptorAttributeArray(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id)](#oh_drawing_getfontfulldescriptorattributearray) | Obtains the object array attributes of the font descriptor. |
| [OH_Drawing_FontVariationAxis* OH_Drawing_GetFontVariationAxisByIndex(OH_Drawing_Array* array, size_t index)](#oh_drawing_getfontvariationaxisbyindex) | Obtains the corresponding font variable axis from the font variable axis array by index. |
| [void OH_Drawing_DestroyFontVariationAxis(OH_Drawing_Array* fontVariaAxisArray)](#oh_drawing_destroyfontvariationaxis) | Releases the memory occupied by the font variable axis array. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontVariationAxisAttributeDouble(OH_Drawing_FontVariationAxis* variationAxis, OH_Drawing_FontVariationAxisAttributeId id, double *value)](#oh_drawing_getfontvariationaxisattributedouble) | Obtains the font variable axis attributes of the double type. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontVariationAxisAttributeInt(OH_Drawing_FontVariationAxis* variationAxis, OH_Drawing_FontVariationAxisAttributeId id, int *value)](#oh_drawing_getfontvariationaxisattributeint) | Obtains the font variable axis attributes of the int type. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontVariationAxisAttributeStr(OH_Drawing_FontVariationAxis* variationAxis, OH_Drawing_FontVariationAxisAttributeId id, OH_Drawing_String *str)](#oh_drawing_getfontvariationaxisattributestr) | Obtains the font variable axis attributes of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| [OH_Drawing_FontVariationInstance* OH_Drawing_GetFontVariationInstanceByIndex(OH_Drawing_Array* array, size_t index)](#oh_drawing_getfontvariationinstancebyindex) | Obtains the corresponding font variable instance from the font variable instance array by index. |
| [void OH_Drawing_DestroyFontVariationInstance(OH_Drawing_Array* fontVariaAxisInstance)](#oh_drawing_destroyfontvariationinstance) | Releases the memory occupied by the font variable instance array. |
| [OH_Drawing_ErrorCode OH_Drawing_GetFontVariationInstanceAttributeStr(OH_Drawing_FontVariationInstance* variationInstance, OH_Drawing_FontVariationInstanceAttributeId id, OH_Drawing_String* str)](#oh_drawing_getfontvariationinstanceattributestr) | Obtains the font variable instance attributes of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| [OH_Drawing_FontVariationInstanceCoordinate* OH_Drawing_GetFontVariationInstanceCoordinate(OH_Drawing_FontVariationInstance* variationInstance, size_t* arrayLength)](#oh_drawing_getfontvariationinstancecoordinate) | Obtains the variable font attribute object of the font variable instance. |
| [const OH_Drawing_FontFullDescriptor* OH_Drawing_GetFontFullDescriptorByFullName(const OH_Drawing_String* fullName, OH_Drawing_SystemFontType fontType)](#oh_drawing_getfontfulldescriptorbyfullname) | Obtains the complete font descriptor object based on the font name and type. |

#### Enum Description

#### OH_Drawing_SystemFontType

```
enum OH_Drawing_SystemFontType
```

**Description**

Defines an enum for the system font types.

**Since**: 14

| Value | Description |
| --- | --- |
| ALL = 1 << 0 | All font types. |
| GENERIC = 1 << 1 | System font type. |
| STYLISH = 1 << 2 | Style font type. |
| INSTALLED = 1 << 3 | User-installed font type. |
| CUSTOMIZED = 1 << 4 | Custom font type. **Since**: 18 |

#### OH_Drawing_FontFullDescriptorAttributeId

```
enum OH_Drawing_FontFullDescriptorAttributeId
```

**Description**

Enumerates font descriptor attributes. You can use the corresponding APIs to obtain the attributes of different font descriptor types. For example, if **FULL_DESCRIPTOR_ATTR_I_WEIGHT** is of the int type, use the [OH_Drawing_GetFontFullDescriptorAttributeInt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_getfontfulldescriptorattributeint) API to obtain its attribute value.

**Since**: 22

| Value | Description |
| --- | --- |
| FULL_DESCRIPTOR_ATTR_S_PATH = 0 | Font file path, of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| FULL_DESCRIPTOR_ATTR_S_POSTSCRIPT_NAME = 1 | Postscript font name, of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| FULL_DESCRIPTOR_ATTR_S_FULL_NAME = 2 | Font name, of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| FULL_DESCRIPTOR_ATTR_S_FAMILY_NAME = 3 | Font family name, of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| FULL_DESCRIPTOR_ATTR_S_SUB_FAMILY_NAME = 4 | Font subfamily name, of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type. |
| FULL_DESCRIPTOR_ATTR_I_WEIGHT = 5 | Font weight, of the int type. |
| FULL_DESCRIPTOR_ATTR_I_WIDTH = 6 | Font width style, of the int type. |
| FULL_DESCRIPTOR_ATTR_I_ITALIC = 7 | Whether the font is italic, of the int type. **1** means that the font is italic; **0** otherwise. |
| FULL_DESCRIPTOR_ATTR_B_MONO = 8 | Whether the font is compact, of the bool type. **true** means yes; **false** otherwise. |
| FULL_DESCRIPTOR_ATTR_B_SYMBOLIC = 9 | Whether the font supports the symbol font, of the bool type. **true** means yes; **false** otherwise. |
| FULL_DESCRIPTOR_ATTR_S_LOCAL_POSTSCRIPT_NAME = 10 | Extracts the postscript name of the font based on the system language configuration. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_LOCAL_FULL_NAME = 11 | Extracts the full name of the font based on the system language configuration. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_LOCAL_FAMILY_NAME = 12 | Extracts the font family name based on the system language configuration. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_LOCAL_SUB_FAMILY_NAME = 13 | Extracts the font subfamily name based on the system language configuration. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_VERSION = 14 | Font version. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_MANUFACTURE = 15 | Font manufacturer information. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_COPYRIGHT = 16 | Font copyright information. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_TRADEMARK = 17 | Font trademark information. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_S_LICENSE = 18 | Font license information. **Since**: 23 |
| FULL_DESCRIPTOR_ATTR_O_VARIATION_AXIS = 19 | Font variable axis array. **Since**: 24 |
| FULL_DESCRIPTOR_ATTR_O_VARIATION_INSTANCE = 20 | Font variable instance array. **Since**: 24 |
| FULL_DESCRIPTOR_ATTR_I_INDEX = 21 | Font index. **Since**: 23 |

#### OH_Drawing_FontVariationAxisAttributeId

```
enum OH_Drawing_FontVariationAxisAttributeId
```

**Description**

Enumerates font variable axis attributes.

**Since**: 24

| Value | Description |
| --- | --- |
| FONT_VARIATION_AXIS_ATTR_S_KEY = 0 | Keyword identifier of the font variable axis. |
| FONT_VARIATION_AXIS_ATTR_D_MIN_VALUE = 1 | Minimum value of the font variable axis. |
| FONT_VARIATION_AXIS_ATTR_D_MAX_VALUE = 2 | Maximum value of the font variable axis. |
| FONT_VARIATION_AXIS_ATTR_D_DEFAULT_VALUE = 3 | Default value of the font variable axis. |
| FONT_VARIATION_AXIS_ATTR_I_FLAGS = 4 | Flag of the font variable axis. The value **0** indicates that the axis is visible to users, and the value **1** indicates that the axis should be hidden. |
| FONT_VARIATION_AXIS_ATTR_S_NAME = 5 | English name of the font variable axis. |
| FONT_VARIATION_AXIS_ATTR_S_LOCAL_NAME = 6 | Localized name of the font variable axis. |

#### OH_Drawing_FontVariationInstanceAttributeId

```
enum OH_Drawing_FontVariationInstanceAttributeId
```

**Description**

Enumerates font variable instance attributes.

**Since**: 24

| Value | Description |
| --- | --- |
| FONT_VARIATION_INSTANCE_ATTR_S_NAME = 0 | English name of the font variable instance. |
| FONT_VARIATION_INSTANCE_ATTR_S_LOCAL_NAME = 1 | Localized name of the font variable instance. |

#### Function Description

#### OH_Drawing_MatchFontDescriptors()

```
OH_Drawing_FontDescriptor* OH_Drawing_MatchFontDescriptors(OH_Drawing_FontDescriptor* desc, size_t* num)
```

**Description**

Obtains all system font descriptors that match a font descriptor. In the [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) struct, the **path** field is not used for matching, and other fields are valid only when they are not set to their default values.

If all fields in **desc** are set to their default values, all system font descriptors are returned.

If no matching is found, NULL is returned. Call [OH_Drawing_DestroyFontDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroyfontdescriptors) to release this pointer when the object is no longer needed.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor)* desc | Pointer. You are advised to use [OH_Drawing_CreateFontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_createfontdescriptor) to obtain a valid [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) instance. For an [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) instance created by yourself, ensure that the fields that are not used for matching are set to default values. |
| size_t* num | Pointer to the number of elements in the array. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor)* | An array of [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) objects. Use [OH_Drawing_DestroyFontDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroyfontdescriptors) to release the array. |

#### OH_Drawing_DestroyFontDescriptors()

```
void OH_Drawing_DestroyFontDescriptors(OH_Drawing_FontDescriptor* descriptors, size_t num)
```

**Description**

Releases an array of [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) objects.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor)* descriptors | Array. |
| size_t num | Number of members in an array of [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) objects. |

#### OH_Drawing_GetFontDescriptorByFullName()

```
OH_Drawing_FontDescriptor* OH_Drawing_GetFontDescriptorByFullName(const OH_Drawing_String* fullName,OH_Drawing_SystemFontType fontType)
```

**Description**

Obtains a font descriptor based on the font name and type. System fonts, style fonts, and user-installed fonts are supported.

A font descriptor is a data structure that describes font features. It contains details of the font appearance and properties.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string)* fullName | Pointer to the font name, which is [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string). |
| [OH_Drawing_SystemFontType](#oh_drawing_systemfonttype) fontType | Enum for the system font types, which is [OH_Drawing_SystemFontType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_systemfonttype). |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor)* | Pointer to an [OH_Drawing_FontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor) object. Call [OH_Drawing_DestroyFontDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_destroyfontdescriptor) to release this pointer when the object is no longer needed. |

#### OH_Drawing_GetSystemFontFullNamesByType()

```
OH_Drawing_Array* OH_Drawing_GetSystemFontFullNamesByType(OH_Drawing_SystemFontType fontType)
```

**Description**

Obtains an array of font names by font type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_SystemFontType](#oh_drawing_systemfonttype) fontType | Enum for the system font types, which is [OH_Drawing_SystemFontType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_systemfonttype). |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* | Returns the pointer to the [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) object of the corresponding font type. Call [OH_Drawing_DestroySystemFontFullNames](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroysystemfontfullnames) to release this pointer when the object is no longer needed. |

#### OH_Drawing_GetSystemFontFullNameByIndex()

```
const OH_Drawing_String* OH_Drawing_GetSystemFontFullNameByIndex(OH_Drawing_Array* fullNameArray, size_t index)
```

**Description**

Obtains the font name with the specified index in the font name array.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* fullNameArray | Pointer to an [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) object. |
| size_t index | Index of the font in the array. |

**Returns**

| Type | Description |
| --- | --- |
| const [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string)* | Returns the pointer to the font name, which is an [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) object. |

#### OH_Drawing_DestroySystemFontFullNames()

```
void OH_Drawing_DestroySystemFontFullNames(OH_Drawing_Array* fullNameArray)
```

**Description**

Releases the memory occupied by the font name array obtained by font type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* fullNameArray | Pointer to an [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) object. |

#### OH_Drawing_GetFontFullDescriptorsFromStream()

```
OH_Drawing_Array* OH_Drawing_GetFontFullDescriptorsFromStream(const void* data, size_t size)
```

**Description**

Obtains the font descriptor array based on the original binary data.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const void* data | Pointer to the raw binary font data buffer. |
| size_t size | Size of the font data buffer, in bytes. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Array*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) | Returns the pointer to the [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) array of the font descriptor corresponding to the font file. Call [OH_Drawing_DestroyFontFullDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroyfontfulldescriptors) to release the pointer when the **OH_Drawing_Array** object is no longer needed. Returns NULL if the operation fails due to an invalid data format or parsing error. |

#### OH_Drawing_GetFontFullDescriptorsFromPath()

```
OH_Drawing_Array* OH_Drawing_GetFontFullDescriptorsFromPath(const char* path)
```

**Description**

Obtains an array of font descriptors based on the font file path.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const char* path | Path of the font file to be queried. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Array*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) | Returns the pointer to the [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) array of the font descriptor corresponding to the font file. Call [OH_Drawing_DestroyFontFullDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroyfontfulldescriptors) to release the pointer when the **OH_Drawing_Array** object is no longer needed. Returns NULL if the font file is not found, the font file path is invalid, the font file does not have the required permission, or the file is not in the font format. |

#### OH_Drawing_GetFontFullDescriptorByIndex()

```
const OH_Drawing_FontFullDescriptor* OH_Drawing_GetFontFullDescriptorByIndex(OH_Drawing_Array* descriptorArray, size_t index)
```

**Description**

Obtains the font descriptor from the font descriptor array based on the index.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* descriptorArray | Pointer to the font descriptor array [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array). |
| size_t index | Index of the array, starting from 0. |

**Returns**

| Type | Description |
| --- | --- |
| const [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor)* | Returns the pointer to the font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor) at the specified index. Returns NULL if the index is out of range or the array is invalid. |

#### OH_Drawing_DestroyFontFullDescriptors()

```
void OH_Drawing_DestroyFontFullDescriptors(OH_Drawing_Array* descriptorArray)
```

**Description**

Releases the memory occupied by the font descriptor array.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* descriptorArray | Pointer to the font descriptor array [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array). |

#### OH_Drawing_DestroyFontFullDescriptor()

```
void OH_Drawing_DestroyFontFullDescriptor(const OH_Drawing_FontFullDescriptor* descriptor)
```

**Description**

Releases the memory occupied by the font descriptor pointer. This function can be used to release the font descriptor pointer obtained by calling [OH_Drawing_GetFontFullDescriptorByFullName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_getfontfulldescriptorbyfullname).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor)* descriptor | Pointer to the font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor). |

#### OH_Drawing_GetFontFullDescriptorAttributeInt()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontFullDescriptorAttributeInt(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id, int* value)
```

**Description**

Obtains the attributes of a font descriptor of the int type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor)* descriptor | Pointer to the font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor). |
| [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid) id | Font descriptor attribute ID. You can obtain the font descriptor attribute from [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid). |
| int* value | Pointer to the attribute of the **int** type. It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the descriptor or value parameter is null. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontFullDescriptorAttributeBool()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontFullDescriptorAttributeBool(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id, bool* value)
```

**Description**

Obtains the font descriptor attribute of the bool type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor)* descriptor | Pointer to the font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor). |
| [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid) id | Font descriptor attribute ID. You can obtain the font descriptor attribute from [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid). |
| bool* value | Pointer to the bool attribute It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the descriptor or value parameter is null. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontFullDescriptorAttributeString()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontFullDescriptorAttributeString(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id, OH_Drawing_String* str)
```

**Description**

Obtains the attributes of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) font descriptor.

If **OH_Drawing_String** is no longer needed, the caller needs to manually release the **strData** member in the **OH_Drawing_String** struct.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor)* descriptor | Pointer to the font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor). |
| [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid) id | Font descriptor attribute ID. You can obtain the font descriptor attribute from [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid). |
| [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string)* str | Pointer to the **OH_Drawing_String** attribute. It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if **descriptor** or **str** is a null pointer. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontUnicodeArrayFromFile()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontUnicodeArrayFromFile(const char* fontSrc, uint32_t index, int32_t** unicodeArray, int32_t* arrayLength)
```

**Description**

Obtains a Unicode array from a font file.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| const char* fontSrc | Font file path. |
| uint32_t index | Index of the font in a TTC/OTC file. This parameter shall be set to **0** for non-TTC/OTC files. |
| int32_t** unicodeArray | Output parameter, which is used to receive the Unicode array. Use **free()** to release the Unicode array when the array is no longer needed. |
| int32_t* arrayLength | Output parameter, which is used to receive the length of the Unicode array. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the font path is invalid or the file is not a font file. |

#### OH_Drawing_GetFontUnicodeArrayFromBuffer()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontUnicodeArrayFromBuffer(uint8_t* fontBuffer, size_t length, uint32_t index, int32_t** unicodeArray, int32_t* arrayLength)
```

**Description**

Obtains a Unicode array from a font buffer.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| uint8_t* fontBuffer | Font file data. |
| size_t length | Length of the font file data. |
| uint32_t index | Index of the font in a TTC/OTC file. This parameter shall be set to **0** for non-TTC/OTC files. |
| int32_t** unicodeArray | Output parameter, which is used to receive the Unicode array. Use **free()** to release the Unicode array when the array is no longer needed. |
| int32_t* arrayLength | Output parameter, which is used to receive the length of the Unicode array. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the buffer data is invalid or not font file data. |

#### OH_Drawing_GetFontCountFromFile()

```
uint32_t OH_Drawing_GetFontCountFromFile(const char* fontSrc)
```

**Description**

Obtains the number of fonts contained in a font file.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| const char* fontSrc | Font file path. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | Number of fonts. |

#### OH_Drawing_GetFontCountFromBuffer()

```
uint32_t OH_Drawing_GetFontCountFromBuffer(uint8_t* fontBuffer, size_t length)
```

**Description**

Obtains the number of fonts contained in a font buffer.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| uint8_t* fontBuffer | Font buffer data. |
| size_t length | Length of the font data. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | Number of fonts. |

#### OH_Drawing_GetFontPathsByType()

```
OH_Drawing_String* OH_Drawing_GetFontPathsByType(OH_Drawing_SystemFontType fontType, size_t* pathCount)
```

**Description**

Obtains all font file paths of the specified font type.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_SystemFontType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_systemfonttype) fontType | Enum for the system font types, which is [OH_Drawing_SystemFontType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_systemfonttype). |
| size_t* pathCount | Number of font file paths in the list returned. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_String*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) | Returns a list of **OH_Drawing_String** objects representing font file paths. Use **free()** to free the object pointer and the internal pointer held by each **OH_Drawing_String** object when they are no longer needed. |

#### OH_Drawing_GetFontFullDescriptorAttributeArray()

```
OH_Drawing_Array* OH_Drawing_GetFontFullDescriptorAttributeArray(const OH_Drawing_FontFullDescriptor* descriptor, OH_Drawing_FontFullDescriptorAttributeId id)
```

**Description**

Obtains the object array attributes of the font descriptor.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor)* descriptor | Pointer to the font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor). |
| [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid) id | Font descriptor attribute ID. You can obtain the font descriptor attribute from [OH_Drawing_FontFullDescriptorAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontfulldescriptorattributeid). |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Array*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array) | Object array returned. |

#### OH_Drawing_GetFontVariationAxisByIndex()

```
OH_Drawing_FontVariationAxis* OH_Drawing_GetFontVariationAxisByIndex(OH_Drawing_Array* array, size_t index)
```

**Description**

Obtains the corresponding font variable axis from the font variable axis array by index.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* array | Pointer to the font variable axis array [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array). |
| size_t index | Index of the array, starting from 0. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_FontVariationAxis*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis) | Returns the pointer to the font variable axis object [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis) at the specified index. Returns NULL if the index is out of range or the array is invalid. |

#### OH_Drawing_DestroyFontVariationAxis()

```
void OH_Drawing_DestroyFontVariationAxis(OH_Drawing_Array* fontVariaAxisArray)
```

**Description**

Releases the memory occupied by the font variable axis array.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* fontVariaAxisArray | Pointer to the font variable axis array object [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array). |

#### OH_Drawing_GetFontVariationAxisAttributeDouble()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontVariationAxisAttributeDouble(OH_Drawing_FontVariationAxis* variationAxis, OH_Drawing_FontVariationAxisAttributeId id, double *value)
```

**Description**

Obtains the font variable axis attributes of the double type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis)* variationAxis | Pointer to the font variable axis object [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis). |
| [OH_Drawing_FontVariationAxisAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationaxisattributeid) id | Font variable axis attribute ID. You can obtain the font variable axis attribute from [OH_Drawing_FontVariationAxisAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationaxisattributeid). |
| double *value | Pointer to the attributes of the double type. It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the parameter **variationAxis** or **value** is a null pointer. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontVariationAxisAttributeInt()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontVariationAxisAttributeInt(OH_Drawing_FontVariationAxis* variationAxis, OH_Drawing_FontVariationAxisAttributeId id, int *value)
```

**Description**

Obtains the font variable axis attributes of the int type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis)* variationAxis | Pointer to the font variable axis object [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis). |
| [OH_Drawing_FontVariationAxisAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationaxisattributeid) id | Font variable axis attribute ID. You can obtain the font variable axis attribute from [OH_Drawing_FontVariationAxisAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationaxisattributeid). |
| int *value | Pointer to the attribute of the **int** type. It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the parameter **variationAxis** or **value** is a null pointer. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontVariationAxisAttributeStr()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontVariationAxisAttributeStr(OH_Drawing_FontVariationAxis* variationAxis, OH_Drawing_FontVariationAxisAttributeId id, OH_Drawing_String *str)
```

**Description**

Obtains the font variable axis attributes of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type.

If **OH_Drawing_String** is no longer needed, the caller needs to manually release the **strData** member in the **OH_Drawing_String** struct.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis)* variationAxis | Pointer to the font variable axis object [OH_Drawing_FontVariationAxis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationaxis). |
| [OH_Drawing_FontVariationAxisAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationaxisattributeid) id | Font variable axis attribute ID. You can obtain the font variable axis attribute from [OH_Drawing_FontVariationAxisAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationaxisattributeid). |
| [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) *str | Pointer to the **OH_Drawing_String** attribute. It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the parameter **variationAxis** or **str** is a null pointer. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontVariationInstanceByIndex()

```
OH_Drawing_FontVariationInstance* OH_Drawing_GetFontVariationInstanceByIndex(OH_Drawing_Array* array, size_t index)
```

**Description**

Obtains the corresponding font variable instance from the font variable instance array by index.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* array | Pointer to the font variable instance array [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array). |
| size_t index | Index of the array, starting from 0. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_FontVariationInstance*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationinstance) | Returns the pointer to the font variable instance object [OH_Drawing_FontVariationInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationinstance) at the specified index. Returns NULL if the index is out of range or the array is invalid. |

#### OH_Drawing_DestroyFontVariationInstance()

```
void OH_Drawing_DestroyFontVariationInstance(OH_Drawing_Array* fontVariaAxisInstance)
```

**Description**

Releases the memory occupied by the font variable instance array.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array)* fontVariaAxisInstance | Pointer to the font variable instance array object [OH_Drawing_Array](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-array). |

#### OH_Drawing_GetFontVariationInstanceAttributeStr()

```
OH_Drawing_ErrorCode OH_Drawing_GetFontVariationInstanceAttributeStr(OH_Drawing_FontVariationInstance* variationInstance, OH_Drawing_FontVariationInstanceAttributeId id, OH_Drawing_String* str)
```

**Description**

Obtains the font variable instance attributes of the [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string) type.

If **OH_Drawing_String** is no longer needed, the caller needs to manually release the **strData** member in the **OH_Drawing_String** struct.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontVariationInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationinstance)* variationInstance | Pointer to the font variable instance object [OH_Drawing_FontVariationInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationinstance). |
| [OH_Drawing_FontVariationInstanceAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationinstanceattributeid) id | Font variable instance attribute ID. You can obtain the font variable instance attribute from [OH_Drawing_FontVariationInstanceAttributeId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_fontvariationinstanceattributeid). |
| [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string)* str | Pointer to the **OH_Drawing_String** attribute. It is used as an output parameter. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Returns the execution result. **OH_DRAWING_SUCCESS** if the operation is successful. **OH_DRAWING_ERROR_INCORRECT_PARAMETER** if the parameter **variationInstance** or **str** is a null pointer. **OH_DRAWING_ERROR_ATTRIBUTE_ID_MISMATCH** if the input attribute ID does not match the called function. |

#### OH_Drawing_GetFontVariationInstanceCoordinate()

```
OH_Drawing_FontVariationInstanceCoordinate* OH_Drawing_GetFontVariationInstanceCoordinate(OH_Drawing_FontVariationInstance* variationInstance, size_t* arrayLength)
```

**Description**

Obtains the variable font attribute object of the font variable instance.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FontVariationInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationinstance)* variationInstance | Pointer to the font variable instance. |
| size_t* arrayLength | Pointer to the list length of OH_Drawing_FontVariationInstanceCoordinate. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_FontVariationInstanceCoordinate*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontvariationinstancecoordinate) | Returns the pointer to the variable font attribute list. |

#### OH_Drawing_GetFontFullDescriptorByFullName()

```
const OH_Drawing_FontFullDescriptor* OH_Drawing_GetFontFullDescriptorByFullName(const OH_Drawing_String* fullName, OH_Drawing_SystemFontType fontType)
```

**Description**

Obtains the complete font descriptor object based on the font name and type.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string)* fullName | Pointer to the font name object [OH_Drawing_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string). |
| [OH_Drawing_SystemFontType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_systemfonttype) fontType | Enum for the system font type object, which is [OH_Drawing_SystemFontType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_systemfonttype). |

**Returns**

| Type | Description |
| --- | --- |
| [const OH_Drawing_FontFullDescriptor*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor) | Returns the pointer to the complete font descriptor object [OH_Drawing_FontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfulldescriptor). If OH_Drawing_FontFullDescriptor is not required, use the [OH_Drawing_DestroyFontFullDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h#oh_drawing_destroyfontfulldescriptor) API to release the pointer of the object. |
