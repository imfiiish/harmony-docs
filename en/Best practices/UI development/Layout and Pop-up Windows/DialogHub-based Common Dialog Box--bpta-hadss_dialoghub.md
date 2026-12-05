---
title: "DialogHub-based Common Dialog Box"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-hadss_dialoghub
fileName: bpta-hadss_dialoghub
lang: en
section: "Best practices > UI development > Layout and Pop-up Windows"
updated: "2026-11-23 13:48:29"
---
# DialogHub-based Common Dialog Box

#### Overview

In HarmonyOS development, dialog boxes are common to every app and their significance is undeniable. As an instant feedback mechanism, dialogs deliver important information or prompts to users, such as login notifications, network request status updates, and operation confirmations. These dialogs are often modal or semi-modal, temporarily halting other user operations to ensure that users focus on and address the messages. In addition, dialogs can also display ads, promotional content, or guide users to take specific actions. For instance, full-screen ads or dialogs on the home page or key pages of an app can effectively enhance user engagement by directing them to participate in activities. To streamline the development process and provide a robust solution for managing dialogs, HarmonyOS introduces DialogHub.

This solution empowers you to efficiently utilize various dialog capabilities, ensuring a seamless and engaging user experience.

1. Page-level dialog capability
  It ensures that the dialog is closely bound to the page lifecycle. When the page is destroyed, the dialog resources are automatically cleared.
  During page switching or navigation, the dialog of the old page is automatically checked and hidden.
2. Dialog management capability
  Manages dialog states to determine whether a dialog is being displayed or closed.
  Provides a listening mechanism that allows you to execute the custom logic when the dialog state changes. The states include popped-up, about-to-pop-up, closed, and about-to-close.
3. Simplified dialog creation process
  Simplifies the API design for chain calls to ensure that common dialogs can be created using simple syntax.
  Provides default configurations to reduce unnecessary parameter settings and improve invocation efficiency.
4. Easy-to-use custom dialog templates
  Allows you to customize templates and save them to the template library for future use.
5. Multiple custom configuration attributes, such as hierarchical management and gesture transparent transmission
  Provides a more flexible hierarchical management mechanism that allows you to dynamically adjust the Z-axis sequence of dialogs.
  Provides solutions for resolving hierarchical conflicts, such as conflicts between existing and newly pinned dialogs.
  Allows you to customize the behavior of gesture transparent transmission, for example, whether to allow gestures to pass through the dialog to the underlying page.
  Provides more custom attributes, such as the animation, background color, and rounded corner radius of dialogs.
6. Dialog refresh mechanism
  Provides a dynamic update mechanism for attribute values, enabling you to modify attributes during dialog display.

This section describes how to use DialogHub in various development scenarios.

#### How to Implement

- Dialog capability: It is implemented based on OverlayManager and bindSheet in the ArkUI framework. OverlayManager provides a display layer that can cover other UI elements for a dialog, and bindSheet supports binding of a dialog to a specific page or component for more refined control.
- Page-level dialog control: Use UIObserver to listen for route changes in the app in real time. When a route change occurs, the corresponding callback is triggered, allowing DialogHub to determine whether to display or hide the dialog based on the current page status.

#### How to Develop

**Prerequisites**

DialogHub has been installed and configured by referring to the [DialogHub user overview](https://gitcode.com/openharmony-sig/dialoghub/blob/master/README.md).

DialogHub has been initialized by using the

init()

API with

UIContext

passed.

```
DialogHub.init(this.getUIContext());
```

#### Dialog Capability Development Process

Use DialogHub to create a dialog and display or destroy it.

1. **Obtaining the dialog constructor:**
  Call APIs such as **getToast()** of DialogHub to obtain the dialog constructor DialogBuilder for different types of dialogs.
  ```
  DialogHub.getToast()
  ```
2. **Configuring the dialog content:**
  Call **setContent()** and **setAnimation()** APIs of DialogBuilder to configure the content, animation, and style of a dialog.
  ```
  DialogHub.getToast()
    .setContent(wrapBuilder(TextToastBuilder), new TextToastParams(CommonConstant.TOAST_TITLE))
    .setAnimation({ dialogAnimation: AnimationType.UP_DOWN })
    .setConfig({ dialogBehavior: { isModal: true } })
    .setStyle({ backgroundColor: $r('sys.color.background_primary') })
  ```
3. **Creating a dialog instance:**
  Call the **build()** API of DialogBuilder to create an InfDialog object.
  ```
  let dialog:InfToast = DialogHub.getToast()
    // ...
    .build()
  ```
4. **Displaying and destroying the dialog:**
  Call the **show()** method of the InfDialog object to display the dialog.
  ```
  dialog.show()
  ```
  Call the **dismiss()** method of the InfDialog object to destroy the dialog.
  ```
  dialog.dismiss()
  ```

#### Template Reuse Capability Development Process

You can customize templates and register them with the template library for future reuse.

1. **Creating a dialog template constructor:**
  Call the **createToastTemplate()** API of DialogHub to create the template constructor DialogTemplate for different types of dialogs.
  ```
  DialogHub.createToastTemplate('SimpleToast')
  ```
2. **Configuring the template content:**
  Call **setContent()** and **setAnimation()** APIs of DialogTemplate to configure the content, animation, and style of a template.
  ```
  DialogHub.createToastTemplate('SimpleToast')
    .setContent(wrapBuilder(TextToastBuilder), new TextToastParams(CommonConstant.TOAST_TITLE))
    .setAnimation({ dialogAnimation: AnimationType.UP_DOWN })
    .setConfig({ dialogBehavior: { isModal: true } })
    .setStyle({ backgroundColor: $r('sys.color.background_primary') })
  ```
3. **Registering the template:**
  Call the **register()** API of DialogTemplate to register and store the configured template.
  ```
  DialogHub.createToastTemplate('SimpleToast')
    // ...
    .register()
  ```
4. **Obtaining and using the dialog template:**
  Call the **getToastTemplate()** API of DialogHub to obtain the corresponding DialogBuilder based on the template name.
  Use DialogBuilder to configure and display the dialog by referring to steps 2 to 4 in section "Dialog Capability Development Process".
  ```
  DialogHub.getToastTemplate('SimpleToast')
    ?.setAnimation({dialogAnimation:AnimationType.FADE_IN_AND_OUT})
    .build()
    .show()
  ```
  The attributes (such as animation and position) configured after the template is obtained take effect only for the current dialog object and do not modify the template content.
5. **(Optional) Updating the template:**
  Call the **updateToastTemplate()** and **updatePopupTemplate()** APIs of DialogHub to update the configuration of the template based on the template name and register the template again.
  ```
  DialogHub.updateToastTemplate('SimpleToast')
    ?.setStyle({backgroundColor:Color.Blue})
    .register()
  ```
6. **(Optional) Deleting the template:**
  Call the **removeTemplate()** API of DialogHub to delete the dialog template based on the template name.
  ```
  DialogHub.removeTemplate('SimpleToast')
  ```
7. **(Optional) Checking whether the template exists:**
  Call the **isTemplateExist()** API of DialogHub to check whether the dialog template with the specified template name has been registered.
  ```
  DialogHub.isTemplateExist('SimpleToast')
  ```

#### Common Service Dialogs

#### Plain Text Toast with Duration

A plain text toast is displayed for a specific duration and disappears when the specified duration ends. Call **setDuration()** to set the toast duration.

```
DialogHub.getToast()
  .setContent(wrapBuilder(TextToastBuilder))
  // ...
  .setDuration(CommonConstant.DURATION_3000)
  .build()
  .show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/D1ck7yCITuehUSqs6skf-Q/en-us_image_0000002824005715.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=27538B35F16F5A26EA8AD4CB4C138A215980A135B1696EB22580CCF2E64FB143)

#### Non-modal Dialog at a Specified Position

The SnackBar that pops up at the bottom of the screen can respond to the tap gesture to either redirect to a different page or close the dialog box.

```
this.specifiedLocationDialog = this.specifiedLocationDialog ?? DialogHub.getCustomDialog()
  .setOperableContent(wrapBuilder(SnackbarBuilder), (action: DialogAction) => {
    let param = new SnackbarParams(() => {
      action.dismiss()
    }, this.pageInfos)
    return param
  })
  ?.setStyle({
    radius: '50%',
    backgroundColor: $r('sys.color.comp_background_gray')
  })
  .setConfig({
    dialogBehavior: { isModal: false, passThroughGesture: true },
    dialogPosition: {
      alignment: DialogAlignment.Bottom,
      offset: { dx: 0, dy: $r('app.float.specified_location_offset') }
    }
  })
  .build();
this.specifiedLocationDialog.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/IY8lgDZYRR-utuwqwHVzMQ/en-us_image_0000002795565682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF1365B941F5F79AF1622B6632A7CB7722ECB70F47D86A5781D7E31E75BFBE6F)

#### Time-limited Dialog with a Pop-up Animation

To implement a time-limited dialog that is automatically closed within 6s:

- Call setAnimation() to set the pop-up animation.
- Call updateContent() of the dialog instance to periodically and dynamically refresh the dialog content.
  ```
  if (!this.intervalsDisappearsDialog) {
    this.intervalsDisappearsDialog = DialogHub.getCustomDialog()
      .setContent(wrapBuilder(TimeToastBuilder), params)
      ?.setStyle({
        radius: '50%',
        backgroundColor: $r('sys.color.comp_background_gray')
      })
      .setAnimation({ dialogAnimation: AnimationType.UP_DOWN })
      .setConfig({
        dialogBehavior: { isModal: false, passThroughGesture: true },
        dialogPosition: {
          alignment: DialogAlignment.Top,
          offset: { dy: $r('app.float.popup_disappears_intervals_offset'), dx: 0 }
        }
      })
      .build();
  
    this.intervalsDisappearsDialog.show();
    if (this.intervalID === -1) {
      this.intervalID = setInterval(() => {
        time -= 1;
        params.content = `${time} ${this.getParamString($r('app.string.SecondsClose').id)}`;
        this.intervalsDisappearsDialog?.updateContent(params)
        if (time <= 0 && this.intervalID) {
          clearInterval(this.intervalID);
          this.intervalsDisappearsDialog?.dismiss();
          this.intervalsDisappearsDialog = null;
          this.intervalID = -1;
        }
      }, CommonConstant.DURATION_1000);
    }
  }
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/2uU7kYUkQjazF830fGB2eA/en-us_image_0000002823965729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=83E22219E1CCC84784BE0EC8DDA27334576F5881B630FBC4B05273336A2A75CF)

#### Dialog That Avoids the Keyboard

Use **keyboardAvoidMode** of **setConfig()** to configure the avoidance mode. **CustomKeyboardAvoidMode.CONTENT_AVOID** indicates that the dialog content avoids the keyboard.

If **requestFocusWhenShow** is set to **true**, the dialog is automatically focused when it is displayed.

```
this.avoidKeyboardDialog = this.avoidKeyboardDialog ?? DialogHub.getCustomDialog()
  .setContent(wrapBuilder(InputBuilder), param)
  // ...
  .setConfig({
    dialogBehavior: {
      isModal: false,
      passThroughGesture: true,
      requestFocusWhenShow: true,
      keyboardAvoidMode: CustomKeyboardAvoidMode.CONTENT_AVOID,
      keyboardAvoidSpace: -12
    },
    dialogPosition: {
      alignment: DialogAlignment.Bottom,
      offset: { dx: 0, dy: -28 }
    }
  })
  .build();
this.avoidKeyboardDialog.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/7PaWLLPlSra_b_vg-qhCzg/en-us_image_0000002795405742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3907E6506359BD67552C229768ED8EF87041D2BE7CE9BA360A9BB87336BCB0CF)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/RkoCmEyrRTSARb6RLyX3wA/en-us_image_0000002823965725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A7FF8B364FB6080C3036666F16DA73C8CAD1E78EC82EBB4945066A146394A8D)

#### Dialog with an Arrow Pointing to the Selected Component

Call **getPopup()** to construct a **Popup** dialog instance. Set **enableArrow**, **arrowOffset**, **arrowWidth**, and **arrowHeight** in **setStyle()** to configure arrow attributes.

Set **preferPlacement** in **setConfig()** to configure the arrow direction.

You need to call **setComponentTargetId(targetCompId)** to bind a component. The component ID **targetCompId** must be unique. Otherwise, an error is reported and the dialog position is abnormal.

```
this.arrowPointingPopup = DialogHub.getPopup()
// ...
  .setComponentTargetId('PopupDialog1')
  .setStyle({
    edgePadding: this.edgePadding
  })
  .setConfig({
    dialogPosition: {
      preferPlacement: Placement.Bottom
    }
  })
  .build();
this.arrowPointingPopup.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/KHgbXfk2RNWIZRFL513dlg/en-us_image_0000002823965727.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA2DEAA77647591F1ACC3B0A35054E98F64E3D2CFE8E9E118A2C234C62C24E26)

#### Dialog That Is Automatically Closed When the Mask Is Tapped

Set **isModal** and **autoDismiss** to **true**.

```
this.maskCloseDialog = this.maskCloseDialog ?? DialogHub.getCustomDialog()
// ...
  .setConfig({ dialogBehavior: { isModal: true, autoDismiss: true, passThroughGesture: false } })
  .build();
this.maskCloseDialog.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/CAcXukkESR6BWCwI6WcStA/en-us_image_0000002795565678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D5A7C8F3CB8C641A12C3F9BDEBC147AA0CCC7861C4AC66044AFFF4D3049303B)

#### Dialog That Can Be Manually Closed

For dialogs that can be closed by tapping the close button, call **setOperableContent()** to set the dialog content and pass the **Dismiss** event of DialogHub as a parameter to Builder.

```
this.activelyCloseDialog = this.activelyCloseDialog ?? DialogHub.getCustomDialog()
  .setOperableContent(wrapBuilder(ActiveCloseBuilder), (action: DialogAction) => {
    let param =
      new ActiveCloseParams(
        this.getParamString($r('app.string.LogOut').id),
        this.getParamString($r('app.string.LogOutTips').id),
        this.getParamString($r('app.string.Cancel').id),
        this.getParamString($r('app.string.Exit').id),
        () => {
          action.dismiss();
        },
        () => {
          action.dismiss();
        }
      )
    return param;
  })
  .setConfig({ dialogBehavior: { isModal: true, autoDismiss: false, passThroughGesture: false } })
  .build();
this.activelyCloseDialog.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/wLpLxHOFQ8uvdAOSQN971A/en-us_image_0000002824005717.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE97C1809289F9E3324D48168A4D96317C22BA88F242777BC533937117B71CA3)

#### Bottom Dialog with Adjustable Height

Perform the following steps to implement a dialog with adjustable height. Different dialog content is displayed at different heights.

- Obtain the sheet dialog instance of DialogHub.
  ```
  this.adjustSheetDialog = DialogHub.getSheet()
    .setContent(wrapBuilder(SheetBuilder), { type: 0 } as SheetParams)
    .setStyle({
      preferType: SheetType.BOTTOM,
      detents: [CommonConstant.SHEET_MIDDLE, CommonConstant.SHEET_LARGE],
    })
    .setConfig({ enableOutsideInteractive: false, scrollSizeMode: ScrollSizeMode.CONTINUOUS })
    .setComponentTargetId(CommonConstant.ADJUST_SHEET_DIALOG_ID)
    .build();
  ```
- Add the sheet height listener onHeightDidChange() to the dialog instance. When the height changes to a certain value, updateContent() is called to refresh the dialog content.
  ```
  this.adjustSheetDialog.addLifeCycleListener({
    onHeightDidChange: (h: number) => {
      let vpValue = this.getUIContext().px2vp(h);
      let keyboardHeight = this.mainWindow?.getWindowAvoidArea(window.AvoidAreaType.TYPE_KEYBOARD).bottomRect.height;
      if (this.isKeyboardShow) {
        this.getUIContext().getFocusController().clearFocus();
      }
      if (vpValue <= CommonConstant.SHEET_MIDDLE) {
        this.adjustSheetDialog?.updateContent({ type: 0 } as SheetParams);
      } else if (vpValue > CommonConstant.SHEET_MIDDLE && keyboardHeight === 0) {
        this.adjustSheetDialog?.updateContent({ type: 1 } as SheetParams);
      }
    },
    // ...
  });
  
              this.adjustSheetDialog?.show();
  ```

For sheet dialogs, call **setComponentTargetId(targetCompId)** to implement the page-level dialogs and ensure that the bound component IDs exist.

The current example is mainly used in narrow-screen scenarios such as bar-type devices. Therefore, in scenarios where the screen width is greater than 600 vp, such as on PCs and in the unfolded state of a triple-fold device, the corresponding entry will be automatically hidden.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/AYHYpLfLQ1quPrv00iHvgQ/en-us_image_0000002795565684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E547471907948E05462FA54E75626B895392132EE6088B8886AD0CE145155A64)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/Lg5-0cTxRoGTiz_CtVRICg/en-us_image_0000002824005711.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2C3B0BDCA6FFAE4D6B23460CFF5419B16C5BD83E963EEF1E91A6A2A06EC2BB7)

#### Application-Aware Dialog States

- Add lifecycle management to the dialog instance to intercept the display and destruction of the dialog.
  ```
  this.sensorDialog?.addLifeCycleListener({
    onWillShow: () => {
      this.isSensorDialogShow = true
      return true;
    },
    onWillDismiss: (reason: DialogDismissReason) => {
      this.isSensorDialogShow = false
      return true;
    }
  })
  ```
- Directly obtain the dialog state.
  ```
  // SHOW: display; HIDE: hide; DEFAULT: default state
  this.sensorDialog?.getStatus();
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/hz5nzUYXRX6SCdgJDsJ3jg/en-us_image_0000002795565680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=34AB4C367FD28FD7D65F98E8400ABC4DFBC3C5DAE40C94C39C2DDFDAADF9A2BB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/jAAkKe83QOyiz93WbdO1RA/en-us_image_0000002824005713.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=70815C0CEE14E07392F38223DD9F772F9DC7CD97BFDB65EFCC16277763A151F6)

#### Interaction Between Dialogs and Surroundings

#### Defining the Back Gesture to Exit the Page or Close the Dialog

Configure the state variable **backCloseDialog**. The value **true** indicates that the back gesture is applied to the dialog, and the value **false** indicates that the back gesture is applied to the page.

```
@State backCloseDialog: boolean = false;
```

Intercept gestures in **onBackPressed()** and choose whether to exit the page or close the top dialog.

```
.onBackPressed(() => {
  if (this.backCloseDialog) {
    let tmp: DialogBackPressResult = DialogHub.dispatchBackPressToDialog();
    if (tmp !== DialogBackPressResult.NO_DIALOG) {
      return true;
    }
  }
  this.pageInfos.pop();
  return true;
})
```

#### Dialog Supporting Gesture Pass-Through

To implement a dialog supporting gesture pass-through, choose the toast-type dialog or actively call **setConfig()** to set **passThroughGesture** to **true**.

```
let passThroughGestureDialog = DialogHub.getCustomDialog()
  .setOperableContent(wrapBuilder(SimpleCustomBuilder), (action: DialogAction) => {
    return new SimpleCustomParams(
      this.getParamString($r('app.string.Dialog').id),
      this.getParamString($r('app.string.passThroughDialog').id),
      () => {
        action.dismiss();
      })
  })
  .setConfig({
    dialogBehavior: {
      passThroughGesture: true
    }
  })
  .build();
```

```
DialogHub.createCustomTemplate(CommonConstant.CUSTOM_TEMPLATE_SIMPLE)
  .setContent(wrapBuilder(TextToastBuilder))
  .setConfig({ dialogBehavior: { passThroughGesture: true, isModal: false } })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/pcpnrUyyQnGShU8TK-uf4w/en-us_image_0000002795405736.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D71846A214EA63090C880D8DE08F98EEF81D7266685B926D3028AFB93925141)

#### Dialog That Needs to Return Data to the Page

Pass a callback function that modifies page data to Builder, and invoke it within Builder.

```
this.returnDataDialog = DialogHub.getCustomDialog()
  .setOperableContent(wrapBuilder(InputCallbackBuilder), (action: DialogAction) => {
    let parms = new InputCallbackParams(CommonConstant.UPDATE_TAG, () => {
      action.dismiss();
    }, (value) => {
      this.tagName = value;
    })
    return parms;
  })
  .setConfig({
    dialogBehavior: {
      isModal: true,
      autoDismiss: false,
      keyboardAvoidMode: CustomKeyboardAvoidMode.CONTENT_AVOID,
      keyboardAvoidSpace: 16
    }
  })
  .build();
this.returnDataDialog.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/simNy1hZRC2v5FN6JhzKUg/en-us_image_0000002823965723.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9CD72F1340D9E2A6409053E95554D775D169FF3B3C6B2A18433E355179F441A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/-l8vd-FZTUWQB5w57giYkw/en-us_image_0000002795405740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=48B3BC6E950194A7F9D9355E1B2BCA0BB56DB4CE0DFF7D5A1F151929D121EC4A)

#### Dialog Whose Content Is Refreshed by the Parent Page

Modify the Builder parameters and then call **updateContent()** for modification.

```
let params = new ProgressParams(this.getParamString($r('app.string.Uploading').id),
  CommonConstant.progressNameStart,
  CommonConstant.progressNameTotal);

this.updateByParentDialog = DialogHub.getCustomDialog()
  .setContent(wrapBuilder(ProgressBuilder), params)
  .setConfig({ dialogBehavior: { isModal: true, autoDismiss: false } })
  .build();
this.updateByParentDialog.show();
if (this.intervalID >= 0) {
  clearInterval(this.intervalID);
  this.intervalID = -1;
}
this.intervalID = setInterval(() => {
  params.value += 1
  if (params.value >= CommonConstant.progressNameTotal && this.intervalID >= 0) {
    this.updateByParentDialog?.dismiss();
    clearInterval(this.intervalID);
  }
  this.updateByParentDialog?.updateContent(params);
}, CommonConstant.Interval_20);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/V1Kgf7AeS-unoC44Pc_XAQ/en-us_image_0000002823965731.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=77E48609FCAAB4D73E4A774CF45D471FF0DACFF6AD8A5309A864A702FDB5FB37)

#### Page-Aware Dialog

DialogHub registers a page dialog number listener, which is triggered when the number of dialogs on the current page changes.

```
DialogHub.addEventListener({
  OnCurentPageDialogNumberChange: (newNum: number, oldNum: number) => {
    this.dialogNum = newNum;
  }
})
```

#### Dialog Containing a Redirection Link

Users can be redirected to another page when they tap the specific content in a dialog.

router: Implements redirection for the dialog Builder.

Navigation: Passes **pageInfos** to the dialog Builder and pushes the page within the dialog.

```
let parms = new SkipParams(() => {
  this.skipDialog?.dismiss();
}, 1, this.pageInfos);
this.skipDialog?.updateContent(parms);
this.skipDialog?.updateConfig({
  dialogPosition: { offset: { dx: 0, dy: 0 } }
});
this.skipDialog?.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/EW-5XRzoRvizeoYdewJaGQ/en-us_image_0000002795405734.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=39B1862ECFF1FE489166650AE61E4620AA4A91D174617B9F09E93C42F88B52FC)

#### Dialog Displayed in Different Positions on an Unfolded Foldable Device

By default, the dialog is displayed in the middle of the screen. You can set the dialog offset to display the dialog in different positions.

To display a dialog on the left half screen:

```
let parms = new SkipParams(() => {
  this.skipDialog?.dismiss()
}, 1, this.pageInfos);
this.skipDialog?.updateContent(parms);
this.skipDialog?.updateConfig({
  dialogPosition: { offset: CommonConstant.LEFT_DIALOG_OFFSET }
});
this.skipDialog?.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/KnJoF9EDQdSvnBQy2gc-sw/en-us_image_0000002824005719.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B297B93BC9986A72264B504759E8D67A3568B45C315E4D91A60CBBAB36B2A0F)

To display a dialog on the right half screen:

```
let parms = new SkipParams(() => {
  this.skipDialog?.dismiss();
}, 1, this.pageInfos);
this.skipDialog?.updateContent(parms);
this.skipDialog?.updateConfig({
  dialogPosition: { offset: CommonConstant.RIGHT_DIALOG_OFFSET }
});
this.skipDialog?.show();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/_RuI8k9VRdWVdBQIzN0iYg/en-us_image_0000002795405738.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=59FFA2314A4B22A88E1094E4A5FCD557B61E33680EA11EBD445B0DA23A623F3E)

#### Dialog Content Reuse Scenario

#### Using a Custom Dialog Template

- Create a dialog template.
  ```
  DialogHub.createToastTemplate(CommonConstant.MY_TEMPLATE_NAME)
    .setTextContent(CommonConstant.TOAST_DISPLAYED_CONTENT)
    // ...
    .setDuration(CommonConstant.TOAST_DISPLAY_DURATION)
    .register();
  ```
- Obtain the dialog template.
  ```
  DialogHub.getToastTemplate(CommonConstant.MY_TEMPLATE_NAME)?.build().show();
  ```
- Delete the dialog template.
  ```
  DialogHub.removeTemplate(CommonConstant.MY_TEMPLATE_NAME);
  ```
- Randomly change the background color of the dialog template.
  ```
  let r = (Math.ceil(Math.random() * 239 + 16) % 255).toString(16).padStart(2, '0');
  let g = (Math.ceil(Math.random() * 239 + 16) % 255).toString(16).padStart(2, '0');
  let b = (Math.ceil(Math.random() * 239 + 16) % 255).toString(16).padStart(2, '0');
  let color = '#ff' + r + g + b;
  DialogHub.updateToastTemplate(CommonConstant.MY_TEMPLATE_NAME)?.setStyle({
    backgroundColor: color
  }).register();
  ```
- (Optional) Define the dialog to pop up after the animation using the template.
  ```
  DialogHub.getToastTemplate(CommonConstant.MY_TEMPLATE_NAME)?.setAnimation({
    dialogAnimation: AnimationType.UP_DOWN
  }).build().show();
  ```

#### Defining a Reusable Dialog

Record the dialog instance object for reuse.

```
originalTemplateDialog?: InfToast;
```

```
this.originalTemplateDialog =
  DialogHub.getToastTemplate(CommonConstant.MY_TEMPLATE_NAME)?.build();
```

```
this.originalTemplateDialog?.show();
```

#### Multi-Dialog Scenario

#### New Dialog Suppressed by an Existing Dialog

- Suppress dialog B when dialog A is displayed.
  Use the **getStatus()** method of the dialog A object to obtain the dialog state and determine whether dialog B is allowed to pop up.
  ```
  if (this.dialogA?.getStatus() !== DialogStatus.SHOW) {
    this.dialogB?.show();
  }
  ```

- Suppress dialog C when a dialog exists on the current page.
  Call the **getCurrentPageDialogs()** method of DialogHub to obtain the number of dialogs on the current page, determine if the count is zero, and control the display of Dialog C accordingly.
  ```
  if (DialogHub.getCurrentPageDialogs().length === 0) {
    this.dialogC?.show();
  }
  ```

#### Controlling Dialog Layers to Achieve Mutual Dialog Overlays

- Set the dialog layer using setLayerIndex().
  ```
  this.dialogF = this.dialogF ??
    this.createMessageBuilder(`${this.getParamString($r('app.string.Dialog').id)} F`,
      CommonConstant.DIALOG_F_CONTENT)
      .setLayerIndex(CommonConstant.DIALOG_F_LAYER_INDEX)
      .build();
  ```

- Set the dialog priority to OLD_FIRST. Existing pinned dialogs take priority, and newly pinned dialogs cannot pop up.
  ```
  this.dialogG = this.dialogG ??
    this.createMessageBuilder(`${this.getParamString($r('app.string.Dialog').id)} G`,
      CommonConstant.DIALOG_G_CONTENT).setConfig({
      dialogBehavior: {
        layerPolicy: { alwaysTop: true, topDialogPriority: TopDialogPriority.OLD_FIRST }
      }
    }).build();
  ```

- Set the dialog priority to NEW_FIRST. Newly pinned dialogs take priority, and existing pinned dialogs are overwritten.
  ```
  this.dialogH = this.dialogH ??
    this.createMessageBuilder(`${this.getParamString($r('app.string.Dialog').id)} H`,
      CommonConstant.DIALOG_H_CONTENT).setConfig({
      dialogBehavior: {
        layerPolicy: { alwaysTop: true, topDialogPriority: TopDialogPriority.NEW_FIRST }
      }
    }).build();
  ```

#### FAQs

#### How Do I Handle the Focus Issue of a Dialog?

- For a dialog of the sheet type, the focus behavior after dialog display is the same as that of the BindSheet.
- For dialogs of other types provided by DialogHub, such as CustomDialog, the focus on the parent page does not move to the dialog by default when the dialog is displayed.
  You can configure the **requestFocusWhenShow** attribute of the dialog to move the focus to the dialog. In this way, a [dialog that avoids the keyboard](#section395448164119) is implemented.

#### An ID Error Reported When the Dialog Is Bound to a Component

The value of [id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id) must be unique. After the bound component ID is set using **setComponentTargetId()**, if the ID is incorrect, an error is reported during the show operation and the dialog position is abnormal.

- If the ID does not exist, check whether id is set for the bound component. Error code: 70000001.

#### Failed to Add Attributes After build() and show() APIs Are Called

After **build()** is called, a dialog instance is returned. Only the API for configuration update is provided.

#### Why the Dialog Instance Created Using a Template Can Still Be Displayed After Template Removal Using removeTemplate()?

Deleting a template does not affect the display and calls of dialogs that have been created using the template.

#### Error Code 50000003 Reported by getxxxTemplate Despite isTemplateExist() Returning true

When creating and obtaining a template, ensure that the dialog types are the same. Otherwise, the template cannot be obtained and an error is reported. The error code is 50000003.

Before obtaining a template, call **queryTemplate()** to query the dialog type of the template.

#### What Is the Toast Dialog Pinning Policy?

Toast dialogs default to being top-pinned, and the top dialog priority is **TopDialogPriority.NEW_FIRST**.

#### How Does the Keyboard Avoidance Mode Change?

After a dialog is displayed using DialogHub, the keyboard avoidance mode is changed to **RESIZE**. When no dialog is displayed or the page is redirected, the avoidance mode is restored.

#### How Does DialogHub Process the Back Gesture of a User?

You can call **Dialoghub.init(xxx, xx)** to set different [dialog modes](https://gitcode.com/openharmony-sig/dialoghub/blob/master/docs/Reference.md#dialogmode). The processing measures vary according to the dialog mode.

- In DialogMode.OverlayManager mode (default), the back gesture takes effect on the page first, and the page consumes the event.
  In this case, perform the following:
  1. Call the dispatchBackPressToDialog() method in onBackPress() of the page to transfer the event to the dialog.
  2. In the onWillDismiss() method of the dialog, process the back gesture based on [DialogDismissReason.PRESS_BACK].

- In DialogMode.CustomDialog mode, the back gesture takes effect on the dialog, and the dialog consumes the event.
  In this case, perform the following:
  1. In the onWillDismiss() method of the dialog, process the back gesture based on [DialogDismissReason.PRESS_BACK].
  2. In the onWillDismiss() method of the dialog, continue to process page operations, for example, processing through the page stack.

#### Sample Code

- Implementing a Common Dialog Library Using DialogHub
