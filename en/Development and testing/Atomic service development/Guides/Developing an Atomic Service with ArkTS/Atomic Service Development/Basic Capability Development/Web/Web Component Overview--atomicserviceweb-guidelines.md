---
title: "Web Component Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomicserviceweb-guidelines
fileName: atomicserviceweb-guidelines
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Web"
updated: "2026-11-19 02:50:17"
---
# Web Component Overview

Except for atomic services outside China, atomic services in other scenarios can only use the **AtomicServiceEnhancedWeb** component. Use the **AtomicServiceEnhancedWeb** component instead within atomic services to avoid release failures.

#### AtomicServiceEnhancedWeb

**AtomicServiceEnhancedWeb** is an enhanced version of **AtomicServiceWeb**, providing you with capabilities such as web page loading, page interaction, and more advanced H5 open features. This ensures a more seamless experience for you in H5 hybrid ArkTS development scenarios. You are advised to use the **AtomicServiceEnhancedWeb** component.

- In an atomic service, you can use the **AtomicServiceEnhancedWeb** component to display web pages, and you need to [configure business domain names](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-business-domain). **AtomicServiceEnhancedWeb** can run without being injected into ASCF.
  For details, see [AtomicServiceEnhancedWeb development guide](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-atomicserviceenhancedweb) and [Configuring Business Domain Names](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-business-domain).
- If a web page in HTML format needs to call atomic service APIs, it can integrate the atomic service JS SDK.
  For details, see [AtomicServiceEnhancedWeb JS SDK](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/components-atomicserviceenhancedweb).

#### AtomicServiceWeb (Not Recommended)

The **AtomicServiceWeb** component is used to display a web page in an atomic service, assisting you in developing features such as web page loading and page interaction.

Though not evolving, the **AtomicServiceWeb** component can still be used by existing atomic services. To use more advanced H5 open capabilities or obtain better web experience, upgrade to the **AtomicServiceEnhancedWeb** component. **AtomicServiceEnhancedWeb** is fully compatible with **AtomicServiceWeb**. You can import the **AtomicServiceEnhancedWeb** project without needing to modify any code in the original **AtomicServiceWeb** APIs.

#### Changing ArkWeb to AtomicServiceEnhancedWeb

For existing atomic services that use the **Web** component, you can upgrade them to the **AtomicServiceEnhancedWeb** component by referring to [Upgrading ArkWeb to AtomicServiceEnhancedWeb](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/web-upgraded-to-atomicserviceweb).
