---
title: "播放视频，摘下耳机后暂停播放，佩戴上以后未恢复播放"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-33
fileName: faqs-audio-33
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:41"
---
# 播放视频，摘下耳机后暂停播放，佩戴上以后未恢复播放

#### 问题现象

播放视频，耳机断开连接后暂停播放，耳机再次连接后未恢复播放。

#### 背景知识

1. AudioRoutingManager：提供音频输入输出设备管理能力，包括查询输入输出设备信息、监听设备连接状态变化等。
2. on('deviceChange')：监听音频设备连接状态变化事件（当音频设备连接状态发生变化时触发）。使用callback异步回调。回调返回的参数有设备连接状态变化DeviceChangeType和设备信息AudioDeviceDescriptors。设备连接状态变化DeviceChangeType有以下两种状态：
  | 名称 | 值 | 说明 |
  | --- | --- | --- |
  | CONNECT | 0 | 设备连接 |
  | DISCONNECT | 1 | 断开设备连接 |

#### 问题定位

1. 检查是否有音频设备连接状态发生变化的监听。
2. 如果有监听，检查在监听函数里是否有再次连接后开启播放的逻辑。

#### 分析结论

未增加音频设备连接状态的监听函数或无再次连接时播放视频的逻辑，导致耳机再次连接时无法继续播放。

#### 修改建议

添加音频设备连接状态发生变化的监听，在监听里完成再次连接后开启播放的逻辑。

```
import audio from '@ohos.multimedia.audio';

@Entry
@Component
struct AudioConnectPlayExample {
  private controller: VideoController = new VideoController();
  private videoSrc: string = 'https://xxxxxxxxxx.mp4'; // 具体的视频地址
  private audioManager = audio.getAudioManager();
  private isPlay = false;

  aboutToAppear(): void {
    let audioRoutingManager = this.audioManager.getRoutingManager();
    // 注册音频输出设备改变状态事件
    audioRoutingManager.on('deviceChange', audio.DeviceFlag.OUTPUT_DEVICES_FLAG,
      (deviceChanged: audio.DeviceChangeAction) => {
        // 设备连接状态变化，0为连接，1为断开连接
        if (deviceChanged.type === 1 && this.isPlay) {
          this.controller.pause();
        } else if (deviceChanged.type === 0 && !this.isPlay) {
          this.controller.start();
        }
      });
  }

  aboutToDisappear(): void {
    let audioRoutingManager = this.audioManager.getRoutingManager();
    // 注销音频输出设备改变状态事件
    audioRoutingManager.off('deviceChange');
  }

  build() {
    Column() {
      Video({
        src: this.videoSrc,
        controller: this.controller
      })
        .onStart(() => {
          this.isPlay = true;
        })
        .onPause(() => {
          this.isPlay = false;
        })
    }
  }
}
```
