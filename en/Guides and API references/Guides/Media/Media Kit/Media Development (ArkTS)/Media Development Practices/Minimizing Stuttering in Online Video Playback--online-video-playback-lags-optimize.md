---
title: "Minimizing Stuttering in Online Video Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/online-video-playback-lags-optimize
fileName: online-video-playback-lags-optimize
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Development Practices"
updated: "2026-12-02 11:48:06"
---
# Minimizing Stuttering in Online Video Playback

#### Overview

Smooth playback is essential for online video viewing. When [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) API is used with [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) to render and play online videos, frame freezing may occur. This issue typically arises due to poor network conditions or the loading of high-bitrate video content that requires more buffering time. With insufficient buffering time, the device frequently downloads video data from the server, causing playback stuttering or even stops. To mitigate this:

- Properly set the preferredBufferDuration attribute to increase the video buffering time. In a poor network environment, this solution can ensure more available buffer, thereby improving smoothness of video playing.
- For streaming media formats, use setBitrate() to dynamically adjust the bitrate and alleviate video buffering pressure. This solution trades off image quality for playback fluency under poor network conditions. For details about the streaming media formats supported by AVPlayer, see the description of setBitrate().

#### How to Implement

#### Buffer Mechanism

For the buffer, the download thread is the producer, and the read thread is the consumer. The producer writes data into the buffer, and the consumer reads data from it.

**Figure 1** Buffer mechanism

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/hx84c8eZSB-WmbcqVGr6fw/en-us_image_0000002828549989.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBB6C976B725BF38482CAD35CD6FF6A5385614F150EB6BDA978656B9C99440CE)

As shown in the preceding figure, there are four types of watermarks.

- Playback start watermark: restricts the behavior of the consumer. It limits the minimum amount of data required in the buffer before the read thread can begin reading data.
- Playback stop watermark: restricts the behavior of the consumer. It reserves the minimum amount of data in the buffer (maintaining a minimum balance).
- Download start watermark: restricts the behavior of the producer. It triggers the start of data downloading when the continuous data at the current read position falls below a specific threshold, ensuring uninterrupted consumption.
- Download pause watermark: restricts the behavior of the producer. It pauses download when the buffer is full.

**Table 1** Watermark description

| Watermark | Default Value | Description |
| --- | --- | --- |
| Playback start watermark | If the download rate is greater than or equal to the bitrate, the playback start watermark is calculated as 0.3 seconds multiplied by the bitrate. If the download rate is less than the bitrate, the playback start watermark is calculated as 5 seconds multiplied by the bitrate. If the playback start watermark is less than 10 KB, the value 10 KB is used. | A balanced approach is taken between achieving quick startup and maintaining smooth playback. |
| Playback stop watermark | Amount of data read at a time. If it is less than 5 KB, the value 5 KB is used. | It prevents the available data in the buffer from being used up. |
| Download start watermark | 480 KB | It reduces thread launch frequency, focusing on batch downloading to minimize CPU and instruction count consumption. |
| Download pause watermark | Buffer size | It pauses download when the buffer is full. Modification is supported. |

- Download speed: quantity of data written to the buffer within a unit time (not shorter than 500 ms). The minimum period for measuring the download rate is 500 ms, indicating that measurements are taken at least once every 500 ms.
- Bitrate: media bitrate parsed from the stream's descriptive information.
- When the buffer is full, the already-read data is sequentially freed from the buffer in the order they were read. This prevents the buffer from overflowing and thereby hindering the writing of new data.

The buffer working principle of **AVPlayer** is as follows:

1. When AVPlayer starts playing, it requests data from the server and stores the data in the in-memory buffer.
2. When the buffer has accumulated a sufficient amount of data for playback standards (playback start watermark), AVPlayer reads the downloaded data from the buffer and plays the video.
3. The video playback process is multi-threaded. The read and download operations are performed by two threads. During normal playback, the video is downloaded while being played. When the data volume in the buffer falls below the playback stop watermark, the playback is paused (the read thread stops reading data). Playback resumes once the buffer refills to the playback start watermark.

#### Multi-Bitrate Video Stream Switching

Traditional video formats like .mp4 or .flv package complete video and audio tracks in single files. These formats perform well for short videos, but struggle in poor network conditions with long-form content. During resolution switching, the entire video must be reloaded, causing noticeable playback lag. In contrast, streaming protocols (such as HLS or DASH) load video in shards, enabling dynamic bitrate adjustment. This delivers better performance in weak networks and smoother user experience during bitrate transitions. Below is a brief overview of multi-bitrate video stream switching.

**Figure 2** Multi-bitrate video stream switching

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/0P08fcn0TK-XJFaF-K9IZQ/en-us_image_0000002828669917.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C66A4754F9D788076F4CDB117BE5B7DC4CFFDEA0D912DF629FD67465829E4AE)

As shown in the preceding figure:

1. The video stream is encoded into three bitrate tiers, each containing complete playback segments. Initial playback starts at the high bitrate from segment 1 (index1 in the figure).
2. When network conditions deteriorate, the player switches to the medium bitrate at segment 2 and continues with this tier for segment 3.
3. If conditions worsen further, the player adjusts to the low bitrate at segment 4 and maintains this tier for segments 5 and 6.
4. As network quality recovers, the bitrate progressively scales back up to the high bitrate for segments 7, 8, and 9.

#### AVPlayer Development Procedure

To implement the optimization solutions outlined above, initialize **AVPlayer** with the following steps before playback. Key development procedures include:

1. Call [createAVPlayer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavplayer9) to create an AVPlayer instance. The initial state of AVPlayer is idle.
2. For streaming formats, register callbacks to obtain the bitrate, resolution, and buffer data.
  - on('availableBitrates') is triggered after transitioning to the prepared state, and returns a list of available bitrates. Use setBitrate() to select a value from this list.
  - on('bitrateDone') is triggered after the bitrate is successfully set using the setBitrate() method.
  - on('videoSizeChange') is triggered after the video size is adjusted. After the bit rate is set, AVPlayer buffers the video data of the new bit rate but consumes the video data of the old bit rate first. The preceding callback is triggered only when the video data of the new bit rate is about to be consumed.
  - on('bufferingUpdate') is a callback provided by AVPlayer during video playback, reflecting the buffer status. For details about the return value, see BufferingInfoType. The return value of the CACHED_DURATION type indicates the estimated playable buffer duration. Low values indicate potential stuttering. Combine this with the download speed (from Step 4) to implement adaptive bitrate logic.
3. Configure the media source and playback policy, initialize the video playback resource, and set **surfaceID** to ensure that the video window is properly displayed. Then, **AVPlayer** enters the prepared state.
  - Use setMediaSource() of AVPlayer to set the media source and playback policy. You can use createMediaSourceWithUrl() to create a media source or directly set the url attribute of AVPlayer. preferredBufferDuration in the playback policy is used to set the size of the player buffer. AVPlayer allocates buffer space based on this value.
  - The surfaceID attribute of AVPlayer needs to be obtained after the XComponent is created. For details, see the description about creating a surface ID using XComponent.
4. For video streaming formats, set a timer to periodically obtain the download speed and record the recent values.
  - getPlaybackInfo() can be proactively called after AVPlayer enters the prepared state to obtain some information during playback, including the average download speed of the video and download rate within 1s.
  - To mitigate the impact of transient speed fluctuations, use a rolling average of recent speeds as the basis for bitrate switching.

After the preceding configurations are complete, you can call the playback control methods of AVPlayer to start video playback. For details, see [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback).

#### Properly Setting the Buffer Size

To cope with playback issues caused by poor network conditions and high-bit-rate content, you should properly set the buffer size based on the media file size. A larger buffer reduces stalls by caching more content, allowing for longer playback times in poor network conditions or when switching to high-bit-rate content. However, an excessively large buffer can lead to high memory usage. Therefore, it is important to set the buffer size appropriately.

Currently, AVPlayer allows you to customize the buffer size. You can use [setMediaSource()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediasource12) to adjust the **preferredBufferDuration** parameter in **PlaybackStrategy**. The unit of **preferredBufferDuration** is second, and the buffer size is equal to the value of **preferredBufferDuration** multiplied by 1 MB. For example, if **preferredBufferDuration** is set to 20 seconds, the buffer size is 20 MB.

**Table 2** Buffer size settings for streaming media

| Default Buffer Size | Custom Buffer Size |
| --- | --- |
| 20 MB | 5 MB to 20 MB |

Refer to the buffer size range provided in the preceding table. If the size of a media file is small, set the buffer size to the file size. If the size of a media file exceeds the maximum configurable buffer size, set the buffer size to the maximum of 20 MB. The following example demonstrates how to configure **preferredBufferDuration**:

```
// entry/src/main/ets/common/CustomConfigs.ets
export class CustomConfigs {
  // ...
  public static readonly PREFERRED_BUFFER_SIZE = 20;

  public static readonly PLAYBACK_STRATEGY: media.PlaybackStrategy = {
    preferredWidth: 1920,
    preferredHeight: 1080,
    preferredBufferDuration: CustomConfigs.PREFERRED_BUFFER_SIZE
  };
  // ...
}
```

```
// entry/src/main/ets/viewmodel/AVPlayerController.ets
public async initAVPlayer(id: string, source: media.MediaSource, strategy: media.PlaybackStrategy) {
  // ...
    this.source = source;
    this.strategy = strategy;
    this.avPlayer.setMediaSource(this.source, this.strategy);
  } catch (error) {
    Logger.error(`initAVPlayer error: ${JSON.stringify(error)}`);
  }
}
```

In this topic, **AVPlayer** and **XComponent** are used to render and play an online video with the size of 56 MB under poor network conditions.

**Table 3** Stutter rate with different custom buffer sizes (a video with the size of 56 MB pause longer than 100 ms is considered one stutter)

| Custom Buffer Size | Stutter Rate (Stutter Rate = Stutter Count/play Duration) |
| --- | --- |
| 5 MB | 65.79% |
| 10 MB | 28.95% |
| 20 MB | 5.26% |

**Figure 3** Line chart of video stutter rate

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/AIZPviUVSWGdNqWxLNp2kA/en-us_image_0000002800270032.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=D82BFFA63884FB3B63522BD6D6C4DA2058BF32CA52001B62C1D23060EBC639CE)

Based on experimental data, when the media file size exceeds the maximum configurable buffer size, the larger the buffer, the lower the video stutter rate. Setting the buffer to its maximum value of 20 MB can minimize video stuttering to the greatest extent.

1. During the test, the playback duration should be defined according to the specific test objectives and scenarios. Generally, a duration of 3 to 5 minutes is recommended for consistency.
2. During loop playback, if the app re-creates a download instance, the new instance will download data again.
3. During loop playback, if the app does not re-create a download instance and the media file size is less than the buffer size, it repeatedly accesses the downloaded data without initiating a new download.
4. During loop playback, if the app does not re-create a download instance and the media file size is greater than the buffer size, it repeatedly downloads the overflow data during each playback loop.

#### Properly Adjusting the Video Streaming Bitrate

To handle weak network conditions for HLS/DASH video streams, in addition to setting the largest possible buffer, dynamically adjusting the bitrate during playback is recommended. The basic adjustment logic is as follows:

- When the buffer's playable duration is short and the current video download speed is lower than the target bitrate, consider downgrading the bitrate. To ensure smooth video playback, you can select an aggressive downgrading policy. For example, immediately reduce the bitrate when the download speed is detected to be lower than the bitrate, and allow multi-tier downgrades based on the magnitude of the speed deficit.
- When the buffer's playable duration is sufficient and the current video download speed exceeds the target bitrate, consider upgrading the bitrate. To avoid frequent bitrate switching, adopt a conservative upgrade policy with additional constraints. For example, after detecting that the download speed exceeds the bitrate, wait for the buffer to fill sufficiently before allowing an upgrade, and permit only single-tier increases per adjustment.

**AVPlayer** currently supports adaptive bitrate switching for HLS/DASH streams by default. However, this feature becomes disabled after a single call to **setBitrate()**. Subsequently, you need to design a custom bitrate switching policy. Below is an example implementation of such a policy based on **AVPlayer**.

**Figure 4** Bitrate adjustment policy

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/8EkQrud8T76EJOPNQkh33g/en-us_image_0000002800110096.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C5AFDBBFA46BBA7F9EB127A710DFECA5B58E3F883FCABDE7D448FB9F55B0E21)

1. Register bitrate-related callbacks, including **on('availableBitrates')**, **on('bitrateDone')**, and **on('videoSizeChange')**.
  ```
  // entry/src/main/ets/viewmodel/AVPlayerController.ets
  private setCustomCallback(avPlayer: media.AVPlayer) {
    avPlayer.on('availableBitrates', (bitrateList: Array<number>) => {
      // ...
      this.bitrateList = bitrateList.sort((a, b) => (a - b));
      // ...
      this.setBitrate(this.bitrateList[bitrateListLength - 1]);
      // ...
    });
    avPlayer.on('bitrateDone', (bitrate: number) => {
      // ...
      this.currentBitrateIndex = this.bitrateList.findIndex((value) => value === bitrate);
    });
    avPlayer.on('videoSizeChange', (width: number, height: number) => {
      // ...
      this.currentResolutionIndex = this.currentBitrateIndex;
      // ...
    });
    // ...
  }
  ```
2. Set a timer and use **getPlaybackInfo()** to obtain the download speed.
  - Since the download speed of AVPlayer is defined as the data written to the buffer within a unit time (no less than 500 ms), the timer must be set to at least 500 ms. In this example, the timer is configured as 500 ms.
  - You are advised to use the average of recent multiple download speeds instead of a single value to mitigate the impact of abrupt speed fluctuations on bitrate switching decisions. In this example, the average of the latest 3 download speeds is adopted as the criterion for bitrate adjustment.
  ```
  // entry/src/main/ets/viewmodel/AVPlayerController.ets
  private setPlaybackInfoInterval(avPlayer: media.AVPlayer) {
    this.playbackCallbackInterval = setInterval(async () => {
      avPlayer.getPlaybackInfo().then((playbackInfo: media.PlaybackInfo) => {
        this.videoInfo.averageDownloadRate = Number(playbackInfo[media.PlaybackInfoKey.AVG_DOWNLOAD_RATE]);
        this.videoInfo.downloadRate = Number(playbackInfo[media.PlaybackInfoKey.DOWNLOAD_RATE]);
        this.downloadRate = this.getRecentDownRate(this.videoInfo.downloadRate);
        this.maxDownloadRate = Math.max(this.downloadRate, this.maxDownloadRate);
      });
    }, AVPlayerConstants.PLAYBACK_INTERVAL_MS);
  }
  ```
3. Within the **on('bufferingUpdate')** callback, implement a custom bitrate adjustment policy based on the buffer status and download speed metrics.
  - Bitrate downgrade policy: When the remaining playable duration drops below a specified percentage of the buffer's maximum capacity, downgrade the current bitrate based on the real-time download speed.
  - Bitrate upgrade policy (all five conditions must be met):
    1. The current bitrate is not the highest bitrate.
    2. The remaining buffered duration meets or exceeds the maximum buffer duration of the next higher bitrate, ensuring smooth playback during the transition.
    3. The recent peak download speed exceeds the next higher bitrate, indicating potential network improvement.
    4. The system is not currently in the resolution adjustment phase (that is, the bitrate has been switched but the resolution remains unchanged) to avoid frequent upgrades.
    5. No resolution adjustments have occurred within a recent period of time, indicating network stability.
  ```
  // entry/src/main/ets/viewmodel/AVPlayerController.ets
  private setCustomCallback(avPlayer: media.AVPlayer) {
    // ...
    avPlayer.on('bufferingUpdate', (infoType: media.BufferingInfoType, value: number) => {
      // ...
      if (value < CustomConfigs.CACHED_PERCENT_THRESHOLD * this.maxBufferValueList[this.currentBitrateIndex!]) {
        const targetBitrate = this.findTargetBitrate();
        if (targetBitrate < this.bitrateList[this.currentBitrateIndex!]) {
          this.autoReduceBitrate(targetBitrate);
        }
      } else {
        const nextBitrateIndex = this.currentBitrateIndex! + 1;
        if (nextBitrateIndex < this.bitrateList.length && value > this.maxBufferValueList[nextBitrateIndex] &&
          this.maxDownloadRate >= this.bitrateList[nextBitrateIndex] &&
          !this.isNewResolutionCaching() && this.isBitrateUpAvailable) {
          this.autoIncreaseBitrate(this.bitrateList[nextBitrateIndex]);
        }
      }
    });
    // ...
  }
  ```

This section describes a test scenario where **AVPlayer**, integrated with **XComponent**, is used to render and play an HLS video stream containing three bitrate levels (low, medium, and high, corresponding to low, medium, and high resolutions, respectively). The video duration is 10 minutes. The initial conditions include setting **preferredBufferDuration** to 20 MB and using **setBitrate()** to force the video at high bitrate (this disables the adaptive switching logic of **AVPlayer**). During video playback, the video is first played in a normal network environment for two minutes, then switched to a poor network environment for two minutes, and finally switched back to the normal network environment until the video ends. The changes in video bitrate and resolution during the entire playback process are as follows:

**Table 4** Bitrates and resolutions during the video stream playback test (Note: The normal network environment during the test ensures smooth playback of the high-bitrate video stream, while the poor network environment only ensures smooth playback of the low-bitrate video stream).

| Time Range | Network Status | Bit Rate | Resolution | Description |
| --- | --- | --- | --- | --- |
| 0s to 120s | Normal | High | High | The video starts at a high resolution and plays smoothly. In this phase, the network quality is normal, allowing sufficient buffering of the high-bitrate video data. |
| 121s to 157s | Relatively lower | High | High | When transitioning to a poor network environment, the video continues playing at high bitrate due to the remaining buffered data. However, since the data consumption rate at the high bitrate exceeds the buffering rate under poor network conditions, the overall buffered data begins to decline. |
| 158s to 168s | Relatively lower | Low | High | Once the remaining buffered data drops below the bitrate switch threshold, the video switches to the low bitrate. In this phase, the player starts buffering low-bitrate video data while continuing to consume the remaining high-bitrate content. |
| 169s to 240s | Relatively lower | Low | Low | After the high-bitrate buffer is exhausted and the low-bitrate buffer reaches the playback start watermark, the video resolution switches to low. In this phase, the low-bitrate data is sufficiently buffered. |
| 241s to 353s | Normal | Middle | Low | When the network environment returns to normal and sufficient time has elapsed since the last resolution adjustment, consider upgrading the bitrate. Given that the low-bitrate buffer has sufficient playable duration and the peak network speed meets the medium-bitrate requirement, the bitrate is upgraded to medium. In this phase, the player starts buffering medium-bitrate data while consuming the remaining low-bitrate content, resulting in continued low-resolution playback. |
| 354s to 363s | Normal | Middle | Middle | After the low-bitrate buffer is exhausted and the medium-bitrate buffer reaches the playback start watermark, the video resolution switches to medium. In this phase, the medium-bitrate data is sufficiently buffered. |
| 364s to 408s | Normal | High | Middle | When sufficient time has elapsed since the last resolution adjustment, consider upgrading the bitrate. Given that the medium-bitrate buffer has sufficient playable duration and the peak network speed meets the high-bitrate requirement, the bitrate is upgraded to high. In this phase, the player starts buffering high-bitrate data while consuming the remaining medium-bitrate content, resulting in continued medium-resolution playback. |
| 409s to 600s | Normal | High | High | After the medium-bitrate buffer is exhausted and the high-bitrate buffer reaches the playback start watermark, the video resolution switches to high. In this phase, the video is played at a high resolution until the end of the video. |

Analysis of the data reveals the following insights:

1. Initial phase in poor network conditions: Video playback relies primarily on cached data. Therefore, setting a larger value for preferredBufferDuration allows more data to be buffered before network degradation, delaying the onset of stuttering.
2. Mid-phase in poor network conditions: As the buffer refill rate cannot sustain the consumption rate at the current bitrate, the buffered data volume continuously declines. To prevent stuttering due to buffer depletion, the bitrate should be downgraded promptly when the buffer reaches a predefined threshold. The threshold setting directly impacts user experience during the transition, requiring tailored thresholds for different bitrate tiers.
3. Bitrate-resolution transition dynamics: Upgrading from a lower bitrate to a higher resolution takes longer than downgrading. This delay occurs because after a bitrate switch, AVPlayer must first deplete the remaining cached data from the previous bitrate before rendering content at the new resolution. During downgrades, the trigger (low buffer) ensures minimal residual data, leading to faster resolution changes. Conversely, upgrades often occur with ample cached data, extending the transition duration.

#### FAQs

#### Video playback is normal after preferredBufferDuration is configured. However, when the user drags the progress bar, the video stutters and pauses. Why?

Reading data from unbuffered positions (for example, when the user drags the progress bar) or from some special sources that jump back and forth to download data during playback. If the amount of data read from the buffer falls below the playback stop watermark, the playback pauses to buffer data and continues once the playback start watermark is reached, resulting in stuttering. If the media file is not greater than 20 MB, set **preferredBufferDuration** based on the file size. If the media file is greater than 20 MB, set **preferredBufferDuration** to **20** to minimize stuttering.

The buffer size directly consumes app memory. For example, creating 10 video instances simultaneously with each configured to use a 20 MB buffer would result in 200 MB of memory usage, which can significantly impact app performance. If the buffer size is set based on the media file size, it can minimize the impact of setting the buffer on app performance.

#### For HLS video streams, calling **setBitrate()** to switch bitrates triggers the **on('bitrateDone')** callback immediately, but the **on('videoSizeChange')** callback is not triggered promptly. Why does the video resolution take time to switch after bitrate adjustment is completed?

After **setBitrate()** is called to switch the bit rate, the data in the current video buffer may not be fully consumed, and the video data of the new bit rate starts to be buffered. As a result, video data of both bit rates exists in the buffer. The video data of the new bit rate is consumed only after the video data of the previous bit rate is fully consumed. This is presented as a successful video resolution switch. To mitigate the impact of this issue, read the remaining playable duration from the return value of the **on('bufferingUpdate')** callback and call **setBitrate()** to switch the bitrate when this value is low, ensuring that the video data of the previous bitrate is consumed quickly.

When the remaining playable duration of buffered data is low, it is necessary to downgrade to an appropriate bitrate based on the current network conditions. When the bitrate downgrading is insufficient, the buffered video data of the previous bitrate may be exhausted, while the buffered data of the new bitrate fails to reach the playback start watermark within a short period, eventually leading to stuttering during the switching process.

#### Sample Code

- Adaptive Bitrate Adjustment for Network Video Streams
