---
title: "Listening to Text Scaling Factor Value Changes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-setting-scaled-density
fileName: reader-setting-scaled-density
lang: en
section: "Guides and API references > Guides > Application Services > Reader Kit > Book Content Typesetting > Modifying Reading Settings"
updated: "2026-12-02 11:49:37"
---
# Listening to Text Scaling Factor Value Changes

In scenarios such as [Multi-Window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-intro), the value of the text scaling factor [Display.scaledDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display) may change. If the new value fails to match the currently applied value of the reader, you need to update the **scaledDensity** attribute of [ReaderSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#readersetting), triggering the **setPageConfig** API of **ReaderComponentController** for page re-typesetting.

#### API Description

This function involves one API. See the following table for detailed API information.

| API | Description |
| --- | --- |
| [setPageConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#setpageconfig)(pageConfig: ReaderSetting): void | Sets or modifies page typesetting attributes. |

#### Preparations

Before listening to the text scaling factor value changes, ensure that you have [built a reader](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-read-page).

#### Development Procedure

1. Import required modules.
  ```
  import { display } from '@kit.ArkUI';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the [display.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonadd--remove--change) API to listen to text scaling factor value changes.
  This API checks whether the system text scaling factor value equals the currently applied value of the reader. If not, it sets **isDensityChange** to **true** through [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) that manages the app-level variable status, and then closes the reading page.
  ```
  @Entry
  @Component
  struct Reader {
    private screenDensityCallBack: Callback<number> | null = null;
  
    aboutToAppear(): void {
      this.registerScreenDensityChange();
      hilog.info(0x0000, 'ReaderLog',
        'aboutToAppear : current scaledDensity = ' + this.readerSetting.scaledDensity + ', change scaledDensity = ' +
        display.getDefaultDisplaySync().scaledDensity);
    }
  
    /**
     * Register a listener for text scaling factor value changes.
     */
    registerScreenDensityChange() {
      this.screenDensityCallBack = (_data: number) => {
        let displaySync = display.getDefaultDisplaySync();
        let scaledDensity = displaySync.scaledDensity;
        if (scaledDensity !== this.readerSetting.scaledDensity) {
          AppStorage.setOrCreate('isDensityChange', true);
          this.getUIContext().getRouter().back();
        }
      }
      display.on('change', this.screenDensityCallBack);
    }
  
    aboutToDisappear(): void {
      display.off('change', this.screenDensityCallBack);
    }
  
    build() {
      // Implement it by referring to the reader building section.
    }
  }
  ```
3. On the parent page of the reading page, use the [@StorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storagelink) decorator to listen to **isDensityChange** changes.
  When you exit a reading page, the **onPageShow** lifecycle callback of the parent index page is triggered. If a **isDensityChange** value change is detected, the method of re-opening the reading page is executed.
  You can save the reading progress by referring to [Notifying the Reading Progress](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-progress), pass the saved progress information to the reading page upon re-entry, and call the [startPlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#startplay) API to resume reading.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  @Entry
  @Component
  struct Index {
    /**
     * Check whether the system text scaling factor value changes. If yes, restart the reader.
     */
    @StorageLink('isDensityChange') isDensityChange: boolean = false;
  
    onPageShow(): void {
      // If the text scaling factor value changes, re-open the book.
      if (this.isDensityChange) {
        this.jumper();
        AppStorage.setOrCreate('isDensityChange', false);
      }
    }
  
    private jumper() {
      this.getUIContext().getRouter().pushUrl({ url: "pages/Reader" }).catch(() => {
        hilog.error(0x0000, 'ReaderLog', 'pushUrl failed');
      });
    }
  
    build() {
      // Implement it based on your service requirements.
    }
  }
  ```
