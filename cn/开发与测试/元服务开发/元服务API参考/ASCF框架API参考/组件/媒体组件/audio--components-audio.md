---
title: "audio"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-audio
fileName: components-audio
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > 组件 > 媒体组件"
updated: "2026-11-27 06:56:06"
---
# audio

用于播放音频文件并控制其播放状态的组件。

**起始版本：** 1.0.16

**关联文档：** [has.createAudioContext](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-audio-context#hascreateaudiocontext)

**属性：**

| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| id | string | - | 否 | audio组件的唯一标识符。 |
| src | string | - | 否 | 要播放音频的资源地址。目前支持在线地址、项目路径、沙箱路径。 |
| loop | boolean | false | 否 | 是否循环播放。 |
| controls | boolean | false | 否 | 是否显示默认控件。 |
| poster | string | - | 否 | 默认控件上的音频封面的图片资源地址。目前支持在线地址、项目路径、沙箱路径。 |
| name | string | - | 否 | 默认控件上的音频名字。 |
| author | string | - | 否 | 默认控件上的作者名字。 |
| binderror | eventhandle | - | 否 | 当发生错误时触发error事件，detail = {errMsg: MediaError.code}。 |
| bindplay | eventhandle | - | 否 | 当开始/继续播放时触发play事件。 |
| bindpause | eventhandle | - | 否 | 当暂停播放时触发pause事件。 |
| bindtimeupdate | eventhandle | - | 否 | 当播放进度改变时触发timeupdate事件，detail = {currentTime, duration}。 |
| bindended | eventhandle | - | 否 | 当播放到末尾时触发ended事件。 |

**binderror的返回信息event.detail：**

| 字段 | 说明 |
| --- | --- |
| errMsg | 报错信息。 返回值说明： - 'MEDIA_ERR_ABORTED'：获取资源被用户禁止。 - 'MEDIA_ERR_NETWORK'：网络错误。 - 'MEDIA_ERR_DECODE'：解码错误。 - 'MEDIA_ERR_SRC_NOT_SUPPORTED'：不合适资源。 |

**bindtimeupdate的返回信息event.detail：**

| 字段 | 说明 |
| --- | --- |
| currentTime | 当前播放位置，单位：s。 |
| duration | 总时长，单位：s。 |

**示例：**

hxml文件：

```
<audio
  id="myAudio"
  poster="{{ posterImg }}"
  src="{{ srcStr }}"
  controls
  loop
  binderror="errorHandle"
  bindplay="playHandle"
  bindpause="pauseHandle"
  bindtimeupdate="timeupdateHandle"
  bindended="endedHandle"
></audio>
```

js文件：

```
Page({
  data: {
    posterImg: 'https://www.example.com/example.jpg', // 此处仅为样例，请开发者更换为可用图片资源地址
    srcStr: 'https://www.example.com/test.mp3', // 此处仅为样例，请开发者更换为可用音频资源地址
  },
  errorHandle(e) {
    console.error('audio error', e.detail);
  },
  playHandle(e) {
    console.info('audio play', e);
  },
  pauseHandle(e) {
    console.info('audio pause', e);
  },
  timeupdateHandle(e) {
    console.info('audio timeupdate', e.detail);
  },
  endedHandle(e) {
    console.info('audio ended', e);
  }
});
```

效果图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/bvyJ_yU_R3KX_7JUzNmBrA/zh-cn_image_0000002796999632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121331Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0DA9EA7EADD62B50DF530B1C6875EE7C48773481408671488DFF4156FD0DC1D)
