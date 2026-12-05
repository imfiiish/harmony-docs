---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction
fileName: scenario-fusion-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit"
updated: "2026-12-02 11:48:10"
---
# About This Kit

Scenario Fusion Kit leverages components of the ArkUI framework, offering scenario-specific components that seamlessly integrate across subsystems. This streamlines developer adoption and fosters a unified user experience within the HarmonyOS ecosystem. ArkUI empowers your app with smart input suggestions and one-tap complex form filling, all with just a single line of core code. Scenario Fusion Kit helps you with system development for your app or atomic service to further enrich the HarmonyOS ecosystem and actually implement services.

#### Business Value

- Higher development efficiency
  Using the service, you can build scenario-specific components across multiple subsystems, which you only need to import once. This unlocks efficient, easier development of frequently used scenarios for your app or atomic service.
- User experience streamlined based on standard component tap behavior
  Button components provided by the kit can collaborate with other services such as Account Kit and system settings to provide unified user experience upon component taps.
- Scenario-specific input suggestions for realizing one-tap filling of complex forms
  SmartFill helps users easily fill out forms. This function can be launched using just a single line of code after you integrate ArkUI input components.

#### Constraints

#### Supported Countries and Regions

| Scenario | Supported Country/Region |
| --- | --- |
| Scenario-specific buttons | Chinese mainland |
| Scenario-specific input component | Chinese mainland |
| Scenario-specific APIs | For details, please refer to [Supported Countries/Regions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-appendix-support-regions). |
| File path conversion API | Chinese mainland |
| SmartFill | Chinese mainland |

#### Supported Devices

| Scenario | Supported Device |
| --- | --- |
| Mobile number quick verification button | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, TVs are supported from API version 5.1.0(18), and cars are supported from API version 26.0.1. |
| Avatar selection button | Phones, tablets, and PCs/2-in-1 devices |
| App launch button | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, TVs are supported from API version 5.1.0(18), and cars are supported from API version 26.0.1. |
| Shipping address selection button | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, TVs are supported from API version 26.0.0. |
| Invoice title selection button | Phones, tablets, and PCs/2-in-1 devices |
| Map location selection button | Phones, tablets, and (since 5.0.1(13)) PCs/2-in-1 devices |
| Permission settings button | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, TVs are supported from API version 5.1.0(18), and cars are supported from API version 26.0.1. |
| Mobile number and risk level retrieval button | Phones, tablets, PCs/2-in-1 devices, and TVs are supported. In addition, cars are supported from API version 26.0.1. |
| Service updates authorization code button | Phones, tablets, and (since 6.1.0(23)) PCs/2-in-1 devices |
| Atomic service sharing button | Phones, tablets, and (since 6.1.0(23)) PCs/2-in-1 devices |
| Feedback button | Phones, tablets, and (since 6.1.0(23)) PCs/2-in-1 devices |
| Province/City/District selector input component | Phones, tablets, and PCs/2-in-1 devices |
| Obtaining system information attributes by API calls | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, wearables and TVs are supported from API version 5.1.0(18), and cars are supported from API version 26.0.1. |
| Obtaining system information attributes by API calls in asynchronous mode | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, wearables and TVs are supported from API version 5.1.0(18), and cars are supported from API version 26.0.1. |
| Obtaining system setting attributes by API calls | Phones, tablets, and PCs/2-in-1 devices are supported. In addition, wearables and TVs are supported from API version 5.1.0(18), and cars are supported from API version 26.0.1. |
| Displaying the follow component by API calls | Phones and tablets |
| File path conversion API | Phones and tablets are supported. In addition, TVs are supported from API version 26.0.0, and cars are supported from API version 26.0.1. |
| SmartFill | Phones, tablets, and (since 5.1.0(18)) PCs/2-in-1 devices |

#### Emulator Support

- This kit supports Emulator-based development. However, there are [some differences compared to real devices](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).
- Specifically, there are some differences in feature support between real devices and the Emulator.

The following table lists the device types supported by the Emulator running on Windows (x86).

| Scenario | Phone | Tablet | 2-in-1 Device | Wearable | TV |
| --- | --- | --- | --- | --- | --- |
| Mobile number quick verification button | No | No | No | No | No |
| Avatar selection button | No | No | No | No | No |
| App launch button | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | No | Yes (5.1.1(19)+) |
| Shipping address selection button | No | No | No | No | No |
| Invoice title selection button | No | No | No | No | No |
| Map location selection button | No | No | No | No | No |
| Permission settings button | Yes (5.0.2(14)+) | Yes (5.0.2(14)+) | Yes (5.0.5(17)+) | No | Yes (5.1.1(19)+) |
| Mobile number and risk level retrieval button | No | No | No | No | No |
| Service updates authorization code button | No | No | No | No | No |
| Atomic service sharing button | No | No | No | No | No |
| Feedback button | No | No | No | No | No |
| Obtaining system information attributes by API calls | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | Yes (6.1.0(23)+) | Yes (5.1.1(19)+) |
| Obtaining system information attributes by API calls in asynchronous mode | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | Yes (6.1.0(23)+) | Yes (5.1.1(19)+) |
| Obtaining system setting attributes by API calls | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | Yes (6.1.0(23)+) | Yes (5.1.1(19)+) |
| Displaying the follow component by API calls | No | No | No | No | No |
| Province/City/District selector input component | No | No | No | No | No |
| SmartFill | No | No | No | No | No |
| File path conversion API | Yes (5.0.2(14)+) | Yes (5.0.2(14)+) | No | No | No |

The following table lists the device types supported by the Emulator running on macOS (ARM).

| Scenario | Phone | Tablet | 2-in-1 Device | Wearable | TV |
| --- | --- | --- | --- | --- | --- |
| Mobile number quick verification button | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | No | Yes (5.1.1(19)+) |
| Avatar selection button | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | No | No |
| App launch button | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | No | Yes (5.1.1(19)+) |
| Shipping address selection button | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | No | No |
| Invoice title selection button | No | No | No | No | No |
| Map location selection button | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | No | No |
| Permission settings button | Yes (5.0.2(14)+) | Yes (5.0.2(14)+) | Yes (5.0.5(17)+) | No | Yes (5.1.1(19)+) |
| Mobile number and risk level retrieval button | Yes (6.0.2(22)+) | Yes (6.0.2(22)+) | Yes (6.0.2(22)+) | No | Yes (6.1.1(24)+) |
| Service updates authorization code button | No | No | No | No | No |
| Atomic service sharing button | No | No | No | No | No |
| Feedback button | No | No | No | No | No |
| Obtaining system information attributes by API calls | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | Yes (6.1.0(23)+) | Yes (5.1.1(19)+) |
| Obtaining system information attributes by API calls in asynchronous mode | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | Yes (6.1.0(23)+) | Yes (5.1.1(19)+) |
| Obtaining system setting attributes by API calls | Yes (5.0.1(13)+) | Yes (5.0.1(13)+) | Yes (5.0.5(17)+) | Yes (6.1.0(23)+) | Yes (5.1.1(19)+) |
| Displaying the follow component by API calls | No | No | No | No | No |
| Province/City/District selector input component | No | No | No | No | No |
| SmartFill | No | No | No | No | No |
| File path conversion API | Yes (5.0.2(14)+) | Yes (5.0.2(14)+) | No | No | No |
