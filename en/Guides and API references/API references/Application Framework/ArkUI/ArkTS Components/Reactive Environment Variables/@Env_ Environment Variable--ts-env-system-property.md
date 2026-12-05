---
title: "@Env: Environment Variable"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property
fileName: ts-env-system-property
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Reactive Environment Variables"
updated: "2026-12-02 11:56:18"
---
# @Env: Environment Variable

The **@Env** decorator is used to obtain system environment variables, helping you sense system environment changes and dynamically adjust the UI display.

The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.

For details about the developer guide, see [@Env Developer Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property).

#### @Env

Env<T>(key: SystemEnvKey<T> | SystemProperties): PropertyDecorator

Obtains system environment variables. Before API version 26.0.0, only the **SystemProperties** enum can be passed in. Since API version 26.0.0, the [SystemEnvKey<T>](#systemenvkeyt) class or the [SystemProperties](#systemproperties) enum can be passed in as the parameter.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| key | SystemEnvKey<T> \| SystemProperties | Yes | Environment variable key. |

**Return value**

| Type | Description |
| --- | --- |
| PropertyDecorator | Property decorator. You do not need to pay attention to this return value. |

**Example**

```
import { uiObserver } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  // @Env reads the system environment variable.
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
        Text(`breakpoint height ${this.breakpoint.heightBreakpoint}`)
        Text(`breakpoint width ${this.breakpoint.widthBreakpoint}`)
    }
  }
}
```

#### EnvDecorator

type EnvDecorator = (value: SystemProperties) => PropertyDecorator

Defines the **EnvDecorator** property decorator type.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [SystemProperties](#systemproperties) | Mandatory | Environment variable attribute name, used to specify the system environment variable to obtain. |

**Return value**

| Type | Description |
| --- | --- |
| PropertyDecorator | Property decorator. You do not need to care about this return value. |

**Error codes**

For details, see [Environment Variable Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-env).

| ID | Error Message |
| --- | --- |
| 140000 | Invalid key for @Env |

#### SystemProperties

Defines the environment variable enum values, which are used to obtain system environment variables through the [@Env](#env) decorator.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| BREAK_POINT | 'system.arkui.breakpoint' | Variable parameter of [@Env](#env). You can obtain a [WindowSizeLayoutBreakpointInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-observer#windowsizelayoutbreakpointinfo22) instance through **@Env(SystemProperties.BREAK_POINT)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the size layout breakpoint information of the window where the current custom component is located. **Atomic service API:** This API can be used in atomic services since API version 22. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_SIZE23+ | 'system.window.size' | Variable parameter of [@Env](#env). You can obtain a [SizeInVP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#sizeinvp23) instance through **@Env(SystemProperties.WINDOW_SIZE)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the size information of the window where the current custom component is located, in vp. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_SIZE_PX23+ | 'system.window.size.px' | Variable parameter of [@Env](#env). You can obtain a [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#size7) instance through **@Env(SystemProperties.WINDOW_SIZE_PX)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the size information of the window where the current custom component is located, in px. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_AVOID_AREA23+ | 'system.window.avoidarea' | Variable parameter of [@Env](#env). You can obtain a [UIEnvWindowAvoidAreaInfoVP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#uienvwindowavoidareainfovp23) instance through **@Env(SystemProperties.WINDOW_AVOID_AREA)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the avoid area information of the window where the current custom component is located, in vp. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_AVOID_AREA_PX23+ | 'system.window.avoidarea.px' | Variable parameter of [@Env](#env). You can obtain a [UIEnvWindowAvoidAreaInfoPX](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#uienvwindowavoidareainfopx23) instance through **@Env(SystemProperties.WINDOW_AVOID_AREA_PX)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the avoid area information of the window where the current custom component is located, in px. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |

#### SystemEnvKey<T>

Defines the type corresponding to the system environment variable key.

#### Attributes

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | T | No | Yes | Data type of the system environment variable key. The default value is **undefined**. |

#### constructor

protected constructor()

Creates an instance of this class.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### WritableSystemEnvKey<T>

Defines a writable system environment variable key, which inherits from [SystemEnvKey<T>](#systemenvkeyt).

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### ReadonlySystemEnvKey<T>

Defines a read-only system environment variable key, which inherits from [SystemEnvKey<T>](#systemenvkeyt).

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### WritableEnvKey

Defines the set of writable system environment variable keys, which are used to obtain the corresponding system environment variables through the **@Env** decorator. You can use the [env](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-env#env) method in [WithEnv](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-env) to set local environment variable values to affect the rendering of descendant components. For details, see [Example 2: Setting Local Layout Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-env#example-2-setting-local-layout-direction).

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| DIRECTION | [WritableSystemEnvKey](#writablesystemenvkeyt)<Direction> | Yes | No | [@Env](#env) variable parameter. The value of the [Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#direction) enum type can be obtained through **@Env(WritableEnvKey.DIRECTION)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the layout direction of the screen where the window is located. |
| FONT_SCALE | [WritableSystemEnvKey](#writablesystemenvkeyt)<number> | Yes | No | [@Env](#env) variable parameter. A value of the number type can be obtained through **@Env(WritableEnvKey.FONT_SCALE)**. The value has no upper limit, and values less than or equal to 0 are treated as 0. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to provide a local font scale factor for descendant components. |

#### ReadonlyEnvKey

Defines the set of read-only system environment variable keys, which are used to obtain the corresponding system environment variables through the **@Env** decorator.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| WINDOW_AVOID_AREA | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<window.UIEnvWindowAvoidAreaInfoVP> | Yes | No | [@Env](#env) variable parameter. A [UIEnvWindowAvoidAreaInfoVP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#uienvwindowavoidareainfovp23) instance can be obtained through **@Env(ReadonlyEnvKey.WINDOW_AVOID_AREA)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the avoid area information of the window where the current custom component is located, in vp. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_AVOID_AREA_PX | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<window.UIEnvWindowAvoidAreaInfoPX> | Yes | No | [@Env](#env) variable parameter. A [UIEnvWindowAvoidAreaInfoPX](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#uienvwindowavoidareainfopx23) instance can be obtained through **@Env(ReadonlyEnvKey.WINDOW_AVOID_AREA_PX)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the avoid area information of the window where the current custom component is located, in px. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_SIZE | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<window.SizeInVP> | Yes | No | [@Env](#env) variable parameter. A [SizeInVP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#sizeinvp23) instance can be obtained through **@Env(ReadonlyEnvKey.WINDOW_SIZE)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the size information of the window where the current custom component is located, in vp. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_SIZE_PX | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<window.Size> | Yes | No | [@Env](#env) variable parameter. A [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#size7) instance can be obtained through **@Env(ReadonlyEnvKey.WINDOW_SIZE_PX)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the size information of the window where the current custom component is located, in px. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_DISPLAY_ID | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<number> | Yes | No | [@Env](#env) variable parameter. A value of the number type can be obtained through **@Env(ReadonlyEnvKey.WINDOW_DISPLAY_ID)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the screen ID of the window where the current custom component is located. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_SYSTEM_DENSITY | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<number> | Yes | No | [@Env](#env) variable parameter. A value of the number type can be obtained through **@Env(ReadonlyEnvKey.WINDOW_SYSTEM_DENSITY)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain the system display size scale factor of the window where the current custom component is located. This parameter is a floating-point number, with a value range of [0.5, 4.0] or -1.0. 4.0 indicates the maximum display size scale factor that the window can display, and -1.0 indicates that the window uses the system display size scale factor. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| WINDOW_IS_FOCUSED | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<boolean> | Yes | No | [@Env](#env) variable parameter. A value of the boolean type can be obtained through **@Env(ReadonlyEnvKey.WINDOW_IS_FOCUSED)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain whether the window where the current custom component is located is in the focused state. true indicates that it is currently in the focused state, and false indicates that it is currently not in the focused state. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. |
| WINDOW_IS_HIGHLIGHTED | [ReadonlySystemEnvKey](#readonlysystemenvkeyt)<boolean> | Yes | No | [@Env](#env) variable parameter. A value of the boolean type can be obtained through **@Env(ReadonlyEnvKey.WINDOW_IS_HIGHLIGHTED)**. When this decorator is declared in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), it is used to obtain whether the window where the current custom component is located is in the highlighted state. true indicates that it is currently in the highlighted state, and false indicates that it is currently not in the highlighted state. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. |
