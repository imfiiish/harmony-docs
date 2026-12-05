---
title: "Dialog Box Component Encapsulation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-dialog-encapsulation
fileName: bpta-dialog-encapsulation
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > News Reading"
updated: "2026-11-23 13:52:36"
---
# Dialog Box Component Encapsulation

#### Overview

During app development, you may need to customize the structure and style of a dialog box. In this case, the provider can encapsulate a utility class that passes in the custom build function and export the class, and the user can import this class and transfer the **@Builder** function as a parameter to the encapsulated static class function, to implement a custom dialog box.

#### How to Implement

To use the **PromptAction** object obtained from UIContext to encapsulate the custom dialog box utility class, call the **getPromptAction** function in the UIContext instance to obtain the **PromptAction** object, create [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) to define the content of the custom dialog box, and transfer the content to the **openCustomDialog** function of the **PromptAction** object as a parameter. When a user opens a dialog box through utility APIs encapsulated by the **PromptAction** object, the content will be displayed. In this way, the structure and style of the dialog box are customized.

#### How to Develop

The following uses the scenario where a custom dialog box is displayed after a user taps a button as an example. To implement the effect shown in the following figure, encapsulate the dialog box utility class using **PromptAction** and perform the following steps.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/ayyxDVuTT-CMy-jTm3pE3w/en-us_image_0000002823964909.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=12C4BD381A6E813B7EE6A007120028A9F37455E85DD970614D2BB56F0BA7AC03)

1. The user encapsulates the dialog box structure using the global **@Builder**.
  ```
  @Builder
  export function buildText(_obj: Object) {
    Column({ space: 16 }) {
      Text($r('app.string.tips'))
        .fontSize($r('app.float.font_size_l'))
        .fontWeight(FontWeight.Bold)
      Text($r('app.string.content'))
        .fontSize($r('app.float.font_size_l'))
      Row() {
        Button($r('app.string.cancel'))
          .fontColor($r('app.color.blue'))
          .backgroundColor(Color.White)
          .margin({ right: $r('app.float.margin_right') })
          .width('42%')
          .onClick(() => {
            PopViewUtils.closePopView();
          })
        Button($r('app.string.confirm'))
          .width('42%')
          .onClick(() => {
            PopViewUtils.closePopView();
          })
      }
      .justifyContent(FlexAlign.Center)
      .width($r('app.float.dialog_width'))
    }
    .width($r('app.float.dialog_width'))
    .padding($r('app.float.padding_l'))
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center)
    .backgroundColor(Color.White)
    .borderRadius($r('app.float.border_radius'))
  }
  ```
2. The provider uses the **PromptAction** object to encapsulate the dialog box utility class by performing the following three steps:
  1. In the onWindowStageCreate() method of the EntryAbility, use AppStorage.setOrCreate() to set the global UIContext object.
    ```
    onWindowStageCreate(windowStage: window.WindowStage): void {
      // ...
      windowStage.loadContent('pages/Index', (err) => {
        // ...
        try {
          AppStorage.setOrCreate('uiContext', windowStage.getMainWindowSync().getUIContext());
        } catch (err) {
          let error = err as BusinessError;
          hilog.error(0x0000, 'testTag', `aboutToAppear err, code: ${error.code}, message: ${error.message}`);
        }
      });
    }
    ```
  2. Call openCustomDialog to create the showDialog function.
    ```
    import { ComponentContent, promptAction } from '@kit.ArkUI';
    import { hilog } from '@kit.PerformanceAnalysisKit';
    import { BusinessError } from '@kit.BasicServicesKit';
    
    export enum PopViewShowType {
      OPEN
    }
    
    interface PopViewModel {
      com: ComponentContent<object>;
      popType: PopViewShowType;
    }
    
    export class PopViewUtils {
      private static popShare: PopViewUtils;
      private infoList: PopViewModel[] = new Array<PopViewModel>();
    
      static shareInstance(): PopViewUtils {
        if (!PopViewUtils.popShare) {
          PopViewUtils.popShare = new PopViewUtils();
        }
        return PopViewUtils.popShare;
      }
    
      static showDialog<T extends object>(type: PopViewShowType, contentView: WrappedBuilder<[T]>, args: T,
        options?: promptAction.BaseDialogOptions):void {
        let uiContext = AppStorage.get<UIContext>('uiContext');
        if (uiContext) {
          // The promptAction object was obtained.
          let prompt = uiContext.getPromptAction();
          let componentContent = new ComponentContent(uiContext, contentView, args);
          let customOptions: promptAction.BaseDialogOptions = {
            alignment: options?.alignment || DialogAlignment.Bottom
          };
          // Open pop-ups using openCustomDialog
          prompt.openCustomDialog(componentContent, customOptions).catch((err: BusinessError) => {
            hilog.error(0x0000, 'PopViewUtils', `openCustomDialog failed. code=${err.code}, message=${err.message}`);
          });
          let infoList = PopViewUtils.shareInstance().infoList;
          let info: PopViewModel = {
            com: componentContent,
            popType: type
          };
          infoList[0] = info;
        }
      }
    
      // ...
    }
    ```
  3. Call closeCustomDialog to create the closeDialog function.
    ```
    static closeDialog(type: PopViewShowType): void {
      let uiContext = AppStorage.get<UIContext>('uiContext');
      if (uiContext) {
        // The promptAction object was obtained.
        let prompt = uiContext.getPromptAction();
        let sameTypeList = PopViewUtils.shareInstance().infoList.filter((model) => {
          return model.popType === type;
        })
        let info = sameTypeList[sameTypeList.length - 1];
        if (info && info.com) {
          PopViewUtils.shareInstance().infoList = PopViewUtils.shareInstance().infoList.filter((model) => {
            return model.com !== info.com;
          })
          // Close pop-ups using closeCustomDialog.
          prompt.closeCustomDialog(info.com).catch((err: BusinessError) => {
            hilog.error(0x0000, 'PopViewUtils', `closeCustomDialog failed. code=${err.code}, message=${err.message}`);
          });
        }
      }
    }
    ```
  4. Encapsulate the openDialog and closeDialog functions.
    ```
    static showPopView<T extends object>(contentView: WrappedBuilder<[T]>, args: T,
      options?: promptAction.BaseDialogOptions):void {
      PopViewUtils.showDialog(PopViewShowType.OPEN, contentView, args, options);
    }
    
    static closePopView():void {
      PopViewUtils.closeDialog(PopViewShowType.OPEN);
    }
    ```
3. The user calls the dialog box utility class to pass in the encapsulated dialog box structure to implement a custom dialog.
  ```
  import { PopViewUtils } from '../model/PopViewUtils';
  // ...
  @Entry
  @Component
  struct DialogComponent {
    build() {
      NavDestination() {
        Column() {
          Button('Click me')
            .width('100%')
            .onClick(() => {
              PopViewUtils.showPopView<Object>(wrapBuilder(buildText), new Object(), { alignment: DialogAlignment.Center });
            })
        }
        .justifyContent(FlexAlign.End)
        .padding({
          left: $r('app.float.padding'),
          right: $r('app.float.padding'),
          bottom: $r('app.float.padding')
        })
        .width('100%')
        .height('100%')
      }
      .title(getResourceString($r('app.string.dialog'), this))
    }
  }
  ```

#### Sample Code

- Component Encapsulation
