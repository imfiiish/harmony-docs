---
title: "slider.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-slider-h
fileName: capi-slider-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:58:55"
---
# slider.h

#### Overview

Defines **Slider** node types for **NativeNode** APIs.

**File to include:** <arkui/node_attributes/slider.h>

**Library:** libace_ndk.z.so

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Since:** 12

**Related module:** [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Sample:** [NativeTypeSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeTypeSample)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ArkUI_SliderBlockStyle](#arkui_sliderblockstyle) | ArkUI_SliderBlockStyle | Enumerates the slider block styles. |
| [ArkUI_SliderDirection](#arkui_sliderdirection) | ArkUI_SliderDirection | Enumerates the scroll directions of the slider. |
| [ArkUI_SliderStyle](#arkui_sliderstyle) | ArkUI_SliderStyle | Enumerates the display styles of the slider block and track. |

#### Enum Description

#### ArkUI_SliderBlockStyle

```
enum ArkUI_SliderBlockStyle
```

**Description**

Enumerates the slider block styles.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_SLIDER_BLOCK_STYLE_DEFAULT = 0 | Uses the default slider (circle). |
| ARKUI_SLIDER_BLOCK_STYLE_IMAGE = 1 | Uses an image resource as the slider. |
| ARKUI_SLIDER_BLOCK_STYLE_SHAPE = 2 | Uses a custom shape as the slider. |

#### ArkUI_SliderDirection

```
enum ArkUI_SliderDirection
```

**Description**

Enumerates the scroll directions of the slider.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_SLIDER_DIRECTION_VERTICAL = 0 | Vertical. |
| ARKUI_SLIDER_DIRECTION_HORIZONTAL = 1 | Horizontal. |

#### ArkUI_SliderStyle

```
enum ArkUI_SliderStyle
```

**Description**

Enumerates the display styles of the slider and track.

**Since:** 12

| Value | Description |
| --- | --- |
| ARKUI_SLIDER_STYLE_OUT_SET = 0 | The slider is on the track. |
| ARKUI_SLIDER_STYLE_IN_SET = 1 | The slider is in the track. |
| ARKUI_SLIDER_STYLE_NONE = 2 | There is no slider. |
