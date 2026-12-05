---
title: "Connecting to Stylus Frame Boost"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-stylus-frame-boost
fileName: pen-stylus-frame-boost
lang: en
section: "Guides and API references > Guides > System > Hardware > Pen Kit > Handwriting Feature Development"
updated: "2026-12-02 11:53:19"
---
# Connecting to Stylus Frame Boost

In API version 26.0.0 and later versions, the stylus frame boost API is added to reduce the stylus writing latency for note apps.

#### Use Cases

When a user uses the writing and drawing function, the corresponding app obtains the type of the touch event on the screen, and calls the stylus frame boost API to reduce the stylus writing latency.

#### Constraints

- To call the stylus frame boost capability, you need to apply for the ohos.permission.STYLUS_FRAME_BOOST permission.
- If a device is not connected to a stylus, the stylus frame boost capability cannot be used.
- The screen refresh rate of the app must be greater than 60 Hz.

#### API Description

The following table describes the stylus frame boost API. For more information about the API and its usage, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-stylusframeboost).

| API Name | Description |
| --- | --- |
| [forceRefreshOneFrame](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-stylusframeboost#forcerefreshoneframe)(action: number): number | Reduces the stylus writing latency of handwriting apps at a high frame rate. |

#### Development Procedure

1. Declare the **ohos.permission.STYLUS_FRAME_BOOST** permission in the **module.json5** configuration file.
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.STYLUS_FRAME_BOOST"
    }
  ]
  ```
2. Import related modules and call the stylus frame boost API to reduce the stylus writing latency.
  ```
  import { inputDevice } from '@kit.InputKit';
  import { StylusFrameBoost } from '@kit.Penkit';
  
  @Entry
  @Component
  struct StylusFrameBoostDemo {
    private device: PencilHelper = new PencilHelper()
    private stylusFrameBoost: StylusFrameBoost = new StylusFrameBoost();
  
    build() {
      Column() {
        Canvas()
          .onTouch((event: TouchEvent) => {
            // Check whether a stylus is connected. This API depends on the stylus service.
            if (this.device.hasPencil) {
              if (event.sourceTool === SourceTool.Pen || event.sourceTool === SourceTool.MOUSE ||
                event.sourceTool === SourceTool.Finger) {
                this.handleWriteEvent(event)
              }
            }
          })
      }
    }
  
    aboutToAppear(): void {
      this.device.init();
    }
  
    handleWriteEvent(event: TouchEvent) {
      if (event.touches.length <= 0) {
        return
      }
      switch (event.type) {
        case TouchType.Down:
          try {
            this.stylusFrameBoost.forceRefreshOneFrame(event.type);
          } catch (error) {
            console.error(`Failed to stylusFrameBoost. Code: ${error.code}, message: ${error.message}`);
          }
          break
        case TouchType.Move:
          try {
            this.stylusFrameBoost.forceRefreshOneFrame(event.type);
          } catch (error) {
            console.error(`Failed to stylusFrameBoost. Code: ${error.code}, message: ${error.message}`);
          }
          break
        case TouchType.Up:
        case TouchType.Cancel:
          try {
            this.stylusFrameBoost.forceRefreshOneFrame(event.type);
          } catch (error) {
            console.error(`Failed to stylusFrameBoost. Code: ${error.code}, message: ${error.message}`);
          }
          break
      }
    }
  }
  
  class PencilHelper {
    private _hasPencil: boolean = false
    private pencilId: number = 0
  
    public get hasPencil(): boolean {
      return this._hasPencil
    }
  
    async init() {
      const deviceIds = await inputDevice.getDeviceList()
      inputDevice.on('change', async (device: inputDevice.DeviceListener) => {
        if (device.type === 'add') {
          const isPencil = await this.isPencil(device.deviceId)
          if (isPencil) {
            this._hasPencil = true
            this.pencilId = device.deviceId
          }
        } else if (this.pencilId === device.deviceId) {
          // The information is deleted and cannot be queried. Only the previous ID can be used for determination.
          this._hasPencil = false
          this.pencilId = 0
        }
      })
      for (const id of deviceIds) {
        const isPencil = await this.isPencil(id)
        if (isPencil) {
          this._hasPencil = true
          this.pencilId = id
          break
        }
      }
    }
  
    async isPencil(deviceId: number) {
      const info = await inputDevice.getDeviceInfo(deviceId)
      return info.name.toLowerCase().indexOf('pencil') >= 0
    }
  }
  ```
