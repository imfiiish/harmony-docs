---
title: "How do I hide the status bar in full screen mode and show it when not in full screen mode?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-360
fileName: faqs-arkui-360
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I hide the status bar in full screen mode and show it when not in full screen mode?

**Symptom**

After the [setWindowLayoutFullscreen](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) API is called to create an immersive layout in full screen mode, the status bar is hidden. What can be done to display the status bar when exiting the full screen mode and returning to the previous page?

**Solution**

When exiting full screen mode, call [setSpecificSystemBarEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setspecificsystembarenabled11) to enable the status bar, and then call [setWindowLayoutFullscreen](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) to refresh the layout for the setting to take effect.

Refer to the code snippet below.

First, obtain the window object. For details, see [Interface (Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window).

```
// EntryAbility.ets

onWindowStageCreate(windowStage: window.WindowStage): void {
  // Main window is created, set main page for this ability
  hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');

  windowStage.loadContent('pages/GridImage', (err) => {
    if (err.code) {
      hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
      return;
    }
    hilog.info(0x0000, 'testTag', 'Succeeded in loading the content.');

    let windowClass: window.Window = windowStage.getMainWindowSync(); // Obtain the main window of the application.
    // 1. Set the window to full screen.
    let isLayoutFullScreen = true;
    windowClass.setWindowLayoutFullScreen(isLayoutFullScreen);
    // 2. Cache the window object.
    AppStorage.setOrCreate('windowClass', windowClass);
  });
}
```

```
import { window } from '@kit.ArkUI';

@Entry
@Component
struct GridImage {
  @State message: string = 'Hello World';
  @State isVisible: boolean = true;
  @State isVisibleButton: boolean = true;
  data: number[] = [];
  windowClass = AppStorage.get<window.Window>('windowClass') as window.Window;

  aboutToAppear(): void {
    for (let i = 0; i < 40; i++) {
      this.data.push(i);
    }
  }

  build() {
    Stack() {
      Grid() {
        ForEach(this.data, (item: number, index: number) => {
          GridItem() {
            Image($r('app.media.startIcon'))
              .width('100%')
              .objectFit(ImageFit.Cover)
              .onClick(() => {
                let isLayoutFullScreen = true;
                this.windowClass.setWindowLayoutFullScreen(isLayoutFullScreen);
                this.windowClass.setSpecificSystemBarEnabled('status', false);
                this.windowClass.setSpecificSystemBarEnabled('navigationIndicator', false);
                this.isVisible = !this.isVisible;
              })
          }
          .aspectRatio(1)
        }, (item: number, index: number) => JSON.stringify(item) + index)
      }
      .visibility(this.isVisible ? Visibility.Visible : Visibility.None)
      .columnsTemplate('1fr 1fr 1fr 1fr')
      .rowsGap(2)
      .columnsGap(2)
      .height('100%')
      .width('100%')

      Image($r('app.media.startIcon'))
        .objectFit(ImageFit.Contain)
        .width('100%')
        .visibility(this.isVisible ? Visibility.None : Visibility.Visible)
        .onClick(() => {
          let isLayoutFullScreen = false;
          this.windowClass.setSpecificSystemBarEnabled('status', true);
          this.windowClass.setSpecificSystemBarEnabled('navigationIndicator', true);
          this.windowClass.setWindowLayoutFullScreen(isLayoutFullScreen);
          this.isVisible = !this.isVisible;
        })
    }
  }
}
```
