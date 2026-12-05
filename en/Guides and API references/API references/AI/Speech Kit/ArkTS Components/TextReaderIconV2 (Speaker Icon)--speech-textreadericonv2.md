---
title: "TextReaderIconV2 (Speaker Icon)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/speech-textreadericonv2
fileName: speech-textreadericonv2
lang: en
section: "Guides and API references > API references > AI > Speech Kit > ArkTS Components"
updated: "2026-12-02 11:53:36"
---
# TextReaderIconV2 (Speaker Icon)

The speaker icon can be loaded as a dynamic component and configured as the main entry of the playback panel.

When an app uses the [state management V1 decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-v1) in ArkTS, the [TextReaderIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/speech-textreadericon) component API is required to start the speaker icon. When an app uses the [state management V2 decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-v2) in ArkTS, the TextReaderIconV2 component API is required to start the speaker icon.

**Since:** 6.1.1(24)

#### Modules to Import

```
import { TextReaderIconV2, UpReadState } from '@kit.SpeechKit';
```

#### UpReadState

type UpReadState = (readState:ReadStateCode)=>void

Callback used by the speaker icon component to trigger the parent component to update its state.

**Atomic service API:** This API can be used in atomic services since API version 6.1.1(24).

**System capability:** SystemCapability.AI.Component.TextReader

**Model restriction:** This API can be used only in the stage model.

**Since:** 6.1.1(24)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| readState | [ReadStateCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/speech-readstatecode) | Yes | Reading status. |

#### TextReaderIconV2

Speaker icon, which can be loaded as a dynamic component. The **onClick** callback is set to start the TextReader when a user taps the speaker icon.

**Decorator:** @ComponentV2

**Atomic service API:** This API can be used in atomic services since API version 6.1.1(24).

**System capability:** SystemCapability.AI.Component.TextReader

**Model restriction:** This API can be used only in the stage model.

**Since:** 6.1.1(24)

**Parameters**

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| readState | [ReadStateCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/speech-readstatecode) | Yes | @Param | Reading status. **NOTE** readState uses [@Param decorator: parent-child unidirectional synchronization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-param). |
| upReadState | [UpReadState](#upreadstate) | Yes | @Event | Callback used to update the reading status. **NOTE** upReadState uses [@Event decorator: child component triggering parent component status update through a callback function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-event). |

#### build

build(): void

Constructor used to create a [TextReaderIconV2](#textreadericonv2) object.

**Atomic service API:** This API can be used in atomic services since API version 6.1.1(24).

**System capability:** SystemCapability.AI.Component.TextReader

**Model restriction:** This API can be used only in the stage model.

**Since:** 6.1.1(24)

**Example**

```
import  {TextReader,ReadStateCode,TextReaderIconV2, UpReadState} from '@kit.SpeechKit'

@Entry
@ComponentV2
struct Index {

  /**
   * Articles to be loaded
   */
  @Local readInfoList: TextReader.ReadInfo[] = [];
  @Local selectedReadInfo: TextReader.ReadInfo = this.readInfoList[0];

  /**
   * Reading status
   */
  @Local readState: ReadStateCode = ReadStateCode.WAITING;

  /**
   * Initialization status
   */
  @Local isInit: boolean = false;

  async aboutToAppear(){
    /**
     * Data loading
     */
    let readInfoList: TextReader.ReadInfo[] = [{
      id: '001',
      title: {
        text:'*Title of the text to read*',
        isClickable:true
      },
      author:{
        text:'*Author of the text to read*',
        isClickable:true
      },
      date: {
        text:'2024/01/01',
        isClickable:false
      },
      bodyInfo: '*Text body to read*'
    }];
    this.readInfoList = readInfoList;
    this.selectedReadInfo = this.readInfoList[0];
    await this.init();
  }

  /**
   * Initialization
   */
  async init() {
    const readerParam: TextReader.ReaderParam = {
      isVoiceBrandVisible: true,
      businessBrandInfo: {
        panelName: 'AI Reader',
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

  // Set action listeners.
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

The following figures show the component.

Idle

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/QPbR8gNqRmCS5KYVYVMe7g/en-us_image_0000002800272324.png?HW-CC-KV=V1&HW-CC-Date=20261205T130644Z&HW-CC-Expire=31536000000&HW-CC-Sign=486DE1AE4F2CC25C6FC37A7FF608288BA04C4C3E2C0008DD245ADD7DE199108B)

Playing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/IsTe6FiKQfeuYpdDPPG41w/en-us_image_0000002800112388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130644Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EFE26266D5DEABA4097A50DFC9A4B6E17995A1175A871F5FBEC35E854E5550F)
