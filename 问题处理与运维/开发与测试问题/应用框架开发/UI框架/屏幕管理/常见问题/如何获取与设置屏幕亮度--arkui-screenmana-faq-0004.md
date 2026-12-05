---
title: "如何获取与设置屏幕亮度"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-screenmana-faq-0004
fileName: arkui-screenmana-faq-0004
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 屏幕管理 > 常见问题"
updated: "2026-11-19 01:48:39"
---
# 如何获取与设置屏幕亮度

**Q：如何获取与设置屏幕亮度？**

**A**：获取与设置屏幕亮度可以通过如下两种方式：

1. 通过使用settings实现屏幕亮度的获取与设置：
  1. 通过使用settings.getValueSync()方法可获取屏幕亮度，传入应用上下文与数据项的名称（屏幕亮度为settings.display.SCREEN_BRIGHTNESS_STATUS），以及默认值，即可获取当前屏幕亮度，获取值范围为0-255。
    ```
    Button('获取屏幕亮度')
      .width(328)
      .margin({
        top: 16,
        bottom:16
      })
      .onClick(() => {
        // Get screen brightness through the getValueSync() method.
        this.settingsBrightness = settings.getValueSync(this.context, settings.display.SCREEN_BRIGHTNESS_STATUS, '10');
      })
    ```
  2. 通过使用settings.setValue()方法可设置屏幕亮度，传入应用上下文与数据项的名称（屏幕亮度为settings.display.SCREEN_BRIGHTNESS_STATUS），以及设置值，即可设置当前屏幕亮度。需要注意的是，settings.setValue()方法仅系统应用可用。
  3. 使用brightness.setValue实现屏幕亮度调节，注意该接口仅系统应用可用。
    ```
    import { brightness } from '@kit.BasicServicesKit';
    try {
      // Set the system screen brightness.
      brightness.setValue(128);
    } catch (err) {
      console.error(`Failed to set brightness. Code: ${err.code}, message: ${err.message}`);
    }
    ```
2. 通过使用window模块实现屏幕亮度的获取与设置：
  1. 在EntryAbility.ets的onWindowStageCreate方法中设置一个AppStorage，保存window实例。
    ```
    onWindowStageCreate(windowStage: window.WindowStage): void {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
      let windowClass = windowStage.getMainWindowSync();
      AppStorage.setOrCreate('windowClass',windowClass);
      // ...
    }
    ```
  2. 通过window实例的getWindowProperties()获取窗口属性，其中包括屏幕亮度的信息。
    ```
    Button('获取屏幕亮度')
      .width(328)
      .margin({
        top: 16,
        bottom:16
      })
      .onClick(() => {
        try {
          // By retrieving window properties using getWindowProperties(), the screen brightness can be obtained.
          let properties = this.windowClass?.getWindowProperties();
          this.windowBrightness = properties?.brightness ?? -1;
        } catch (exception) {
          hilog.error(0x0000, TAG,
            `Failed to obtain the window properties. Cause code: ${exception.code}, message: ${exception.message}`);
        }
      })
    ```
    屏幕亮度。该参数为浮点数，可设置的亮度范围为0.0,1.00.0,1.0，其取1.0时表示最大亮度值。如果窗口没有设置亮度值，表示亮度跟随系统，此时获取到的亮度值为-1。
  3. 通过window实例提供的setWindowBrightness()方法，即可设置屏幕亮度。
    ```
    Button('设置屏幕亮度')
      .width(328)
      .onClick(() => {
        try {
          this.windowBrightness = Math.random() * (1.0 - 0.0) + 0.0;
          if (this.windowBrightness < 0 || this.windowBrightness > 1) {
            hilog.error(0x0000, TAG, `WindowBrightness is not within the valid range`);
            return;
          }
          this.windowClass?.setWindowBrightness(this.windowBrightness, (err: BusinessError) => {
            const errCode: number = err.code;
            if (errCode) {
              hilog.error(0x0000, TAG,
                `Failed to set the brightness. Cause code: ${err.code}, message: ${err.message}`);
              return;
            }
            hilog.info(0x0000, TAG, 'Succeeded in setting the brightness.');
          });
        } catch (exception) {
          hilog.error(0x0000, TAG,
            `Failed to set the brightness. Cause code: ${exception.code}, message: ${exception.message}`);
        }
      })
    ```
    该接口设置的屏幕亮度仅在应用内生效，不影响系统本身屏幕亮度。

参考链接：[@ohos.settings (设置数据项名称)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-settings)。

**Q：如何获取屏幕的宽度、高度、分辨率和横竖屏等信息？**

A：引入屏幕属性模块，通过调用[display.getDefaultDisplaySync()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9)方法获取display对象后，可获取到屏幕的宽度、高度、分辨率和横竖屏等信息。
