---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-component-overview
fileName: web-component-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb"
updated: "2026-12-02 11:49:42"
---
# About This Kit

#### When to Use

ArkWeb provides **Web** components to display web page content in apps. You can use the components in the following scenarios:

- Web page integration: Apps can use **Web** components to embed web page content to reduce development costs and improve development and O&M efficiency.
- Web browsing: Browser apps can use **Web** components to open third-party web pages, browse web pages in traceless mode, and set advertisement blocking.
- Applet: Host applications of applets can use **Web** components to render the pages of the applets, implement same-layer rendering, and take over video playback.

#### Available Capabilities

The **Web** component provides various capabilities for you to control web pages, including:

- Web page loading: declarative loading and off-screen loading of web pages.
- Lifecycle management: component lifecycle status change and web page loading status change notification.
- Common attributes and events: [User-Agent development guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-default-useragent), [cookie and data storage management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-cookie-and-data-storage-mgmt), fonts and [Web dark mode adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-set-dark-mode), permission management, and more.
- Interaction with the application UI: The custom text selection menu, context menu, and file upload page can interact with the application UI.
- Apps interact with web pages through JavaScriptProxy.
- Security and privacy: traceless browsing mode, advertisement blocking, and Secure Shield mode.
- Maintenance and debugging capability: [DevTools](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-debugging-with-devtools) for debugging, crashpad for collecting crash information of the Web component, and troubleshooting white screen issues on web pages.
- Other advanced capabilities: same-layer rendering with system components, network and media playback takeovers, [Adding Password Vault for Web Pages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkweb-access-password-safe)and custom input method for **Web** component text boxes.

#### Required Permissions

To access online web pages through the **Web** component, you must add the network permission ohos.permission.INTERNET. For details about how to request the permission, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

```
"requestPermissions":[
  {
    "name" : "ohos.permission.INTERNET"
  }
],
```

#### Constraints

- You can query the W3C standard support status on relevant websites based on the ArkWeb kernel version. For example: [https://developer.mozilla.org/en-US/](https://developer.mozilla.org/en-US/) and [https://webassembly.org/features/](https://webassembly.org/features/).
- ArkWeb kernel version: ArkWeb is developed based on the Google Chromium kernel. The following table lists the mapping between the system version and the Chromium version.
  | System Version | Chromium Version |
  | --- | --- |
  | HarmonyOS 4.0 and earlier | M99 |
  | HarmonyOS 4.1-5.1 | M114 |
  | HarmonyOS 6.0 | M132 (default, recommended; see [M114->M132 Migration Guide](https://gitcode.com/openharmony-tpc/chromium_src/blob/master/web/ReleaseNote/ArkWeb_114_132.md)) M114 (optional; if your app needs to switch to this kernel, see [M114 Kernel Adaptation Guide on HarmonyOS 6.0](https://gitcode.com/openharmony-tpc/chromium_src/blob/master/web/ReleaseNote/CompatibleWithLegacyWebEngine_6.0.md)) |
  | HarmonyOS 6.1 | M132 |
  | HarmonyOS 7.0 | M144 (default, recommended; see [M132->M144 Migration Guide](https://gitcode.com/openharmony-tpc/chromium_src/blob/master/web/ReleaseNote/ArkWeb_132_144.md)) M132 (optional; if your app needs to switch to this kernel, see [M132 Kernel Adaptation Guide on HarmonyOS 7.0](https://gitcode.com/openharmony-tpc/chromium_src/blob/master/web/ReleaseNote/CompatibleWithLegacyWebEngine_7.0.md)) |
