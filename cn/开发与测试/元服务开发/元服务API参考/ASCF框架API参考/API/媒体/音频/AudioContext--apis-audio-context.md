---
title: "AudioContext"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-audio-context
fileName: apis-audio-context
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 媒体 > 音频"
updated: "2026-11-27 06:56:09"
---
# AudioContext

#### has.createAudioContext

has.createAudioContext(string id): AudioContext

创建内部[audio](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-audio)上下文AudioContext对象。

**起始版本：** 1.0.16

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| id | string | 是 | [audio](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-audio)组件的id。 |

**返回值：**

返回AudioContext对象。

**示例：**

```
const audioContext = has.createAudioContext('myAudio');
```

#### AudioContext

AudioContext实例，可通过[has.createAudioContext](#hascreateaudiocontext)获取。

AudioContext通过id跟一个[audio](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-audio)组件绑定，操作对应的[audio](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-audio)组件。

**起始版本：** 1.0.16

#### AudioContext.setSrc()

AudioContext.setSrc(string src): void

设置音频地址。

**起始版本：** 1.0.16

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| src | string | 是 | 音频地址。 |

**示例：**

```
const audioContext = has.createAudioContext('myAudio');
audioContext.setSrc('https://www.example.com/test.mp3'); // 此处仅为样例，请开发者更换为可用的网址
audioContext.play();
```

#### AudioContext.play()

AudioContext.play(): void

播放音频。

**起始版本：** 1.0.16

**示例：**

```
const audioContext = has.createAudioContext('myAudio');
audioContext.setSrc('https://www.example.com/test.mp3'); // 此处仅为样例，请开发者更换为可用的网址
audioContext.play();
```

#### AudioContext.pause()

AudioContext.pause(): void

暂停播放音频。

**起始版本：** 1.0.16

**示例：**

```
const audioContext = has.createAudioContext('myAudio');
audioContext.setSrc('https://www.example.com/test.mp3'); // 此处仅为样例，请开发者更换为可用的网址
audioContext.pause();
```

#### AudioContext.seek()

AudioContext.seek(number position): void

跳转到指定位置。

**起始版本：** 1.0.16

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| position | number | 是 | 跳转位置，单位：s。 |

**示例：**

```
const audioContext = has.createAudioContext('myAudio');
audioContext.setSrc('https://www.example.com/test.mp3'); // 此处仅为样例，请开发者更换为可用的网址
audioContext.seek(20);
```
