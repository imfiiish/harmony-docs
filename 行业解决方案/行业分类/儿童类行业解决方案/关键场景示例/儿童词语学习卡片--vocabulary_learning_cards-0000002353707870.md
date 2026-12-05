---
title: "儿童词语学习卡片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/vocabulary_learning_cards-0000002353707870
fileName: vocabulary_learning_cards-0000002353707870
lang: cn
section: "行业解决方案 > 行业分类 > 儿童类行业解决方案 > 关键场景示例"
updated: "2026-11-06 05:08:16"
---
# 儿童词语学习卡片

#### 场景介绍

本示例面向儿童词汇学习场景，结合图文与发音强化记忆。支持左右滑动切换动物词语卡片，点击即可播放中、英文读音。技术实现上，采用了[AVPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/media-kit-intro#avplayer)播放音频，并通过[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-stack-layout)组件构建堆叠卡片轮转效果，提升交互体验。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/qz-OAzNzQ8yqSghNcoCN3Q/zh-cn_image_0000002810608757.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA6E149F2992B960FD5C0DF46D685C7A57E19E880FCB568E553BF401F9974B63)

#### 实现思路

1. 使用AVPlayer实现音频播放类MediaPlayer。
  ```
  export default class MediaPlayer {
    // singleton
    private static instance: MediaPlayer | null;
    // avPlayer
    public avPlayer: media.AVPlayer | null = null;
    // Status
    public static state: string = '';
    // Current audio ID
    public static curAudioId: string = '';
    // Currently Playing Resource
    public static audioUrl: string = '';
    // Whether to play
    public static isPlaying: boolean = false;
    // Playback Index
    public static playIndex: number = 0;
    // Song Duration
    public static duration: number = 0;
    // Playback Duration
    public static time: number = 0;
    // Playback Mode: 0: Single Track; 1: All Tracks (Default: Single Track)
    public static playMode: number = PLAY_SINGLE;
  
    // Private constructor to prevent external instantiation
    private constructor() {
    }
  
    // Method to obtain a singleton instance
    public static async getInstance(): Promise<MediaPlayer> {
      if (!MediaPlayer.instance) {
        MediaPlayer.instance = new MediaPlayer();
      }
      return MediaPlayer.instance;
    }
  
    // Initialize the player
    public async initialize(avPlayer: media.AVPlayer, context: common.UIAbilityContext): Promise<void> {
      if (avPlayer) {
        this.avPlayer = avPlayer;
        this.setupCallbacks(this.avPlayer, context);
        return;
      }
  
      try {
        avPlayer = await media.createAVPlayer();
        this.setupCallbacks(avPlayer, context);
      } catch (error) {
        hilog.error(0x0000, 'MediaPlayer', `Failed to initialize the player：${(error as BusinessError).message}`);
      }
    }
  
    private setupCallbacks(avPlayer: media.AVPlayer, context: common.UIAbilityContext): void {
      avPlayer.on('error', (err: BusinessError) => {
        MediaPlayer.instance?.reset();
        hilog.error(0x0000, 'err' + err, '');
      });
  
      avPlayer.on('stateChange', (state) => {
        MediaPlayer.state = state;
        switch (state) {
          case 'idle':
            MediaPlayer.isPlaying = false;
            MediaPlayer.state = 'idle';
  
            if (MediaPlayer.audioUrl !== '') {
              let fileDescriptor = context.resourceManager.getRawFdSync(MediaPlayer.audioUrl);
              let avFileDescriptor: media.AVFileDescriptor =
                { fd: fileDescriptor.fd, offset: fileDescriptor.offset, length: fileDescriptor.length };
              avPlayer.fdSrc = avFileDescriptor;
            }
            break;
          case 'initialized':
            MediaPlayer.state = 'initialized';
            avPlayer.prepare();
            break;
          case 'prepared':
            MediaPlayer.state = 'prepared';
            avPlayer.play();
            break;
          case 'playing':
            MediaPlayer.isPlaying = true;
            MediaPlayer.state = 'playing';
            break;
          case 'paused':
            MediaPlayer.state = 'paused';
            MediaPlayer.isPlaying = false;
            break;
          case 'completed':
            MediaPlayer.state = 'completed';
            MediaPlayer.isPlaying = false;
            break;
          case 'stopped':
            MediaPlayer.state = 'stopped';
            MediaPlayer.isPlaying = false;
            avPlayer.reset();
            break;
          case 'released':
            MediaPlayer.state = 'released';
            MediaPlayer.isPlaying = false;
            break;
          case 'error':
            MediaPlayer.state = 'error';
            avPlayer.reset();
            break;
          default:
            avPlayer.reset();
            break;
        }
      });
  
      avPlayer.on('seekDone', (seekDoneTime: number) => {
        MediaPlayer.time = seekDoneTime;
      });
  
      avPlayer.on('durationUpdate', (duration) => {
        MediaPlayer.duration = duration;
      });
  
      avPlayer.on('timeUpdate', (time) => {
        MediaPlayer.time = time;
      });
    }
  
    public async setAudioResourceFromRowFile(url: string, context: common.UIAbilityContext) {
      if (url === undefined) {
        return;
      }
  
      if (!this.avPlayer) {
        this.avPlayer = await this.getAVPlayer(context);
      }
  
      let fileDescriptor = context.resourceManager.getRawFdSync(url);
      let avFileDescriptor: media.AVFileDescriptor =
        { fd: fileDescriptor.fd, offset: fileDescriptor.offset, length: fileDescriptor.length };
      this.avPlayer.fdSrc = avFileDescriptor;
    }
  
    public async prepare() {
      if (!this.avPlayer) {
        return;
      }
  
      await this.avPlayer.prepare();
    }
  
    // Play function
    public async play() {
      if (!this.avPlayer) {
        return;
      }
      await this.avPlayer.play();
    }
  
    public async pause() {
      if (!this.avPlayer || !MediaPlayer.isPlaying) {
        return;
      }
  
      try {
        await this.avPlayer.pause();
        // Use MediaPlayer.curAudioId to determine the situation, and after stopping, play from the beginning next time.
        MediaPlayer.curAudioId = '';
      } catch (error) {
        hilog.error(0x0000, '', `Failed to pause playback: ${(error as BusinessError).message}`);
      }
    }
  
    public async reset() {
      if (!this.avPlayer) {
        return;
      }
      await this.avPlayer.reset();
    }
  
    public async stop() {
      if (!this.avPlayer || !MediaPlayer.isPlaying) {
        return;
      }
  
      try {
        await this.avPlayer.stop();
        await this.avPlayer.reset();
        MediaPlayer.curAudioId = '';
      } catch (error) {
        hilog.error(0x0000, '', `Failed to stop playback: ${(error as BusinessError).message}`);
      }
    }
  
    public async release() {
      if (!this.avPlayer) {
        return;
      }
  
      try {
        await this.stop();
        await this.avPlayer.release();
        this.avPlayer = null;
        MediaPlayer.instance = null;
      } catch (error) {
        hilog.error(0x0000, '', `Failed to release the player: ${(error as BusinessError).message}`);
      }
    }
  
    public setPlayIndex(index: number) {
      MediaPlayer.playIndex = index;
    }
  
    public getPlayIndex(): number {
      return MediaPlayer.playIndex;
    }
  
    public async getAVPlayer(context: common.UIAbilityContext): Promise<media.AVPlayer> {
      if (!this.avPlayer) {
        this.avPlayer = await media.createAVPlayer();
        this.setupCallbacks(this.avPlayer, context);
      }
      return this.avPlayer;
    }
  };
  ```
2. 使用Stack实现卡片堆叠，通过PanGesture实现手势左右滑动。
  ```
  Stack() {
    ForEach(this.swiperData, (item: CardsModel, index: number) => {
      Column({ space: this.scaled(index !== this.currentIndex ? 10 : 20) }) {
        Row({ space: this.scaled(index !== this.currentIndex ? 100 : 52) }) {
          Image(item.image)
            .width(this.scaled(index !== this.currentIndex ? 185 : 232))
            .height(this.scaled(index !== this.currentIndex ? 160 : 200));
          Column() {
            Text(item.pinyin)
              .fontSize(this.scaled(index !== this.currentIndex ? 25 : 32))
              .fontWeight(400);
            Text(item.chineseName)
              .fontSize(this.scaled(index !== this.currentIndex ? 38 : 48))
              .fontWeight(400)
              .margin({ top: this.scaled(5), bottom: this.scaled(16) });
            Text(item.englishName)
              .fontColor($r('app.color.blue'))
              .fontSize(this.scaled(index !== this.currentIndex ? 25 : 38))
              .fontWeight(400);
          };
        };
  
        Row() {
          Image(this.getChinesePronunciationIcon())
            .borderRadius(14)
            .width(this.scaled(92))
            .height(this.scaled(28))
            .margin({ left: '28%', right: this.scaled(13) })
            .onClick(async () => {
              let instance: MediaPlayer = await MediaPlayer.getInstance();
              MediaPlayer.audioUrl = item.chineseAudioUrl;
              let fileDescriptor = this.context.resourceManager.getRawFdSync(MediaPlayer.audioUrl);
              let avFileDescriptor: media.AVFileDescriptor =
                { fd: fileDescriptor.fd, offset: fileDescriptor.offset, length: fileDescriptor.length };
              (await instance.getAVPlayer(this.context)).fdSrc = avFileDescriptor;
            });
          Image(this.getEnglishPronunciationIcon())
            .borderRadius(14)
            .width(this.scaled(92))
            .height(this.scaled(28))
            .onClick(async () => {
              let instance: MediaPlayer = await MediaPlayer.getInstance();
              MediaPlayer.audioUrl = item.englishAudioUrl;
              let fileDescriptor = this.context.resourceManager.getRawFdSync(MediaPlayer.audioUrl);
              let avFileDescriptor: media.AVFileDescriptor =
                { fd: fileDescriptor.fd, offset: fileDescriptor.offset, length: fileDescriptor.length };
              (await instance.getAVPlayer(this.context)).fdSrc = avFileDescriptor;
            });
          Text(item.id + '/' + this.swiperData.length)
            .fontSize(this.scaled(index !== this.currentIndex ? 14 : 18))
            .fontWeight(400)
            .margin({ left: '15%' });
        };
      }
      .padding({
        top: this.scaled(index !== this.currentIndex ? 12 : 16),
        bottom: this.scaled(index !== this.currentIndex ? 18 : 25),
        left: this.scaled(index !== this.currentIndex ? 12 : 16),
        right: this.scaled(28)
      })
      .shadow(ShadowStyle.OUTER_DEFAULT_SM)
      .backgroundColor(Color.White)
      .borderRadius(this.scaled(16))
      .offset({
        x: this.getOffSetX(index),
        y: 0
      })
      .blur(index !== this.currentIndex ? 12 : 0)
      .zIndex(index !== this.currentIndex && this.getImgCoefficients(index) === 0 ?
        0 : 2 - Math.abs(this.getImgCoefficients(index)))
      .width(this.scaled(CommonConstants.CARD_BASE_WIDTH))
      .height(index !== this.currentIndex ? this.scaled(224) : CommonConstants.FULL_HEIGHT);
    });
  }
  .height(CommonConstants.FULL_HEIGHT)
  .width(CommonConstants.FULL_WIDTH)
  .gesture(
    PanGesture({ direction: PanDirection.Horizontal })
      .onActionStart((event: GestureEvent) => {
        this.startAnimation(event.offsetX < 0, this.automaticSlidingDuration);
      })
      .onActionEnd(() => {
      })
  )
  .alignContent(Alignment.Center);
  ```
3. 计算偏移量，通过animateTo实现轮转动画效果。
  ```
  /**
   * Calculate the offset
   */
  getOffSetX(index: number): number {
    let offsetIndex: number = this.getImgCoefficients(index);
    let tempOffset: number = Math.abs(offsetIndex);
    let offsetX: number = 0;
    if (tempOffset === 1) {
      // Determine the left and right offsets based on the image hierarchy coefficient.
      offsetX = this.scaled(-127) * offsetIndex;
    }
    return offsetX;
  }
  
  startAnimation(isLeft: boolean, duration: number): void {
    this.uiContext.animateTo({
      duration: duration,
    }, () => {
      let dataLength: number = this.swiperData.length;
      let tempIndex: number = isLeft ? this.currentIndex + 1 : this.currentIndex - 1 + dataLength;
      this.currentIndex = tempIndex % dataLength;
    });
  }
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets
│  ├──constants                         
│  │  └──CommonConstants.ets              // 静态常量类
│  ├──entryability
│  │  └──EntryAbility.ets                 // 程序入口类
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets
│  ├──model                         
│  │  └──CardsModel.ets                   // 卡片数据结构
│  ├──pages
│  │  ├──MainPage.ets                     // 主页面
│  │  └──SwiperStackComponent.ets         // 页面功能
│  └──utils  
│     └──MediaPlayer.ets                  // 音频播放类
└──entry/src/main/resources               // 应用静态资源目录
```

#### 参考文档

[Media Kit简介](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/media-kit-intro)

[层叠布局 (Stack)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-stack-layout)

[AVPlayer](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/media-kit-intro#avplayer)

[animateTo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto)

[PanGesture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-gestures-pangesture)

#### 示例代码

[儿童词语学习卡片示例代码](https://gitcode.com/scenario_samples/VocabularyLearningCards)
