---
title: "@system.prompt (Prompt)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-prompt
fileName: js-apis-system-prompt
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Deprecated APIs"
updated: "2026-12-02 11:57:11"
---
# @system.prompt (Prompt)

The **Prompt** module provides APIs for creating and showing toasts, dialog boxes, and action menus.

- The APIs of this module are deprecated since API version 8. You are advised to use [@ohos.promptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction) instead.
- The initial APIs of this module are supported since API version 3. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import prompt from '@system.prompt';
```

#### prompt.showToast

showToast(options: ShowToastOptions): void

Shows the toast.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ShowToastOptions](#showtoastoptions) | Yes | Options for showing the toast. |

**Example**

```
import prompt from '@system.prompt';
class A{
  showToast() {
    prompt.showToast({
      message: 'Message Info',
      duration: 2000
    });
  }
}
export default new A()
```

#### prompt.showDialog

showDialog(options: ShowDialogOptions): void

Shows the dialog box.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ShowDialogOptions](#showdialogoptions) | Yes | Options for showing the dialog box. |

**Example**

```
import prompt from '@system.prompt';
class B{
  showDialog() {
    prompt.showDialog({
      title: 'Title Info',
      message: 'Message Info',
      buttons: [
        {
          text: 'button',
          color: '#666666'
        },
      ],
      success: (data)=> {
        console.info('dialog success callback, click button : ' + data.index);
      },
      cancel: ()=> {
        console.info('dialog cancel callback');
      },
    });
  }
}
export default new B()
```

#### prompt.showActionMenu6+

showActionMenu(options: ShowActionMenuOptions): void

Shows the action menu.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ShowActionMenuOptions](#showactionmenuoptions6) | Yes | Options for showing the action menu. |

**Example**

```
import prompt from '@system.prompt';
class C{
  showActionMenu() {
    prompt.showActionMenu({
      title: 'Title Info',
      buttons: [
        {
          text: 'item1',
          color: '#666666'
        },
        {
          text: 'item2',
          color: '#000000'
        },
      ],
      success: (tapIndex)=> {
        console.info('dialog success callback, click button : ' + tapIndex);
      },
      fail: (errMsg)=> {
        console.info('dialog fail callback' + errMsg);
      },
    });
  }
}
export default new C()
```

#### ShowToastOptions

Describes the options for showing the toast.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| message | string | Yes | Text to display. |
| duration | number | No | Duration that the toast will remain on the screen. The default value is 1500 ms. The recommended value range is 1500 ms to 10000 ms. If a value less than 1500 ms is set, the default value is used. |
| bottom5+ | string\|number | No | Distance between the toast border and the bottom of the screen. |

#### Button

Defines the display information of a button.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text of the button. |
| color | string | Yes | Color of the button. |

#### ShowDialogSuccessResponse

Defines the dialog box response result.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the clicked button. |

#### ShowDialogOptions

Describes the options for showing the dialog box.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| title | string | No | Title of the text to display. |
| message | string | No | Text body. |
| buttons | [[Button](#button), [Button](#button)?, [Button](#button)?] | No | Array of buttons in the dialog box. The structure is {text:'button', color: '#666666'}, which supports 1 to 3 buttons. If more than 3 buttons are specified, the dialog box is not displayed. |
| success | (data: [ShowDialogSuccessResponse](#showdialogsuccessresponse)) => void | No | Callback upon success. |
| cancel | (data: string, code: string) => void | No | Callback invoked when the API call is canceled. |
| complete | (data: string) => void | No | Called when the API call is complete. |

#### ShowActionMenuOptions6+

Describes the options for showing the action menu.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| title | string | No | Title of the text to display. |
| buttons | [[Button](#button), [Button](#button)?, [Button](#button)?, [Button](#button)?, [Button](#button)?, [Button](#button)?] | Yes | Array of buttons in the action menu. The structure is {text: 'button', color: '#666666'}, which supports 1 to 6 buttons. |
| success | (tapIndex: number, errMsg: string) => void | No | Callback invoked when an action menu item is selected successfully. |
| fail | (errMsg: string) => void | No | Callback upon failure. |
| complete | (data: string) => void | No | Called invoked when the API call is complete. |
