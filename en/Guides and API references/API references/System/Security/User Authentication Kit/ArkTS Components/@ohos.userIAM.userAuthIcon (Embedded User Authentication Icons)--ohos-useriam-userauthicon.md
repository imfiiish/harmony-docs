---
title: "@ohos.userIAM.userAuthIcon (Embedded User Authentication Icons)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-useriam-userauthicon
fileName: ohos-useriam-userauthicon
lang: en
section: "Guides and API references > API references > System > Security > User Authentication Kit > ArkTS Components"
updated: "2026-12-02 12:00:40"
---
# @ohos.userIAM.userAuthIcon (Embedded User Authentication Icons)

The **userAuthIcon** module is a UI component module of the HarmonyOS user identity and access management (UserIAM) system. It provides an out-of-the-box authentication icon component (**UserAuthIcon**). This component is used to display the face authentication or fingerprint authentication icon on the application UI. It supports custom icon colors and dimensions, and can directly launch the system authentication dialog box component when the icon is tapped.

This module applies to the following scenarios:

- Quickly integrating the face or fingerprint authentication entry into the application UI.
- Displaying biometric authentication icons in a unified style.
- Tapping the icon to trigger the system-level authentication process.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Key Classes and APIs

#### UserAuthIcon Component

**UserAuthIcon** is an ArkTS custom component (@Component struct) that encapsulates the logic for displaying the authentication icon and triggering authentication. You only need to pass the authentication parameters and result callback to quickly implement the authentication function.

The main attributes are as follows:

- authParam: authentication parameters, including the authentication mode and trust level.
- widgetParam: parameters of the authentication dialog box, including the title and window mode.
- iconHeight: icon height (aspect ratio 1:1).
- iconColor: icon color.
- onAuthResult: authentication result callback.
- onIconClick: icon click callback.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/hIZWXfWRSJaIpkgSQybB0w/en-us_image_0000002800271936.png?HW-CC-KV=V1&HW-CC-Date=20261205T130557Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9523D60F15A95D5F803BB2E6521D20EA887313636884E008FB50C5E1591D998)

#### APIs Called in Pairs

The typical process of using the **userAuthIcon** module is as follows:

```
// The following is the pseudocode for describing the calling logic. It provides only the step description and does not provide detailed executable code.
// 1. Use the UserAuthIcon component directly on the ArkTS page.
// Configure authentication parameters.
let authParam = {
  challenge: new Uint8Array([]), // challenge is used to prevent replay attacks and must be obtained using the secure random number generator.
  authType: [userAuth.UserAuthType.FACE, userAuth.UserAuthType.FINGERPRINT],
  authTrustLevel: userAuth.AuthTrustLevel.ATL3
};

// Configure the parameters of the dialog box page.
let widgetParam = {
  title: 'Verify identity'
};

// 2. Use the component in the page layout.
UserAuthIcon({
  authParam: authParam,
  widgetParam: widgetParam,
  iconHeight: '80fp',
  iconColor: Color.Blue,
  onAuthResult: (result) => {
    // Process the authentication result.
  },
  onIconClick: () => {
    // (Optional) Process the icon tap event.
  }
});
```

#### Modules to Import

```
import { userAuth, UserAuthIcon } from '@kit.UserAuthenticationKit';
```

#### Child Components

None.

#### Attributes

The universal attributes are not supported.

#### UserAuthIcon

Defines the embedded user authentication icon component. It provides the face and fingerprint authentication icons of the system criterion. You can tap the icons to automatically trigger the authentication process. You only need to configure the authentication parameters and callback function to integrate the authentication entry into the application UI.

```
UserAuthIcon({
  authParam: userAuth.AuthParam,
  widgetParam: userAuth.WidgetParam,
  iconHeight?: Dimension,
  iconColor?: ResourceColor,
  onIconClick?: () => void,
  onAuthResult: (result: userAuth.UserAuthResult) => void
})
```

**Decorator**: @Component

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.UserIAM.UserAuth.Core

**Parameters**

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| authParam | [userAuth.AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) | No | No | Parameters related to user authentication. Contains configurations such as the challenge value (challenge), authentication type list (authType), and authentication trust level (authTrustLevel). The challenge value is used to prevent replay attacks, the authentication type specifies the available authentication methods (such as face, fingerprint, and PIN), and the authentication trust level determines the security strength of the authentication. |
| widgetParam | [userAuth.WidgetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10) | No | No | Parameters related to the user authentication UI configuration. Contains configurations such as the authentication UI title (title) and navigation button text (navigationButtonText), which are used to customize the display content of the authentication dialog box. |
| iconHeight | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Icon height. Sets the height of the authentication icon, with a width-to-height ratio of 1:1. Percentage strings are not supported. It is recommended that you select an appropriate size based on the UI layout. **Default value:** 64fp |
| iconColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Icon color. Sets the color of the authentication icon. Multiple formats such as color values and resource references are supported. The system activated color is used by default. Developers can customize the color based on the application theme, for example, by using Color.Blue or $r('app.color.primary'). **Default value:** $r('sys.color.ohos_id_color_activated') |
| onIconClick | () => void | No | Yes | Icon tap callback. This callback is triggered when the user taps the authentication icon. You can perform preparations before the tap or record user behavior logs in this callback. If this callback is not set, the authentication process is triggered directly after the icon is tapped. |
| onAuthResult | (result: [userAuth.UserAuthResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthresult10)) => void | No | No | Authentication result callback. This callback is triggered after the user completes authentication. The callback parameter contains the authentication result code (result), authentication token (token), authentication type (authType), and other information. The application needs to process the authentication result in this callback, for example, obtaining the token for subsequent security operations when authentication succeeds, and prompting the user to retry when authentication fails. **Note:** The application needs to apply for the ohos.permission.ACCESS_BIOMETRIC permission. Otherwise, the application only displays the icon and cannot properly bring up the identity authentication control. |

#### Events

Universal events are not supported.

#### Example

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { userAuth, UserAuthIcon } from '@kit.UserAuthenticationKit';

@Entry
@Component
struct Index {
  rand = cryptoFramework.createRandom();
  len: number = 16;
  randData: Uint8Array = this.rand?.generateRandomSync(this.len)?.data;
  authParam: userAuth.AuthParam = {
    challenge: this.randData,
    authType: [userAuth.UserAuthType.FACE, userAuth.UserAuthType.PIN],
    authTrustLevel: userAuth.AuthTrustLevel.ATL3
  };
  widgetParam: userAuth.WidgetParam = {
    title: 'Verify identity'
  };

  build() {
    Row() {
      Column() {
        UserAuthIcon({
          authParam: this.authParam,
          widgetParam: this.widgetParam,
          iconHeight: 200,
          iconColor: Color.Blue,
          onIconClick: () => {
            console.info('The user clicked the icon.');
          },
          onAuthResult: (result: userAuth.UserAuthResult) => {
            console.info(`Get user auth result, result = ${result.result}`);
          }
        });
      }
    }
  }
}
```

Calling **onAuthResult** may throw an error code. For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [User Authentication Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-useriam).

**Facial authentication icon**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/XWgn2O91SLqlAd1r8MnZxQ/en-us_image_0000002800112000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130557Z&HW-CC-Expire=31536000000&HW-CC-Sign=D585B412D0716D152DB1DE12BD6065A651A1F3F171831DAAEC5B704F63013FBD)

**Fingerprint authentication icon**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/ZPrgG5IcRnOhGL5Vx59j1A/en-us_image_0000002828551889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130557Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C200E6C635F448D4E8C881D19E8E318E73982A4DDBFBA8D926CC272F28677BD)
