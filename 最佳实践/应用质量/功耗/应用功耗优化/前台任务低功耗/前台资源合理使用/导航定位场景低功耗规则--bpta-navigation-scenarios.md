---
title: "导航定位场景低功耗规则"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-navigation-scenarios
fileName: bpta-navigation-scenarios
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗优化 > 前台任务低功耗 > 前台资源合理使用"
updated: "2026-11-30 08:03:24"
---
# 导航定位场景低功耗规则

#### 规则

- 导航类应用需设置正确的应用类型，并使用系统自带的导航场景音效算法，避免冗余处理。
- 在导航类应用无语音播报等语音输出时，禁止持续向系统写入音频空数据。

#### 开发步骤

为了避免导航类应用无法使用系统低功耗方案，确保正确设置usage类型。配置音频渲染参数并创建AudioRenderer实例时，设置usage类型为audio.StreamUsage.STREAM_USAGE_NAVIGATION。

```
import { audio } from '@kit.AudioKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

let audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_44100,
  channels: audio.AudioChannel.CHANNEL_1,
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
};
let audioRendererInfo: audio.AudioRendererInfo = {
  usage: audio.StreamUsage.STREAM_USAGE_NAVIGATION,
  rendererFlags: 0
};
let audioRendererOptions: audio.AudioRendererOptions = {
  streamInfo: audioStreamInfo,
  rendererInfo: audioRendererInfo
};
audio.createAudioRenderer(audioRendererOptions, (err, data) => {
  if (err) {
    hilog.error(0x0000, 'Sample', `Invoke createAudioRenderer failed, code is ${err.code}, message is ${err.message}`);
    return;
  } else {
    hilog.info(0x0000, 'Sample', 'Invoke createAudioRenderer succeeded.');
    let audioRenderer = data;
  }
});
```

#### 调测验证

- 通过以下命令查看日志确认：
  ```
  hdc shell
  hilog | grep usage
  ```
- 执行效果如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/LGmITTvpRpqCQXuDoUJkVg/zh-cn_image_0000002229450993.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=93272EC0D979121B10AF1C25D419F48072676DD165813661761F412256C8802C)

#### 结果对比

- 优化前：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/KCUuhObiQnu-1PHexn5VYg/zh-cn_image_0000002193851136.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=D577C71CB132A49202A6906FA9EB9D14432B336AF1978B844CA9CF08DF4F9D57)

- 优化后，图中字段证明系统低功耗方案使能成功（根据实验室测试功耗，功耗负载降低约43.89%。）：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/xRczq5wJTCGSv_IcW2PSPA/zh-cn_image_0000002194010716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=9169F007A9306365A4C404A1A8E487F22A030EA31490F525E2E4A806BD53EA65)
