---
title: "@ohos.multimodalInput.pointer (Mouse Cursor and Cursor-Type Peripherals)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pointer
fileName: js-apis-pointer
lang: en
section: "Guides and API references > API references > System > Basic Functions > Input Kit > ArkTS APIs"
updated: "2026-12-02 12:01:55"
---
# @ohos.multimodalInput.pointer (Mouse Cursor and Cursor-Type Peripherals)

This module provides the management functions of the mouse cursor and cursor-type peripherals, used to query and set the related properties of the mouse cursor and cursor-type peripherals.

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### pointer.setPointerVisible

setPointerVisible(visible: boolean, callback: AsyncCallback<void>): void

Sets the cursor visibility state, which applies to all windows of the current process. The actual display/hidden effect of the cursor on the screen is also affected by the rendering service process. This API uses an asynchronous callback.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| visible | boolean | Yes | Whether the mouse pointer is visible in the current window. The value **true** indicates that the mouse pointer is visible, and the value **false** indicates the opposite. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**. Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. Applicable version: 18+ |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Setting Mouse Pointer Visibility
            pointer.setPointerVisible(true, (error: BusinessError) => {
              if (error) {
                console.error(`Failed to set pointer cursor visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                return;
              }
              console.info(`Succeeded in setting pointer cursor visible.`);
            });
          } catch (error) {
            console.error(`Failed to set pointer cursor visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        });
    }
  }
}
```

#### pointer.setPointerVisible

setPointerVisible(visible: boolean): Promise<void>

Sets the cursor visibility state, which applies to all windows of the current process. The actual display/hidden effect of the cursor on the screen is also affected by the rendering service process. This API uses a promise to return the result asynchronously.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| visible | boolean | Yes | Whether the mouse pointer is visible in the current window. The value **true** indicates that the mouse pointer is visible, and the value **false** indicates the opposite. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. Applicable version: 18+ |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Setting Mouse Pointer Visibility
            pointer.setPointerVisible(false).then(() => {
              console.info(`Succeeded in setting pointer cursor visible.`);
            }).catch((error: BusinessError) => {
              console.error(`Failed to set pointer cursor, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            })
          } catch (error) {
            console.error(`Failed to set pointer cursor, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.setPointerVisibleSync10+

setPointerVisibleSync(visible: boolean): void

Sets the cursor visibility state, which applies to all windows of the current process. The actual display/hidden effect of the cursor on the screen is also affected by the rendering service process. This API is called synchronously.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| visible | boolean | Yes | Whether the mouse pointer is visible in the current window. The value **true** indicates that the mouse pointer is visible, and the value **false** indicates the opposite. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Synchronously sets the visibility of the mouse pointer
            pointer.setPointerVisibleSync(false);
            console.info(`Succeeded in setting pointer cursor visible.`);
          } catch (error) {
            console.error(`Failed to set pointer cursor visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.isPointerVisible

isPointerVisible(callback: AsyncCallback<boolean>): void

Obtains the display/hidden state of the current window. This state reflects the cursor display/hidden state set by the multimodal process for the process where this window resides, rather than the real cursor display/hidden situation. Whether the cursor is correctly displayed or hidden is also affected by the rendering service process. This API uses an asynchronous callback.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**, and **data** is the visible status of the mouse pointer (**true** if visible and **false** if invisible). Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Checks whether the mouse pointer is visible
            pointer.isPointerVisible((error: BusinessError, visible: boolean) => {
              if (error) {
                console.error(`Failed to get pointer visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                return;
              }
              console.info(`Succeeded in getting pointer visible, visible: ${JSON.stringify(visible)}.`);
            });
          } catch (error) {
            console.error(`Failed to get pointer visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.isPointerVisible

isPointerVisible(): Promise<boolean>

Obtains the display/hidden state of the current window. This state reflects the cursor display/hidden state set by the multimodal process for the process where this window resides, rather than the real cursor display/hidden situation. Whether the cursor is correctly displayed or hidden is also affected by the rendering service process. This API uses a promise to return the result asynchronously.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. **true** is returned if the mouse pointer is visible; **false** is returned if the mouse pointer is hidden. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Checks whether the mouse pointer is visible
            pointer.isPointerVisible().then((visible: boolean) => {
              console.info(`Succeeded in getting pointer visible, visible: ${JSON.stringify(visible)}.`);
            }).catch((error: BusinessError) => {
              console.error(`Failed to get pointer, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            })
          } catch (error) {
            console.error(`Failed to get pointer visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.isPointerVisibleSync10+

isPointerVisibleSync(): boolean

Obtains the display/hidden state of the current window. This state reflects the cursor display/hidden state set by the multimodal process for the process where this window resides, rather than the real cursor display/hidden situation. Whether the cursor is correctly displayed or hidden is also affected by the rendering service process. This API is called synchronously.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Return value**

| Type | Description |
| --- | --- |
| boolean | Visible status of the mouse pointer. The value **true** indicates that the mouse pointer is visible, and the value **false** indicates the opposite. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            let visible: boolean = pointer.isPointerVisibleSync();
            console.info(`Succeeded in getting pointer visible, visible: ${JSON.stringify(visible)}.`);
          } catch (error) {
            console.error(`Failed to get pointer visible, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.getPointerStyle

getPointerStyle(windowId: number, callback: AsyncCallback<PointerStyle>): void

Obtains the mouse pointer style type of a specified window. This API can obtain only the mouse pointer style type of windows within the current application process. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than or equal to **-1**. The value **-1** indicates the global window. If the window ID is valid and the corresponding window exists, the mouse pointer style of the window is returned. If the window ID is valid but the window does not exist, the global mouse pointer style is returned by default. If the mouse pointer style is set for a non-existent window through [setPointerStyle](#pointersetpointerstyle), this API can obtain the mouse pointer style properly. |
| callback | AsyncCallback<[PointerStyle](#pointerstyle)> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**, and **data** is the mouse pointer style type. Otherwise, **err** is an error object. In specific scenarios (obtaining the style on a window with a custom pointer style), **DEVELOPER_DEFINED_ICON** is returned. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // Obtains the most recent window in the application.
          window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
            if (error) {
              console.error(`Failed to obtain the top window, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              return;
            }
            let windowId = win.getWindowProperties().id;
            if (windowId < 0) {
              console.info(`Invalid windowId.`);
              return;
            }
            try {
              // Obtains the mouse pointer style.
              pointer.getPointerStyle(windowId, (error: BusinessError, style: pointer.PointerStyle) => {
                if (error) {
                  console.error(`Failed to get pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                  return;
                }
                console.info(`Succeeded in getting pointer style, style: ${JSON.stringify(style)}.`);
              });
            } catch (error) {
              console.error(`Failed to get pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            }
          });
        })
    }
  }
}
```

#### pointer.getPointerStyle

getPointerStyle(windowId: number): Promise<PointerStyle>

Obtains the mouse pointer style type. This API can obtain only the mouse pointer style type of windows within the current application process. This API uses a promise to return the result.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than or equal to **-1**. The value **-1** indicates the global window. If the window ID is valid and the corresponding window exists, the mouse pointer style of the window is returned. If the window ID is valid but the window does not exist, the global mouse pointer style is returned by default. If the mouse pointer style is set for a non-existent window through [setPointerStyle](#pointersetpointerstyle-1), this API can obtain the mouse pointer style properly. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PointerStyle](#pointerstyle)> | Promise object, which is used to return the mouse pointer style. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // Obtains the most recent window in the application.
          window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
            if (error.code) {
              console.error(`Failed to obtain the top window, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              return;
            }
            let windowId = win.getWindowProperties().id;
            if (windowId < 0) {
              console.info(`Invalid windowId.`);
              return;
            }
            try {
              // Obtains the mouse pointer style.
              pointer.getPointerStyle(windowId).then((style: pointer.PointerStyle) => {
                console.info(`Succeeded in getting pointer style, style: ${JSON.stringify(style)}.`);
              }).catch((error: BusinessError) => {
                console.error(`Failed to get pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              });
            } catch (error) {
              console.error(`Failed to get pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            }
          });
        })
    }
  }
}
```

#### pointer.getPointerStyleSync10+

getPointerStyleSync(windowId: number): PointerStyle

Queries the mouse pointer style type of a specified window, such as east arrow, west arrow, south arrow, and north arrow. This API can obtain only the mouse pointer style type of windows within the current application process.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than or equal to **-1**. The value **-1** indicates the global window. If the window ID is valid and the corresponding window exists, the mouse pointer style of the window is returned. If the window ID is valid but the window does not exist, the global mouse pointer style is returned by default. If the mouse pointer style is set for a non-existent window through [setPointerStyleSync](#pointersetpointerstylesync10), this API can obtain the mouse pointer style properly. |

**Return value**

| Type | Description |
| --- | --- |
| [PointerStyle](#pointerstyle) | Mouse pointer style. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          let windowId = -1;
          try {
            let style: pointer.PointerStyle = pointer.getPointerStyleSync(windowId);
            console.info(`Succeeded in getting pointer style, style: ${JSON.stringify(style)}.`);
          } catch (error) {
            console.error(`Failed to get pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.setPointerStyle

setPointerStyle(windowId: number, pointerStyle: PointerStyle, callback: AsyncCallback<void>): void

Sets the mouse pointer style type for a specified window. This API can set only the mouse pointer style type of windows within the current application process. For details about how to set the mouse pointer style type of the host window through the **UIExtensionAbility** process, see [setCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-cursorcontroller#setcursor12). This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than or equal to 0. If the window ID is valid and the corresponding window exists, the mouse pointer style of the window can be set properly. If the window ID is valid but the window does not exist, the mouse pointer style can also be set properly. The result can be obtained through [getPointerStyle](#pointergetpointerstyle). |
| pointerStyle | [PointerStyle](#pointerstyle) | Yes | Pointer style. Do not pass **DEVELOPER_DEFINED_ICON**. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**. Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // Obtains the most recent window in the application.
          window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
            if (error.code) {
              console.error(`Failed to obtain the top window, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              return;
            }
            let windowId = win.getWindowProperties().id;
            if (windowId < 0) {
              console.info(`Invalid windowId.`);
              return;
            }
            try {
              // Sets the mouse pointer style.
              pointer.setPointerStyle(windowId, pointer.PointerStyle.CROSS, error => {
                console.info(`Succeeded in setting pointer style.`);
              });
            } catch (error) {
              console.error(`Failed to set pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            }
          });
        })
    }
  }
}
```

#### pointer.setPointerStyle

setPointerStyle(windowId: number, pointerStyle: PointerStyle): Promise<void>

Sets the mouse pointer style type for a specified window. This API can set only the mouse pointer style type of windows within the current application process. For details about how to set the mouse pointer style type of the host window through the **UIExtensionAbility** process, see [setCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-cursorcontroller#setcursor12). This uses a promise to return the result.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than or equal to 0. If the window ID is valid and the corresponding window exists, the mouse pointer style of the window can be set properly. If the window ID is valid but the window does not exist, the mouse pointer style can also be set properly. The result can be obtained through [getPointerStyle](#pointergetpointerstyle-1). |
| pointerStyle | [PointerStyle](#pointerstyle) | Yes | Pointer style. DEVELOPER_DEFINED_ICON cannot be passed as a parameter. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // Obtains the most recent window in the application.
          window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
            if (error.code) {
              console.error(`Failed to obtain the top window, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              return;
            }
            let windowId = win.getWindowProperties().id;
            if (windowId < 0) {
              console.info(`Invalid windowId.`);
              return;
            }
            try {
              // Sets the mouse pointer style.
              pointer.setPointerStyle(windowId, pointer.PointerStyle.CROSS).then(() => {
                console.info(`Succeeded in setting pointer style.`);
              }).catch((error: BusinessError) => {
                console.error(`Failed to set pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              });
            } catch (error) {
              console.error(`Failed to set pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            }
          });
        })
    }
  }
}
```

#### pointer.setPointerStyleSync10+

setPointerStyleSync(windowId: number, pointerStyle: PointerStyle): void

Sets the mouse pointer style type for a specified window and returns the result synchronously. This API can set only the mouse pointer style type of windows within the current application process. For details about how to set the mouse pointer style type of the host window through the **UIExtensionAbility** process, see [setCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-cursorcontroller#setcursor12).

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than or equal to 0. If the window ID is valid and the corresponding window exists, the mouse pointer style of the window can be set properly. If the window ID is valid but the window does not exist, the mouse pointer style can also be set properly. The result can be obtained through [getPointerStyleSync](#pointergetpointerstylesync10). |
| pointerStyle | [PointerStyle](#pointerstyle) | Yes | Pointer style. DEVELOPER_DEFINED_ICON cannot be passed as a parameter. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // Obtains the most recent window within the application.
          window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
            if (error.code) {
              console.error(`Failed to obtain the top window, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              return;
            }
            let windowId = win.getWindowProperties().id;
            if (windowId < 0) {
              console.info(`Invalid windowId.`);
              return;
            }
            try {
              // Synchronously sets the mouse pointer style.
              pointer.setPointerStyleSync(windowId, pointer.PointerStyle.CROSS);
              console.info(`Succeeded in setting pointer style.`);
            } catch (error) {
              console.error(`Failed to set pointer style, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            }
          });
        })
    }
  }
}
```

#### PrimaryButton10+

Type of the primary mouse button.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

| Name | Value | Description |
| --- | --- | --- |
| LEFT | 0 | Left button. |
| RIGHT | 1 | Right button. |

#### RightClickType10+

Enumerates shortcut menu triggering modes.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

| Name | Value | Description |
| --- | --- | --- |
| TOUCHPAD_RIGHT_BUTTON | 1 | Tapping the right-button area of the touchpad. |
| TOUCHPAD_LEFT_BUTTON | 2 | Tapping the left-button area of the touchpad. |
| TOUCHPAD_TWO_FINGER_TAP | 3 | Tapping or pressing the touchpad with two fingers. |
| TOUCHPAD_TWO_FINGER_TAP_OR_RIGHT_BUTTON20+ | 4 | Tapping or pressing the touchpad with two fingers, or tapping the right-button area of the touchpad. |
| TOUCHPAD_TWO_FINGER_TAP_OR_LEFT_BUTTON20+ | 5 | Tapping or pressing the touchpad with two fingers, or tapping the left-button area of the touchpad. |

#### PointerStyle

Mouse pointer style types.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

| Name | Value | Description | Legend |
| --- | --- | --- | --- |
| DEFAULT | 0 | Default | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/P5Pg3mz3QweNNURbr_J6Lg/en-us_image_0000002828671837.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=B019BA5A676EF2357809B5E42279B6CF36B79EB49D3C36A3768B07D3DC06D403) |
| EAST | 1 | East arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/DSF-njQBSRmWsOsb98jI0w/en-us_image_0000002800271950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB74C14DAD7BE25D760D8C31B4E586FEE09FD001169C4FB2FCEABB48785AAAA6) |
| WEST | 2 | West arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/fctwDW1STxCuVJT0LiVfcQ/en-us_image_0000002800112014.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=686ABE7CE0B9E9E4C68A2AE5FEC20B1495FB5DB5DDC18CC6359E187EA4B022D2) |
| SOUTH | 3 | South arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/TU1SSTxMTq2s-40RrSZk2A/en-us_image_0000002828551903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0CF5DEAD46B1785E147CCDB09720074DCAF9E8CCA7DBADBC6C7979CE339878A) |
| NORTH | 4 | North arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/qifcwCQnRZyLproKCCZ1SA/en-us_image_0000002828671839.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=0904FA1F2957E12DC2F5BA7A74C90A8E585D6DEC3A0918D31A5300F4AD0F654D) |
| WEST_EAST | 5 | West-east arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/ArAm0qLeRLK60iHVmP_WZg/en-us_image_0000002800271952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DC4775127ACFE321E718C8CC14072A643F8DE1A9C71D1BFF9CB45A55FB0F64A) |
| NORTH_SOUTH | 6 | North-south arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/AzrbMD66S--AbxegOtEdtA/en-us_image_0000002800112016.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=189CB4F9C65FDE8ED340319809C44BFF0A9461732B70ED0383A29DCC30982C13) |
| NORTH_EAST | 7 | North-east arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/59cMCQuuSO6tttAWIoNMPw/en-us_image_0000002828551905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=88A5AC97FC593A1F60A64FBEBEB490B7F89301290772C22ACA008B00627F8B71) |
| NORTH_WEST | 8 | North-west arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/zCIBqEkVRi-juRNPmrllUQ/en-us_image_0000002828671841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B804E51D45D4D69C5DA5EA91974CB94F17AE4682142FB3A1035738E1C98D6AD) |
| SOUTH_EAST | 9 | South-east arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/bS76x6kHTPOazYLjmUdlhw/en-us_image_0000002800271954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=2931FB52787DCD2010B631C2671D8B3A36AF46A0EAF3A540FEC804B78790BF0B) |
| SOUTH_WEST | 10 | South-west arrow | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/vtLQE94ES1yWGyZY520oyA/en-us_image_0000002800112018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5ED52F0B28274647C68016E39591F1CA44FD8CFEBF7E726D3CDF98C0353A97B) |
| NORTH_EAST_SOUTH_WEST | 11 | North-east and south-west adjustment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/J_TawEKrQSuiKhe8YOwLkA/en-us_image_0000002828551907.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=C000D9535A986006067337F4D78181CAB8AE1738AF8C7018B7E4940B8D3487EE) |
| NORTH_WEST_SOUTH_EAST | 12 | North-west and south-east adjustment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/7SsGolJJTECLOg0sAU8cCg/en-us_image_0000002828671843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=1550C721C9D00C0A0BD1FF6D043E4C014B30F18DE35CB245A4B4ED365992AF1D) |
| CROSS | 13 | Cross (accurate selection) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/GExA_j5GSaedqgaMqzBnAQ/en-us_image_0000002800271956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A8BB46902FE9038AB51E7F4280BAEBC77267EDCEC951EB12293076348354966) |
| CURSOR_COPY | 14 | Copy | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/RtMjfMeiTmaQx8XgCOQ0Qw/en-us_image_0000002800112020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=35BD1457A62F22F9B5180FE851DE08A7D6BB93B38707AB3314AA231195D4C356) |
| CURSOR_FORBID | 15 | Forbid | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/fahiXIbbQfaEtdcP8V4LNQ/en-us_image_0000002828551909.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC9271EB7DC673A6AF7C9579462FBCDE779A9CC1C4A2C4AFDF96C50E07167FDB) |
| COLOR_SUCKER | 16 | Color picker | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/STywGp2QQOiPHtSRqu9DOA/en-us_image_0000002828671845.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A7252391F165DFE369842E1D97B0D124539C702C20104A621C104B3F71F084) |
| HAND_GRABBING | 17 | Grabbing hand | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/Ha4Qy7bKQqyPhGAtuvTgHw/en-us_image_0000002800271958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=811E308714C677C5420DE7152F6DF04F965DEBB8A2A03378BFD11A7C5E2C7B45) |
| HAND_OPEN | 18 | Opening hand | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/xS7XGdxQTwK115dJmLNMyw/en-us_image_0000002800112022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=37C836087FAE15B883394ED4B239A3C69EF96C990445841AFB0164993138AEAD) |
| HAND_POINTING | 19 | Hand pointer. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/8KVU7UwcTUenDJ5AbxlrPg/en-us_image_0000002828551911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=D76A902AE8589DD1ABEEEF7C533F24B5FCB29B7EA8997EE77E0D26D34F949165) |
| HELP | 20 | Help | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/7xcRYyzZTOGE39SETjvKag/en-us_image_0000002828671847.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=17E62D86C34CA0C09D2D7D76C516B4903C0739DA7FDF1353905213BC36AF0CEC) |
| MOVE | 21 | Move | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/sPc2TnW_QumzNZhw197wWg/en-us_image_0000002800271960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=344A694CBDB28BF2FC5DDAC9EF4BFBB125AD59B928E8A695477AD149DA69C1CE) |
| RESIZE_LEFT_RIGHT | 22 | Left and right resizing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/mR3bGSpPSwG5DXx45m3nCw/en-us_image_0000002800112024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=19963F0554A871CADC3514C337A5DEBE2218F190C467C63B146934C1420D57AC) |
| RESIZE_UP_DOWN | 23 | Up and down resizing | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/uBZSeydKSHqVHmmmc8wxgQ/en-us_image_0000002828551913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6B855F639A5BDC008A2D482AEDA061305FD6381A157D543532602FF5E547456) |
| SCREENSHOT_CHOOSE | 24 | Screenshot crosshair | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/jhdVi9e1TLme-rVm1A7YlQ/en-us_image_0000002828671849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E948386BB654D1C984B8F8D7272420461BA8609542C6CE63564C91C94ED8999) |
| SCREENSHOT_CURSOR | 25 | Screenshot | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/SqZhkhljQLCIByIrJzvBwQ/en-us_image_0000002800271962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=C62458F456939F5B85C47F2333856A3EE7203419A916AC3FD90710AB5DC1C96D) |
| TEXT_CURSOR | 26 | Text selection | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/FTucm_MORO2RF5t1yw4jFA/en-us_image_0000002800112026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=556DF04A6D37291320E97EFFCF186E9BEFFFA24E3548FDA4460296DC4F3227BC) |
| ZOOM_IN | 27 | Zoom in | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/QOwY08gdQBq8b49wP1dY4w/en-us_image_0000002828551915.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCAFA54B1E416C6EEA0E3DD32924C14E33EB7585E70A663D08E540E51FC364ED) |
| ZOOM_OUT | 28 | Zoom out | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/ZpOc507pTJC0w-iNkO0G3g/en-us_image_0000002828671851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=44A8B4E74EB29249C8AC533AFC551649BA2B4E622F7E8F1C712225F9E6D4B3FA) |
| MIDDLE_BTN_EAST | 29 | Scrolling east | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/aEnfVPwjQpuAxXqbNI4VrQ/en-us_image_0000002800271964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=364B0656B7603D8CAEFAEF3B56F927BE213316026340273875380BFB35697571) |
| MIDDLE_BTN_WEST | 30 | Scrolling west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/7FGPNBDnSK-vjPvMsqQzmg/en-us_image_0000002800112028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AD3A5FA864087EC8654AA0F2918C2BF82B27565181E9089690AE7DAFC9F172B) |
| MIDDLE_BTN_SOUTH | 31 | Scrolling south | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/g7x40wtoT9Cr0BoiI4aX3g/en-us_image_0000002828551917.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB6C1FF1BDE73B4BCB2ACE5D51DA062223CE70243714170D331C3257CC8404A7) |
| MIDDLE_BTN_NORTH | 32 | Scrolling north | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/j1I6h8-pSRSRPRoQHkjM3A/en-us_image_0000002828671853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F3507905E9CFD79474D7BBE68A14096307A5764D805710858900E35CCA79DA6) |
| MIDDLE_BTN_NORTH_SOUTH | 33 | Scrolling north-south | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/W0fk2NzWShqrLYZo9QLU4A/en-us_image_0000002800271966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A7D20BBE2001BB6CE054B9A30D83AD859760A256835519F0543E20948222517) |
| MIDDLE_BTN_NORTH_EAST | 34 | Scrolling north-east | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/0vMb45kXStieZ0Z0fH4ucw/en-us_image_0000002800112030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC8ED6D85CA21FF4CEFDDC76E07064C1A66C45FEFABC7BB04677A5E5E5722F4B) |
| MIDDLE_BTN_NORTH_WEST | 35 | Scrolling north-west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/B7jJUVDAQvm3xj8JXIlB9A/en-us_image_0000002828551919.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB64861328489796001C2683BD404DC65DCAA8FC874722BEC2BD90BA4CBA7FA9) |
| MIDDLE_BTN_SOUTH_EAST | 36 | Scrolling south-east | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/0u6-ykEpQ7eEKH8b9LwZpg/en-us_image_0000002828671855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0426361C0409CADA809F5CD2625E6C566481E30B7AFB212135F4362A423BEDD) |
| MIDDLE_BTN_SOUTH_WEST | 37 | Scrolling south-west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/-yR_RIZgQlq-UAZccGiU9g/en-us_image_0000002800271968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=41EFF1D71483679382E36A4A0A7F74BCF916EE0ACB283DE45B881DD5CD628813) |
| MIDDLE_BTN_NORTH_SOUTH_WEST_EAST | 38 | Moving as a cone in four directions | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/uEbRfVKqQSemh_usA9JEJw/en-us_image_0000002800112032.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AEECFA3FC0E9BE0C55BC033D22D248460E2359779BAE0F82F2A8C4F08E21FEB) |
| HORIZONTAL_TEXT_CURSOR10+ | 39 | Horizontal text selection. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/F3w6l3DdSpetEr8RiDYrdA/en-us_image_0000002828551921.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=623744F6BB124E1D31A92480910DF6E6B06684ABB7A21989A758480BB385C4D0) |
| CURSOR_CROSS10+ | 40 | Cross | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/v5JlrxF-SNi_Xhku8Rekqg/en-us_image_0000002828671857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=975D0FB1433C3DEB4B9AAE29514DCE06A8CDF445C17D4101AAD535ED916A7874) |
| CURSOR_CIRCLE10+ | 41 | Circle | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/CMNI0WFwQsmyNEPE_XACpg/en-us_image_0000002800271970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=82A41ACF2FFCC8040ADEFA7A2DA83EAB36474C7A72DD67219C5745E228D4003D) |
| LOADING10+ | 42 | Animation loading **Atomic service API**: This API can be used in atomic services since API version 12. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/065rtZGZTyiFl_Ah3Mk1lg/en-us_image_0000002800112034.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4CA2FC8AA108C01BDC729A1558BDBC704C22CDF42D53996A1805F103260A82E) |
| RUNNING10+ | 43 | Animation running in the background **Atomic service API**: This API can be used in atomic services since API version 12. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/DWeAwXm7QU6xzXFWUfjZLg/en-us_image_0000002828551923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=C094DEE4B7EFEB147874FC6849280A73E92159A6D1E1B23041C5613B1FBA5BB8) |
| MIDDLE_BTN_EAST_WEST18+ | 44 | Scrolling east-west | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/vDzTAw6RQRS0HjnKLzIYVg/en-us_image_0000002828671859.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FD17739DF14AF0817046E9F40F072274DB4B2EE6B53AACB3D6A67B8673B3C7D) |
| RUNNING_LEFT22+ | 45 | Animated cursor for background running (extension 1). | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/n2YvLq_-SXG1s0lElLnFyQ/en-us_image_0000002800271972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=18C06D7535DE27C4E7EBB5738F902961BB6E8C8E53BDD7D7910C964ECC9F92B2) |
| RUNNING_RIGHT22+ | 46 | Animated cursor for background running (extension 2). | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/lXBOeFhuRZKmI5FiCAIZnw/en-us_image_0000002800112036.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=17E1A8FA9C8017335278C22E321716C2FE2CB13B9B5477A51CDFD88331B31E3C) |
| AECH_DEVELOPER_DEFINED_ICON22+ | 47 | Custom circular pointer | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/y1CR2bmXS72fvzlMxUIfZA/en-us_image_0000002828551925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B26690CEC03EC0C6805E233A0A80D6CF9CE98CDAA245C7B202984E7F26CBC23) |
| SCREENRECORDER_CURSOR20+ | 48 | Screen recording | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ieb0Ch9SR6qnUxVOOWTbsg/en-us_image_0000002828671861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE0FA42074C37ECF006C0C3C8C3DE76142333A3E7B10E5F59B2F826B9583B65A) |
| LASER_CURSOR22+ | 49 | Floating cursor. This cursor is used when the stylus enters air mouse mode and cannot be set directly. In air mouse mode, the stylus can be rotated in the air to control the movement of the virtual cursor on the screen, and the buttons on the stylus body can be used to page up and down. This mode is used in scenarios such as PPT presentations and air operations. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/hYeJl9W-R-6ee2o4n1gMfg/en-us_image_0000002800271974.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=56CC35209B4906F6FB48DA55638CD52285FADE72AA6F62B2A2EB955E4D486ADB) |
| LASER_CURSOR_DOT22+ | 50 | Click cursor. This cursor is used when the stylus enters air mouse mode and cannot be set directly. In air mouse mode, the stylus can be rotated in the air to control the movement of the virtual cursor on the screen, and the buttons on the stylus body can be used to page up and down. This mode is used in scenarios such as PPT presentations and air operations. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/-DuWPRY4Sju1m7FZzCYKBg/en-us_image_0000002800112038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0F5A53F433B4B3804DB7B3F27DB6C167B4800BBA9D54A92A5BFBD9A40A3B60F) |
| LASER_CURSOR_DOT_RED22+ | 51 | Laser pointer cursor. This cursor is used when the stylus enters air mouse mode and cannot be set directly. In air mouse mode, the stylus can be rotated in the air to control the movement of the virtual cursor on the screen, and the buttons on the stylus body can be used to page up and down. This mode is used in scenarios such as PPT presentations and air operations. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/90_24PhuSVCZiLIrMScHrw/en-us_image_0000002828551927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130608Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CE12A896B78FFACF1EF18D570DA08026CA7EBCF48980045ED5938627F3ABCF8) |
| DEVELOPER_DEFINED_ICON22+ | -100 | Custom pointer. You can use [setCustomCursor](#pointersetcustomcursor15) to set a custom pointer. The custom pointer cannot be directly set using [setPointerStyle](#pointersetpointerstyle-1). | Custom pointer style, set via the API. This value is used by **getPointerStyle** to return data in specific scenarios (obtaining the style on a window where a custom pointer style has been set). It cannot be used as an input parameter of the **setCustomCursor** or **setPointerStyle** API. |

#### pointer.setCustomCursor11+

setCustomCursor(windowId: number, pixelMap: image.PixelMap, focusX?: number, focusY?: number): Promise<void>

Sets a custom pointer style for a specified window. This API can set only the custom pointer style of windows within the current application process. For details about how to set the custom pointer style of the host window through the **UIExtensionAbility** process, see [setCustomCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-cursorcontroller#setcustomcursor). This API uses a promise to return the result.

In the following scenarios, the cursor may switch back to the system style, and developers need to set the cursor style again: the application window layout changes, the hot zone switches, the page navigates, the cursor moves out of and back into the window, or the cursor moves across different areas of the window.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than 0. |
| pixelMap | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Custom cursor resource. |
| focusX | number | No | Custom cursor focus X, in px. The value must be greater than or equal to 0. The default value is **0**. |
| focusY | number | No | Custom cursor focus Y, in px. The value must be greater than or equal to 0. The default value is **0**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { image } from '@kit.ImageKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // app_icon is an example resource. Configure the resource file based on the actual requirements.
          this.getUIContext()?.getHostContext()?.resourceManager.getMediaContent(
            $r('app.media.app_icon').id, (error: BusinessError, svgFileData: Uint8Array) => {
            const svgBuffer: ArrayBuffer = svgFileData.buffer.slice(0);
            let svgImageSource: image.ImageSource = image.createImageSource(svgBuffer);
            let svgDecodingOptions: image.DecodingOptions = { desiredSize: { width: 50, height: 50 } };
            // Create a PixelMap
            svgImageSource.createPixelMap(svgDecodingOptions).then((pixelMap) => {
              window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
                let windowId = win.getWindowProperties().id;
                try {
                  pointer.setCustomCursor(windowId, pixelMap).then(() => {
                    console.info(`Succeeded in setting custom cursor.`);
                  });
                } catch (error) {
                  console.error(`Failed to set custom cursor, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                }
              });
            }).catch((error: BusinessError) => {
                console.error(`Failed to create pixel map promise, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              });
          });
        })
    }
  }
}
```

#### CustomCursor15+

Defines custom cursor resources.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pixelMap | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Pixel map. The minimum size is subject to the minimum limit of the image. The maximum size is 256 x 256 px. |
| focusX | number | No | Yes | Horizontal coordinate of the custom pointer focus, in px. This coordinate is limited by the custom pointer size. The minimum value is 0, and the maximum value is the maximum width of the resource image. The default value is **0** when this parameter is omitted. |
| focusY | number | No | Yes | Vertical coordinate of the custom pointer focus, in px. This coordinate is limited by the custom pointer size. The minimum value is 0, and the maximum value is the maximum width of the resource image. The default value is **0** when this parameter is omitted. |

#### CursorConfig15+

Defines custom cursor configuration.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| followSystem | boolean | No | No | Whether to adjust the cursor size based on system settings. The value **false** means to use the custom cursor style size, and **true** means to adjust the cursor size based on system settings. The adjustable range is [cursor resource image size, 256×256]. |

#### pointer.setCustomCursor15+

setCustomCursor(windowId: number, cursor: CustomCursor, config: CursorConfig): Promise<void>

Sets a custom pointer style for a specified window. This API can set only the custom pointer style of windows within the current application process. For details about how to set the custom pointer style of the host window through the **UIExtensionAbility** process, see [setCustomCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-cursorcontroller#setcustomcursor). This API uses a promise to return the result.

The cursor may be switched back to the system style in the following cases: application window layout change, hot zone switching, page redirection, moving of the cursor out of the window and then back to the window, or moving of the cursor in different areas of the window. In this case, you need to reset the cursor style.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value is an integer greater than 0. |
| cursor | [CustomCursor](#customcursor15) | Yes | Custom cursor resource. |
| config | [CursorConfig](#cursorconfig15) | Yes | Custom cursor configuration, used to configure whether to adjust the cursor size based on system settings. If followSystem in CursorConfig is set to true, the adjustable range of the cursor size is [cursor resource image size, 256×256]. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Mouse Pointer Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pointer).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Abnormal windowId parameter passed in. 2. Abnormal pixelMap parameter passed in; 3. Abnormal focusX parameter passed in.4. Abnormal focusY parameter passed in. |
| 26500001 | Invalid windowId. Possible causes: The window id does not belong to the current process. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { image } from '@kit.ImageKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // app_icon is an example resource. Configure the resource file based on the actual requirements.
          this.getUIContext()?.getHostContext()?.resourceManager.getMediaContent(
            $r('app.media.app_icon').id, (error: BusinessError, svgFileData: Uint8Array) => {
            const svgBuffer: ArrayBuffer = svgFileData.buffer.slice(0);
            let svgImageSource: image.ImageSource = image.createImageSource(svgBuffer);
            let svgDecodingOptions: image.DecodingOptions = { desiredSize: { width: 50, height: 50 } };
            // Create a PixelMap
            svgImageSource.createPixelMap(svgDecodingOptions).then((pixelMap) => {
              // Get the most recent window within the application
              window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
                let windowId = win.getWindowProperties().id;
                try {
                  // Set a custom pointer
                  pointer.setCustomCursor(windowId, { pixelMap: pixelMap, focusX: 25, focusY: 25 },
                    { followSystem: false }).then(() => {
                    console.info(`Succeeded in setting custom cursor.`);
                  });
                } catch (error) {
                  console.error(`Failed to set custom cursor, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                }
              });
            }).catch((error: BusinessError) => {
                console.error(`Failed to create pixel map promise, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
              });
          });
        })
    }
  }
}
```

#### pointer.setCustomCursorSync11+

setCustomCursorSync(windowId: number, pixelMap: image.PixelMap, focusX?: number, focusY?: number): void

Sets a custom pointer style for a specified window synchronously. This API can set only the custom pointer style of windows within the current application process. For details about how to set the custom pointer style of the host window through the **UIExtensionAbility** process, see [setCustomCursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-cursorcontroller#setcustomcursor).

In the following scenarios, the cursor may switch back to the system style, and developers need to set the cursor style again: the application window layout changes, the hot zone switches, the page navigates, the cursor moves out of and back into the window, or the cursor moves across different areas of the window.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowId | number | Yes | Window ID. The value must be an integer greater than 0. |
| pixelMap | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Custom cursor resource. |
| focusX | number | No | Custom pointer focus X, in px. The value must be greater than or equal to 0. The default value is **0**. |
| focusY | number | No | Custom pointer focus Y, in px. The value must be greater than or equal to 0. The default value is **0**. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { image } from '@kit.ImageKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          // app_icon is an example resource. Configure the resource file based on the actual requirements.
          this.getUIContext()?.getHostContext()?.resourceManager.getMediaContent(
            $r('app.media.app_icon').id, (error: BusinessError, svgFileData: Uint8Array) => {
            const svgBuffer = svgFileData.buffer;
            let svgImageSource: image.ImageSource = image.createImageSource(svgBuffer);
            // Width and height of the pointer image
            let svgDecodingOptions: image.DecodingOptions = { desiredSize: { width: 50, height: 50 } };
            // Create a PixelMap
            svgImageSource.createPixelMap(svgDecodingOptions).then((pixelMap) => {
              // Get the most recent window in the application
              window.getLastWindow(this.getUIContext().getHostContext(), (error: BusinessError, win: window.Window) => {
                let windowId = win.getWindowProperties().id;
                try {
                  // Set a custom pointer synchronously
                  pointer.setCustomCursorSync(windowId, pixelMap, 25, 25);
                  console.info(`Succeeded in setting custom cursor sync.`);
                } catch (error) {
                  console.error(`Failed to set custom cursor sync, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                }
              });
            }).catch((error: BusinessError) => {
              console.error(`Failed to create pixel map promise, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            });
          });
        }
      )
    }
  }
}
```

#### pointer.getTouchpadScrollDirection

getTouchpadScrollDirection(callback: AsyncCallback<boolean>): void

Obtains the touchpad scroll direction. This API uses an asynchronous callback to return the result.

**Since:** 26.0.1

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**, and **state** indicates whether the touchpad scroll direction matches the direction of finger movement (**true** indicates yes). Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Obtain the touchpad scroll direction.
            pointer.getTouchpadScrollDirection((error: BusinessError, state: boolean) => {
              if (error) {
                console.error(`Failed to get touchpad scroll direction, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
                return;
              }
              console.info(`Succeeded in getting touchpad scroll direction, state: ${JSON.stringify(state)}.`);
            });
          } catch (error) {
            console.error(`Failed to get touchpad scroll direction, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```

#### pointer.getTouchpadScrollDirection

getTouchpadScrollDirection(): Promise<boolean>

Obtains the scroll direction of the touchpad. This API uses a promise to return the result.

**Since:** 26.0.1

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the touchpad scroll direction matches the direction of finger movement, and the value **false** indicates the opposite. The default value is **true**. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example**

```
import { pointer } from '@kit.InputKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            // Obtain the touchpad scroll direction.
            pointer.getTouchpadScrollDirection().then((state: boolean) => {
              console.info(`Succeeded in getting touchpad scroll direction, state: ${JSON.stringify(state)}.`);
            }).catch((error: BusinessError) => {
              console.error(`Failed to get touchpad scroll direction, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
            })
          } catch (error) {
            console.error(`Failed to get touchpad scroll direction, Code: ${(error as BusinessError).code}, message: ${(error as BusinessError).message}.`);
          }
        })
    }
  }
}
```
