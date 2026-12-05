---
title: "Dialog Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview
fileName: arkts-base-dialog-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Popup Windows > Dialog Boxes (Dialog)"
updated: "2026-12-02 11:51:24"
---
# Dialog Overview

A dialog is a modal window that temporarily displays information requiring user attention or pending operations while maintaining the current context. A dialog does not need to be bound to any component, and its content typically consists of multiple components such as text, lists, input boxes, and images to achieve the desired layout. ArkUI currently provides two categories of dialog components: **custom** and **fixed style**.

- Custom dialog: allows you to pass in custom components to populate the dialog based on your use case, enabling customized dialog content. Key APIs include the basic custom dialog (CustomDialog) and the global custom dialog (openCustomDialog), which does not depend on any UI component.
- Fixed-style dialog: offers a predefined structure for simple and standard interactions. Available APIs include AlertDialog, ActionSheet, PickerDialog, showDialog, and showActionMenu.

#### Use Cases

| Item | Description |
| --- | --- |
| [Global custom dialog independent of UI components (openCustomDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-uicontext-custom-dialog) | Used to dynamically update the attributes of the custom dialog. |
| [Basic custom dialog (CustomDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-custom-dialog) | Customize the components and content within the dialog. |
| [Alert dialog (AlertDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#alert-dialog-box-alertdialog) | Fixed style, used to display critical information or operations requiring user focus. Suitable for sensitive action confirmations. |
| [List selection dialog (ActionSheet)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#action-sheet-actionsheet) | Fixed-style dialog, used when the information that the user needs to focus on or confirm involves list selection. |
| [Picker dialog (PickerDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#picker-dialog-box-pickerdialog) | Fixed style, used to allow users to select dates, time, or text. |
| [Common dialog (showDialog)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#common-dialog-box-showdialog) | Fixed style, used to handle asynchronous responses after dialog interactions. |
| [Action menu (showActionMenu)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fixes-style-dialog#action-menu-showactionmenu) | Fixed style, used to handle asynchronous responses after action menu interactions. |
| [Page-level dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-embedded-dialog) | Used when the dialog needs to switch with navigation page changes. |
| [Dialog layer management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-levelorder) | Used to manage the dialog display sequence using the [levelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11) parameter, available since API version 18. |
| [Dialog controller](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-controller) | Used to bind the [DialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#dialogcontroller18) using the **controller** parameter, and operate the dialog through the controller, available since API version 18. |
| [Dialog focus policy](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-focusable) | Used to control dialog focus acquisition using the [focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11) parameter, available since API version 19. |
| [Dialog mask control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dialog-mask) | Used to customize the dialog mask by setting parameters such as **maskColor** and **maskRect**. |

#### Constraints

- It is recommended that you use the dialog APIs provided by UIContext.
- You can use the getPromptAction API in UIContext to obtain the PromptAction object associated with the current UI context.
- Due to system security policies, custom dialogs cannot be displayed while system permission dialogs are active.
