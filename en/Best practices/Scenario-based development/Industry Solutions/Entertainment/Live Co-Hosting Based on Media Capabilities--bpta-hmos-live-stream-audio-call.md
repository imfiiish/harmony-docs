---
title: "Live Co-Hosting Based on Media Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-hmos-live-stream-audio-call
fileName: bpta-hmos-live-stream-audio-call
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:36"
---
# Live Co-Hosting Based on Media Capabilities

#### Overview

Co-hosting is a common scenario in live streaming. It refers to the real-time audio and video interaction between two or more hosts or between hosts and fans, implementing cross-space connections. It is widely used in fields such as entertainment interaction, e-commerce, and online education. For example, in entertainment scenarios, co-hosting supports PK and chorus interaction between hosts and audiences, improving audience engagement. In e-commerce scenarios, co-hosting between brand hosts and influencers can integrate their traffic to expand product exposure. In education scenarios, co-hosting between teachers and students can implement real-time Q&A and simulate offline classroom experience.

For live streaming apps, the core technologies on the client side are audio/video capture and encoding, which have been described in [Unicast Live Streaming Based on Media Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-hmos-live-stream-solution). In live co-hosting scenarios, decoding and rendering on audio/video streams of co-hosts (streamers/viewers) are added.

Therefore, this topic focuses on the decoding and playback of audio and video streams on the client side and describes the corresponding technical implementation solutions in detail. The live streaming push and pull protocols and cloud server transcoding and distribution are not involved in this topic. The following figure shows the processing procedure of the live co-hosting system.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/7DfdPShDSj2W49fnzhPjLw/en-us_image_0000002823966027.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EE0A944D238E65E844D765D396531FDC155B922A11F525D6EF162C6CB258965)

#### Live Co-Hosting Architecture

The following figure shows the layered technical architecture of the cloud, app client, and system in the scenario where two streamers co-host. In actual live streaming scenarios, multiple channels of co-hosting are supported. The technical solution and basic principles of each channel are similar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/rW65nKZSQvOZS5FJD8-nSw/en-us_image_0000002824004437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF0B46DE0DCC009CC5864C2AFD52E814CEE2DC4CB1737410B6BDDBDA0C12843A)

As shown in the preceding figure, the live co-hosting process consists of the following phases:

- Phase 1 (Initiating co-hosting): Streamer 1 initiates a co-hosting request through the app client. The cloud server receives the request and sends it to streamer 2. Streamer 2 sends an approval for the request to the cloud server through the app client.
- Phase 2 (Establishing co-hosting): The client app SDK of streamer 1 collects the audio and video data of streamer 1, encodes the data, and sends it to the cloud signaling server. The SDK also obtains the audio and video stream of streamer 2 from the cloud server, decodes and renders the stream on the local client, and then combines and displays the images of streamer 1 and streamer 2 on the local mobile phone screen based on the co-hosting UI layout designed by the app service layer. For streamer 2, the process is similar.
- Phase 3 (Viewing co-hosting): The cloud signaling server receives the audio and video data of streamer 1 and streamer 2, and performs the mixing operation on the cloud. Specifically, it combines the images of streamer 1 and streamer 2 into video frames based on the co-hosting UI layout, and mixes the two audio streams into one audio stream. After the mixing, the mixed stream is distributed to the viewer clients through CDN. The viewer clients pull the co-hosted audio and video stream based on the transmission protocol, and decode and play the stream through the local player.

As shown in the preceding process, cloud services such as service scheduling and signaling communication can be used across devices. Compared with the basic unicast scenario, the main difference in the co-hosting scenario is that the streamer side needs to add the audio and video decoding and playback capabilities. These capabilities can be developed and implemented through the APIs of Audio Kit, AVCodec Kit, and Graphic Kit. Generally, the audio and video data pulled by the viewer side comes from the cloud, and the mixing operation is completed on the cloud. Therefore, the viewer-side solution in the co-hosting scenario is the same as that in the unicast scenario. For details, see [Viewer-Side Solution](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-hmos-live-stream-solution#section1818019424273)

#### Streamer-Side Solution

#### When to Use

For example, in a scenario where two streamers co-host, during the recording of streamer 1, the device pulls the audio and video stream of streamer 2 from the cloud server and plays the stream synchronously with the preview image of streamer 1. Similarly, the process for streamer 2 is similar.

#### How to Implement

The client of streamer 1 pulls the video stream (usually in H.264 or H.265 format) of streamer 2 from the cloud server and decodes the stream. After the stream is associated with the surface ID created by **XComponent** of the co-hosting UI layout, the stream can be rendered and displayed on the screen. The following figure shows the principles.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/woBds-CaT8eRQiq0ho1HOQ/en-us_image_0000002795564402.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0822D1087D4F3597AA3C7BA434FDDB5D9E6EC14482169660058525A13FA0FAF4)

#### How to Develop

**(1) Local streamer recording**

The solution for the local streamer recording scenario is the same as that for the unicast scenario. For details, see [Streamer-Side Solution](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-hmos-live-stream-solution#section1343131711158).

**(2) Peer decoding and playback**

1. Create a video decoder instance.

```
int32_t VideoDecoder::Create(const std::string &videoCodecMime) {
    // Create a video decoder instance
    decoder = OH_VideoDecoder_CreateByMime(videoCodecMime.c_str());
    CHECK_AND_RETURN_RET_LOG(decoder != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Create failed");
    return AVCODEC_SAMPLE_ERR_OK;
}
```

2. Configure a video encoder.

```
int32_t VideoDecoder::Configure(const SampleInfo &sampleInfo) {
    // Configure the video decoder
    OH_AVFormat *format = OH_AVFormat_Create();
    CHECK_AND_RETURN_RET_LOG(format != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "AVFormat create failed");

    OH_AVFormat_SetIntValue(format, OH_MD_KEY_ROTATION, sampleInfo.videoInfo.videoRotation);
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_HEIGHT, sampleInfo.videoInfo.videoHeight);
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_WIDTH, sampleInfo.videoInfo.videoWidth);
    OH_AVFormat_SetDoubleValue(format, OH_MD_KEY_FRAME_RATE, sampleInfo.videoInfo.frameRate);
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_PIXEL_FORMAT, sampleInfo.videoInfo.pixelFormat);

    int ret = OH_VideoDecoder_Configure(decoder, format);
    CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Config failed, ret: %{public}d", ret);
    OH_AVFormat_Destroy(format);
    format = nullptr;

    return AVCODEC_SAMPLE_ERR_OK;
}
```

3. Register a decoding callback function.

```
int32_t VideoDecoder::SetCallback(CodecUserData *codecUserData) {
    int32_t ret = AV_ERR_OK;
    // Register the decoding callback function
    ret = OH_VideoDecoder_RegisterCallback(decoder,
                                           {SampleCallback::OnCodecError, SampleCallback::OnCodecFormatChange,
                                            SampleCallback::OnNeedInputBuffer, SampleCallback::OnNewOutputBuffer},
                                           codecUserData);
    CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Set callback failed, ret: %{public}d", ret);

    return AVCODEC_SAMPLE_ERR_OK;
}
```

4. Bind the decoder surface ID.

```
int32_t VideoDecoder::Config(const SampleInfo &sampleInfo, CodecUserData *codecUserData) {
    // ...
    // SetSurface from video decoder
    if (sampleInfo.videoInfo.window != nullptr) {
        int ret = OH_VideoDecoder_SetSurface(decoder, sampleInfo.videoInfo.window);
        CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK && sampleInfo.videoInfo.window, AVCODEC_SAMPLE_ERR_ERROR,
                                 "Set surface failed, ret: %{public}d", ret);
    }
    // ...

    return AVCODEC_SAMPLE_ERR_OK;
}
```

5. After the decoder starts, the video is displayed on the screen.

```
int32_t VideoDecoder::Start() {
    CHECK_AND_RETURN_RET_LOG(decoder != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Decoder is null");
    // Start the decoder
    int ret = OH_VideoDecoder_Start(decoder);
    CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Start failed, ret: %{public}d", ret);
    return AVCODEC_SAMPLE_ERR_OK;
}
```

#### Viewer-Side Solution

As shown in the [preceding architecture](#section1270917618481), the audio and video data pulled by the viewer side comes from the cloud, and the mixing operation is completed on the cloud. Therefore, the viewer-side solution is the same as that in the basic unicast scenario. For details, see [Viewer-Side Solution](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-hmos-live-stream-solution#section1818019424273).

#### Sample Code

- Live Co-Hosting Using the Media Subsystem
