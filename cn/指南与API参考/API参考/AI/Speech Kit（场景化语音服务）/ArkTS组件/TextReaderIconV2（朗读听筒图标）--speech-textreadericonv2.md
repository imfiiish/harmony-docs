---
title: "TextReaderIconV2（朗读听筒图标）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/speech-textreadericonv2
fileName: speech-textreadericonv2
lang: cn
section: "指南与API参考 > API参考 > AI > Speech Kit（场景化语音服务） > ArkTS组件"
updated: "2026-11-30 07:15:19"
---
# TextReaderIconV2（朗读听筒图标）

朗读听筒图标，可以作为动态组件加载，并配置成为播放面板的主入口。

在应用使用ArkTS的[状态管理V1装饰器](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state-management-v1)时，需要通过[TextReaderIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/speech-textreadericon)组件接口拉起朗读听筒图标；在应用使用[状态管理V2装饰器](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state-management-v2)时，需要通过TextReaderIconV2组件接口拉起朗读听筒图标。

**起始版本：** 6.1.1(24)

#### 导入模块

```
import { TextReaderIconV2, UpReadState } from '@kit.SpeechKit';
```

#### UpReadState

type UpReadState = (readState:ReadStateCode)=>void

用于听筒图标组件触发父组件状态更新的回调函数。

**元服务API：** 从版本6.1.1(24)开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.AI.Component.TextReader

**模型约束：** 此接口仅可在Stage模型下使用。

**起始版本：** 6.1.1(24)

**参数：**

| 名称 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| readState | [ReadStateCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/speech-readstatecode) | 是 | 播报状态。 |

#### TextReaderIconV2

朗读听筒图标，可以作为动态组件加载。设置onClick回调，在用户点击听筒图标时启动朗读控件。

**装饰器类型：** @ComponentV2

**元服务API：** 从版本6.1.1(24)开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.AI.Component.TextReader

**模型约束：** 此接口仅可在Stage模型下使用。

**起始版本：** 6.1.1(24)

**参数：**

| 名称 | 类型 | 必填 | 装饰器类型 | 说明 |
| --- | --- | --- | --- | --- |
| readState | [ReadStateCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/speech-readstatecode) | 是 | @Param | 播报状态。 **说明：** readState使用[@Param装饰器：父子单向同步](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-param)。 |
| upReadState | [UpReadState](#upreadstate) | 是 | @Event | 回调函数，更新播报状态。 **说明：** upReadState使用[@Event装饰器：子组件通过回调函数触发父组件状态更新](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-event)。 |

#### build

build(): void

用于创建[TextReaderIconV2](#textreadericonv2)对象的构造函数。

**元服务API：** 从版本6.1.1(24)开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.AI.Component.TextReader

**模型约束：** 此接口仅可在Stage模型下使用。

**起始版本：** 6.1.1(24)

**示例：**

```
import  {TextReader,ReadStateCode,TextReaderIconV2, UpReadState} from '@kit.SpeechKit'

@Entry
@ComponentV2
struct Index {

  /**
   * 待加载的文章
   */
  @Local readInfoList: TextReader.ReadInfo[] = [];
  @Local selectedReadInfo: TextReader.ReadInfo = this.readInfoList[0];

  /**
   * 播放状态
   */
  @Local readState: ReadStateCode = ReadStateCode.WAITING;

  /**
   * 初始化状态
   */
  @Local isInit: boolean = false;

  async aboutToAppear(){
    /**
     * 加载数据
     */
    let readInfoList: TextReader.ReadInfo[] = [{
      id: '001',
      title: {
        text:'水调歌头.明月几时有',
        isClickable:true
      },
      author:{
        text:'宋.苏轼',
        isClickable:true
      },
      date: {
        text:'2024/01/01',
        isClickable:false
      },
      bodyInfo: '明月几时有？把酒问青天。'
    }];
    this.readInfoList = readInfoList;
    this.selectedReadInfo = this.readInfoList[0];
    await this.init();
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
      let context: Context | undefined = this.getUIContext().getHostContext()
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
       TextReader.on('requestMore', () => {
      TextReader.loadMore([], true);
    });
  }

  onStateChanged = (state: TextReader.ReadState) => {
    if (this.selectedReadInfo?.id === state.id) {
      this.readState = state.state;
    } else {
      this.readState = ReadStateCode.WAITING;
    }
  };
  
  updateReadState: UpReadState = (readState: ReadStateCode) => {
    this.readState = readState
    console.info(`TextReader new readState:${readState}`)
  }

  build() {
    Column() {
      TextReaderIconV2({ readState: this.readState,upReadState:this.updateReadState})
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
        })
    }
    .height('100%')
  }
}
```

组件如下图：

静止状态

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/qgEFOhnSS_a0oY6waDE8wg/zh-cn_image_0000002797994652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121320Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3B5F8D38CCF2241B7AF8117297DAD8CD2ADBF767ACF3AD230D7DA1CA39BFA8D)

播放状态

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/M77eny-YSV--T6O79o-7pA/zh-cn_image_0000002826634521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121320Z&HW-CC-Expire=31536000000&HW-CC-Sign=62A8953EEF8E919C0F5A4AC1752720A76079D599458BD477024187CBD8D6C105)
