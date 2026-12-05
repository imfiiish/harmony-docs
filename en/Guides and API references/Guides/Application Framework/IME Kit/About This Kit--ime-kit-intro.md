---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ime-kit-intro
fileName: ime-kit-intro
lang: en
section: "Guides and API references > Guides > Application Framework > IME Kit"
updated: "2026-12-02 11:49:42"
---
# About This Kit

IME Kit is responsible for establishing a communication channel between the application in which the text input box is located and the input method application, to ensure that the two work together to provide text input, and also enables system applications to manage the input method application.

#### When to Use

IME Kit provides two types of APIs: input method framework APIs and input method service APIs. With these APIs, you can develop and manage an input method and implement a custom text input box.

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/FuKtK2xyTZiwDK0q85nwJw/en-us_image_0000002800269668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EDC76DF941DD24BA489970D15300168135F16AC3A3263F67FD1AE33A181B0F8)

#### Features

- Input method:
  Comes with three types of panels: fixed, floating, and status bar. One input method can be deployed across different device types, such as smartphones and tablets.
- Custom text input box:
  Can be bound to an input method and implement operations such as typing, deleting, selecting text and moving the cursor.

#### Available Capabilities

- The APIs related to the input method service are provided for input methods. You can use these APIs to create a soft keyboard window, insert or delete characters, select text, and listen for physical keyboard key events.
- The APIs related to the input method framework are provided for custom text input boxes. You can use these APIs to bind the text input box with an input method and implement operations such as typing, deleting, selecting text and moving the cursor.
- APIs are also provided for system applications to manage input methods. For example, they can be used to display or hide the soft keyboard, switch between input methods, and obtain the list of input methods.

#### Relationship with Other Kits

ArkUI: With respect to soft keyboards and custom text input boxes, IME Kit can use some components, events, animations, and state management capabilities provided by ArkUI, for example, the **<Text>** and **<Button>** components and the **onClick** event.

#### Constraints

For the system API for switching between input method applications, the system permission is required. Some APIs can be called only by the current input method application.

#### Emulator Support

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).

#### API Reference

- [inputMethodEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine)
- [inputMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod)
- [InputMethodExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-extension-ability)
- [InputMethodExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-extension-context)
- [inputMethodList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodlist)
- [InputMethodSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-subtype)
- [inputMethod.Panel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-panel)
