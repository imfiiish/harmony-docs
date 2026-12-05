---
title: "Global Popup Independent of UI Components (openPopup)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-and-menu-components-uicontext-popup
fileName: arkts-popup-and-menu-components-uicontext-popup
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Popup Windows > Using Popups"
updated: "2026-12-02 11:51:41"
---
# Global Popup Independent of UI Components (openPopup)

The [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-and-menu-components-popup) API is a great option for creating popups, but it relies on a bound UI component to work. Since API version 18, however, the global API [openPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#openpopup18) offers a more flexible solution. This API can be used directly or encapsulated in scenarios where no bound UI components are available, making it ideal for use cases such as event callbacks or when integrating with external systems.

#### Displaying a Popup

To display a popup, call the [openPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#openpopup18) API. The following is a basic example:

```
this.promptAction.openPopup(this.contentNode, { id: targetId }, {
  enableArrow: true
})
  .then(() => {
    hilog.info(0xFF00, 'popupBuildText', 'openPopup success');
  })
  .catch((err: BusinessError) => {
    hilog.error(0xFF00, 'popupBuildText', 'openPopup error: ' + err.code + ' ' + err.message);
  });
```

#### Creating a ComponentContent Instance

Use the **openPopup** API to display a popup and define **ComponentContent** to customize the popup content. For details about the specifications, see [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent).

```
private contentNode: ComponentContent<Object> =
  new ComponentContent(this.uiContext, wrapBuilder(buildText), new Params(this.message, this.promptActionClass));
```

If **wrapBuilder** contains other components (such as [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup) and [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip)), you need to set [nestingBuilderSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#buildoptions12) to **true** when creating a **ComponentContent**.

```
@Builder
export function buildText(params: Params) {
  Popup({
    // Set the icon content.
    icon: {
      // Replace $r('app.media.app_icon') with the actual resource file.
      image: $r('app.media.app_icon'),
      width: 32,
      height: 32,
      fillColor: Color.White,
      borderRadius: 10
    } as PopupIconOptions,
    // Set the text content.
    title: {
      text: `This is a Popup title 1`,
      fontSize: 20,
      fontColor: Color.Black,
      fontWeight: FontWeight.Normal
    } as PopupTextOptions,
    // Set the text content.
    message: {
      text: `This is a Popup message 1`,
      fontSize: 15,
      fontColor: Color.Black
    } as PopupTextOptions,
    // Set the buttons.
    buttons: [{
      text: 'confirm',
      action: () => {
        hilog.info(0xFF00, 'popupBuildText', 'confirm button click');
      },
      fontSize: 15,
      fontColor: Color.Black,
    },
      {
        text: 'cancel',
        action: () => {
          hilog.info(0xFF00, 'popupBuildText', 'cancel button click');
        },
        fontSize: 15,
        fontColor: Color.Black
      },] as [PopupButtonOptions?, PopupButtonOptions?]
  });
}

let contentNode: ComponentContent<Object> =
  new ComponentContent(uiContext, wrapBuilder(buildText), message, { nestingBuilderSupported: true });
```

#### Providing Bound Component Information

When calling **openPopup**, you must provide the [TargetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-i#targetinfo18) of the bound component. If no valid target is passed, the popup cannot be displayed.

Currently, there are two ways to set the target node:

- If **id** is a number, you should set it to the component's **UniqueID**, whose uniqueness is guaranteed by the system.
  ```
  let frameNode: FrameNode | null = this.uiContext.getFrameNodeByUniqueId(this.getUniqueId());
  let targetId = frameNode?.getChild(0)?.getUniqueId();
  ```
- If **id** is a string, you should set it to the component's universal attribute [id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id). If the uniqueness of the ID cannot be ensured due to multiple-team development or reused custom component, you can set the **componentId** attribute to specify the ID range to accurately specify the target node. In this case, the **componentId** attribute can be set to the parent component or the **UniqueID** of the custom component.
  ```
  build() {
    NavDestination() {
      Column() {
        Row() {
          Button('button1')
            .id(this.targetIdString)
        }
  
        Row() {
          Button('button2')
            .id(this.targetIdString)
        }
  
        Button('openPopup')
          .onClick(() => {
            let frameNode: FrameNode | null = this.uiContext.getFrameNodeByUniqueId(this.getUniqueId());
            let componentId = frameNode?.getChild(1)?.getChild(0)?.getChild(1)?.getUniqueId();
            if (componentId == undefined) {
              this.componentId = 0;
            } else {
              this.componentId = componentId;
            }
            this.promptActionClass.setPromptAction(this.promptAction);
            this.promptActionClass.setContentNode(this.contentNode);
            this.promptActionClass.setOptions(this.options);
            this.promptActionClass.setIsPartialUpdate(false);
            this.promptActionClass.setTarget({ id: this.targetIdString, componentId: this.componentId });
            this.promptActionClass.openPopup();
          })
      }
    }
  }
  ```

#### Customizing the Popup Style

When calling **openPopup**, you can customize the popup style using [PopupCommonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupcommonoptions18).

```
private options: PopupCommonOptions = { enableArrow: true };
```

#### Updating the Popup Style

To update the popup style, use the [updatePopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#updatepopup18) API, supported since API version 18. You can update the style fully or incrementally. However, certain properties, including **showInSubWindow** of [PopupCommonOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupcommonoptions18), **focusable**, **onStateChange**, **onWillDismiss**, and **transition**, cannot be updated.

```
this.promptAction.updatePopup(this.contentNode, {
  enableArrow: false
}, true)
  .then(() => {
    hilog.info(0xFF00, 'popupBuildText', 'updatePopup success');
  })
  .catch((err: BusinessError) => {
    hilog.error(0xFF00, 'popupBuildText', 'updatePopup error: ' + err.code + ' ' + err.message);
  });
```

#### Closing the Popup

To close the popup, use the [closePopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#closepopup18) API, supported since API version 18.

```
this.promptAction.closePopup(this.contentNode)
  .then(() => {
    hilog.info(0xFF00, 'popupBuildText', 'closePopup success');
  })
  .catch((err: BusinessError) => {
    hilog.error(0xFF00, 'popupBuildText', 'closePopup error: ' + err.code + ' ' + err.message);
  });
```

The [updatePopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#updatepopup18) and [closePopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#closepopup18) APIs rely on the content to identify the popup. Therefore, you must maintain the content instance throughout the popup's lifecycle.

#### Using the Global Popup in HAR Packages

You can encapsulate a popup using the [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package) package to provide display, update, and close capabilities.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { ComponentContent, TargetInfo, PromptAction } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

export class PromptActionClass {
  private promptAction: PromptAction | null = null;
  private contentNode: ComponentContent<Object> | null = null;
  private options: PopupCommonOptions | null = null;
  private target: TargetInfo | null = null;
  private isPartialUpdate: boolean = false;

  public setPromptAction(promptAction: PromptAction) {
    this.promptAction = promptAction;
  }

  public setContentNode(node: ComponentContent<Object>) {
    this.contentNode = node;
  }

  public setTarget(target: TargetInfo) {
    this.target = target;
  }

  public setOptions(options: PopupCommonOptions) {
    this.options = options;
  }

  public setIsPartialUpdate(isPartialUpdate: boolean) {
    this.isPartialUpdate = isPartialUpdate;
  }

  public openPopup() {
    if (this.promptAction != null) {
      this.promptAction.openPopup(this.contentNode, this.target, this.options)
        .then(() => {
          hilog.info(0xFF00, 'popupMainPage', 'openPopup success');
        })
        .catch((err: BusinessError) => {
          hilog.error(0xFF00, 'popupMainPage', 'openPopup error: ' + err.code + ' ' + err.message);
        });
    }
  }

  public closePopup() {
    if (this.promptAction != null) {
      this.promptAction.closePopup(this.contentNode)
        .then(() => {
          hilog.info(0xFF00, 'popupMainPage', 'closePopup success');
        })
        .catch((err: BusinessError) => {
          hilog.error(0xFF00, 'popupMainPage', 'closePopup error: ' + err.code + ' ' + err.message);
        });
    }
  }

  public updatePopup(options: PopupCommonOptions) {
    if (this.promptAction != null) {
      this.promptAction.updatePopup(this.contentNode, options, this.isPartialUpdate)
        .then(() => {
          hilog.info(0xFF00, 'popupMainPage', 'updatePopup success');
        })
        .catch((err: BusinessError) => {
          hilog.error(0xFF00, 'popupMainPage', 'updatePopup error: ' + err.code + ' ' + err.message);
        });
    }
  }
}
```

```
import { PromptActionClass } from './PopupMainPage';
import { ComponentContent, PromptAction } from '@kit.ArkUI';

const ID: number = 0;

class Params {
  public text: string = '';
  public promptActionClass: PromptActionClass = new PromptActionClass();

  constructor(text: string, promptActionClass: PromptActionClass) {
    this.text = text;
    this.promptActionClass = promptActionClass;
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    Text(params.text)
      .fontSize(20)
      .margin({ top: 10 })
    Button('Update')
      .margin({ top: 10 })
      .width(100)
      .onClick(() => {
        params.promptActionClass.updatePopup({
          enableArrow: false,
        });
      })
    Button('Close')
      .margin({ top: 10 })
      .width(100)
      .onClick(() => {
        params.promptActionClass.closePopup();
      })
  }.width(130).height(150)
}

@Entry
@Component
export struct OpenPopup {
  @State message: string = 'hello';
  private uiContext: UIContext = this.getUIContext();
  private promptAction: PromptAction = this.uiContext.getPromptAction();
  private promptActionClass: PromptActionClass = new PromptActionClass();
  private targetId: number = ID;
  private contentNode: ComponentContent<Object> =
    new ComponentContent(this.uiContext, wrapBuilder(buildText), this.message);
  private options: PopupCommonOptions = { enableArrow: true };

  build() {
    NavDestination() {
      Column() {
        Button('openPopup')
          .margin({ top: 50, left: 100 })
          .onClick(() => {
            let frameNode: FrameNode | null = this.uiContext.getFrameNodeByUniqueId(this.getUniqueId());
            let targetId = frameNode?.getChild(0)?.getUniqueId();
            if (targetId == undefined) {
              this.targetId = 0;
            } else {
              this.targetId = targetId;
            }
            this.promptActionClass.setPromptAction(this.promptAction);
            this.promptActionClass.setContentNode(this.contentNode);
            this.promptActionClass.setOptions(this.options);
            this.promptActionClass.setIsPartialUpdate(false);
            this.promptActionClass.setTarget({ id: this.targetId });
            this.promptActionClass.openPopup();
          })
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/xp3WBBXYREKvwTxGYVk0zw/en-us_image_0000002800109258.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=45C338EBF1ABA7CF324C55D30C0A9A34C982309BD7B11C85B1F7F417B91B43B6)
