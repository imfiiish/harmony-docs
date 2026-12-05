---
title: "ASCF Assistant (VS Code)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/ascf-assistant
fileName: ascf-assistant
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Obtaining ASCF Development Tools > ASCF Plugin"
updated: "2026-11-19 02:50:13"
---
# ASCF Assistant (VS Code)

To support developers who use Visual Studio Code (VS Code), the ASCF team has developed and maintains the VS Code plugin, [ASCF Assistant](https://marketplace.visualstudio.com/items?itemName=atomicservice.ascf-plugin-vscode). It provides one-click project creation, quick conversion, and debugging features to aid in atomic service development.

Before using the VS Code plugin, ensure that DevEco Studio is installed and the necessary environment variables are configured.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/uCUQDwPSTI2pzcFMPHwQ-w/en-us_image_0000002789035678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C17200C91246F96F38C1DF163A0D3FCF8CF5EDED8839B67E4540006ACB11B11)

#### Installation

In VS Code, click **Extensions**. Search for "ASCF Assistant" in the Marketplace and click **Install**. A successful installation is indicated by the appearance of the atomic service icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/t5EtifRdQB2IvkwE7AXAjg/en-us_image_0000002818315013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=595E1E26CFA0696332B0ED570979412F411306448975592429648AE4B312DFBC) in the sidebar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/WS0lHFDjStyNYQ-I1fse8g/en-us_image_0000002789035670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F4BAF207B13231B729E19D27F24BEB9F72E04EC3257C942F5F5666FAA9C9CDF)

Click the atomic service icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/GRObomcyQGqsWAYbKDadZg/en-us_image_0000002789195616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=B21576A79007EC293E45C46F7BB5873D7609C01D5597EFEE48E6007B57648A39) to start development with ASCF Assistant.

ASCF Assistant 1.0.7 introduces the Developer Home feature. You can click the atomic service icon ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/sI3fjC2nQ86Ud2Zq5vawYQ/en-us_image_0000002818195083.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A725A42754B8194895E96F9028EE40B236E4011659B910D0DCF525177B0DF2) to access the **Developer Home** page, facilitating your atomic service development. For details, please refer to [Developer Home](#developer-home).

#### Creating or Importing a Project

#### Creating a Project

1. Click the project creation button.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/kzPQqyIRSb2MtII6gxE-Vw/en-us_image_0000002789035680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=41B486C3AABA3178922800333B04D0C223C57FB1BE300B19B2D1E0C2AF0DD786)
2. On the displayed page, configure the project information as prompted to create a project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/kHzOhOFDTZ2j9DeF4Ku4fA/en-us_image_0000002818315015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4E9653ED93393B3CE16D80F3ADC94F423C99E98C8D3B2C8EB20083694FA17EC)
3. Click **Industry template** and select an industry template for hands-on development. Currently, templates for education, e-commerce, news, reading, and takeaway are available.
4. Complete the project configuration and click **Finish**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/GUE39m5zSzWV0qPO9J8hUQ/en-us_image_0000002789195618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADE99BB7A763C02C090680EB0F4AD60E9F48FD7CD211BB43BB42D2CEA4CA8724)
  | Project Information | Description |
  | --- | --- |
  | App ID | App ID. You can find the app ID of your atomic service by signing in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) and choosing **My Projects** > **Settings** > **Regular** > **App** > **APP ID**. |
  | Project Name | Name of the created project. |
  | Save Location | Path for saving the created project. Ensure that the selected folder is empty. |
  | Device Types | Device types on which the atomic service can run. Currently, the atomic service can run on phones and tablets. |
  You can query the app ID in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). However, the VS Code plugin does not support signature generation for atomic services. You need to configure the signature corresponding to the app ID in the **signingConfigs** field of the **build-profile.json5** file in the root directory of the new project. You can use the signature automatically generated by DevEco Studio or an existing signature.
  Example:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/z5AsFEqYSO64LkC-ggxnAw/en-us_image_0000002818195085.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=2765FB0FEE8C10C7F838E2CFDCFB52DA7B823E75E6440935624C4C0B982FAFB2)

#### Importing an ASCF Project

1. Click the button for opening the ASCF project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/rka00iYoRfSBQu_PMGOt1g/en-us_image_0000002789035682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=368A021811335F2E409832F6DAB756B838E98F90F96618A04CCF59D3B74ED21E)
2. Right-click on a historical record and choose **Open ASCF project**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/akFSZdQrRLWcr9pCEca8zg/en-us_image_0000002818315017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA4CF6C3CAB31B339CFEA3C91C8CFC082E7C45A339E96ED8C9E8EE7B9EDA13A5)

#### Converting a Mini Program Project to an ASCF Project

1. Open the new ASCF project and delete the **ascf/ascf_src** directory.
2. Click the conversion button and select a mini program project (such as WeChat or Alipay mini program).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/lF1TCeFrRdWHJvTl5N_Fqg/en-us_image_0000002789195622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0E2066F1DA7D202CDB8E2B7CEE11146E04CABC320B49DE3F67B39E2D30414AF)
  After a successful conversion, you can view the conversion information by clicking the **Open Report** button in the bottom-right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/FMNrfXRqTlaRUN9wYqptHw/en-us_image_0000002818195087.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B27ABCE773A80FF0A3E71CF2097FC4F30E42E8DDDEF5A396855CCFFE1A8F5F3)

#### How to Develop

During development, ASCF Assistant supports the following features to help you develop atomic services more conveniently and efficiently:

- One-click creation of pages and components
  By right-clicking in a directory file and selecting **New ASCF Page**, you can quickly generate the files required for a page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/gcCoYkmISZukGBXwegdyeA/en-us_image_0000002789035684.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=669B3BBBFACF6CD47E6D141B9BE504A7618821F69390709A2886EDC819702669)
- Intelligent API completion
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/ZJV0jgN-SKa5u3W91PK3Fw/en-us_image_0000002818315019.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB1D885FD4C953CF50040B46A994F3901573D930E892A9060D8980490E8EF610)
- Code highlighting and automatic completion of component properties
- One-click generation of atomic service icons
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/WlzicnMWSOOGwaDHQTlsDg/en-us_image_0000002789195624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=53C5CB32F6EC642CE9C2F7E85A258FB33F39D265DB2C0CF7666AB3CF51C7F97E)
  For details, please refer to [Atomic Service Icon Generation Tool](#atomic-service-icon-generation-tool).

#### Compiling an Atomic Service

You can click the run button at the bottom of VS Code to compile the atomic service. If a device is connected, the atomic service will automatically run on the selected device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/i0p_DhmDR6KI7Z8wVQc-QA/en-us_image_0000002818195089.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6EBFBF6DA427363EB3928B09FA9B028B209C3958F1353BDBB6DEA3AFFC72A88)

After the build starts, the ASCF Assistant run log panel will open automatically. You can click the gear button to view logs filtered by log level.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/YGirJzgdTOuPBBjM1O72Rg/en-us_image_0000002789035686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=041B278710BA1F9781EFB4D43ABDC6B2D44E68A750381E84331D23A3F4522939)

ASCF Assistant 1.0.8 and later versions support screen mirroring on devices running HarmonyOS 4 or earlier. Screen mirroring is automatically enabled upon atomic service startup.

1. macOS does not support screen mirroring.
2. To disable screen mirroring during runtime, go to Settings and deselect Ascf-plugin: Run And Start Screen Casting.

#### Function Buttons

In addition to the run buttons, ASCF Assistant also provides other commonly used function buttons.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/dWXNHYMXR0augA5ICdiqVg/en-us_image_0000002818315021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A01DCA5FB77D80A595E9B015E460EDA672DE9B7549EB531AE106745D14D0F42)

#### Selecting a Device

You can click the device selection button (marked by ① in the figure in [Function Buttons](#function-buttons); the button shows **No Devices** when no device is selected) to select the device connected to the computer. If the connected device changes, you need to reselect it. Debugging and running are supported on devices running HarmonyOS 4 or earlier and devices running HarmonyOS 5.0 or later. The device name and OS version are displayed in the device selection list. Select a suitable device for debugging and running.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/xRpSNuzPT8O2E0U5_NhbMw/en-us_image_0000002789195626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=72A46A633709E000B65F7D8F561B491F485A8B0390C8850FAFA6CD14A1E88DDD)

After the connected device is changed, you need to click the device selection button to change the device before running the atomic service.

#### Switching Between Build Environments

You can click the build environment button (marked as ② in the figure in [Function Buttons](#function-buttons)) to switch the build environment.

Both debug and release build environments are supported:

- In the debug environment, the debug build mode is used. Subpackages are disabled by default; source maps are generated; and debugging is supported.
- In the release environment, the release build mode is used to compress, obfuscate, and package code.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/Pbg58yc6S5yLa0uS5JCDsg/en-us_image_0000002818195091.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=A90D0E4742C34A5629234FF304E5934120093DCF969C4FAE1C4D2D3C24A0B4AA)

If a device running HarmonyOS 4 or earlier is selected, the following build artifacts are generated:

- When the build environment is set to debug and package splitting is disabled, the artifact is **entry\build\default\outputs\default\entry-default-signed.hap**.
- When the build environment is set to debug and package splitting is enabled, add the **ascf.config.json** file to the **ascf\ascf_src** directory and set the file content to **{ "disableSubpackages": false }**. The artifact is **ascf\build\name-default.zip**.
- When the build environment is set to release, the artifact is **build\outputs\default\name-default-signed.app**.

On devices running HarmonyOS 4 or earlier, you need to [download and install Quick App Loader](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-quickapp-loader-manual-installation) to debug and run the atomic service. You can run the preceding artifact on Quick App Loader using the **adb** command.

Through a server: Start the server in the preceding artifact directory, replace **${appid}** with the app ID of your atomic service, and replace **${app}** with the artifact name.

```
http-server -p 3000
adb reverse tcp:3000 tcp:3000
adb shell am start -a android.intent.action.VIEW -d hap://app/com.atomicservice.${appid} -p com.huawei.fastapp.dev --es pkgUrl http://127.0.0.1:3000/${app}
```

Through local package pushing: Replace **path/to/app** with the path of the preceding artifact, **${appid}** with the app ID of your atomic service, and **${app}** with the artifact name.

```
adb push path/to/app /data/local/tmp/
adb shell am start -a android.intent.action.VIEW -d hap://app/com.atomicservice.${appid} -p com.huawei.fastapp.dev --es pkgUrl file:///data/local/tmp/${app}
```

#### Enabling/Disabling Hot Reload

You can click the hot reload button (marked by ③ in the figure in [Function Buttons](#function-buttons)) to enable or disable hot reload. Clicking the run button initiates hot reload for compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/gDR3UhhJTgCasGA_6mIZPg/en-us_image_0000002789035688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAC5721EE07BAA03ADA79407FE3A20AE6EB578B7ACAA1131DD94885B5E650B71)

Currently, hot reload is not supported on devices running HarmonyOS 4 or earlier.

#### Enabling HiLog

You can click **Start Hilog** (marked as ④ in the figure in [Function Buttons](#function-buttons)) to view logs. You can filter log information by log level and search keyword. Features such as log export, word wrap, and clearing window logs are also available. After connecting a device to the computer, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/IKuHfHT6Th6W1xLDmiW23Q/en-us_image_0000002818315023.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=91A8A7F00E4940A7C69B3621C808EB662FFB0C48BF0563446D375D318AACEBA1) to enable HiLog.

After the device is connected to the computer and the ASCF atomic service is started, you can enable HiLog to view logs of the corresponding level.

The buttons in the HiLog window are described as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/hq6J9ZliQ--eERUnvJxlew/en-us_image_0000002789195630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5980B634B4425DB4EFC7940454F8EF0E360FED6F6AD17554A1C06F6B5F4FB40): starts the log process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/zs0lylZWSlul5pye3Pr7MA/en-us_image_0000002818195093.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=6516CA90FBB8410AA149ADF1A1367844A5AB4468E81BBF7DFA1BB6CDC86498A9): pauses log output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/AlFn4FRkQVylUfoqgDRZpw/en-us_image_0000002789035692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E3F68B492BC3F9D56126542F2F80AA08A5409BF0ACE7F2815F10DF8D054C8B): resumes log output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/f8ZbtHMKTKCSPP7wsxvwaw/en-us_image_0000002818315025.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A7B1C298272660A797C3A69B58AB4ABB2AC3118194D9A7DD31CA24017BA267C): saves logs to a file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/Ju1G0IBjQyKM90RzYKBkww/en-us_image_0000002789195632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC36583A523928824FCDBB209547C6D424A234E05C81DCC4F717E2A2AEB134EE): enables word wrap for logs. Otherwise, logs are displayed as raw lines.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/ttglso2LRdyZShhaIqOsFg/en-us_image_0000002818195095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB9E58D36EE59DBC03673E6B3072D63C5633949A25A0D8D5B9DB39DCD0B69413): exits the log process.

#### Filtering Logs by the Package Name of a Running Atomic Service

For devices running HarmonyOS 5.0 or later, the system queries the running atomic service process based on the bundle name of the project by default and displays the logs of the process. If no matching process is found, **Unlimited** is automatically selected. To view the startup logs, you need to enable log collection in the **Unlimited** mode and then run the atomic service.

For devices running HarmonyOS 4 or earlier, the system queries the running atomic service process by default and displays the logs of the process. If no matching process is found, **Unlimited** is automatically selected. To view the startup logs, you need to enable log collection in the **Unlimited** mode and then run the compatible atomic service.

#### Filtering Logs by Keyword

You can filter logs by keyword.

#### Filtering Logs by Log Level

You can filter and view logs by selecting a log level from the drop-down list.

#### Filtering Logs by Domain

You can view logs by domain. The default value is **0x006F**, indicating service logs output by atomic services. All logs are output when the value is empty. Multiple values can be entered. Use commas (,) to separate the values (for example, **0x006F,0x8BF2**).

#### Maximum Number of Cached Logs

The default maximum number of cached logs in the memory is 5,000. A larger value can be configured as needed.

- A large number of logs may affect performance. Therefore, do not set a large value.
- After the value modification, restart the log process for the modification to take effect.

#### Enabling Debugging

You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/HnmFTGdqSGOXOxmsD6Jt7w/en-us_image_0000002789035694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFC5B207618BF54A6BF4407C90A518F649CFCD9AB2985C0468B72221B4285748) to enable or disable debugging. Clicking the debug button starts debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/gwaMeuwvSB2DX2jW90nzzg/en-us_image_0000002818315027.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=399F9076840F8E2FF1E1A1AB8D42F835C6BD3A289F964166BEC335F8CE951B39)

For details, please refer to [Debugging with ASCF Assistant](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/debug-ascf-code#debugging-with-ascf-assistant).

#### Atomic Service Icon Generation Tool

The atomic service icon generation tool consists of two parts: the tool integrated in ASCF Assistant (on the IDE side) and the SDK.

**IDE tool**

Similar to [atomic service icon generation](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation) in DevEco Studio, you can also generate atomic service icons directly when developing with ASCF Assistant.

The atomic service icon generation tool is supported in ASCF Assistant 1.0.5 and later versions.

1. After installing ASCF Assistant and opening an ASCF project, right-click any folder in the project and choose **Image Asset** from the shortcut menu to open the atomic service icon generation tool, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/zp3PiIvcTEWM6gpeg7d91Q/en-us_image_0000002789195634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=41011C10F67AA2B91C5FC7FFB1261C1393CB18C57D49B34743182467A9FEC0A3)
2. Select an image by following the instructions on the opened page. For details about the image format, please refer to the [atomic service icon design specifications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/0GOKMUqXR2aqB3SHV3_0hA/en-us_image_0000002818195097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C588A678EE443993C2A50B7B5068B24AB4B0D14C251B47582A57F70F51D741F)
3. Select the color of the outer circle line and click the corresponding button to generate the atomic service icon.

**SDK**

To meet service providers' needs, ASCF provides an SDK version to help them integrate the atomic service icon generation capability.

1. Install the SDK in the frontend project.
  ```
  npm install @atomicservice/as-icon-generator
  ```
2. Use the SDK.
  ```
  import { AsIconGenerator } from '@atomicservice/as-icon-generator';
  // Note: srcImg can be either a URL or an image object.
  const img = new Image();
  img.src = 'src/assets/test.jpg';
  const asIconGenerator = new AsIconGenerator({ srcImg: img });
  // Obtain the color.
  const colors = await asIconGenerator.getColors();
  // Note: All available colors need to be displayed on the interface so that users can select a suitable color.
  asIconGenerator.setColor(colors[0]);
  // Generate an image. agc: true indicates that the icon used in AppGallery Connect is also generated.
  const result = await asIconGenerator.generate({ agc: true });
  // result.outputImage
  // result.agcImage
  ```

If a cross-origin error occurs during the request for the selected image, the server hosting the source image must be configured to support cross-origin access.

#### Developer Home

If no ASCF project is open, click the atomic service icon. Then you can create or import an ASCF project, or convert a mini program project into an ASCF project.

**Basic information of an atomic service**

The basic information module consists of the atomic service icon, **AppName**, **AppID**, signature configuration, and runtime version.

1. Atomic service icon
  The icon in the upper left corner of the **Developer Home** page is the icon of the current atomic service project. You can click the icon to open the [atomic service icon generation tool](#atomic-service-icon-generation-tool). Clicking anywhere outside the atomic service icon generation tool page or clicking the close button at the bottom of the tool page exits the tool.
2. Atomic service name
  **AppName** indicates the name of the current atomic service project. You can click **Edit** to change the atomic service name in the dialog that is displayed, and then click **Save**.
3. App ID
  **AppID** indicates the app ID of the current atomic service project.
4. Atomic service signature configuration
  It indicates whether a debug or release signature has been configured for the current atomic service project.
  It indicates whether a signature has been configured based on the **signingConfigs** field in the **build-profile.json5** file in the root directory of the atomic service project. Signature configurations defined in developer-customized targets are not supported.
  Click **Reference** to open the signature configuration reference document. Click **Configure** to open the **build-profile.json5** file. After you modify the **signingConfigs** field and save the file, the signature configuration status on the **Developer Home** page will be automatically updated.
5. Runtime version
  It displays the runtime version of the current project.

**Shortcut operations**

1. Permission configuration
  Click **Permission Configuration** to open the permission configuration dialog.
  The application reason and invoking time in the permission modification and application dialog are not mandatory. For details, please refer to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).
  Select the required permissions in the list of permissions that have not been obtained, and click **Apply**. In the dialog that is displayed, enter the application reason and invoking time, and click **Save** to add the permission application configuration.
  Select a permission from the list of obtained permissions and click **Modify**. In the dialog that is displayed, modify the application reason and invoking time, and click **Save** to modify the permission application configuration.
  After selecting a permission, click **Delete** to delete unnecessary permission configuration information.
2. Package size analysis
  Before using the package size analysis feature, ensure that the project can be compiled properly.
  Click the package size analysis button to start analyzing the package of the current project from multiple dimensions.
  Click **Disable service** to exit the package size analysis feature.

**Basic configuration**

1. Atomic service domain name management
  Clicking **Edit Domain Name** opens [Configuring Server Domain Names](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/agc-help-harmonyos-server-domain) on HUAWEI Developers in the browser, where you can view the configuration guide.
2. Development capabilities
  Clicking the configuration button opens [Enabling Huawei Open Capabilities for Your HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506#section1817619495251) on HUAWEI Developers in the browser, where you can view the configuration guide.

**Resource center**

Click **Developer Documentation**, **API Documentation**, **Service Provider Development Documentation**, **Harmony Assistant**, or **ASCF Community** to access the corresponding guide on HUAWEI Developers in a browser.

#### Running Commands via the Top Search Box

You can run ASCF commands by entering them in the search box, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/hYAJiNTGT8-gfYv7Y3b8qQ/en-us_image_0000002789035696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=172021ED01001374D3E06D7A3C9680BDB3E72A7748BC194B113C10727B45D91F)

#### Built-in Commands of the ASCF Assistant Plugin

| ID | Title | Description |
| --- | --- | --- |
| ascf-plugin.addProject | Create ASCF Project | Creates an ASCF project. |
| ascf-plugin.ascfBuild | Build ASCF | Builds the ASCF project. |
| ascf-plugin.ascfBuild.clean | Clean | Cleans the build output. |
| ascf-plugin.ascfBuild.install | Install dependencies | Installs dependencies. |
| ascf-plugin.ascfBuild.stop | Stop build ASCF | Stops building. |
| ascf-plugin.ascfBuild.sync | Sync | Synchronizes project configurations. |
| ascf-plugin.ascfBuildAndDebug | Build and debug ASCF | Builds and debugs the ASCF project. |
| ascf-plugin.ascfBuildAndDebug.stop | Stop build ASCF | Stops building. |
| ascf-plugin.ascfBuildApp | Build ASCF App | Builds the ASCF app. |
| ascf-plugin.ascfDebugger.start | Start Debugger | Starts the debugger. |
| ascf-plugin.ascfDebugger.stop | Stop Debugger | Stops the debugger. |
| ascf-plugin.chooseDevice | Choose device | Selects a device. |
| ascf-plugin.createAscfComponent | New ASCF Component | Creates an ASCF component. |
| ascf-plugin.createAscfPage | New ASCF Page | Creates an ASCF page. |
| ascf-plugin.createServiceWidget | New ASCF Service Widget | Creates an ASCF service widget. |
| ascf-plugin.deleteRecentProject | Remove recent ASCF project | Removes the latest ASCF project. |
| ascf-plugin.hilog | Hilog | Starts HiLog. |
| ascf-plugin.hilog.stop | Stop Hilog | Stops HiLog. |
| ascf-plugin.importProject | Import miniprogram | Converts mini program resources. |
| ascf-plugin.initTypings | Init typings | Initializes typings. |
| ascf-plugin.openProject | Open ASCF project | Imports an ASCF project. |
| ascf-plugin.openSelectProject | Open ASCF project | Imports an ASCF project. |
| ascf-plugin.showConvertReport | Show convert report | Displays the conversion report. |
| ascf-plugin.startAbility | Start ability | Starts an ability. |
| ascf-plugin.startScreenCast | Start ScreenCast | Starts screen mirroring. |

#### Plugin Configuration

The ASCF Assistant plugin supports run configuration settings. Click the gear button ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/ulY-RQcxQfCh-Z24VNBD3g/en-us_image_0000002818315029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=93EF2564F2EC3FF8F357E450D75B97B4B08277C2C0989E45BBEADD4E65BB0CAE) in the bottom-left corner of VS Code to open the Manage menu, select **Settings**, and enter **ascf-plugin** in the search box to configure the plugin behavior.

| ID | Description | Default Value |
| --- | --- | --- |
| ascf-plugin.devecoSdkHome | DEVECO SDK path. | "" |
| ascf-plugin.forceNewWindow | Indicates whether to open a new project in a new window. | false |
| ascf-plugin.hilogDomains | HiLog domain ID. | "0x006F" |

The following GIF image shows how to configure the plugin.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/Cbi8qIDsTRmDKqy-jJHD4A/en-us_image_0000002789195636.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B866C694CC351C260F92A93F8B54F96CC49A3621509511FB96515A5CEBF4AE6)
