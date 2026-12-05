---
title: "native_material.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-material-h
fileName: capi-native-material-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:58:35"
---
# native_material.h

#### Overview

Provides immersive material types and API declarations for ArkUI on the native side, to implement immersive UI effects such as the blurred background in semi-transparent mode and light sensing interaction feedback.

**File to include**: <arkui/native_material.h>

**Library**: libace_ndk.z.so

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Since**: 26.0.0

#### Summary

#### Enum

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_ImmersiveStyle](#arkui_immersivestyle) | ArkUI_ImmersiveStyle | Enumerates immersive material styles. The value range is defined in [ArkUI_ImmersiveStyle](#arkui_immersivestyle). Invalid input of a style will cause creation to fail and return **NULL**. Different styles correspond to different material parameters, affecting the thickness and transparency of the material. |
| [ArkUI_MaterialLevel](#arkui_materiallevel) | ArkUI_MaterialLevel | Enumerates material levels, which are related to device computing power levels. You can use [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel) to obtain the material level of the current device. |

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_ImmersiveMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerial) | ArkUI_ImmersiveMaterial | Defines an immersive material object on the native side. Immersive materials are classified into different levels based on device computing power. A material level is defined by [ArkUI_MaterialLevel](#arkui_materiallevel) and can be obtained through [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel). On devices with high- and mid-level computing power, the filter and shadow ([NODE_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_shadow) or [NODE_CUSTOM_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_custom_shadow)) of the material layer are affected. On devices with low computing power, the background color ([NODE_BACKGROUND_COLOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-common#node_background_color)), border color ([NODE_BORDER_COLOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-layoutattributes#node_border_color)), border width ([NODE_BORDER_WIDTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-layoutattributes#node_border_width)), and shadow ([NODE_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_shadow) or [NODE_CUSTOM_SHADOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_custom_shadow)) are affected. |
| [ArkUI_ImmersiveMaterial*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) | ArkUI_ImmersiveMaterialHandle | Defines the pointer to an immersive material object. The immersive material is used to implement immersive visual effects. An immersive material object can be created by [OH_ArkUI_NativeModule_ImmersiveMaterial_Create](#oh_arkui_nativemodule_immersivematerial_create). The immersive material object can be destroyed by [OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy](#oh_arkui_nativemodule_immersivematerial_destroy). The immersive material object to be destroyed must be a valid object created by **OH_ArkUI_NativeModule_ImmersiveMaterial_Create**. |
| [ArkUI_LightEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptions) | ArkUI_LightEffectOptions | Defines a light sensing interaction effect configuration object for immersive materials, which is used to configure the light sensing response effect generated when the immersive material interacts with users. After creation, the configuration object must be set to the immersive material object through [OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect](#oh_arkui_nativemodule_immersivematerial_setlighteffect) to take effect. By default, the light sensing interaction color is white (0xffffffff) during creation. |
| [ArkUI_LightEffectOptions*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle) | ArkUI_LightEffectOptionsHandle | Defines the pointer to a light sensing interaction effect configuration object. You can configure and manage the light sensing interaction effect parameters of the immersive material through this pointer. A light sensing interaction effect configuration object can be created by [OH_ArkUI_NativeModule_LightEffectOptions_Create](#oh_arkui_nativemodule_lighteffectoptions_create). The light sensing interaction effect configuration object can be destroyed by [OH_ArkUI_NativeModule_LightEffectOptions_Destroy](#oh_arkui_nativemodule_lighteffectoptions_destroy). The light sensing interaction effect configuration object to be destroyed must be a valid object created by **OH_ArkUI_NativeModule_LightEffectOptions_Create**. |

#### Function

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [bool OH_ArkUI_NativeModule_GetSystemMaterialSupported()](#oh_arkui_nativemodule_getsystemmaterialsupported) | - | Checks whether the current device supports system materials (that is, the built-in material rendering capability of the device system). If **true** is returned, the [NODE_SYSTEM_MATERIAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_system_material) attribute can be used. Otherwise, setting this attribute will not take effect. This configuration item is defined by the device and cannot be modified. |
| [ArkUI_MaterialLevel OH_ArkUI_NativeModule_GetGlobalMaterialLevel()](#oh_arkui_nativemodule_getglobalmateriallevel) | - | Obtains the global material level, which is related to the device computing power. This configuration item is defined by the device and cannot be modified. |
| [ArkUI_ImmersiveMaterialHandle OH_ArkUI_NativeModule_ImmersiveMaterial_Create(ArkUI_ImmersiveStyle style)](#oh_arkui_nativemodule_immersivematerial_create) | - | Creates an immersive material object with a specified style. The material level of the created object follows the global material level, which can be obtained through [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel). It is recommended to call [OH_ArkUI_NativeModule_GetSystemMaterialSupported](#oh_arkui_nativemodule_getsystemmaterialsupported) first to check whether the device supports system materials. If the device does not support system materials, setting the material through the [NODE_SYSTEM_MATERIAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_system_material) attribute will have no effect. |
| [void OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy(ArkUI_ImmersiveMaterialHandle material)](#oh_arkui_nativemodule_immersivematerial_destroy) | - | Destroys the immersive material object. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetStyle(ArkUI_ImmersiveMaterialHandle material, ArkUI_ImmersiveStyle style)](#oh_arkui_nativemodule_immersivematerial_setstyle) | - | Sets a style for an immersive material object. This attribute is valid only for display effects of devices with high- and mid-level computing power. It does not take effect for devices with low-level computing power, but no error is reported. On devices with low-level computing power, the material affects attributes such as the background color and border, which are not controlled by the style parameters. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetStyle(ArkUI_ImmersiveMaterialHandle material, ArkUI_ImmersiveStyle* style)](#oh_arkui_nativemodule_immersivematerial_getstyle) | - | Obtains the style of an immersive material object. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetMaterialColor(ArkUI_ImmersiveMaterialHandle material, uint32_t color)](#oh_arkui_nativemodule_immersivematerial_setmaterialcolor) | - | Sets a material color for an immersive material object. This attribute is valid for the filter and shadow display effects on devices with all computing power levels. If not set, the default value **0** is used, indicating the transparent color. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetMaterialColor(ArkUI_ImmersiveMaterialHandle material, uint32_t* color)](#oh_arkui_nativemodule_immersivematerial_getmaterialcolor) | - | Obtains the material color of an immersive material object. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetApplyShadow(ArkUI_ImmersiveMaterialHandle material, bool applyShadow)](#oh_arkui_nativemodule_immersivematerial_setapplyshadow) | - | Sets whether to apply a shadow to an immersive material object. This parameter takes effect for materials of all levels. If the value is **true**, the shadow effect in the material takes effect, which takes precedence over the common shadow attribute. It is applicable to the scenario where the shadow of the material is used. When the value is **false**, the common shadow attribute takes effect, and the material has no shadow effect. It is applicable to the scenario where the custom shadow effect needs to be used to replace the material shadow. If this parameter is not set, the default value **true** is used. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetApplyShadow(ArkUI_ImmersiveMaterialHandle material, bool* applyShadow)](#oh_arkui_nativemodule_immersivematerial_getapplyshadow) | - | Obtains whether a shadow is applied to an immersive material object. If this attribute has never been explicitly set, the default value **true** is returned. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetInteractive(ArkUI_ImmersiveMaterialHandle material, bool interactive)](#oh_arkui_nativemodule_immersivematerial_setinteractive) | - | Sets whether an immersive material object can be interactively deformed. This parameter takes effect for materials of all levels. If this parameter is set to **true**, the material can be interactively deformed. If this parameter is set to **false**, the material cannot be interactively deformed. If this parameter is not set, the component behavior is followed. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetInteractive(ArkUI_ImmersiveMaterialHandle material, bool* interactive)](#oh_arkui_nativemodule_immersivematerial_getinteractive) | - | Obtains whether an immersive material object can be interactively deformed. If this attribute has never been set, call **OH_ArkUI_NativeModule_ImmersiveMaterial_SetInteractive** first to set this attribute before obtaining it. Otherwise, the API returns [ARKUI_ERROR_CODE_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode). |
| [ArkUI_LightEffectOptionsHandle OH_ArkUI_NativeModule_LightEffectOptions_Create()](#oh_arkui_nativemodule_lighteffectoptions_create) | - | Creates a light sensing interaction effect configuration object, which is used to configure the effect of highlighted feedback upon touch for an immersive material. The default color is white (0xffffffff). |
| [void OH_ArkUI_NativeModule_LightEffectOptions_Destroy(ArkUI_LightEffectOptionsHandle options)](#oh_arkui_nativemodule_lighteffectoptions_destroy) | - | Destroys the light sensing interaction effect configuration object. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_LightEffectOptions_SetColor(ArkUI_LightEffectOptionsHandle options, uint32_t color)](#oh_arkui_nativemodule_lighteffectoptions_setcolor) | - | Sets a color for the light sensing interaction effect. If this parameter is not set, the default color is white (0xffffffff). |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect(ArkUI_ImmersiveMaterialHandle material, const ArkUI_LightEffectOptionsHandle options)](#oh_arkui_nativemodule_immersivematerial_setlighteffect) | - | Sets the light sensing interaction effect for an immersive material object. This attribute takes effect for materials of all levels. If a null pointer is passed, the light sensing interaction effect is disabled. If a non-null pointer is passed, the light sensing interaction effect is enabled using the configuration parameters. A non-null pointer to the light sensing interaction effect configuration can be created through [OH_ArkUI_NativeModule_LightEffectOptions_Create](#oh_arkui_nativemodule_lighteffectoptions_create), and its color can be set through [OH_ArkUI_NativeModule_LightEffectOptions_SetColor](#oh_arkui_nativemodule_lighteffectoptions_setcolor). If this API is not called, the light sensing interaction effect follows the component's behavior. |
| [ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetLightEffectColor(ArkUI_ImmersiveMaterialHandle material, uint32_t* color)](#oh_arkui_nativemodule_immersivematerial_getlighteffectcolor) | - | Obtains the color of the light sensing interaction effect for an immersive material object. This API can successfully obtain the color value only after [OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect](#oh_arkui_nativemodule_immersivematerial_setlighteffect) is called to set a non-null pointer to the light sensing interaction effect. If the light sensing interaction effect has never been set or has been disabled (by passing a null pointer to the light sensing interaction effect configuration), [ARKUI_ERROR_CODE_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) will be returned. |

#### Enumeration Type Description

#### ArkUI_ImmersiveStyle

```
enum ArkUI_ImmersiveStyle
```

Enumerates immersive material styles. Different styles correspond to different material parameters, which affect material thickness.

**Since**: 26.0.0

| Enum Item | Description |
| --- | --- |
| ARKUI_IMMERSIVE_STYLE_ULTRA_THIN = 0 | Ultra-thin style, which provides a very strong transparent effect. |
| ARKUI_IMMERSIVE_STYLE_THIN = 1 | Thin style, which provides a strong transparent effect. |
| ARKUI_IMMERSIVE_STYLE_REGULAR = 2 | Regular style, which provides a balanced visual effect. |
| ARKUI_IMMERSIVE_STYLE_THICK = 3 | Thick style, which provides a strong blur effect. |
| ARKUI_IMMERSIVE_STYLE_ULTRA_THICK = 4 | Ultra-thick style, which provides an extremely strong blur effect. |

#### ArkUI_MaterialLevel

```
enum ArkUI_MaterialLevel
```

Enumerates material levels, which are related to device computing power levels.

You can use [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel) to obtain the material level of the current device.

**Since**: 26.0.0

| Enum Item | Description |
| --- | --- |
| ARKUI_MATERIAL_LEVEL_EXQUISITE = 0 | Material level of devices with high-level computing power. |
| ARKUI_MATERIAL_LEVEL_GENTLE = 1 | Material level of devices with mid-level computing power. |
| ARKUI_MATERIAL_LEVEL_SMOOTH = 2 | Material level of devices with low-level computing power. |

#### Function Description

#### OH_ArkUI_NativeModule_GetSystemMaterialSupported()

```
bool OH_ArkUI_NativeModule_GetSystemMaterialSupported()
```

**Description**

Checks whether the current device supports system materials (that is, the built-in material rendering capability of the device system).

If **true** is returned, the [NODE_SYSTEM_MATERIAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-animator#node_system_material) attribute can be used. Otherwise, setting this attribute will not take effect. This configuration item is defined by the device and cannot be modified.

**Since**: 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| bool | Whether the current device supports system materials. The value **true** indicates that the current device supports system materials, and **false** indicates the opposite. |

#### OH_ArkUI_NativeModule_GetGlobalMaterialLevel()

```
ArkUI_MaterialLevel OH_ArkUI_NativeModule_GetGlobalMaterialLevel()
```

**Description**

Obtains the global material level, which is related to the device computing power. This configuration item is defined by the device and cannot be modified.

**Since**: 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_MaterialLevel](#arkui_materiallevel) | Material level of the device. [ARKUI_MATERIAL_LEVEL_EXQUISITE](#arkui_materiallevel) (0): material level for devices with high-level computing power. [ARKUI_MATERIAL_LEVEL_GENTLE](#arkui_materiallevel) (1): material level for devices with medium-level computing power. [ARKUI_MATERIAL_LEVEL_SMOOTH](#arkui_materiallevel) (2): material level for devices with low-level computing power. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_Create()

```
ArkUI_ImmersiveMaterialHandle OH_ArkUI_NativeModule_ImmersiveMaterial_Create(ArkUI_ImmersiveStyle style)
```

**Description**

Creates an immersive material object with a specified style. The material level of the created object follows the global material level, which can be obtained through [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveStyle](#arkui_immersivestyle) style | Material style. Passing an invalid style will cause the setting failure, and the error code [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) will be returned. This style is effective only for the display effect on devices with high- and mid-level computing power, and has no effect on devices with low-level computing power but no error will be reported. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) | Pointer to the created immersive material object. If the creation fails or the material style is invalid, null is returned. The returned object must be released by calling [OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy](#oh_arkui_nativemodule_immersivematerial_destroy) after being used. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy()

```
void OH_ArkUI_NativeModule_ImmersiveMaterial_Destroy(ArkUI_ImmersiveMaterialHandle material)
```

**Description**

Destroys the immersive material object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_SetStyle()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetStyle(ArkUI_ImmersiveMaterialHandle material, ArkUI_ImmersiveStyle style)
```

**Description**

Sets a style for an immersive material object. This attribute is valid only for display effects of devices with high- and mid-level computing power. It does not take effect for devices with low-level computing power, but no error is reported. You can call [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel) to obtain the material level of the current device to determine whether this attribute takes effect.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. If **material** is **NULL**, the API returns the error code [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode). |
| [ArkUI_ImmersiveStyle](#arkui_immersivestyle) style | Material style. Passing an invalid style will cause the setting failure, and the error code [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) will be returned. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** is **NULL** or **style** is invalid). Ensure that a valid material pointer and a valid style enumerated value are passed. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_GetStyle()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetStyle(ArkUI_ImmersiveMaterialHandle material, ArkUI_ImmersiveStyle* style)
```

**Description**

Obtains the style of an immersive material object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| [ArkUI_ImmersiveStyle](#arkui_immersivestyle) style | Pointer to the variable used to receive the material style. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** or **style** is **NULL**). Ensure that both **material** and **style** are valid pointers. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_SetMaterialColor()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetMaterialColor(ArkUI_ImmersiveMaterialHandle material, uint32_t color)
```

**Description**

Sets a material color for an immersive material object. This attribute is valid for the display effects on devices with all computing power levels. You can call [OH_ArkUI_NativeModule_GetGlobalMaterialLevel](#oh_arkui_nativemodule_getglobalmateriallevel) to obtain the material level of the current device to determine whether this attribute takes effect. If this parameter is not set, the default value **0** is used, indicating the transparent color.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. If **material** is **NULL**, the API returns the error code [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode). |
| uint32_t color | Material color, in 0xAARRGGBB format, which takes effect on the display effects of devices with all computing power levels. The value **0** indicates transparent (default value). |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** is **NULL**). Ensure that **material** is a valid pointer. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_GetMaterialColor()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetMaterialColor(ArkUI_ImmersiveMaterialHandle material, uint32_t* color)
```

**Description**

Obtains the material color of an immersive material object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| uint32_t* color | Pointer to the variable used to receive the material color in 0xAARRGGBB format. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** or **color** is **NULL**). Ensure that both **material** and **color** are valid pointers. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_SetApplyShadow()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetApplyShadow(ArkUI_ImmersiveMaterialHandle material, bool applyShadow)
```

**Description**

Sets whether to apply a shadow to an immersive material object. This parameter takes effect for materials of all levels.

If this parameter is set to **true**, the shadow effect in the material takes effect and takes precedence over the common shadow attribute. If this parameter is set to **false**, the common shadow attribute takes effect, and the material has no shadow effect. If this parameter is not set, the default value **true** is used.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| bool applyShadow | Whether to apply a shadow to the material. The value **true** indicates that the material shadow takes effect and takes precedence over the common shadow attribute. The value **false** indicates that the material shadow is not added and the common shadow attribute takes effect. The default value is **true**. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** is **NULL**). Ensure that **material** is a valid pointer. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_GetApplyShadow()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetApplyShadow(ArkUI_ImmersiveMaterialHandle material, bool* applyShadow)
```

**Description**

Obtains whether a shadow is applied to an immersive material object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| bool* applyShadow | Pointer to the variable used to receive whether the shadow is applied. If never explicitly set, this pointer receives the default value **true**. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** or **applyShadow** is **NULL**). Ensure that both **material** and **applyShadow** are valid pointers. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_SetInteractive()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetInteractive(ArkUI_ImmersiveMaterialHandle material, bool interactive)
```

**Description**

Sets whether an immersive material object can be interactively deformed. That is, whether the material generates a visual deformation response during user interaction (such as touch and press). This parameter takes effect for materials of all levels.

If this parameter is set to **true**, the material can be interactively deformed. If this parameter is set to **false**, the material cannot be interactively deformed. If this parameter is not set, the component behavior is followed.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| bool interactive | Whether interactive deformation can be performed for a material. The value **true** indicates that interactive deformation can be performed for a material, and **false** indicates the opposite. If this parameter is not set, the component behavior is followed. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** is **NULL**). Ensure that **material** is a valid pointer. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_GetInteractive()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetInteractive(ArkUI_ImmersiveMaterialHandle material, bool* interactive)
```

**Description**

Obtains whether an immersive material object can be interactively deformed. You are advised to call [OH_ArkUI_NativeModule_ImmersiveMaterial_SetInteractive](#oh_arkui_nativemodule_immersivematerial_setinteractive) to set this attribute before calling this API. If this attribute has never been set, [ARKUI_ERROR_CODE_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) will be returned.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. If **material** is **NULL**, the API returns the error code [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode). |
| bool* interactive | Pointer to the variable used to receive whether the material supports interactive deformation. If **interactive** is **NULL**, the API returns the error code [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode). |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** or **interactive** is **NULL**). Ensure that both **material** and **interactive** are valid pointers. Returns [ARKUI_ERROR_CODE_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if this attribute has never been set. Call **OH_ArkUI_NativeModule_ImmersiveMaterial_SetInteractive** to set this attribute before obtaining it. |

#### OH_ArkUI_NativeModule_LightEffectOptions_Create()

```
ArkUI_LightEffectOptionsHandle OH_ArkUI_NativeModule_LightEffectOptions_Create()
```

**Description**

Creates a light sensing interaction effect configuration object, which is used to configure the effect of highlighted feedback upon touch for an immersive material. The default color is white (0xffffffff). After the creation is complete, you need to call [OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect](#oh_arkui_nativemodule_immersivematerial_setlighteffect) to set the configuration object to the immersive material object for the configuration to take effect.

**Since**: 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_LightEffectOptionsHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle) | Pointer to the created light sensing interaction effect configuration object. The returned object must be released by calling [OH_ArkUI_NativeModule_LightEffectOptions_Destroy](#oh_arkui_nativemodule_lighteffectoptions_destroy) after being used. |

#### OH_ArkUI_NativeModule_LightEffectOptions_Destroy()

```
void OH_ArkUI_NativeModule_LightEffectOptions_Destroy(ArkUI_LightEffectOptionsHandle options)
```

**Description**

Destroys the light sensing interaction effect configuration object.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_LightEffectOptionsHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle) options | Pointer to the light sensing interaction effect configuration object. |

#### OH_ArkUI_NativeModule_LightEffectOptions_SetColor()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_LightEffectOptions_SetColor(ArkUI_LightEffectOptionsHandle options, uint32_t color)
```

**Description**

Sets a color for the light sensing interaction effect. If this parameter is not set, the default color is white (0xffffffff).

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_LightEffectOptionsHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle) options | Pointer to the light sensing interaction effect configuration object. |
| uint32_t color | Color of the light sensing interaction effect, in 0xAARRGGBB format. If this parameter is not set, the default color is white (0xffffffff). |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**options** is **NULL**). Ensure that **options** is a valid pointer. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect(ArkUI_ImmersiveMaterialHandle material, const ArkUI_LightEffectOptionsHandle options)
```

**Description**

Sets the light sensing interaction effect for an immersive material object, that is, the light reflection on the material surface that dynamically changes with user interaction. This parameter takes effect for materials of all levels.

If a null pointer is passed, the light sensing interaction effect is disabled, which applies to scenarios of purely presentational material surfaces. If a non-null pointer is passed, the light sensing interaction effect is enabled using the configuration parameters, which applies to scenarios of interactive components that require enhanced touch and visual feedback. If this API is not called, the light sensing interaction effect follows the component's behavior.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| const [ArkUI_LightEffectOptionsHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-lighteffectoptionshandle) options | Pointer to the light sensing interaction effect configuration object. A null pointer disables the light sensing interaction effect, and a non-null enables it. A non-null pointer must be created through [OH_ArkUI_NativeModule_LightEffectOptions_Create](#oh_arkui_nativemodule_lighteffectoptions_create). |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** is **NULL**). Ensure that **material** is a valid pointer. |

#### OH_ArkUI_NativeModule_ImmersiveMaterial_GetLightEffectColor()

```
ArkUI_ErrorCode OH_ArkUI_NativeModule_ImmersiveMaterial_GetLightEffectColor(ArkUI_ImmersiveMaterialHandle material, uint32_t* color)
```

**Description**

Obtains the color of the light sensing interaction effect for an immersive material object.

This API can successfully obtain the color value only after [OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect](#oh_arkui_nativemodule_immersivematerial_setlighteffect) is called to set a non-null pointer to the light sensing interaction effect. If the light sensing interaction effect has never been set or has been disabled (by passing a null pointer to the light sensing interaction effect configuration), [ARKUI_ERROR_CODE_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) will be returned.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_ImmersiveMaterialHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-immersivematerialhandle) material | Pointer to the immersive material object. |
| uint32_t* color | Pointer to the variable used to receive the light sensing interaction effect color in 0xAARRGGBB format. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) | Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs (**material** or **color** is **NULL**). Ensure that both **material** and **color** are valid pointers. Returns [ARKUI_ERROR_CODE_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the light sensing interaction effect has never been set or has been disabled. Call **OH_ArkUI_NativeModule_ImmersiveMaterial_SetLightEffect** first to set a non-null light sensing interaction effect configuration pointer before obtaining the color. |
