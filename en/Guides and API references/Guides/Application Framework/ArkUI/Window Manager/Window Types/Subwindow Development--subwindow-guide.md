---
title: "Subwindow Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/subwindow-guide
fileName: subwindow-guide
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Window Types"
updated: "2026-12-02 11:50:34"
---
# Subwindow Development

#### When to Use

A subwindow is the most basic type of auxiliary window, used to provide auxiliary functions or display additional information.

- In the non-freeform window state, a subwindow is displayed only within the bounds of the app's main window.
- In the freeform window state, a subwindow can be displayed beyond the bounds of the app's main window.

#### How to Develop

1. Create an app subwindow using the [createSubWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#createsubwindow9-1) or [createSubWindowWithOptions()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#createsubwindowwithoptions11) API. After creation, the subwindow defaults to [immersive layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/immersive-window-feature#immersive-layout).
  Starting from API version 26.0.0, when creating a subwindow using [createSubWindowWithOptions()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#createsubwindowwithoptions11), you can set **zLevelAboveParentLoosened** in [SubWindowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#subwindowoptions11) to **true**. The subwindow created in this way is called an independent subwindow.
  In the [freeform window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/freeform-window-overview#freeform-window) state, an independent subwindow does not follow the main window's foreground/background switching and is only destroyed together with the main window. The independent subwindow and the main window can adjust their z-order by clicking.
  ```
  let windowStage_: window.WindowStage | undefined = undefined;
  let subWindowClass: window.Window | undefined = undefined;
  // ...
        // Get windowStage.
        windowStage_ = AppStorage.get('windowStage');
        // Create an app subwindow.
        if (windowStage_ == null) {
          console.error('Failed to create the subwindow. Cause: windowStage_ is null');
        } else {
          // 1. Create a subwindow using the createSubWindow API.
          windowStage_.createSubWindow('SubWindow', (err, data) => {
            if (err?.code) {
              console.error(`Failed to create the subwindow. Cause code: ${err.code}, message: ${err.message}`);
            }
            subWindowClass = data;
            if (!subWindowClass) {
              console.error('subWindowClass is null');
              return;
            }
            console.info('Succeeded in creating the subwindow. Data: ' + JSON.stringify(data));
            // ...
          })
        }
  ```
  ```
  let independentWindowClass: window.Window | undefined = undefined;
  // ...
      // Obtain windowStage.
      windowStage_ = AppStorage.get('windowStage');
      // 1. Create an independent subwindow.
      // ...
          let options : window.SubWindowOptions = {
            title: 'IndependentSubWindow',
            decorEnabled: true,
            zLevelAboveParentLoosened: true  // For an independent subwindow, zLevelAboveParentLoosened must be set to true.
          };
          let promise = windowStage_.createSubWindowWithOptions('IndependentSubWindow', options);
          promise.then((data: window.Window | undefined) => {
            independentWindowClass = data;
            if (!independentWindowClass) {
              console.error('independentSubWindowClass is null');
              return;
            }
            console.info(`Succeeded in creating the subwindow. Data: ${JSON.stringify(data)}`);
            // ...
            });
  ```
2. Set subwindow attributes.
  - After the subwindow is created, you can change its size, position, and other attributes, as well as set properties such as the window background color and brightness based on the app's needs.
  - Before calling [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9-1), it is recommended to set the size and position of the subwindow.
  - If the size of the subwindow is not set, the following behavior occurs after calling [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9-1):
    - In the [freeform window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/freeform-window-overview#freeform-window) state, the default subwindow size is the size of the current physical screen.
    - In the non-[freeform window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/freeform-window-overview#freeform-window) state, the default subwindow size is the size of the main window.
  Take setting the attributes of an independent subwindow as an example. The sample code is as follows:
  ```
  // 2. After the subwindow is created, set its position, size, and related attributes.
  independentWindowClass.moveWindowTo(100, 100, (err) => {
    if (err?.code) {
      console.error(`Failed to move the window. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in moving the window.');
    if (!independentWindowClass) {
      console.error('independentWindowClass is null');
      return;
    }
    independentWindowClass.resize(1000, 500, (err) => {
      if (err?.code) {
        console.error(`Failed to change the window size. Cause code: ${err.code}, message: ${err.message}`);
        return;
      }
      console.info('Succeeded in changing the window size.');
    });
  });
  ```
3. Load and display the specific content of the subwindow.
  Load and display the specific content of the subwindow through the [setUIContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setuicontent9-1) and [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9-1) APIs.
  Take loading and displaying the specific content of an independent subwindow as an example. The sample code is as follows:
  ```
  // 3. Load the corresponding target page for the subwindow.
  independentWindowClass.setUIContent('pages/IndependentSubWindow', (err) => {
    if (err?.code) {
      console.error(`Failed to load the content. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in loading the content.');
    if (!independentWindowClass) {
      console.error('independentWindowClass is null');
      return;
    }
    // Show the subwindow.
    independentWindowClass.showWindow((err) => {
      if (err?.code) {
        console.error(`Failed to show the window. Cause code: ${err.code}, message: ${err.message}`);
        return;
      }
      console.info('Succeeded in showing the window.');
    });
  });
  ```
4. Destroy the subwindow.
  When certain subwindows are no longer needed, you can destroy them using the [destroyWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#destroywindow9-1) API based on the specific implementation logic.
  The following takes destroying an independent subwindow as an example. The sample code is as follows:
  ```
  // 4. Destroy the subwindow. When the subwindow is no longer needed, destroy it by calling destroyWindow based on the specific implementation logic.
  independentWindowClass.destroyWindow((err) => {
    if (err?.code) {
      console.error(`Failed to destroy the window. Cause code: ${err.code}, message: ${err.message}`);
      return;
    }
    console.info('Succeeded in destroying the window.');
  });
  ```
