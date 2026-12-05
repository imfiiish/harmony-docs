---
title: "@performance/gif-hardware-decoding-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-gif-hardware-decoding-check
fileName: ide-gif-hardware-decoding-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:57"
---
# @performance/gif-hardware-decoding-check

Enable hardware decoding to improve GIF loading performance when the @ohos/gif-drawable library is used to decode GIF images.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/gif-hardware-decoding-check": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// @ohos/gif-drawable can be downloaded and installed by running ohpm install @ohos/gif-drawable@2.1.0.
import { GIFComponentV2, ResourceLoader } from '@ohos/gif-drawable'

@Entry
@ComponentV2
struct GifDrawableNoReport0 {
  @Local model2:GIFComponentV2.ControllerOptions = new GIFComponentV2.ControllerOptions();
  @Local gifAutoPlay:boolean = false;
  @Local gifReset:boolean = false;

  aboutToAppear(): void {
    this.model2.destroy();
    let model22:GIFComponentV2.ControllerOptions = new GIFComponentV2.ControllerOptions();
    // Call the setOpenHardware API and set the value to true to enable hardware decoding.
    model22.setOpenHardware(true);
    model22.setSpeedFactor(1);
    ResourceLoader.downloadDataWithContext(this.getUIContext().getHostContext(), {
      url: 'https://example.com/test.gif'
    }, (sucBuffer: ArrayBuffer) => {
      model22.loadBuffer(sucBuffer, () => {
        console.log('Successfully loaded and parsed the image, triggering the callback for rendering.')
        this.gifAutoPlay = true;
        // Assign new user configuration parameters to the component data to implement the subsequent GIF animation effect.
        this.model2 = model22;
      })
    }, (err: string) => {
      // Handle service logic based on the returned error message (display a failure placeholder image, reload, load another image, and more).
    })
  }
  build() {
    Row() {
      GIFComponentV2({model:this.model2!!, autoPlay:this.gifAutoPlay!!, resetGif: this.gifReset!!})
    }
  }
}
```

#### Example of Incorrect Code

```
// @ohos/gif-drawable can be downloaded and installed by running ohpm install @ohos/gif-drawable@2.1.0.
import { GIFComponentV2, ResourceLoader } from '@ohos/gif-drawable'

@Entry
@ComponentV2
struct GifDrawableReport0 {
  // Call the setOpenHardware API and set the value to true to enable hardware decoding.
  // If model0 does not call the setOpenHardware API, an alarm is generated.
  @Local model0: GIFComponentV2.ControllerOptions = new GIFComponentV2.ControllerOptions();
  @Local gifAutoPlay:boolean = false;
  @Local gifReset:boolean = false;

  aboutToAppear(): void {
    this.model0.destroy();
    // If model00 does not call the setOpenHardware API, an alarm is generated.
    let model00: GIFComponentV2.ControllerOptions = new GIFComponentV2.ControllerOptions();
    model00.setSpeedFactor(1);
    ResourceLoader.downloadDataWithContext(this.getUIContext().getHostContext(), {
      url: 'https://example.com/test.gif'
    }, (sucBuffer: ArrayBuffer) => {
      model00.loadBuffer(sucBuffer, () => {
        console.log('Successfully loaded and parsed the image, triggering the callback for rendering.')
        this.gifAutoPlay = true;
        // Assign new user configuration parameters to the component data to implement the subsequent GIF animation effect.
        this.model0 = model00;
      })
    }, (err: string) => {
      // Handle service logic based on the returned error message (display a failure placeholder image, reload, load another image, and more).
    })
  }
  build() {
    Row() {
      GIFComponentV2({model:this.model0!!, autoPlay:this.gifAutoPlay!!, resetGif: this.gifReset!!})
    }
  }
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
