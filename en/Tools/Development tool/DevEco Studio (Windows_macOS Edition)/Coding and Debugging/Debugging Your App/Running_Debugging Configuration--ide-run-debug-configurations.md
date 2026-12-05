---
title: "Running/Debugging Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-debug-configurations
fileName: ide-run-debug-configurations
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:50:47"
---
# Running/Debugging Configuration

#### Configuring App Debugging

Whether an app supports debugging is determined based on the **debug** field in the **app.json5** file and the **debuggable** field in the **build-profile.json5** file. The **app.json5** file takes precedence over the **build-profile.json5** file.

1. Configure the debug field in the app.json5 file.
  - true: The app supports debugging.
  - false: The app does not support debugging.
2. If the debug field is not set, the debuggable field in the build-profile.json5 file takes effect.
  - true: The app supports debugging. If the build mode is not release, the default value of debuggable is true, indicating that the app supports debugging.
  - false: The app does not support debugging. If the build mode is release, the default value of debuggable is false, indicating that debugging is not supported.

#### Setting the Debug Type

Choose **Run** > **Edit Configurations** > **Debugger**. On the left pane, choose **Application** > target module. On the right pane, set **Debug type**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/OcBVp2PsSGKF2TfjNXxrtg/en-us_image_0000002821823331.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE77F02EBD0D7930BE0B40B051601CF60F260FDF4FBEA2BD753553B570CEA562)

By default, the project debug type is

Detect Automatically

. The table below describes the debug types.

| Debug Type | Code Type |
| --- | --- |
| **Detect Automatically** | ArkTS/JS. The debugger is selected based on the programming languages involved in the project module and its dependent modules. |
| **ArkTS/JS** | ArkTSJS |
| **Native** | C/C++ |
| **Dual (ArkTS/JS + Native)** | ArkTS/JS and C/C++ for C/C++ projects |

#### Setting the HAP Installation Mode

You can use either of the following modes as required:

- Mode 1: Uninstall the app/atomic service and then reinstall it. This will clear all cached app/atomic service data on the device.
  Since DevEco Studio 4.1 Canary2, the app/atomic service package is not pushed for installation if the code does not change. That is, only the changed modules and the modules that rely on the changed modules are pushed and installed on the device. For example, the entry module relies on the HSP module. If the code of the HSP module changes, the HSP and entry modules will be pushed and installed during debugging.
- Mode 2: Install the app/atomic service in overwrite mode, which does not uninstall the existing app/atomic service. In this mode, the cached data of the app/atomic service will be retained.

To set the HAP installation mode:

Choose **Run** > **Edit Configurations**, and select or deselect **Keep Application Data** under **Installation Options**. Selecting **Keep Application Data** will install the app/atomic service in overwrite mode, which retains the app/atomic service cached data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/YmogDJtmTDaxVHK4-yFPTQ/en-us_image_0000002821823321.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D22F87367EED1126493EA9DB6670299B6D751B3FD7EF7057D6F9AC5D5D106048)

#### Setting Debugging Parameters

If you do not set debugging parameters, the app/atomic service will be installed and run based on the default configuration. You can set the parameters under **Installation Options** and **Launch Options** to match your case.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/C8rpXF8LQ-WvwnwQCPs6jA/en-us_image_0000002793023372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E63F18BF224CAABCE728EBC59086279C6BD00E380E875F8D0A3D9130EA30B0A)

- Installation Options
  - DebugLine Support: Select Enable DebugLine to enable the system components in the build products to include the debugline attribute, with which you can navigate through source code in ArkUI Inspector.
  - Install Flags: You can enter parameters of the bm install command. For details, see install. For example, you can enter -w 360 to set the timeout to 360 seconds.
- Launch Options
  - Launch: Select the ability to start after the app is installed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/v0NdG2mmTgWxXunNfpSQoQ/en-us_image_0000002821823319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=30DA47AF8B53DE504207CCD7E00BA46BA48F596CE740309538EC2AD4C6266E1A)
    - Nothing: does not start any ability.
    - Default Ability: starts the default EntryAbility. The default EntryAbility varies with the development model you use.
      - Stage model: The default EntryAbility is the first ability under skills in the module.json5 file. If no ability is configured under skills, it is the ability specified by mainElement (the ability must be configured in the abilities array). If mainElement is not specified, the default EntryAbility is the first ability in the abilities array.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/DiWnmjg4QpOBXCyb63ecMQ/en-us_image_0000002792863410.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F33A2C6CF140FC926CEE119E6D530D795D899BAABE20CFB979854414FD76AF6E)
      - FA model: The default EntryAbility is the first ability under skills in the config.json file. If no ability is configured under skills, it is the ability specified by mainAbility (the ability must be configured in the abilities array). If mainAbility is not specified, the default EntryAbility is the first ability in the abilities array.
    - Specified Ability: starts a UIAbility or an ExtensionAbility in the project.
      You can add a UIAbility or an ExtensionAbility to the project. For details, see [UIAbility Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability) or [ExtensionAbility Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview).
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/Prec-kEzQAys2royqfpVCQ/en-us_image_0000002821743317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEFCAB27467E1507A5C8BA86838B7AFFEFAE3B46ED4EDA6CD3F962E8638F6522)
  - Launch Flags: You can enter parameters of the aa start command. For details, see start.

#### Setting Environment Variables

By configuring environment variables under **Environment Variables**, you can configure and manage the app development environment, as well as control the app behavior.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/KrzyozvMQ3aPcPXZAumCvw/en-us_image_0000002793023376.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2221CFA37B3C59EC5354B36293E7B8AC4F9A18A4AB0F4B4518AFAD33D8794BAF)

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/-85CZ8VKSaaYKgjlFjA_OA/en-us_image_0000002792863414.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F82E1BB2C8E05C7E59B8F4314B4C4BB3E3E28C95E3454D4D4AE95AEB1A45DA3D) to add a configuration item. The following configuration items are supported:

- ASAN_OPTIONS: defines behavior of ASan at runtime. You can set the detection level, output format, detail level of memory error reports, and other options. For details, see Configuring Parameters. If log_exe_name and abort_on_error are not configured, DevEco Studio will automatically fill them in. ASAN_OPTIONS applies at the app level and is only effective when configured in entry and feature modules; it does not take effect in HAR or HSP modules.

After the environment variables are configured, **Keep Application Data** does not take effect.

Select the set environment variables, and then click **Apply** for them to take effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/7o2XN8B_TRO1U51Of1VuGw/en-us_image_0000002821743319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=13F684B80D13B20F9162E05349DD45CF021AC676F177E27B914A6F23248BF09B)

#### Automatically Mapping the WebView Debugging Link.

If your app contains a **WebView** component page to be debugged, use DevTools of the browser. For details, see [Debugging Frontend Pages by Using DevTools](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-debugging-with-devtools). Debugging the **WebView** component requires complex command line operations such as port forwarding. You can select **Auto WebView Debug** in DevEco Studio, which automatically listens for the **WebView** process that can be debugged and completes port forwarding within two minutes after the app is started.

This feature is supported since DevEco Studio 5.0.5 Release.

To enable the feature:

Choose **Run** > **Edit Configurations**. On the **General** tab page, select **Auto WebView Debug**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/BQ2iTPH-T2KmU-q_3g6RFw/en-us_image_0000002821823309.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C2A6AE6C58850875175B7EBC7CCC195E8772E8F5F79D21092879A2AA31C9EEA)

After this feature is enabled, when a **WebView** component process that can be debugged is detected on the device, the port that is successfully forwarded is displayed on the **Run** panel. You can connect to the port for debugging using DevTools of the browser.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/2qPjkwMtQZeM2NHvAZSSCw/en-us_image_0000002821743327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=369189AE78DE15CCEB61AA96731B03C93F0573CE42D0DDFB66DE4F21B80B49EC)

#### Debugging Multiple Modules

#### Installing Multiple Modules

If a device in a project has multiple modules (for example, a device has **entry** and **feature** modules) and the modules are invoked by each other, you need to install the HAPs of the modules on the device in the debugging phase. In this case, you need to specify the modules on the **Deploy Multi Hap/Hsp** tab page. When you start debugging, DevEco Studio will install the specified modules on the device.

To install multiple modules for debugging:

Choose **Run** > **Edit Configurations**. On the **Deploy Multi Hap/Hsp** tab page, select **Deploy Multi Hap/Hsp Packages** and specify the modules.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/IB9B5zzLRWihp54QWXbpdA/en-us_image_0000002792863398.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B7043251207DEDA75EE6E2B1C86FFC2472548CBD4A5169BF8F3D16D84930797)

#### Installing Dependencies Automatically

If an entry module, a feature module, or an HSP module in a project directly depends on other HAR or HSP modules (for example, an entry module depends on an HSP module) and indirectly depends on other modules (for example, an entry module depends on a HAR module, which in turn depends on an HSP module), the packages of the module and all its dependent modules need to be installed on the device during debugging. In this case, you can enable Auto Dependencies so that all dependent modules are automatically installed on the device when debugging starts.

To deploy dependencies:

Choose **Run** > **Edit Configurations**. On the **General** tab page, select **Auto Dependencies**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/RcSGib5KTeaEJ7vlBOf_Lw/en-us_image_0000002821823329.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C73EB45252F4002529D4125337E11E83A4307EB10FB5770F223710C239E59EB4)

In the **Before launch** pane, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/XOe_wzqUQe-FJ1KoY_joTA/en-us_image_0000002792863416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=52060A753F1A4237ADA00058C44C03DAD8E5C0F8284D0B8415DA25E113BA248A) to add a task before the app is started.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/UyHzt6m6RymLEVyy1y2qfg/en-us_image_0000002793023380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FDAD402BF044F6E7A751AA273E68EBC8CE4CB412F137C906060F877AF273C73)

To remove a task, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/OWrrq2pKQVqlxKCWrBnqXg/en-us_image_0000002793023382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=9105040633F644DB7534C3A04EFD4EFDC8592B0E9CB9C19980490F0DB5AA991A).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/4PEqHl6LRmiU42WGJ-dmHA/en-us_image_0000002793023368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=652BE388FBFB6CB760C7F1227947B5F076570180417EB9B52E5BF1DE8E456A3D)

After selecting **Auto Dependencies**, you can also select **Deploy Multi Hap/Hsp Packages** to push all packages.

#### Running on Multiple Devices

DevEco Studio 6.0.2 Beta1 and later versions allow your app to run on multiple devices, including real devices and launched emulators.

1. In the device selection box, click Select Multiple Devices… to open the multi-device selection dialog.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/Z_ZXLlc7QPWc2AIgZ2az3Q/en-us_image_0000002792863402.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=73231A006D4E01BDC7A24DD17C96FC41CFA4BD64E763407A670734B0F8892E04)
2. Select the target devices where you want to run your app.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/zi5wqr3nQC6stXICg1Rcrw/en-us_image_0000002793023384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=83BF6E9A1A1D658495FB381AF7E00AE354528477484A36CE912012A07A0EDDB8)
3. The device bar will show Multiple Devices(*N*), indicating that N devices are selected. Click the Run button to launch and run the app on all selected devices at once.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/IbXOeVIdR2WWGIqxfllXiQ/en-us_image_0000002821823327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8156CFDC9ACAE4334A5ECE8806CE2ED4DE1E050CF2B94C1A908FEC3C917C15C8)
