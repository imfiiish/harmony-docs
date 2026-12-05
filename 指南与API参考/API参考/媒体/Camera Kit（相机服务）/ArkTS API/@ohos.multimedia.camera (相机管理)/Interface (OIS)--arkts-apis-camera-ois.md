---
title: "Interface (OIS)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-ois
fileName: arkts-apis-camera-ois
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > ArkTS API > @ohos.multimedia.camera (相机管理)"
updated: "2026-11-30 07:16:22"
---
# Interface (OIS)

OIS继承自[OISQuery](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-oisquery)。

光学防抖（Optical Image Stabilization）对象。

- 本模块首批接口从API version 10开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 本Interface首批接口从API version 24开始支持。

#### 导入模块

```
import { camera } from '@kit.CameraKit';
```

#### setOISMode24+

setOISMode(mode: OISMode): void

设置OIS模式。

设置OIS模式前，先通过[isOISModeSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-oisquery#isoismodesupported24)查询设置的模式是否支持OIS能力。

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API version 24开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Multimedia.Camera.Core

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| mode | [OISMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-e#oismode24) | 是 | 设置的OIS模式。 |

**错误码：**

以下错误码的详细介绍请参见[Camera错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-camera)。

| 错误码ID | 错误信息 |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**示例：**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setOISMode(photoSession: camera.PhotoSession, mode: camera.OISMode): void {
  try {
    if (photoSession.isOISModeSupported(mode)) {
      photoSession.setOISMode(mode);
    }
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The setOISMode call failed. error code: ${err.code}`);
  }
}
```

#### setOISModeCustom24+

setOISModeCustom(pitch: number, yaw: number): void

设置各轴向的自定义OIS偏置值，仅在[OISMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-e#oismode24)为CUSTOM模式时支持调用。通过[getCurrentOISMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-oisquery#getcurrentoismode24)获取当前OIS模式。

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API version 24开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Multimedia.Camera.Core

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| pitch | number | 是 | 俯仰轴偏置值。 |
| yaw | number | 是 | 偏航轴偏置值。 |

**错误码：**

以下错误码的详细介绍请参见[Camera错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-camera)。

| 错误码ID | 错误信息 |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**示例：**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setOISModeCustom(photoSession: camera.PhotoSession, pitch: number, yaw: number): void {
  if (photoSession.getCurrentOISMode() != camera.OISMode.CUSTOM) {
    console.error(`current OISmode not supported for setting`);
    return;
  }
  try {
    photoSession.setOISModeCustom(pitch, yaw);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The setOISModeCustom call failed. error code: ${err.code}`);
  }
}
```
