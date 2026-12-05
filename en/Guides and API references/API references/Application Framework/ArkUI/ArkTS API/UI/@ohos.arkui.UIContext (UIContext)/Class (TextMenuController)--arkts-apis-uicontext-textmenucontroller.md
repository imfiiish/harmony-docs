---
title: "Class (TextMenuController)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller
fileName: arkts-apis-uicontext-textmenucontroller
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:23"
---
# Class (TextMenuController)

**TextMenuController** is used to control the behavior of the text selection menu. It supports setting menu display options (such as displaying in a separate window with priority), and disabling system service menu items or specific menu items. It is applicable to application scenarios where the text selection menu display mode needs to be customized or specific menu functions need to be restricted, such as disabling translation, search, and other features in specific service scenarios.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 16.
- **setMenuOptions** is a non-static API. You need to first use [getTextMenuController()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#gettextmenucontroller16) in UIContext to obtain a **TextMenuController** instance, and then call the corresponding API through this instance. **disableSystemServiceMenuItems** and **disableMenuItems** are static APIs and can be called directly through the **TextMenuController** class.

#### setMenuOptions16+

setMenuOptions(options: TextMenuOptions): void

Sets menu options. For example, when the text selection menu needs to be displayed in a separate window with priority under a specific UIContext, the menu display mode can be set through this API. If not set through this API, the text selection menu is displayed in the current window by default (**showMode** is set to **TextMenuShowMode.DEFAULT**).

**Atomic service API**: This API can be used in atomic services since API version 16.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [TextMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuoptions16) | Yes | Menu options used to control the display mode of the text selection menu. |

**Example**

```
// xxx.ets
@Entry
@Component
struct Index {
  aboutToAppear(): void {
    // Set the UIContext to preferentially display the text selection menu in a separate window.
    this.getUIContext()
      .getTextMenuController()
      .setMenuOptions(
        {
          showMode: TextMenuShowMode.PREFER_WINDOW
        }
      );
  }

  build() {
    Row() {
      Column() {
        TextInput({ text: 'This is a TextInput. Long press to display the text selection menu.' })
          .height(60)
          .fontStyle(FontStyle.Italic)
          .fontWeight(FontWeight.Bold)
          .textAlign(TextAlign.Center)
          .caretStyle({ width: '4vp' })

        Text('This is a Text. Long press to display the text selection menu.')
          .height(60)
          .copyOption(CopyOptions.InApp)
          .fontStyle(FontStyle.Italic)
          .fontWeight(FontWeight.Bold)
          .textAlign(TextAlign.Center)
      }.width('100%')
    }
    .height('100%')
  }
}
```

#### disableSystemServiceMenuItems20+

static disableSystemServiceMenuItems(disable: boolean): void

Disables all system service menu items in the text selection menu. This is applicable to scenarios where the text selection menu needs to be fully customized, for example, in enterprise security applications where only basic features such as copy, cut, select all, and paste are retained, and service menus such as search, translation, and share that may involve outgoing data transmission are disabled. If not set through this API, system service menu items are not disabled by default.

- This API takes effect globally for the entire app process after being called.
- This API can be used in [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).
- After this API is called, it affects the text component's API [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#editmenuoptions12), and the input parameter list of its callback method [onCreateMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#oncreatemenu12) does not include the disabled menu options.
- Components involving the text selection menu include [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor), and [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web).
- System service menu items refer to menu items other than copy, cut, select all, and paste in [TextMenuItemId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuitemid12).
- When both **disableSystemServiceMenuItems** and **disableMenuItems** are set, the method called first takes precedence. For example, if **disableSystemServiceMenuItems(true)** is called first and then **disableMenuItems([...])** is called, the setting of **disableSystemServiceMenuItems** prevails. Conversely, if **disableMenuItems([...])** is called first, the setting of **disableMenuItems** prevails. It is recommended to use only one of the two methods based on the actual disabling scope requirements and avoid calling both.
- When this API is used, it takes effect globally, and if it is called multiple times, the last call prevails.
- The disabled menu can be restored in the following three ways:
  - If only disableSystemServiceMenuItems(true) is set to disable the menu, set it to false to restore the menu.
  - If only disableMenuItems is set to disable the menu, set it to an empty array to restore the menu.
  - If both disableSystemServiceMenuItems and disableMenuItems are used, set the former to false and the latter to an empty array to restore the menu.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| disable | boolean | Yes | Whether to disable the system service menu items. The value **true** indicates yes, and false indicates **no**. |

**Example**

```
import { TextMenuController } from '@kit.ArkUI';

// xxx.ets
@Entry
@Component
struct Index {
  aboutToAppear(): void {
    // Disable all system service menu items except copy, cut, select all, and paste.
    TextMenuController.disableSystemServiceMenuItems(true);
  }

  aboutToDisappear(): void {
    // Restore system service menu items when the page disappears.
    TextMenuController.disableSystemServiceMenuItems(false);
  }

  build() {
    Row() {
      Column() {
        TextInput({ text: 'This is a TextInput. Long press to display the text selection menu.' })
          .height(60)
          .fontStyle(FontStyle.Italic)
          .fontWeight(FontWeight.Bold)
          .textAlign(TextAlign.Center)
          .caretStyle({ width: '4vp' })
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
                // menuItems does not contain the disabled system menu items.
                return menuItems;
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
                // The onMenuItemClick callback returns a boolean value.
                return false;
            }
          })
      }.width('100%')
    }
    .height('100%')
  }
}
```

#### disableMenuItems20+

static disableMenuItems(items: Array<TextMenuItemId>): void

Disables specified system service menu items in the text selection menu. This is applicable to scenarios where specific menu features need to be disabled on demand, for example, disabling the search and translation menus to simplify the user interface or restrict access to external services. If not set through this API, no menu items are disabled by default.

- This API takes effect globally for the entire app process after being called.
- This API can be used in [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).
- After this API is called, it affects the text component's API [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#editmenuoptions12), and the input parameter list of its callback method [onCreateMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#oncreatemenu12) does not include the disabled menu options.
- Components involving the text selection menu include [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor), and [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web).
- System service menu items refer to menu items other than copy, cut, select all, and paste in [TextMenuItemId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuitemid12).
- When both **disableSystemServiceMenuItems** and **disableMenuItems** are set, the setting result of **disableSystemServiceMenuItems** that is set first prevails.
- When this API is used, it takes effect globally, and if it is called multiple times, the last call takes effect.
- Disabling a first-level menu item also disables all its second-level menu items. For example, disabling the first-level menu item **autoFill** (parent menu item) in [TextMenuItemId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuitemid12) also disables the second-level menu item **passwordVault** (child menu item) in [TextMenuItemId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuitemid12).
- Disabling second-level menu items is not supported. If needed, this can be achieved by disabling the corresponding first-level menu item.
- The disabled menu can be restored in the following three ways:
  - If only disableSystemServiceMenuItems(true) is set to disable the menu, set it to false to restore the menu.
  - If only disableMenuItems is set to disable the menu, set it to an empty array to restore the menu.
  - If both disableSystemServiceMenuItems and disableMenuItems are used, set the former to false and the latter to an empty array to restore the menu.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| items | Array<[TextMenuItemId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuitemid12)> | Yes | List of disabled menu items. Only system service menu items (excluding copy, cut, select all, and paste) can be disabled. Disabling a first-level menu item also disables all its second-level menu items. Second-level menu items cannot be disabled directly. |

**Example**

```
import { TextMenuController } from '@kit.ArkUI';

// xxx.ets
@Entry
@Component
struct Index {
  aboutToAppear(): void {
    // Disable search and translate menu items.
    TextMenuController.disableMenuItems([TextMenuItemId.SEARCH, TextMenuItemId.TRANSLATE]);
  }

  aboutToDisappear(): void {
    // Restore system service menu items.
    TextMenuController.disableMenuItems([]);
  }

  build() {
    Row() {
      Column() {
        TextInput({ text: 'This is a TextInput. Long press to display the text selection menu.' })
          .height(60)
          .fontStyle(FontStyle.Italic)
          .fontWeight(FontWeight.Bold)
          .textAlign(TextAlign.Center)
          .caretStyle({ width: '4vp' })
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
              // menuItems does not include search and translation.
              return menuItems;
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
              // The onMenuItemClick callback returns a boolean value.
              return false;
            }
          })
      }.width('100%')
    }
    .height('100%')
  }
}
```
