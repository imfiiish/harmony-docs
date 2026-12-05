---
title: "Camera Controller (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-control-center
fileName: camera-control-center
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (ArkTS)"
updated: "2026-12-02 11:47:51"
---
# Camera Controller (ArkTS)

Starting from API version 20, the camera framework provides capabilities such as beautification and bokeh for apps in live streaming scenarios through the camera controller.

The camera controller is designed for live streaming and video calls and currently works only with the front camera in video mode, supporting up to 1080p resolution at 30fps.

#### How to Develop

Read [Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera) for the API reference.

1. Import the camera module, which provides camera-related properties and methods.
  ```
  import { camera } from '@kit.CameraKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call [isControlCenterSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-controlcenterquery#iscontrolcentersupported20) to check whether the current device and scenario support the camera controller.
  ```
  isControlCenterSupported(videoSession: camera.VideoSession): boolean {
    let isSupported: boolean = videoSession.isControlCenterSupported();
    return isSupported;
  }
  ```
3. Call [getSupportedEffectTypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-controlcenterquery#getsupportedeffecttypes20) to query the effect types supported by the camera controller on the current device and in the current scenario.
  ```
  getSupportedEffectTypes(videoSession: camera.VideoSession): camera.ControlCenterEffectType[] {
    let effectTypes: camera.ControlCenterEffectType[] = [];
    effectTypes = videoSession.getSupportedEffectTypes();
    return effectTypes;
  }
  ```
4. Call [enableControlCenter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-controlcenter#enablecontrolcenter20) to enable or disable the camera controller, if it is supported.
  ```
  enableControlCenter(videoSession: camera.VideoSession, enable: boolean): void {
    let isSupported: boolean = videoSession.isControlCenterSupported();
    if (isSupported) {
      videoSession.enableControlCenter(enable);
    }
  }
  ```
5. Once the camera controller is enabled, the **Video effects** icon is displayed in the status bar.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/tq37I_ZRTUSV2mGH_9KTvw/en-us_image_0000002828549947.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A5B6A0A9F10B54123BC523F1C52EE808D8F23702CEB1CA42DD1C0828B9F0755)
6. You can tap the **Video effects** icon to go to the secondary screen, where you can adjust effects like **Beautification** and **Background blur**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/TXQPvpWZRDiCBG3-EntwRg/en-us_image_0000002828669875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=3456340431C7E5EEA4F6687D3EF04C7AFFC1EB9B2591DA957745224F1F93F0A9)

#### Status Listening

Applications can listen for the enabled status of the camera controller's effects.

Register the [controlCenterEffectStatusChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#oncontrolcentereffectstatuschange20) callback to track changes in the enabled status of each effect.

When the enabled status of an effect in the camera controller changes, the callback returns the [ControlCenterStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#controlcenterstatusinfo20) parameter.

```
controlCenterEffectStatusChangeCallback(err: BusinessError, status: camera.ControlCenterStatusInfo): void {
  if (err !== undefined && err.code !== 0) {
    console.error(`Callback Error, errorCode: ${err.code}`);
    return;
  }
  console.info(`controlCenterEffectStatusChange: ${status}`);
}

registerControlCenterEffectStatusChangeCallback(videoSession: camera.VideoSession): void {
  videoSession.on('controlCenterEffectStatusChange', this.controlCenterEffectStatusChangeCallback);
}
```
