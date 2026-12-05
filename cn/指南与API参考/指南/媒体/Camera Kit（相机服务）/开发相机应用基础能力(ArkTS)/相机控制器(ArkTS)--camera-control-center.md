---
title: "相机控制器(ArkTS)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-control-center
fileName: camera-control-center
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Camera Kit（相机服务） > 开发相机应用基础能力(ArkTS)"
updated: "2026-11-30 07:06:06"
---
# 相机控制器(ArkTS)

从API version 20开始，相机框架通过相机控制器，为应用在直播场景提供美颜、虚化等能力。

相机控制器为直播和视频通话场景设计，目前仅支持在前置镜头的录像模式下使用，最高可支持1080P分辨率和30fps帧率。

#### 开发步骤

详细的API说明请参考[Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera)。

1. 导入camera接口，接口中提供了相机相关的属性和方法，导入方法如下。
  ```
  import { camera } from '@kit.CameraKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 通过[isControlCenterSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-controlcenterquery#iscontrolcentersupported20)接口，查询当前设备及当前场景是否支持相机控制器。
  ```
  isControlCenterSupported(videoSession: camera.VideoSession): boolean {
    let isSupported: boolean = videoSession.isControlCenterSupported();
    return isSupported;
  }
  ```
3. 通过[getSupportedEffectTypes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-controlcenterquery#getsupportedeffecttypes20)接口，查询当前设备及当前场景下，相机控制器支持的效果类型。
  ```
  getSupportedEffectTypes(videoSession: camera.VideoSession): camera.ControlCenterEffectType[] {
    let effectTypes: camera.ControlCenterEffectType[] = [];
    effectTypes = videoSession.getSupportedEffectTypes();
    return effectTypes;
  }
  ```
4. 若设备及场景支持相机控制器，使用[enableControlCenter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-controlcenter#enablecontrolcenter20)接口可启用或关闭控制器。
  ```
  enableControlCenter(videoSession: camera.VideoSession, enable: boolean): void {
    let isSupported: boolean = videoSession.isControlCenterSupported();
    if (isSupported) {
      videoSession.enableControlCenter(enable);
    }
  }
  ```
5. 使能相机控制器后，可以在状态栏看到新增的视频效果图标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/Xo8Am9JHTm6diOCcFGmXFw/zh-cn_image_0000002798152266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121200Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F143EB96BA0573255DE87B436BDFC435F7BCF0B93C2817F9520C2AD74F294B8)
6. 点击视频效果图标，在弹出的二级页面中，用户可调节控制器支持的效果，如图所示为美颜和背景虚化。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/jgQwaxO_Q6aLPt_WHr3usQ/zh-cn_image_0000002797992338.png?HW-CC-KV=V1&HW-CC-Date=20261205T121200Z&HW-CC-Expire=31536000000&HW-CC-Sign=0605D25525A2F27EA0233D25AF37777EC2757D45270674043F487F550AB41090)

#### 状态监听

使用相机控制器的过程中，应用可以监听控制器效果的使能状态。

通过注册[controlCenterEffectStatusChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-videosession#oncontrolcentereffectstatuschange20)的回调函数获取控制器中各效果的使能状态。

当控制器中某效果使能状态发生变化时，callback返回[ControlCenterStatusInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-i#controlcenterstatusinfo20)参数。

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
