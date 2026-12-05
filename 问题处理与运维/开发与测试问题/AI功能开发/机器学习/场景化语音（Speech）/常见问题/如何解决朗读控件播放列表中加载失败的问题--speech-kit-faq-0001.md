---
title: "如何解决朗读控件播放列表中加载失败的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/speech-kit-faq-0001
fileName: speech-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 机器学习 > 场景化语音（Speech） > 常见问题"
updated: "2026-10-27 03:14:35"
---
# 如何解决朗读控件播放列表中加载失败的问题

**Q：参考[官网](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/speech-textreader-guide)示例，实际运行时，点击朗读控件的播放列表时，会展示“加载失败”字样，如何解决该问题？效果图如下所示：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/SIHFQrbqQGiPWdCN69-LTA/zh-cn_image_0000002764471196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=F119D65558FE2AA62D54CBD80535D902DC49025150E9B50B872CFAB51A8026FE)

**A**：案例中展示“加载失败”是由于未自定义设置请求更多文章回调函数导致的，需要补充请求更多文章回调函数，并添加空列表项即可。示例代码如下：

```
import { ReadStateCode, TextReader, TextReaderIcon } from '@kit.SpeechKit';

@Entry
@Component
struct Index {
  /**
   * 待加载的文章
   */
  readInfoList: TextReader.ReadInfo[] = [];
  selectedReadInfo: TextReader.ReadInfo = this.readInfoList[0];
  /**
   * 播放状态
   */
  @State readState: ReadStateCode = ReadStateCode.WAITING;
  /**
   * 用于显示当前页的按钮状态
   */
  isInit: boolean = false;

  async aboutToAppear() {
    /**
     * 加载数据
     */
    let readInfoList: TextReader.ReadInfo[] = [{
      id: '001',
      title: {
        text: '水调歌头.明月几时有',
        isClickable: true
      },
      author: {
        text: '宋.苏轼',
        isClickable: true
      },
      date: {
        text: '2024/01/01',
        isClickable: false
      },
      bodyInfo: '明月几时有？把酒问青天。'
    }];
    this.readInfoList = readInfoList;
    this.selectedReadInfo = this.readInfoList[0];
    this.init();
  }

  /**
   * 初始化
   */
  async init() {
    const readerParam: TextReader.ReaderParam = {
      isVoiceBrandVisible: true,
      businessBrandInfo: {
        panelName: '小艺朗读',
        panelIcon: $r('app.media.startIcon')
      }
    };
    try {
      let context: Context | undefined = this.getUIContext().getHostContext();
      if (context) {
        await TextReader.init(context, readerParam);
        this.isInit = true;
      }
    } catch (err) {
      console.error(`TextReader failed to init. Code: ${err.code}, message: ${err.message}`);
    }
  }

  // 设置操作监听
  setActionListener() {
    TextReader.on('stateChange', (state: TextReader.ReadState) => {
      this.onStateChanged(state);
    });

    // 添加请求更多文章回调函数，并在回调函数中新增空列表项
    TextReader.on('requestMore', () => {
      console.info(`requestMore`);
      try {
        console.info(`loadMore`);
        TextReader.loadMore([], true);
      } catch (e) {
        console.error(`TextReader failed to loadMore. Code: ${e.code}, message: ${e.message}`);
      }
    });
  }

  onStateChanged = (state: TextReader.ReadState) => {
    if (this.selectedReadInfo?.id === state.id) {
      this.readState = state.state;
    } else {
      this.readState = ReadStateCode.WAITING;
    }
  };

  build() {
    Column() {
      TextReaderIcon({ readState: this.readState })
        .margin({ right: 20 })
        .width(32)
        .height(32)
        .onClick(async () => {
          try {
            this.setActionListener();
            await TextReader.start(this.readInfoList, this.selectedReadInfo?.id);
          } catch (err) {
            console.error(`TextReader failed to start. Code: ${err.code}, message: ${err.message}`);
          }
        });
    }
    .height('100%');
  }
}
```

修改后效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/8ucOUcQnTB2xmOs-p0rRDw/zh-cn_image_0000002793710131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=019FBF83FECB13660D41049BEE78957C8A90AEA0FFD31EC33D6B086036F67D47)
