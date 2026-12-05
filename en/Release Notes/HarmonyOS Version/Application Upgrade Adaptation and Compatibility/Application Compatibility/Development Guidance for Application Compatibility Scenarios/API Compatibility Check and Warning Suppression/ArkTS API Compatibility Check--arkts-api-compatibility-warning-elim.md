---
title: "ArkTS API Compatibility Check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/arkts-api-compatibility-warning-elim
fileName: arkts-api-compatibility-warning-elim
lang: en
section: "Release Notes > HarmonyOS Version > Application Upgrade Adaptation and Compatibility > Application Compatibility > Development Guidance for Application Compatibility Scenarios > API Compatibility Check and Warning Suppression"
updated: "2026-09-14 03:12:16"
---
# ArkTS API Compatibility Check

#### Overview

To ensure that your applications are compatible with earlier HarmonyOS versions, you may set earlier **compatibleSdkVersion** for them. However, this may cause your application to crash when if it calls unchecked new APIs in an earlier system (for example, the device of an earlier version calls the API of a later version by mistake). To address this issue and help you isolate versions when calling new APIs, we provide the following best practices for compatibility checks.

Since API version 26.0.0, you are advised to use the **apiAvailable** API to check compatibility.

#### Compatibility Check Using the apiAvailable API

#### API Definition and Usage

**API Definition**

```
apiAvailable(version: string | number): boolean;
```

Checks whether a specified API version is available on the current device. The appropriate version check method is automatically selected based on the input format and API version range.

The running result of the **apiAvailable** API contains only two return states. If **true** is returned, the input version number is compatible with the current device running environment and the API capability is available. If **false** is returned, the input version number is incompatible with the current device running environment or the parameter format of the API does not comply with the specifications.

**For details, see**[apiavailable API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info#deviceinfoapiavailable).

Example:

- For API version 26.0.0 and later, use the apiAvailable API to check compatibility.
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  
  function getTestData(): void {
    if (deviceInfo.apiAvailable('26.0.0')) {
    // Call the new API of version 26.0.0.
    } else {
    // Fallback solution.
    }
  }
  ```

- For HarmonyOS device-specific APIs that are exclusive to versions prior to API version 26.0.0, that is, APIs marked as since M.S.F(N) (documented as "Since: M.S.F(N)" and located under the hms directory in the SDK physical package), use the apiAvailable API for compatibility check protection.
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  
  // For HarmonyOS-specific APIs, that is, APIs marked with since M.S.F(N).
  function getTestData(): void {
    // Pass the parameter without the version in parentheses.
    if (deviceInfo.apiAvailable('5.0.1')) {
    // Call the new API of version 5.0.1(13).
    } else {
    // Fallback solution.
    }
  }
  ```
- For OpenHarmony base APIs that are prior to API version 26.0.0, that is, APIs marked as since N (documented as "Since: N" and located under the openharmony directory in the SDK physical package), use the apiAvailable API for compatibility check protection.
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  
  // For OpenHarmony base public APIs, that is, APIs marked with since N
  function getTestData(): void {
    if (deviceInfo.apiAvailable(22)) {
    // Call the API of version 22.
    } else {
    // Fallback solution.
    }
  }
  ```

#### API Usage Restrictions

1. Version verification for the apiAvailable input parameter
  - OpenHarmony project
    The version number passed in is an integer, with 0 < X < 26.
    The version number is passed in the semantic versioning format *X.Y.Z*, where X ≥ 26, 0 ≤ Y ≤ 99, and 0 ≤ Z ≤ 99.
  - HarmonyOS project
    The version number passed in is an integer, with 0 < X < 26.
    The version number is passed in the semantic versioning format, where X > 0, 0 ≤ Y ≤ 99, and 0 ≤ Z ≤ 99. (If X < 26, check whether the HarmonyOS closed-source version supports the version number. Otherwise, a compilation error will be reported.)
2. Strictly follow the recommended way of calling this API and specify the version number directly as a literal in the API parameters. This allows incorrect version numbers to be detected and validated at compile time. If the version number is passed in through a variable or other means, the compiler will not be able to detect an incorrectly specified version number at compile time.
  Positive example
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  function getTestData(): void {
    if(deviceInfo.apiAvailable('6.1.1')) { // Use a literal version number. The version number will be verified during compilation.
      // Call APIs of version 6.1.1.
    }
  }
  ```
  Negative example:
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  function getTestData(): void {
    let format_error_version: string = '6.1.01'; // Passing a version number in an incorrect format as a parameter, and no compile-time warning is shown. Leading zeros are not allowed in version numbers; it should be changed to 6.1.1.
    if(deviceInfo.apiAvailable(format_error_version)) { // Returns false, indicating an incorrect format.
      // Call APIs of version 6.1.1.
    }
    let not_exist_version: string = '6.1.3'; // Passing a version number that does not exist as a parameter, and no compile-time warning is shown.
    if(deviceInfo.apiAvailable(not_exist_version)) { // Return a result based on the actual device version number during runtime, without checking whether the closed-source HarmonyOS version number exists.
      // Call APIs of version 6.1.3.
    }
  }
  ```
3. The alarm clearance function is supported only in if statements. Custom encapsulation is not supported. Version parameters cannot be passed by assigning values to variables. The standard version number (literal) must be passed.
  Negative example:
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  
  class BbClass {
    version: string = '27.0.0';
  }
  function getTestData(): void {
    // Alarm clearance does not support class assignment.
    const Bb: BbClass = new BbClass();
    if (deviceInfo.apiAvailable(Bb.version)) {
    // Call the new API of version 27.0.0.
    }
    // Alarm clearance does not support custom encapsulation.
    let result:boolean =  deviceInfo.apiAvailable('26.0.0');
    if(result) {
    // Call the new API of version 26.0.0.
    }
  }
  ```
4. The alarm clearance function can be used only in if statements. The if statement does not support ternary expressions or compound logical operators, such as '&&', '||' and '!'.
  Negative example:
  ```
  import { deviceInfo } from '@kit.BasicServicesKit';
  
  function getTestData(): void {
    // Alarm clearance does not support logical NOT.
    if(!deviceInfo.apiAvailable('26.0.0')) {
    // Call the new API of version 26.0.0.
    }
    // Alarm clearance does not support logical AND.
    if(deviceInfo.apiAvailable('26.0.0') && deviceInfo.softwareModel == 'ALN-AL00') {
    // Call the new API of version 26.0.0.
    }
    // Alarm clearance does not support logical OR.
    if(deviceInfo.apiAvailable('26.0.0') || deviceInfo.apiAvailable(24)) {
    // Call the new API of version 26.0.0.
    }
    // Alarm clearance does not support ternary expressions.
    if(deviceInfo.softwareModel == 'ALN-AL00' ? deviceInfo.apiAvailable('26.0.0') : deviceInfo.apiAvailable('27.0.0')) {
    // Call the corresponding new API.
    }
    // Alert clearance does not support compound logical operators.
    if(deviceInfo.apiAvailable('26.0.0') && deviceInfo.softwareModel == 'ALN-AL00' || deviceInfo.apiAvailable('26.0.0') && deviceInfo.softwareModel == 'ALN-AL00') {
    // Call the new API of version 26.0.0.
    }
  }
  ```

#### Important Notes

- For checking application capability compatibility, use developer-oriented APIs (such as apiAvailable).
- Among the various version numbers displayed on a HarmonyOS device (Settings > **Device name** > About), you only need to focus on the API version.
- Do not use consumer-oriented HarmonyOS version information (for example, the version numbers returned by fields like distributionOSVersion or displayVersion, which are the device ROM versions) for application capability compatibility checks. These are not strictly correlated with the API version numbers and cannot guarantee a one-to-one correspondence.
- Note that deviceInfo.sdkApiVersion should only be used for compatibility checks of OpenHarmony base APIs.

#### Example 1: HdsActionBar Component Adaptation

**Scenario**: The application operation bar (ActionBar) needs to be compatible with different system versions. In this scenario, tapping the center button in the action bar switches the icon and toggles the bar's expansion state.

The code calls **apiAvailable** to determine whether the device supports API version 6.0.0(20), corresponding to a value of **60000**, and implements compatibility handling accordingly. For 6.0.0(20) and later, it directly uses the **HdsActionBar** component from UIDesignKit, leveraging its built-in **startButtons** and **endButtons** configuration items to quickly build the action bar. For earlier versions, it employs a fallback solution using a combination of **Row** containers and basic **Button** components to conditionally render the expand/collapse states and implement icon switching logic via basic tap events, ensuring core interactive functionality remains usable.

```
import { HdsActionBar, ActionBarButton, ActionBarStyle } from '@kit.UIDesignKit';
import { deviceInfo } from '@kit.BasicServicesKit';

@Component
export struct ActionBarAdapter {
  @State isExpand: boolean = true;
  @State isPrimaryIconChanged: boolean = false;
  build() {
    Column() {
      if (deviceInfo.apiAvailable(20)) {
        // Call the component of the API version 6.0.0 (20).
        HdsActionBar({
          startButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.stopwatch_fill')
          })],
          endButtons: [new ActionBarButton({
            baseIcon: $r('sys.symbol.mic_fill')
          })],
          primaryButton: new ActionBarButton({
            baseIcon: $r('sys.symbol.plus'),
            altIcon: $r('sys.symbol.play_fill'),
            onClick: () => {
              this.isExpand = !this.isExpand;
              this.isPrimaryIconChanged = !this.isPrimaryIconChanged;
            }
          }),
          actionBarStyle: new ActionBarStyle({
            isPrimaryIconChanged: this.isPrimaryIconChanged
          }),
          isExpand: this.isExpand!!
        })
      } else {
        // Fallback plan.
        Row({ space: 25 }) {
          if (this.isExpand) {
            Button({ type: ButtonType.Circle }) {
              SymbolGlyph($r('sys.symbol.stopwatch_fill'))
                .fontSize(24)
                .fontColor([$r('sys.color.font_secondary')])
            }
            .aspectRatio(1)
            .height(45)
            .backgroundColor($r('sys.color.background_secondary'))
            .margin({ left: 10 })
          }
          Button({ type: ButtonType.Circle }) {
            SymbolGlyph(this.isExpand ? $r('sys.symbol.plus') : $r('sys.symbol.play_fill'))
              .fontSize(24)
              .fontColor([$r('sys.color.white')])
          }
          .aspectRatio(1)
          .height(55)
          .backgroundColor($r('sys.color.brand'))
          .onClick(() => {
            this.isExpand = !this.isExpand;
          })
          if (this.isExpand) {
            Button({ type: ButtonType.Circle }) {
              SymbolGlyph($r('sys.symbol.mic_fill'))
                .fontSize(24)
                .fontColor([$r('sys.color.font_secondary')])
            }
            .aspectRatio(1)
            .height(45)
            .backgroundColor($r('sys.color.background_secondary'))
            .margin({ right: 10 })
          }
        }
        .backgroundColor($r('sys.color.background_primary'))
        .borderRadius(30)
      }
    }
    .width('100%')
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center)
  }
}
```

#### Example 2: Scroll Component Zoom Function Adaptation

**Scenario**: In the development of image browsing applications—such as photo galleries or e-commerce product detail pages—it is typically necessary to implement zoom viewing functionality for images. The zooming feature of the **Scroll** component (such as setting the maximum/minimum zoom ratio and elastic zoom effect) requires a high system API level (API version 20 or later).

To prevent crashes on unsupported earlier versions while providing richer interactive experiences on later versions, you can dynamically enable these advanced features based on the device's API version.

This example creates a custom attribute modifier **MyModifier** and calls its **applyNormalAttribute** method to check the device's **sdkApiVersion**. The attributes related to zooming (**maxZoomScale**, **minZoomScale**, and **enableBouncesZoom**) are set for the **Scroll** container only if the device meets the requirement (API version ≥ 20). This provides a smooth image zooming experience for users on devices running a later version while maintaining basic image viewing for users on devices running an earlier version.

```
import { deviceInfo } from '@kit.BasicServicesKit';

class MyModifier implements AttributeModifier<ScrollAttribute> {
  applyNormalAttribute(instance: ScrollAttribute): void {
    // Determine the API version based on the device information.
    if (deviceInfo.apiAvailable(20)) {
      // To adapt to the zooming attribute of the scrollbar, you can set the minimum and maximum zoom scales.
      instance.maxZoomScale(1.2)
        .minZoomScale(0.5)
        .enableBouncesZoom(true)
    }
  }
}
@Component
export struct ScrollComponentAdapter {
  adaptModifier: MyModifier = new MyModifier();
  build() {
    Scroll() {
      // 'app.media.image1' is only an example. Replace it with your actual image.
      Image($r('app.media.startIcon'))
    }
    .scrollable(ScrollDirection.FREE)
    .width('100%')
    .attributeModifier(this.adaptModifier)
  }
}
```

#### Example 3: Marquee Effect Adaptation for the Text Component

**Scenario**: In applications that display news or real-time information, a text marquee effect is often required to present long text content (such as news headlines or important notices) within a limited space. The marquee functionality for the **Text** component requires API version 18 or later.

To ensure the application runs normally on systems with an earlier version while providing more dynamic visual effects on systems with a later version, you must enable this feature dynamically based on the device's API version.

This sample demonstrates how to conditionally enable the text marquee functionality through version checking. By using a custom attribute modifier, **MyModifier**, the sample checks the device's API version within its **applyNormalAttribute()** method. The **Text** component's overflow mode is set to **TextOverflow.MARQUEE** and the scrolling effect is activated (via **marqueeOptions**) only when the device version reaches version 18 or above. This approach delivers an engaging, scrolling text effect for users on high-version devices, while users on low-version devices see static text (which may be truncated or displayed with an ellipsis), thus ensuring basic information legibility and achieving a balance between functionality and compatibility.

```
import { deviceInfo } from "@kit.BasicServicesKit";

class MyModifier implements AttributeModifier<TextAttribute> {
  applyNormalAttribute(instance: TextAttribute): void {
    // Determine the API version based on the device information.
    if (deviceInfo.apiAvailable(18)) {
      // When the device version is 18 or later, set the text overflow mode of the Text component to marquee.
      instance.textOverflow({ overflow: TextOverflow.MARQUEE })
        .marqueeOptions({ start: true })
    }
  }
}
@Component
export struct TextComponentAdapter {
  private message: string = 'This a simple Code of Text Marquee';
  private adaptModifier: MyModifier = new MyModifier();
  build() {
    Text(this.message)
      .fontSize(24)
      .height(200)
      .width('100%')
      .attributeModifier(this.adaptModifier)
  }
}
```

#### Using @Available to Annotate the Minimum Applicable Version

In versions earlier than API version 22, developers can only manually write comments to mark the earliest applicable version of a method. In this mode, version constraints are not accurately transferred. To address this issue, the system provides **@Available** to help you manage and control version dependencies during API calls in a more standardized and efficient manner. However, the features provided by **@Available** are not only for eliminating compatibility warnings. Instead, **@Available** allows you to mark related APIs and then determine the behavior of the APIs to be marked based on your service requirements.

#### How to Use

**Parameters of @Available**

- minApiVersion indicates the earliest version in which an API can be introduced. It consists of the system type and version number.
- When used in an OpenHarmony project, the minApiVersion field cannot be set to HarmonyOS.
  For example, the following configuration is supported in a HarmonyOS project:
  @Available({minApiVersion: '22'}), @Available({minApiVersion: 'OpenHarmony 22'}), and @Available({minApiVersion: 'HarmonyOS 6.0.2'})
  The following configuration is supported in an OpenHarmony project:
  @Available({minApiVersion: '22'}), @Available({minApiVersion: 'OpenHarmony 22'})

**@Available lifecycle**

As a source code–level annotation, it is involved only in the compilation process.

**@Available usage restrictions**

- It can be used to annotate variable declarations, type declarations (struct, class, interface, typeAlias, and enum), function declarations, namespace declarations, annotation declarations, and members of struct, class, and interface.
- It cannot be used to annotate non-declarative elements.

#### Check Logic

The compiler performs the check based on the **compatibleSdkVersion** configured for the project. If the version is earlier than the version in which the annotated API is introduced, the compiler triggers a compatibility warning, indicating that the earlier version system may crash due to the calling of a non-existent API.

**Alarm Example**

```
The 'commonPrintUtil' API is available since SDK version 22. However, the current compatible SDK version is 5.0.3(15).
It is recommended to use apiAvailable to safeguard API compatibility.
```

#### Positive and Negative Examples

**Positive example of a HarmonyOS project:**

```
import { Available } from '@kit.BasicServicesKit';

// The API is available on OpenHarmony devices running API version 22 or later.
@Available({minApiVersion: 'OpenHarmony 22'}) class testClassA {}
@Available({minApiVersion: '22'}) // The API is available on OpenHarmony devices running API version 22 or later.
class testClassB {}
@Available({minApiVersion: 'HarmonyOS 6.0.2'}) // The API is available on HarmonyOS devices running version 6.0.2 (22) or later.
class testClassC {}
```

**Positive example of semantic versioning:**

```
import { Available } from '@kit.BasicServicesKit';

@Available({minApiVersion: '26.0.0'}) // The API is available on HarmonyOS devices running API version 26.0.0 or later.
class testClassD {}
@Available({minApiVersion: '27.0.0'}) // The API is available on HarmonyOS devices running API version 27.0.0 or later.
class testClassE {}
```

**Negative example of a HarmonyOS project:**

```
import { Available } from '@kit.BasicServicesKit';

// The version number verification fails. The correct OpenHarmony version number is an integer ranging from 1 to 999.
// An error is reported during editing and compilation: The runtime OS for the current project is HarmonyOS. The OS version number 9999 is invalid. The OpenHarmony version must be an integer between 1 and 999, and when the OpenHarmony version is greater than or equal to 26, the version number format also supports the M.S.F format.
@Available({minApiVersion: '9999'})
class testClassA {}
// The version number verification fails. The correct format of the HarmonyOS version number is M.S.F, where M is an integer ranging from 1 to 99, and S and F are integers ranging from 0 to 99.
// An error is reported during editing and compilation: ...The HarmonyOS version must follow the M.S.F format, where M is an integer between 1 and 99, and S and F are integers between 0 and 99.
@Available({minApiVersion: 'HarmonyOS 6.0.2.0'})
class testClassB {}
// The system type verification fails. Currently, only HarmonyOS and OpenHarmony are supported in HarmonyOS projects.
// An error is reported during editing and compilation: The runtime OS for the current project is HarmonyOS. @Available is not supported on the OS: OpenHarmonyNew.
@Available({minApiVersion: "OpenHarmonyNew 22"})
class testClassC {}
```

**Positive example of an OpenHarmony project:**

```
import { Available } from '@kit.BasicServicesKit';

@Available({minApiVersion: 'OpenHarmony 22'}) // The API is available on OpenHarmony devices running API version 22 or later.
class testClassA {}
@Available({minApiVersion: '22'}) // The API is available on OpenHarmony devices running API version 22 or later.
class testClassB {}
```

**Negative example of an OpenHarmony project:**

```
import { Available } from '@kit.BasicServicesKit';

// The version number verification fails. The correct OpenHarmony version number is an integer ranging from 1 to 999.
// An error is reported during editing and compilation: The runtime OS for the current project is HarmonyOS. The OS version number 9999 is invalid. The OpenHarmony version must be an integer between 1 and 999, and when the OpenHarmony version is greater than or equal to 26, the version number format also supports the M.S.F format.
@Available({minApiVersion: '9999'})
class testClassA {}
// The OSName verification fails. The system type parameter of @Available in the OpenHarmony project supports only OpenHarmony.
// An error is reported during editing and compilation: The runtime OS for the current project is OpenHarmony. @Available is not supported on the OS: HarmonyOS.
@Available({minApiVersion: 'HarmonyOS 6.0.2'})
class testClassB {}
// The system type verification fails. The system type parameter of @Available in the OpenHarmony project supports only OpenHarmony.
// An error is reported during editing and compilation: The runtime OS for the current project is OpenHarmony. @Available is not supported on the OS: OpenHarmonyNew.
@Available({minApiVersion: "OpenHarmonyNew 22"})
class testClassC {}
```

#### Example Scenario

When using APIs provided by other developers, you can check the **@Available** annotation of the APIs to determine whether the APIs can run on the earliest system version supported by your application.

If you provide APIs with version constraints for other developers (for example, through a HAR), you should also use the **@Available** annotation on the provided APIs to indicate the earliest system version in which the APIs are introduced.

**Scenario**

When you add a public API for calling system capabilities during version iteration, you need to use the **@Available** annotation to mark the earliest available version for the API. If the version of the running environment of the API caller is earlier than the earliest version specified in the annotation, a compatibility warning will be triggered during compilation and editing, prompting you to pay attention to version adaptation issues. For such compatibility warnings, the caller can use several methods to clear the warning.

**Provider example**

```
import { Available } from '@kit.BasicServicesKit';

@Available({minApiVersion: '22'})
export function commonPrintUtil(): void {
  // Call the new API of version 6.0.2 (22).
}
```

**Caller example**

```
import { Available, deviceInfo } from '@kit.BasicServicesKit';
// commonPrintUtil requires importing the API definition file from the provider.
import { commonPrintUtil} from '../../util';

// Not recommended: If the value of compatibleSdkVersion in the build-profile.json5 file in the root directory of the HarmonyOS project is earlier than 22, for example, 5.0.3(15),
// then directly calling the developer-defined custom function without any version check will cause the compiler to issue a warning at the call site, indicating that this method may fail on lower-version devices.

function businessFuncA(): void {
  commonPrintUtil(); // Warning: The 'commonPrintUtil' API is available since SDK version 22. However, the current compatible SDK version is 5.0.3(15).
}
// Suggestion 1: Use deviceInfo.sdkApiVersion to obtain the API version of system software for check, which can prevent exceptions on devices of earlier versions and eliminate compilation warnings.
function businessFuncB(): void {
  if (deviceInfo.sdkApiVersion >= 22) {
    commonPrintUtil();
  } else {
    // Perform processing based on the service.
  }
}
// Suggestion 2: On the parent function (or class) where the developer-defined custom function is called, mark the @Available annotation with the starting version information. When the newly marked version number is not lower than the minimum available version of the developer-defined custom function, the compilation warning will be eliminated.
@Available({minApiVersion: '22'})
function businessFuncC(): void {
  commonPrintUtil();
}
```

**Example of semantic versioning**

**Provider: Mark the APIs added in 26.0.0.**

```
import { Available } from '@kit.BasicServicesKit';

@Available({minApiVersion: '26.0.0'})
export function newFeature26(): void {
  // Implementation of the API added in 26.0.0.
}
```

**Caller: Use the apiAvailable compatibility check.**

```
import { deviceInfo } from '@kit.BasicServicesKit';
// newFeature26 requires importing the API definition file from the provider.
import { newFeature26 } from '../../util';

function caller() {
  if (deviceInfo.apiAvailable('26.0.0')) {
    newFeature26();
  } else {
    // Fallback solution.
  }
}
```
