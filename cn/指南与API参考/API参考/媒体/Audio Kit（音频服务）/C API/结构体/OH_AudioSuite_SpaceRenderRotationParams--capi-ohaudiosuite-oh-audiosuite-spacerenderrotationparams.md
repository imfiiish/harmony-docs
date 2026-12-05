---
title: "OH_AudioSuite_SpaceRenderRotationParams"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiosuite-spacerenderrotationparams
fileName: capi-ohaudiosuite-oh-audiosuite-spacerenderrotationparams
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# OH_AudioSuite_SpaceRenderRotationParams

```
typedef struct OH_AudioSuite_SpaceRenderRotationParams {...} OH_AudioSuite_SpaceRenderRotationParams
```

#### 概述

定义空间渲染效果节点旋转模式配置参数。

**起始版本：** 23

**相关模块：** [OHAudioSuite](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohaudiosuite)

**所在头文件：** [native_audio_suite_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float x | 空间中的X坐标。取值范围为[-5.0, 5.0]，单位为米。 |
| float y | 空间中的Y坐标。取值范围为[-5.0, 5.0]，单位为米。 |
| float z | 空间中的Z坐标。取值范围为[-5.0, 5.0]，单位为米。 |
| int32_t surroundTime | 单周环绕时间。取值范围为[2, 40]，单位为秒。 |
| [OH_AudioSuite_SurroundDirection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_surrounddirection) surroundDirection | 环绕方向。0表示逆时针旋转，1表示顺时针旋转。 |
