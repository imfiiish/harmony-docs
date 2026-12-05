---
title: "Low-Power Rules in Video Encoding and Decoding Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-video-codec
fileName: bpta-video-codec
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:27"
---
# Low-Power Rules in Video Encoding and Decoding Scenarios

#### Rules

- Video applications must use video hardware codecs.
- In video scenarios, the dedicated video decoder (VDEC) should be used, which has a significantly better power consumption efficiency than the CPU software decoding. Therefore, you are advised to use the VDEC of the platform for video playback.

#### How to Develop

Call the **OH_AVCodec** APIs to use the video hardware codec for video processing.

```
// To create a decoder using a codec name, if the application has special requirements, such as selecting a decoder that supports a certain resolution specification, 
// the capability can be queried first, and then the decoder can be created based on the codec name.
OH_AVCapability *capability = OH_AVCodec_GetCapability(OH_AVCODEC_MIMETYPE_VIDEO_AVC, false);
const char *name = OH_AVCapability_GetName(capability);
// Create a decoder through mimetype
// Hard solution: Create H264 decoder. When there are multiple optional decoders, the system will create the most suitable decoder
OH_AVCodec *videoDec = OH_VideoDecoder_CreateByMime(OH_AVCODEC_MIMETYPE_VIDEO_AVC);
// Hard solution: Create H265 decoder
OH_AVCodec *videoDecH = OH_VideoDecoder_CreateByMime(OH_AVCODEC_MIMETYPE_VIDEO_HEVC);
```

#### Debugging and Verification

- Method 1: In the Command Prompt window, execute the hdc shell top command to check the CPU usage of top-running processes. If the CPU load of the av_codec_service process exceeds 5%, video hardware decoding has been enabled.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/5guOxVI_TXOYA0i95P8Vvw/en-us_image_0000002823964933.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF0A227E81E3F959BC4CED06B49DEE8A250BA83F6879C81649DD1B748A2ABC50)

- Method 2: Use the Profiler in DevEco Studio to capture systrace.
  Verify the load of the av_codec_service process via Systrace, as shown below. Frequent process wakeups with actual function executions indicate that hardware video decoding is active.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/uDLncr-SSGi0IfGttfDg-Q/en-us_image_0000002795564884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1B482A5DC353D54ADDDA305D0A2A6E58955D2382E1658A50FD0787F43CF6A70)
