---
title: "Dialog Window Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dialog-window-guide
fileName: dialog-window-guide
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Window Types"
updated: "2026-12-02 11:50:46"
---
# Dialog Window Development

A dialog window is used to temporarily display critical information or guide users to complete specific actions (such as saving information). It interrupts the user's current operation flow and requires a response before other operations can continue. It is typically used in scenarios where important information needs to be conveyed to the user.

#### How to Develop

1. Create a dialog window.
  Create a dialog window (**TYPE_DIALOG**) through the [window.createWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-f#windowcreatewindow9-1) API.
  ```
  let dialogWindowClass: window.Window | undefined = undefined;
  // ...
      // 1. Create a dialog window.
      let context1: common.UIAbilityContext | undefined = AppStorage.get<common.UIAbilityContext>('context');
      let config: window.Configuration = {
        name: 'dialogWindow', windowType: window.WindowType.TYPE_DIALOG, ctx: context1 as common.BaseContext
      };
      window.createWindow(config, (err, data) => {
        if (err?.code) {
          console.error(`Failed to create the dialogWindow. Cause code: ${err.code}, message: ${err.message}`);
          return;
        }
        console.info('Succeeded in creating the dialogWindow. Data: ' + JSON.stringify(data));
        dialogWindowClass = data;
        // ...
      });
  ```
2. Set dialog window attributes.
  - After the dialog window is created, you can change its size, position, and other attributes, as well as set properties such as window background color and brightness based on app requirements.
  - Before calling [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9), it is recommended to set the size and position of the dialog window.
  ```
  // 2. After the modal window is created, set its position, size, and related attributes.
  dialogWindowClass.moveWindowTo(100, 100, (err) => {
    if (err?.code) {
      console.error(`Failed to move the window. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in moving the window.');
    if (!dialogWindowClass) {
      console.error('dialogWindowClass is null');
      return;
    }
    dialogWindowClass.resize(500, 500, (err) => {
      if (err?.code) {
        console.error(`Failed to change the window size. Cause code: ${err.code}, message: ${err.message}`);
        return;
      }
      console.info('Succeeded in changing the window size.');
    });
  });
  ```
3. Load and display the specific content of the window.
  Use the [setUIContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setuicontent9) and [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9) APIs to load and display the specific content of the dialog window.
  ```
  // 3. Load the corresponding target page for the modal window.
  dialogWindowClass.setUIContent('pages/DialogWindow', (err) => {
    if (err?.code) {
      console.error(`Failed to load the content. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in loading the content.');
    // Display the modal window.
    (dialogWindowClass as window.Window).showWindow((err) => {
      if (err?.code) {
        console.error(`Failed to show the window. Cause code: ${err.code}, message: ${err.message}`);
        return;
      }
      console.info('Succeeded in showing the window.');
    });
  });
  ```
4. Destroy the window.
  When the dialog window is no longer needed, you can use the [destroyWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#destroywindow9) API to destroy it based on your specific implementation logic.
  ```
  // 4. Destroy the modal window. When the modal window is no longer needed, destroy it by calling destroyWindow based on the specific implementation logic.
  dialogWindowClass.destroyWindow((err: BusinessError) => {
    let errCode: number = err.code;
    if (errCode) {
      console.error(`Failed to destroy the window. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in destroying the window.');
  });
  ```
