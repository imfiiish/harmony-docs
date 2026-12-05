---
title: "应用从后台返回前台时，视频窗口闪屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-862
fileName: faqs-arkui-862
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:11"
---
# 应用从后台返回前台时，视频窗口闪屏

#### 问题现象

应用从后台返回前台时，视频窗口内容闪过其他内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/K2oTY7Q4SOS8SUy9zR1_3Q/zh-cn_image_0000002628398894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2EF077960700B6E56DAA29B460E0B5F32BD47FA89C3BE9FE0FED6C34CDAD036)

#### 背景知识

- onPageShow/onPageHide在页面跳转、应用进入/退出前台等场景时触发一次。
- Video为用于播放视频文件并控制其播放状态的组件。

#### 问题定位

1. 使用DevEco Testing查看问题组件，为Stack组件下的Video组件，且同层组件为Image组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/OhIreg0URLag0w0wB8rmSw/zh-cn_image_0000002658798169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E870138ED01CA6704D57A76CBFB8A589619FC1691C3E9CEAB1257A78911AD0A)
2. 查看该页面的相关设置，发现页面使用了onPageShow和onPageHide在应用进入和退出前台时控制图片的显示。应用退出前台暂停播放时显示静态图片，返回前台恢复播放时又从图片切换到视频，造成视频窗口闪屏。
  ```
  import { window } from '@kit.ArkUI';
  import { common } from '@kit.AbilityKit';
  
  @Entry
  @Component
  export struct Index {
    private videoSrc: ResourceStr = $rawfile('video1.mp4'); // $rawfile('video1.mp4')需要替换为开发者需要的视频资源文件
    controller: VideoController = new VideoController();
    @State showImg: boolean = true;
    context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
    aboutToAppear(): void {
      window.getLastWindow(this.context).then((lastWindow) => {
        lastWindow.setWindowLayoutFullScreen(true);
        let systemBarProperties: window.SystemBarProperties = {
          statusBarColor: '#00000000',
          statusBarContentColor: '#ffffff'
        };
        lastWindow.setWindowSystemBarProperties(systemBarProperties);
      });
    }
  
    onPageHide(): void {
      // 应用退到后台时显示预览图和暂停视频
      this.showImg = true;
      this.controller.pause();
    }
  
    onPageShow(): void {
      // 应用返回时播放视频
      // 模拟视频加载
      setTimeout(() => {
        this.controller.start();
      }, 300);
    }
  
    build() {
      Stack({ alignContent: Alignment.Start }) {
        Video({
          src: this.videoSrc,
          controller: this.controller,
        })
          .width('100%')
          .height('90%')
          .objectFit(ImageFit.Contain)
          .loop(true)
          .autoPlay(true)
          .onStart(() => {
            this.showImg = false; // 开始播放视频时不显示预览图
          });
        if (this.showImg) {
          Image($r('app.media.myposter1')) // $r('app.media.myposter1')需要替换为开发者需要的图片资源文件
            .width('100%')
            .height('90%')
            .objectFit(ImageFit.Contain);
        }
      }
      .height('100%')
      .width('100%')
      .backgroundColor(Color.Black)
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]); // 扩展页面区域到导航栏和状态栏
    }
  }
  ```

#### 分析结论

应用退出前台暂停播放时显示静态图片，返回前台恢复播放时又从图片切换到视频，造成视频窗口闪屏。

#### 修改建议

应用进入和退出前台时不改变图片的显示，只在初次播放时改变。

```
import { window } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

interface DurationObject {
  duration: number;
}

interface TimeObject {
  time: number;
}

@Entry
@Component
export struct Index {
  private videoSrc: ResourceStr = $rawfile('video1.mp4'); // $rawfile('video1.mp4')需要替换为开发者需要的视频资源文件
  controller: VideoController = new VideoController();
  @State showImg: boolean = true;
  @State isPlay: boolean = false;
  @State durationTime: number = 0;
  @State currentTime: number = 0;
  @State sliderWidth: number = 230;
  @State @Watch('changeOrientation') isFull: boolean = false;
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;

  aboutToAppear(): void {
    window.getLastWindow(this.context).then((lastWindow) => {
      lastWindow.setWindowLayoutFullScreen(true);
      let systemBarProperties: window.SystemBarProperties = {
        statusBarColor: '#00000000',
        statusBarContentColor: '#ffffff'
      };
      lastWindow.setWindowSystemBarProperties(systemBarProperties);
    });
  }

  timeConvert(time: number): string {
    let min: number = Math.floor(time / 60);
    let second: string = (time % 60).toFixed(0);
    second = second.padStart(2, '0');
    return `${min}:${second}`;
  }

  changeOrientation() {
    let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    window.getLastWindow(context).then((lastWindow) => {
      lastWindow.setPreferredOrientation(this.isFull ? window.Orientation.AUTO_ROTATION_LANDSCAPE :
        window.Orientation.PORTRAIT);
      // 进入全屏时进入沉浸式，退出全屏时再显示状态栏和导航栏
      lastWindow.setWindowLayoutFullScreen(this.isFull);
      lastWindow.setWindowSystemBarEnable(this.isFull ? [] : ['status', 'navigation']);
    });
  }

  onPageHide(): void {
    // 应用退到后台时暂停视频
    this.controller.pause();
  }

  onPageShow(): void {
    // 应用返回时播放视频
    // 模拟视频加载
    setTimeout(() => {
      this.controller.start();
    }, 300);
  }

  build() {
    Stack({ alignContent: Alignment.Start }) {
      Video({
        src: this.videoSrc,
        controller: this.controller,
      })
        .width('100%')
        .height('100%')
        .objectFit(ImageFit.Contain)
        .controls(false)
        .loop(true)
        .autoPlay(true)
        .onPrepared((e?: DurationObject) => {
          this.showImg = false; // 加载完成视频时不显示预览图
          console.info('duration is ' + e?.duration);
          this.isPlay = true;
          if (e !== undefined) {
            this.durationTime = e.duration;
          }
        })
        .onUpdate((e?: TimeObject) => {
          if (e !== undefined) {
            this.currentTime = e.time;
          }
        })
        .onSizeChange(() => {
          this.sliderWidth = this.isFull ? 650 : 230;
        });

      Stack() {
        Row() {
          // $r('app.media.ic_video_play')和$r('app.media.ic_video_pause')需要替换为开发者需要的图片资源文件
          Image(this.isPlay ? $r('app.media.ic_video_play') : $r('app.media.ic_video_pause'))
            .width(25)
            .height(25)
            .onClick(() => {
              if (this.isPlay) {
                this.controller.pause();
                this.isPlay = false;
              } else {
                this.controller.start();
                this.isPlay = true;
              }
            });

          // 左侧时间
          Text(this.timeConvert(this.currentTime))
            .fontColor(Color.White)
            .textAlign(TextAlign.End)
            .fontWeight(FontWeight.Regular)
            .margin({ left: 10 });

          Slider({
            value: this.currentTime,
            min: 0,
            max: this.durationTime,
            style: SliderStyle.OutSet
          })
            .blockColor(Color.White)
            .trackColor(Color.Gray)
            .selectedColor('#007DFF')
            .showTips(false)
            .width(this.sliderWidth)
            .onChange((value: number, mode: SliderChangeMode) => {
              if (mode === SliderChangeMode.Begin) {
                this.controller.pause();
              } else if (mode === SliderChangeMode.Moving) {
                this.controller.setCurrentTime(value);
              } else if (mode === SliderChangeMode.End) {
                this.controller.start();
              }
            });

          // 右侧时间
          Text(this.timeConvert(this.durationTime))
            .id('durationTimeText')
            .fontColor(Color.White)
            .fontWeight(FontWeight.Regular);

          // $r('app.media.out')和$r('app.media.full')需要替换为开发者需要的图片资源文件
          Image(this.isFull ? $r('app.media.out') : $r('app.media.full'))
            .width(20)
            .height(20)
            .objectFit(ImageFit.Contain)
            .onClick(() => {
              this.isFull = !this.isFull; // 进入全屏或退出全屏
            })
            .margin({ left: 5 });
        }
        .width('100%')
        .justifyContent(FlexAlign.Center)
        .padding({ left: 10, right: 5 })
        .margin({ bottom: 5 });
      }
      .width('100%')
      .height('100%')
      .alignContent(Alignment.Bottom);

      if (this.showImg) {
        Image($r('app.media.myposter1')) // $r('app.media.myposter1')需要替换为开发者需要的图片资源文件
          .width('100%')
          .height('90%')
          .objectFit(ImageFit.Contain);
      }
    }
    .height('100%')
    .width('100%')
    .backgroundColor(Color.Black)
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]); // 扩展页面区域到导航栏和状态栏
  }
}
```

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/YBmnEBm5QZS1z64DPpVuNA/zh-cn_image_0000002628558794.png?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA009866A1DA00512D3A242E14BC2751301E15D2CE8BE0152FD495E75922EB30)
