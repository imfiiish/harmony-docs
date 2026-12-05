---
title: "Full-Link Stock Tracking Development Practice"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-always-on-market-watch
fileName: bpta-always-on-market-watch
lang: en
section: "Best practices > Advanced feature development > Scenario Innovation > Productivity > Finance"
updated: "2026-11-23 13:48:24"
---
# Full-Link Stock Tracking Development Practice

#### Overview

In financial stock apps, users need to track stock market changes in real time. However, traditional financial apps only allow users to view market information when they open the app, which cannot meet the requirements for 24/7 stock tracking. Full-link stock tracking leverages multiple system-level capabilities, such as the floating ball, float view, lock screen widget, and standby screensaver, to meet users' needs for viewing market information in various scenarios, including home screen browsing, lock screen standby, and charging standby. It also incorporates screen privacy protection to ensure user privacy and security.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Floating Ball** | **Float view** | **Screen Privacy Protection** | **Lock Screen Widget** | **Standby Screensaver** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/D9NhQmuUSXyWaH2EZKwvtg/en-us_image_0000002795565968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=1ECE24D5094E2830FF0C355D5BD8A021C4B726E353F8E95FE704E05AD31F3218) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/dn8spAYJTfm7WkEaIuWLfg/en-us_image_0000002823966001.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=D175B79F7F3ED153E43F4175CC42821ABABAFD674B370C72BF9E5BEF15141E25) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/oMNNIJqDQe6oLBhHBvFO-A/en-us_image_0000002795565970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=38062CBFA784C3E69C42C2B950F5701C26F6C9848316CA5044C125F9CA035A66) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/iV5_-hCXQjCuOj-mZl1i4w/en-us_image_0000002795406026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=25B3D97ADB357C9ACD546D417E60A5D0D77610152D88C187438769AE825D0746) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/ow9BVVimTPSGfRT97arutQ/en-us_image_0000002823966007.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E40FE5BA643F6595CC4CF10495010D2AC309D753B8B43962441B2360BA6CCE1) |

Full-link stock tracking involves the comprehensive use of multiple system capabilities. The following figure shows the collaboration between these capabilities.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/4WrewnGgQfWh-Ef3fd_Nfw/en-us_image_0000002795565964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=92DE3568D1D16D5A27ADB8AEAD65A2A91169A14B6F3966120A4181C5C4541E1C)

This topic covers the following content:

Stock tracking on the home screen: describes how to create and bind a floating ball and float view, as well as how to switch the form of them.

Screen privacy protection: describes how to listen for the screen privacy protection status and display an overlay.

Stock tracking on the lock screen: describes how to configure and develop lock screen widgets.

Stock tracking on the standby screensaver: describes how to configure and develop standby screensaver widgets.

#### Constraints

| Capability | API Version | Device |
| --- | --- | --- |
| [Float view](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-floatview) | 26.0.0 or later | Phones and tablets. |
| Floating ball window | 6.0.0(20) or later |  |
| Lock screen widget | 5.1.0(18) or later |  |
| ArkTS standby screensaver widget | 6.1.0(23) or later | Devices where the standby screensaver option is available. You can go to **Settings** > **Home screen & style** > **SideShow** to check whether this option is available on the device. |
| [Screen privacy protection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-dlpantipeep) | 6.0.0(20) or later | Devices where the screen privacy protection option is available. You can go to **Settings** > **Privacy & security** > **Screen Privacy** to check whether this option is available on the device. |

#### Stock Tracking on the Home Screen

#### When to Use

On the **Self Select Stock** page, the user can long press any stock to display the operation menu and tap **watchStock** to start the floating ball. The user can tap the floating ball to switch to the float view in the normal state, which displays the list of stocks being tracked. The list includes information such as the stock name, price, and price change. On large-screen devices such as foldables and tablets, information such as the intraday chart can be displayed. When the float view is in the normal state, the user can swipe up with two fingers to switch the floating window to the compact banner state. When the float view is in the banner state, the user can swipe down with two fingers to restore it to the normal state. The following figure shows the effect of the stock tracking on the home screen.

**Floating ball**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/-H-_gL8-RTWV5cDZoeWljQ/en-us_image_0000002823965999.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA3B249225E0E93CB96C23039815B76CF092D2E637EBBBB93AF57B8450802DA0)

|  |  |  |
| --- | --- | --- |
| **Float View in the Normal State (Phone)** | **Float Views in the Normal State (Foldable)** | **Float View in the Normal State (Tablet)** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/xNHB1n0SQuei9wppWzaptQ/en-us_image_0000002795565972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=FADC69F625FB38718776CF3F710A58ACB979935EA0F32AA78E1F5AAD4BC48E36) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/moZWR4xQTMGEoQpzdZh_CQ/en-us_image_0000002795406030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB8A088CA63D7AB6485E7C05E9D1F82B07187EC43937B0AF16F82E5D3834ACC1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/jmfqumAqTRy_DNkOtPJQ_A/en-us_image_0000002795406024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=72B3F18CF57DE15013CB4C2E4DC886EE1738F05D0070507E6F58A5C0CF93BBC9) |

|  |  |  |
| --- | --- | --- |
| **Float View in the Banner State (Phone)** | **Float View in the Banner State (Foldable)** | **Float View in the Banner State (Tablet)** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/vB_Dq-yWReO-bk_ZFQIy-g/en-us_image_0000002824006003.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD424C2E541086A959665FE6A319B3B23CFD44C49A705E2C71C3EF21C5FB6842) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/nJzIc4shSRi4szSfjmhN9g/en-us_image_0000002795565966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=57F8C9E374ADCCFDC4B1CE8791D8CB0560113B4FD88AFFF115E439B7ACD169CE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/TDq_3DSRSke-XibFXr_wYQ/en-us_image_0000002824006005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F9F01758DE567E7779FCFEE7FBB279FD873DF85D18EB9E04D2BBB4623EC72CF) |

#### How to Implement

The home screen stock tracking feature works based on the collaboration between the **FloatingBall** and **FloatView** system capabilities. The floating ball is a lightweight home screen entry. When tapped, it expands into a float view to display detailed market information. The two capabilities are bound through the **floatView.bind()** API to implement linkage control.

The core APIs are described as follows:

- floatingBall.create(): creates a floating ball controller instance and passes the context parameter for initialization.
- floatingBallController.startFloatingBall(): starts the floating ball and passes FloatingBallParams to configure the title and content.
- floatView.create(): creates a float view controller instance and configures the context and templateType parameters.
- floatView.bind(): binds the float view controller to the floating ball controller to implement linkage.
- FloatViewController.setWindowSize(): dynamically adjusts the size of the float view for form switching.

The initialization process of the stock tracking on the home screen is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/JlThQmBkT8GcmI6Jnwzkiw/en-us_image_0000002824005997.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6F9B9A1365C579D395362B45B0AC906865CDB1856C7D4DABAACDC4AC5F2CB39)

#### How to Develop

1. Apply for the float view permission: Call [abilityAccessCtrl.createAtManager()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#abilityaccessctrlcreateatmanager) to create a permission manager and [requestPermissionsFromUser()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) to request the ohos.permission.FLOAT_VIEW permission.

```
const PERMISSION_ARRAY: Permissions[] = ['ohos.permission.FLOAT_VIEW'];

async function requestFloatViewPermission(context: Context): Promise<boolean> {
  const atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
  try {
    const requestStatus =
      await atManager.requestPermissionsFromUser(context, PERMISSION_ARRAY); //Request FLOAT_VIEW permission
    const results = requestStatus?.authResults ?? [];
    return results.length > 0 && results.every(item => item === 0);
  } catch (error) {
    Logger.error(
      `Failed to requestPermissionsFromUser. Code: ${error.code}, Message: ${error.message}`); //Failed to get FLOAT_VIEW permission
  }
  return false;
}
```

2. Create a floating ball controller: Call the **floatingBall.create()** method to create a [FloatingBallController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-floatingball#floatingballcontroller) instance and pass the **UIAbilityContext** parameter.

```
public static async createFloatingBall(context: common.UIAbilityContext): Promise<void> {
  let ballConfig: floatingBall.FloatingBallConfiguration = {
    context: context
  };
  try {
    FloatingBallController.floatingBallController = await floatingBall.create(ballConfig);
    Logger.info('succeed in creating floatingBall');
  } catch (error) {
    Logger.error(`failed to create floatingBall: ${error.code}`);
  }
}
```

3. Create a float view controller: Call **floatView.isFloatViewEnabled()** to check whether the device supports the float view capability, and then call **floatView.create()** to create a controller instance.

```
public static async createFloatView(context: common.UIAbilityContext): Promise<void> {
  if (!floatView.isFloatViewEnabled()) {//The device does not support Float view
    Logger.error('Float view is not enabled on this device')
    return;
  }
  let config: floatView.FloatViewConfiguration = {
    context: context,
    templateType: floatView.FloatViewTemplateType.ROUNDED_RECTANGLE//Floating window type
  };

  try {
    await floatView.create(config).then((controller: floatView.FloatViewController) => {
      FloatViewController.floatViewController = controller;
      Logger.info('Succeeded in creating float view controller');
    }).catch((err: BusinessError) => {
      Logger.error(`Failed to create. Code: ${err.code}, Message: ${err.message}`);
    });
  } catch (error) {
    Logger.error(`Create error: Code: ${error.code}, Message: ${error.message}`);
  }
}
```

4. Initialize the float view UI and size: Call **setUIContent** to set the path of the float view page, use **DisPlayUtil** to obtain the device screen breakpoint information, and set the initial size of the float view based on the breakpoint value.

```
initFloatView() {
  FloatViewController.setUIContent('pages/FloatView');
  const disPlayUtilInstance = DisPlayUtil.getInstance();
  const uiContext = AppStorage.get('uiContext') as UIContext; //get UIContext
  const initDisPlayWidthBp = disPlayUtilInstance.getInitialDisPlayWidthBp(uiContext);
  let initWindowSize: window.Size = {
    //Set different sizes for the FloatView based on breakpoints of different devices.
    width: uiContext.vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_WIDTH_XS,
      StockFloatPanelConstants.FLOAT_VIEW_WIDTH_SM, StockFloatPanelConstants.FLOAT_VIEW_WIDTH_MD,
      StockFloatPanelConstants.FLOAT_VIEW_WIDTH_LG, StockFloatPanelConstants.FLOAT_VIEW_WIDTH_XL)
      .getValue(initDisPlayWidthBp)),
    height: uiContext.vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_XS,
      StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_SM, StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_MD,
      StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_LG, StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_XL)
      .getValue(initDisPlayWidthBp))
  };
  FloatViewController.setWindowSize(initWindowSize);
  // ...
}
```

5. Bind the floating ball to the float view and start the floating ball: Call **floatView.bind()** to bind the two controllers, and then call **startFloatPanel()** to start the floating ball.

```
bindControllers(): Promise<void> {
  let ballParams: floatingBall.FloatingBallParams =
    StockFloatViewModel.getInstance().getFloatingBallParams(); //getFloatingBallParams
  if (FloatViewController.floatViewController &&
    FloatingBallController.floatingBallController) { //Ensure that both floatViewController and floatingBallController exist.
    Logger.info('floatViewController and floatingBallController are not null');
    return floatView.bind(FloatViewController.floatViewController, FloatingBallController.floatingBallController,
      ballParams)
      .then(async () => {
        Logger.info('Succeeded in binding');
      }).catch((err: BusinessError) => {
        Logger.error(`Bind failed. Code: ${err.code}`);
      });
  } else {
    Logger.error('Controller contains a null value.');
    return Promise.resolve();
  }
}
```

```
async startFloatPanel() {
  let ballParams: floatingBall.FloatingBallParams = StockFloatViewModel.getInstance().getFloatingBallParams();
  FloatingBallController.onClickCreateFloatingBall(ballParams.template, ballParams.title, ballParams.content);
}
```

6. Listen for screen size changes and change the size of the float view based on the screen breakpoint changes.

```
aboutToAppear(): void {
  DisPlayUtil.getInstance().subscribeDisplayChange(this.getUIContext(), (disPlayWidthBp) => {
    let size: window.Size = {//Set different sizes for the FloatView based on breakpoints of different devices.
      width: this.getUIContext()
        .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_WIDTH_XS,
          StockFloatPanelConstants.FLOAT_VIEW_WIDTH_SM, StockFloatPanelConstants.FLOAT_VIEW_WIDTH_MD,
          StockFloatPanelConstants.FLOAT_VIEW_WIDTH_LG,
          StockFloatPanelConstants.FLOAT_VIEW_WIDTH_XL).getValue(disPlayWidthBp)),
      height: this.getUIContext()
        .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_XS,
          StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_SM, StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_MD,
          StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_LG,
          StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_XL).getValue(disPlayWidthBp))
    };
    FloatViewController.setWindowSize(size)
  })
}
```

```
aboutToAppear(): void {
  DisPlayUtil.getInstance().subscribeDisplayChange(this.getUIContext(), (disPlayWidthBp) => {
    let size: window.Size = {//Set different sizes for the FloatView based on breakpoints of different devices.
      width: this.getUIContext()
        .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_WIDTH_XS,
          StockFloatPanelConstants.FLOAT_VIEW_WIDTH_SM, StockFloatPanelConstants.FLOAT_VIEW_WIDTH_MD,
          StockFloatPanelConstants.FLOAT_VIEW_WIDTH_LG,
          StockFloatPanelConstants.FLOAT_VIEW_WIDTH_XL).getValue(disPlayWidthBp)),
      height: this.getUIContext()
        .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_XS,
          StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_SM, StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_MD,
          StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_LG,
          StockFloatPanelConstants.FLOAT_VIEW_HEIGHT_XL).getValue(disPlayWidthBp))
    };
    FloatViewController.setWindowSize(size)
  })
}
```

7. Implement the float view state switching: Register the two-finger swipe-up gesture (using **PanGesture**) in the normal float view list to switch to the banner state and adjust the size. Register the two-finger swipe-down gesture in the banner state to switch back to the normal state.

```
.gesture(
  PanGesture({ fingers: 2, direction: PanDirection.Up })
    .onActionStart(() => {
      Logger.info(`2 fingers direction:Up`)
      this.viewMode = 'banner';
      let size: window.Size = {//Set different sizes for the FloatView based on breakpoints of different devices.
        width: this.getUIContext()
          .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_XS,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_SM,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_MD,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_LG,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_XL).getValue(this.disPlayWidthBp)),
        height: this.getUIContext()
          .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_XS,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_SM,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_MD,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_LG,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_XL).getValue(this.disPlayWidthBp))
      };
      FloatViewController.setWindowSize(size)
    })
)
```

```
.gesture(
  PanGesture({ fingers: 2, direction: PanDirection.Up })
    .onActionStart(() => {
      Logger.info(`2 fingers direction:Up`)
      this.viewMode = 'banner';
      let size: window.Size = {//Set different sizes for the FloatView based on breakpoints of different devices.
        width: this.getUIContext()
          .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_XS,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_SM,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_MD,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_LG,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_WIDTH_XL).getValue(this.disPlayWidthBp)),
        height: this.getUIContext()
          .vp2px(new BreakpointType(StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_XS,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_SM,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_MD,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_LG,
            StockFloatPanelConstants.FLOAT_VIEW_BANNER_HEIGHT_XL).getValue(this.disPlayWidthBp))
      };
      FloatViewController.setWindowSize(size)
    })
)
```

#### Screen Privacy Protection

#### When to Use

When a user views stock information in a float view, the app needs to automatically detect any peeping behavior and protect privacy data if there are strangers around. The screen privacy protection feature uses system-level sensors to detect the screen peeping status. When detecting that a non-owner is peeping at the screen, the app automatically displays an overlay to cover the float view. Users can manually cancel the protection or switch the float view to the floating ball to cancel the overlay. The effect of the screen privacy protection feature is as follows.

|  |  |
| --- | --- |
| **Screen Privacy Protection - Normal State** | **Screen Privacy Protection - Banner State** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/_1gWu79xTymwydxz5RcDmw/en-us_image_0000002824006001.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B745CB7B16329C2DDFA52B1C1CAF6CF5C8061EAFC14AAB32D31792560E43B88) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/lZOUuR3KTnyEQnouzzDwSw/en-us_image_0000002823966005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=563DA5FD9365712F960054F9FC18FEED1E4666C3E503D5A21379BF062BCB369E) |

#### How to Implement

The screen privacy protection feature is implemented based on the

DlpAntiPeep

module in Device Security Kit. The system intelligently identifies the user who consistently unlocks the phone using facial recognition as the device owner. When the system detects that both the device owner and a non-owner are looking at the screen, it calls back to notify the app that the screen is being peeped at.

The core APIs are described as follows:

- canIUse(): queries whether the system has a specific capability.
- DlpAntiPeep.isDlpAntiPeepSwitchOn(): asynchronously queries whether screen privacy protection is enabled for the current app.
- DlpAntiPeep.on('dlpAntiPeep', callback): registers a listener for the screen privacy protection status. The value of callback is the enumerated value of DlpAntiPeepStatus.
- DlpAntiPeep.getDlpAntiPeepInfo(): synchronously obtains the current peeping status.

The process of listening for screen privacy protection is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/9cC3SUD3T12HrZTX83TXbw/en-us_image_0000002795406022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=21EDFD7BD82E6CA95A2F1EB7B2E6BA0DBDD5D4876FEAEF2461225E62CAD05E5C)

#### How to Develop

1. Encapsulate the screen privacy protection tool class: Encapsulate the core operations of screen privacy protection into independent tool methods, including **canUseAntiPeep()** (used to check whether the current device supports screen privacy protection), **isAntiPeepOn()** (used to check whether screen privacy protection is enabled), and **getAntiPeepInfo()** (used to obtain the enumeration of the current peeping status).

```
/**
 * can use screen privacy capability
 * */
export function canUseAntiPeep(): boolean {
  return canIUse('SystemCapability.Security.DlpAntiPeep');
}

/**
 * is screen privacy enabled
 * */
export async function isAntiPeepOn(): Promise<boolean> {
  try {
    let result: boolean = await dlpAntiPeep.isDlpAntiPeepSwitchOn();
    Logger.info('AntiPeepUtils', `[isAntiPeepOn] isDlpAntiPeepSwitchOn success. ${result}`)
    return result;
  } catch (err) {
    Logger.error('AntiPeepUtils', `[isAntiPeepOn] isDlpAntiPeepSwitchOn failed.${JSON.stringify(err)}`);
    return false;
  }
}

/**
 * get current screen privacy status
 * */
export function getAntiPeepInfo(): dlpAntiPeep.DlpAntiPeepStatus {
  try {
    let dlpAntiPeepStatus = dlpAntiPeep.getDlpAntiPeepInfo();
    Logger.info('AntiPeepUtils', `getDlpHideInfo success. ${JSON.stringify(dlpAntiPeepStatus)}`);
    return dlpAntiPeepStatus;
  } catch (err) {
    Logger.info('AntiPeepUtils', `getDlpHideInfo failed. ${JSON.stringify(err)}`);
    return -1;
  }
}
```

2. Register a screen privacy protection status listener: Call **dlpAntiPeep.on()** to register the status callback and update the peeping status based on the returned enumerated value of **DlpAntiPeepStatus**. The value **0** indicates that no one is peeping, and the value **1** indicates that someone other than the device owner is peeping.

```
/**
 * listen on screen privacy
 * */
export function listenOnAntiPeepStatus(antiPeepCB: AntiPeepCallback): boolean {
  try {
    Logger.info('AntiPeepUtils', `start on('dlpAntiPeep')`);
    Logger.info('AntiPeepUtils', `start on('dlpAntiPeep')`);
    dlpAntiPeep.on('dlpAntiPeep', (dlpAntiPeepStatus: dlpAntiPeep.DlpAntiPeepStatus) => {
      Logger.info('AntiPeepUtils', `dlpAntiPeep callback: ${JSON.stringify(dlpAntiPeepStatus)}`);
      if (antiPeepCB) {
        antiPeepCB.onStatusChanged(dlpAntiPeepStatus);
      } else {
        Logger.warn('AntiPeepUtils', `antiPeepCB is empty`);
      }
    });
    Logger.info('AntiPeepUtils', `on('dlpAntiPeep') ok`);
    return true;
  } catch (err) {
    Logger.error('AntiPeepUtils', `dlpAntiPeep.on failed. ${JSON.stringify(err)}`);
    return false;
  }
}
```

3. Initialize screen privacy protection on the float view page: In the **aboutToAppear()** lifecycle, check whether the device supports screen privacy protection, the switch status, and the current peeping status in sequence. After the initialization is complete, register the listener.

```
private initAntiPeepStatus() {
  if (canUseAntiPeep()) {//Check if the device is supported
    isAntiPeepOn().then((opened) => {
      if (opened) {
        let info = getAntiPeepInfo();
        this.handleAntiPeepStatus(info);
        this.isListenOn = listenOnAntiPeepStatus(this.antiPeepCB);
        if(this.isListenOn){
          Logger.info('succeed in listenOnAntiPeepStatus ')
        }
      } else {
        try {
          this.getUIContext().getPromptAction().showToast({
            message: $r('app.string.anti_peep_not_enable')
          });
        } catch (error) {
          Logger.error('show toast error. code =' + error.code + ', message =' + error.message);
        }
      }
    })
  } else {
    try {
      this.getUIContext().getPromptAction().showToast({
        message: $r('app.string.device_not_supported')
      });
    } catch (error) {
      Logger.error('show toast error. code =' + error.code + ', message =' + error.message);
    }
  }
}
```

4. Process the peeping status change: Update the **isPeep** status based on the value of the **DlpAntiPeepStatus** callback. When the status is **HIDE**, the screen is being peeped at. The UI layer displays the overlay component or the normal market component based on the **isPeep** status.

```
build() {
  Stack() {
    Column(){
      if (this.viewMode === 'list') {
        FloatViewStockList()
      } else {//FloatView in banner mode
        FloatViewStockBanner()
      }
    }
    if(this.isPeep&&!this.isSystemLayerTriggered){//Stranger peeping has been detected.
      FloatViewMaskLayer()
    }
  }
  .width('100%')
  .height('100%')
  .backgroundColor($r('app.color.THS_deepGrey'))
  .padding({top:32})
}
```

#### Stock Tracking on the Lock Screen

#### When to Use

When the device screen is locked, users can add a full-link stock tracking widget through the system lock screen editing function to view key information such as the name and price change of their selected stocks without unlocking the screen. Users can tap the widget to go to the app home screen to view details. The following figure shows the effect of the stock tracking on the lock screen.

**Lock screen widget**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/n_BjNFrbSJCl1-Uah_PiHQ/en-us_image_0000002823966003.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBD6CE7C1ADE60AE5C46EEE81B524198DF9DC806FEFE3AE4D34579C88185D3F0)

#### How to Implement

The lock screen stock tracking feature is implemented based on the lock screen widget capability provided by [Form Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/formkit-overview). A lock screen widget is a special display form of an [ArkTS widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview). It is displayed on the lock screen of a device and supports two sizes: 1 × 1 and 1 × 2. The widget data is managed by **FormExtensionAbility**, and the widget content is refreshed using the **formProvider.updateForm()** API.

The lock screen widget and home screen widget share the same **FormExtensionAbility** data management logic.

#### How to Develop

1. Apply for the lock screen widget capability: When creating an app in AppGallery Connect, apply for the lock screen widget capability on the **Integrate open capabilities** page. After the application is approved, your app can display the widget on the lock screen. For details, see *Applying for the Lock Screen Widget Capability*.

2. Configure lock screen widget information: Configure the widget name, page path, size, and rendering mode in the

form_config.json

file. The

renderingMode

and

supportDimensions

fields must be configured for the lock screen widget. The

renderingMode

field can only be set to

singleColor

or

autoColor

. The value of

supportDimensions

must contain

1*1

or

1*2

.

```
{
   "forms": [
     {
       "name": "LockScreenCard",
       "displayName": "$string:widget_display_name",
       "description": "$string:widget_desc",
       "src": "./ets/widget/pages/LockScreenCard.ets",
       "uiSyntax": "arkts",
       "isDynamic": true,
       "isDefault": false,
       "transparencyEnabled": true,
       "updateEnabled": false,
       "renderingMode": "autoColor",
       "defaultDimension": "1*2",
       "supportDimensions": [
         "1*2"
       ]
     }
   ]
 }
```

3. Implement the lock screen widget UI: Use **LocalStorageProp** to receive the stock data, and use **ForEach** to traverse and display the stock information, including the name and price change.

```
let storageUpdateByMsg = new LocalStorage();

@Entry(storageUpdateByMsg)
@Component
struct LockScreenCard {
  @LocalStorageProp('finalWatchList') lockScreenStockList: WatchedStockInfo[] = []
  readonly actionType = 'router';
  readonly abilityName = 'EntryAbility';
  build() {
    Column() {
      ForEach(this.lockScreenStockList.slice(0, 3), (stock: WatchedStockInfo) => {
        Row({ space: 2 }) {
          Text(stock.name)
            .textAlign(TextAlign.Start)
            .fontSize(10)
            .width(45)
            .maxLines(1)
            .textOverflow({ overflow: TextOverflow.Ellipsis })
          Text(stock.rate)
            .textAlign(TextAlign.End)
            .fontSize(10)
            .width(35)
        }
        .width('100%')
        .justifyContent(FlexAlign.SpaceBetween)
        .padding({
          left: '12%',
          right: '12%'
        })
      }, (stock: WatchedStockInfo) => stock.code)
    }
    .justifyContent(FlexAlign.SpaceBetween)
    .padding({ top: '5%', bottom: '5%' })
    .height('100%')
    .width('100%')
    .onClick(() => {
      postCardAction(this, {
        action: this.actionType,//router
        abilityName: this.abilityName,//EntryAbility
      });
    })
  }
}
```

4. Manage and update card data: Use Push Kit to remotely push the update of card stock market data. For details, see the following:

[Pushing a Widget Update Message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-form-update#%25E5%25BC%2580%25E5%258F%2591%25E5%258D%25A1%25E7%2589%2587)

#### Stock Tracking on the Standby Screensaver

#### When to Use

To access the standby screensaver, insert the charger or enable the **Display when not charging** feature. Lock the device in landscape mode and place it at an angle of 45° to 90° relative to the desktop. (For foldable devices, switch to the cover screen. The SideShow mode of foldables also supports screensaver display.) Users can add a full-link stock tracking widget on the standby screensaver editing screen to continuously view stock quotes in charging standby mode. The effect of the stock tracking on the standby screensaver is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/UfdoshNVTCq_c3KDWbWVYQ/en-us_image_0000002795406028.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5A2AD0FB42DE53D8B22F4F147A25B0921765F8F0A4A00433312245D8B3B4C02)

#### How to Implement

The standby screensaver stock tracking feature is implemented based on the standby screensaver widget capability provided by Form Kit and is supported since API version 23. The standby screensaver widget supports only the size of 2 × 2 and is displayed on the device standby screensaver. The standby screensaver widget shares the same **FormExtensionAbility** data management logic with the home screen widget and lock screen widget.

#### How to Develop

1. Apply for the standby screensaver capability: When creating an app in AppGallery Connect, apply for the standby screensaver widget capability on the **Integrate open capabilities** page. After the application is approved, your app can display the widget on the standby screensaver. For details, see *Applying for the Standby Screensaver Capability*.

2. Configure the standby screensaver widget information: In the

form_config.json

file, set the

standby

field for the standby screensaver widget. Set

isSupported

to

true

to declare that the standby screensaver display is supported, and set

isAdapted

to

true

to indicate that the UX specifications of the standby screensaver have been adapted.

```
{
   "forms": [
     {
       "name": "widget",
       "displayName": "$string:widget_display_name",
       "description": "$string:widget_desc",
       "src": "./ets/widget/pages/WidgetCard.ets",
       "uiSyntax": "arkts",
       "isDynamic": true,
       "isDefault": true,
       "updateEnabled": false,
       "renderingMode": "autoColor",
       "defaultDimension": "2*2",
       "supportDimensions": [
         "2*2"
       ],
       "standby": {
         "isSupported": true,
         "isAdapted": true,
         "isPrivacySensitive": false
       }
     }
   ]
 }
```

3. Implement the standby screensaver widget UI: Use **LocalStorageProp** to receive the stock data and display the stock name and price change information.

```
let storageUpdateByMsg = new LocalStorage();

@Entry(storageUpdateByMsg)
@Component
struct WidgetCard {
  @LocalStorageProp('finalWatchList') lockScreenStockList: WatchedStockInfo[] = []
  readonly actionType = 'router';
  readonly abilityName = 'EntryAbility';

  build() {
    Column({ space: 10 }) {
      ForEach(this.lockScreenStockList.slice(0, 3), (stock: WatchedStockInfo) => {
        Column({ space: 2 }) {
          Row() {
            Text(stock.name)
              .textAlign(TextAlign.Start)
              .fontSize(14)
              .maxLines(1)
              .textOverflow({ overflow: TextOverflow.Ellipsis })
              .fontColor(Color.White)
            Text(stock.price)
              .textAlign(TextAlign.Start)
              .fontSize(14)
              .fontColor(stock.rate.startsWith('+') ? Color.Red : Color.Green)
          }
          .width('100%')
          .justifyContent(FlexAlign.SpaceBetween)

          Row() {
            Text(stock.code)
              .textAlign(TextAlign.Start)
              .fontSize(11)
              .maxLines(1)
              .textOverflow({ overflow: TextOverflow.Ellipsis })
              .fontColor('#999999')
            Text(stock.rate)
              .textAlign(TextAlign.Start)
              .fontSize(11)
              .fontColor(stock.rate.startsWith('+') ? Color.Red : Color.Green)
          }
          .width('100%')
          .justifyContent(FlexAlign.SpaceBetween)
        }
      }, (stock: WatchedStockInfo) => stock.code)
    }
    .justifyContent(FlexAlign.SpaceBetween)
    .alignItems(HorizontalAlign.Center)
    .padding({
      left: 12,
      top: 12,
      bottom: 12,
      right: 12
    })
    .backgroundColor('#1C1C1C')
    .height('100%')
    .width('100%')
    .onClick(() => {
      postCardAction(this, {
        action: this.actionType,//router
        abilityName: this.abilityName,//EntryAbility
      });
    })
  }
}
```

#### FAQs

#### What should I do if binding the float view to the floating ball fails?

When the **floatView.bind()** method is called to bind the float view to the floating ball instance, the API returns an error code. As a result, the binding process is interrupted and the function cannot be used properly.

**Possible causes**

The asynchronous creation time sequence is incorrect. The floating ball and float view instances are created asynchronously. If **floatView.bind()** is called in advance before the instance is initialized, the system fails to trigger the instance because the corresponding instance object cannot be found.

**Solution**

Asynchronous mechanisms such as async and await are used to ensure that the float view and floating ball instances have been successfully created and are not null before **floatView.bind()** is called.

#### What should I do if screen privacy protection is not triggered?

**Symptom**

After the **dlpAntiPeep.on()** listener is registered, no notification is received when someone is peeping at the screen.

**Possible causes**

The device does not support screen privacy protection, or the protection feature is not enabled for the app under **Settings** > **Privacy & security** > **Screen Privacy**.

**Solution**

Call **canIUse()** to check whether the device supports the screen privacy protection capability, and then call **isDlpAntiPeepSwitchOn()** to check whether the function is enabled.

#### What should I do if a lock screen widget cannot be added?

**Symptom**

Developers cannot find the developed app on the lock screen editing page. As a result, they cannot add a lock screen widget.

**Possible causes**

The lock screen widget permission is not applied for, or the registered app is not associated during automatic signing.

**Solution**

Ensure that the lock screen widget permission has been applied for in AppGallery Connect, and the registered app has been associated during automatic signing.

#### Sample Code

- Full-Link Stock Tracking
