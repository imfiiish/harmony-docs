---
title: "Low-Power Rules in Navigation and Positioning Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-navigation-scenarios
fileName: bpta-navigation-scenarios
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:26"
---
# Low-Power Rules in Navigation and Positioning Scenarios

#### Rules

- Set a correct app type for the navigation app and use the built-in sound effect algorithm for navigation scenarios to avoid redundant processing.
- Prohibit the navigation app from continuously writing empty audio data to the system when there is no voice output.

#### How to Develop

To ensure that navigation apps can use the system's low-power scheme, you must correctly set

usage

. When setting audio rendering parameters and creating an

AudioRenderer

instance, set

usage

to

audio.StreamUsage.STREAM_USAGE_NAVIGATION

.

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

#### Debugging and Verification

- Run the following command to view logs:
  ```
  hdc shell
  hilog | grep usage
  ```
- The following figure shows the execution result.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/EbC3Q4OQSq6zE15Tu9IlgQ/en-us_image_0000002823965225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=92236CE78E947C35F5A4EA4DB89025D50B6AD1B811C37AF4A453B42FCD824033)

#### Result Comparison

- Before optimization
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/jXKhQg47SvqVkvWtEdmZ8A/en-us_image_0000002795405240.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=46F315DB23E479B2B536D2975320958FE8AD313DBAC7C2C52B54BE768970EDD0)

- After optimization, the fields in the figure indicate that the low-power solution is successfully enabled. (According to the lab test, the power consumption load decreases by about 43.89%.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/hGjwxlnMS6mboUmCIqnCBQ/en-us_image_0000002824005215.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C334C32C097D15AA0E02235B17A4A46223E6164D5062CA804FAB937AE4E3A12A)
