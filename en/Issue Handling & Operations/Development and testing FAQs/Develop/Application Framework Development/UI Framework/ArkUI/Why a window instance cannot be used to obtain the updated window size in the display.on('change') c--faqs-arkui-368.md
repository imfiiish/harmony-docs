---
title: "Why a window instance cannot be used to obtain the updated window size in the display.on('change') callback?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-368
fileName: faqs-arkui-368
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# Why a window instance cannot be used to obtain the updated window size in the display.on('change') callback?

**Solution**

The rotation action involves two modules, [@ohos.window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-window) and [@ohos.display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display), which run in separate processes. After a rotation, the display update occurs earlier than the window update: The display updates by simply swapping width and height values, whereas the window requires the completion of the ArkUI layout. Consequently, there is a timing issue when the application attempts to obtain window information during a display change event. At the time the display change is triggered, the window information has not been fully updated yet, so using the **Window** instance will return the old width and height. To address this, the application can listen for display changes through the **display.on('change')** API. In the callback, instead of using the **Window** instance directly, use the **Display** instance to obtain the screen's width, height, and orientation.

Example of Incorrect Code

```
// The display is updated first
display.on('change', async (data) => {
  let newDisplay: display.Display = display.getDefaultDisplaySync();
  console.info('Orientation: ' + newDisplay.orientation);
  let windowClass: window.Window = await window.getLastWindow(this.context);
  // After updating the window, the retrieved width and height are still the original ones.
  let windowProperties = windowClass.getWindowProperties();
  console.info('Width: ' + windowProperties.windowRect.width +
    ', height: ' + windowProperties.windowRect.height);
  // Please ensure that you have obtained the relevant Window instance, that is windowClass.
 try {
   windowClass.getWindowAvoidArea(window.AvoidAreaType.TYPE_CUTOUT);
  } catch (err) {
   hilog.error(DOMAIN, 'testTag', 'Failed. Cause: %{public}s', JSON.stringify(err));
  }
});
```

**Example of Correct Code**

```
display.on('change', (data) => {
  console.info('Succeeded in enabling the listener for display changes. Data: ' +
  JSON.stringify(data));
  let newDisplay: display.Display = display.getDefaultDisplaySync();
  console.info('Orientation: ' + newDisplay.orientation + 'width: ' +
  newDisplay.width + ', height: ' + newDisplay.height);
});
```

**Reference**

[display.on('change')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonaddremovechange)
