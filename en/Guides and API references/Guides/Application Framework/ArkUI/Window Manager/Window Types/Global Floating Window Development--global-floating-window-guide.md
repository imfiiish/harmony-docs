---
title: "Global Floating Window Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/global-floating-window-guide
fileName: global-floating-window-guide
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Window Types"
updated: "2026-12-02 11:50:54"
---
# Global Floating Window Development

#### When to Use

The global floating window has the ability to continue displaying in the foreground when the application's main window goes to the background, making it suitable for scenarios such as multi-person video calls and screen sharing.

The global floating window has a higher hierarchy level than all app main windows and sub-windows.

#### Constraints

The global floating window is currently only supported on PC/2-in-1 devices.

#### Prerequisites

To create a window of the **WindowType.TYPE_FLOAT** type, that is, a global floating window, you need to apply for the [ohos.permission.SYSTEM_FLOAT_WINDOW](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionsystem_float_window) permission, which is a restricted permission. For details about how to apply, see [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

If such permissions are declared in the configuration file without a permission certificate requested from HUAWEI AppGallery, the application installation will fail.

#### How to Develop

1. Create a global floating window.
  Create a window of the global floating window type (TYPE_FLOAT) through the [window.createWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-f#windowcreatewindow9) API.
  ```
  let floatWindowClass: window.Window | undefined = undefined;
  // ...
  // 1. Create a global floating window.
  let context: common.UIAbilityContext | undefined = AppStorage.get<common.UIAbilityContext>('context');
  let config: window.Configuration = {
    name: 'floatWindow', windowType: window.WindowType.TYPE_FLOAT, ctx: context as common.BaseContext
  };
  window.createWindow(config, (err, data) => {
    if (err?.code) {
      console.error(`Failed to create the floatWindow. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    floatWindowClass = data;
    console.info('Succeeded in creating the floatWindow. Data: ' + JSON.stringify(data));
    // ...
  });
  ```
2. Set properties and perform other operations on the global floating window.
  After the global floating window is created, you can change its size, position, and other attributes. You can also set properties such as the background color and brightness of the global floating window based on application requirements.
  ```
  // 2. After the global floating window is created, set its position, size, and related properties.
  floatWindowClass.moveWindowTo(100, 100, (err) => {
    if (err?.code) {
      console.error(`Failed to move the window. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in moving the window.');
    if (!floatWindowClass) {
      console.error('float_windowClass is null');
      return;
    }
    floatWindowClass.resize(600, 900, (err) => {
      if (err?.code) {
        console.error(`Failed to change the window size. Cause code: ${err.code}, message: ${err.message}`);
        return;
      }
      console.info('Succeeded in changing the window size.');
    });
  });
  ```
3. Load and display the specific content of the global floating window.
  Use the [setUIContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setuicontent9-1) and [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9-1) APIs to load and display the specific content of the global floating window.
  ```
  // 3. Load the corresponding target page for the global floating window.
  floatWindowClass.setUIContent('pages/FloatWindow', (err) => {
    if (err?.code) {
      console.error(`Failed to load the content. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in loading the content.');
    // Show the global floating window.
    (floatWindowClass as window.Window).showWindow((err) => {
      if (err?.code) {
        console.error(`Failed to show the window. Cause code: ${err.code}, message: ${err.message}`);
        return;
      }
      console.info('Succeeded in showing the window.');
    });
  });
  ```
4. Destroy the global floating window.
  When the global floating window is no longer needed, use the [destroyWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#destroywindow9-1) API to destroy it based on the specific implementation logic.
  ```
  // 4. Destroy the global floating window. When the global floating window is no longer needed, destroy it by calling destroy based on the specific implementation logic.
  floatWindowClass.destroyWindow((err) => {
    if (err?.code) {
      console.error(`Failed to destroy the window. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in destroying the window.');
  });
  ```
