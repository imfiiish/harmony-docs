---
title: "Running and Debugging an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/debug-ascf-code
fileName: debug-ascf-code
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process"
updated: "2026-11-19 02:50:11"
---
# Running and Debugging an Atomic Service

To verify how an atomic service looks and behaves, you can run and debug it.

#### Running an Atomic Service on a Local Real Device

The procedure for running a HarmonyOS atomic service on a phone is the same as that on a tablet. You can use either USB or wireless debugging for connection.

For details, see [Running Your App on a Local Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device).

#### Running an Atomic Service on the Emulator

DevEco Studio includes the Emulator that mimics the essential features of real devices. This tool allows you to work more flexibly and efficiently when developing and debugging your atomic service, ultimately improving the overall development experience and productivity.

- Only DevEco Studio 5.1.1 Beta and later are supported (download link).
- Compared with real devices, the Emulator currently supports only a subset of features. For details, see Differences Between the Emulator and the Real Device.
- If a runtime error occurs, handle it by referring to How can I handle Emulator runtime issues?

For details, see [Running Your App on the Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-emulator).

#### Debugging with Hot Reload

Hot reload allows code changes to take effect in real time. After this feature is enabled in DevEco Studio, the debug device will automatically apply changes upon modification of page files (CSS, HXML, JS, or JSON) without additional steps. This significantly reduces recompilation and execution time while delivering a dramatic boost to development efficiency.

You can also use the ASCF CLI tool to enable hot reload. For details, see [Enabling Hot Reload](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/run-ascf-cli#enabling-hot-reload).

#### Environment Requirements

The following conditions should be met to use hot reload:

- The ASCF runtime version must be 1.0.10 or later.
- The ASCF Toolkit version must be 1.0.5 or later.
- The ASCF Plugin version must be 1.0.4.303 or later.

#### Enabling Hot Reload

1. Connect to a device and select the device where the atomic service is running in DevEco Studio.
2. Select an entry with ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/i3j89OCLQMGEUf0Y56Zj3g/en-us_image_0000002789195642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E7CE819BBBAB253A3FB7AE4B62874299C3222526C692BBF88D43F3485B2819D) from the run/debug configuration menu to enter the hot reload mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/l_ynAkqzQ_Wn_F3SGKUqMg/en-us_image_0000002818195105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=B197846399F1BCE904BBEEA1D0BAB8A1DDA6A4FB77C7941BA151825CA7E548ED)
3. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/swLdPtTTSHWmcc_M_DSA_Q/en-us_image_0000002789035706.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C3D8887DE8EA9FE2266547C28267720878ED4B8D209AE74386733B8461DA23E) to enable hot reloading. Wait until hot reload is enabled.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/lKUFolxxSliZi984XzEbgA/en-us_image_0000002818315037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=8680261F920FE45EB82B65127FAA4E31505DD5CA8BF5265B51143A549C22CBA5)
4. Modify and save the CSS, HXML, JS, and JSON files and view the effects on the device in real time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/DXWGnCjfTBiVtOi7eMXALg/en-us_image_0000002789195644.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0142735B846B1E92FA5C4F5ACC4759C827A9E33FE2378D678724077D86D5360)
5. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/37SDtl_BROi_jsFDJzs9xQ/en-us_image_0000002818195107.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=A40C67B943DB56372D6C325B863B1B543A724A094214E091D9993DDA76A974EC) to disable hot reload.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/Lr6mVaYWTUyuJ2TLMWL6qg/en-us_image_0000002789035708.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=611E5484D8BA8DBA34BA0ACF165C725C5719FA8AC3868F20FDFDB9EC20FDEB20)

#### Debugging and Running ASCF Source Code

ASCF runtime includes the view layer (Webview) and the logic layer (V8 engine), with both supporting local debugging.

#### Using the ASCF Debugger

**The ASCF Plugin version must be 1.0.4.304 or later.**

For versions earlier than DevEco Studio 6.0, the debugging page is opened in the browser.

1. Open the debugging page via **View** > **Tool Windows** > **ASCF Debugger**, or directly click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/j-VPuzgfTt6cmdIAM2aFwA/en-us_image_0000002818315039.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5DF3DF4FF7D32B92C70E8EFA96E61E21D0DDF40600007DF7A2AF1AD5E3B4BBC) in the bottom-left tool window bar (new UI only). For DevEco Studio versions earlier than 6.0.0, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/2EFEGYU2Tr-t49lj16NkMw/en-us_image_0000002789195646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D4412966D950752FDA56CF0C2912DE211CEC8C3E14A688105798E64772328B6) in the tool window bar at the bottom to open it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/BnZNk_woTZy-cqwSoNZMYw/en-us_image_0000002818195109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6DE2E99A585CEDB5B8D762F32193D630CDDBC1B69D1F496A071DD6F8F2042B4)
2. Run the atomic service in DevEco Studio. For details, see [Running an Atomic Service on a Local Real Device](#running-an-atomic-service-on-a-local-real-device).
3. Debugging covers two layers: the view layer (Webview) and the logic layer (V8 engine). For details, see [Debugging and Running ASCF Source Code](#debugging-and-running-ascf-source-code).
  Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/yxjLSoi5RdqzTuUXlB_NYA/en-us_image_0000002789035710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=2526C6DA66D1093287EFEA0C80811D5195039D1811182AECC8B08E40C8AC25CC) in the ASCF Debugger, and logic layer (V8 engine) debugging will be initiated automatically in DevEco Studio, as shown in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/tQY0b43jSTS8JwOtVA92RQ/en-us_image_0000002818315041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B459D34AD478B99062221D9A5CC65BBBA4D3C36295ADE83F490CC5792C409A2)
  Open **chrome://inspect/#devices** in a browser to debug the view layer (Webview).
4. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/s6xBBya5RrqlECnnGtjDxw/en-us_image_0000002789195648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=42519DD075A4266FADF71EB9A3474E2639238E65ACC4299A40F2A39C82E365E5) in the ASCF Debugger to stop debugging.

#### Opening the Debugging Page Using Commands

In debug mode, run the following commands in the root directory of the ASCF project to enable or disable debugging.

Enabling Webview debugging and V8 engine debugging:

```
ascf debugger start
```

After the command is executed successfully, [open the debugger page in Chrome](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-debugging-with-devtools#opening-the-debugging-tool-page-in-chrome) based on the log prompts.

Opening the V8 engine debugging page in the browser:

```
ascf debugger start -o
```

Disabling Webview debugging and V8 engine debugging:

```
ascf debugger stop
```

Enabling Webview debugging:

```
ascf debugger start-view
```

Disabling Webview debugging:

```
ascf debugger stop-view
```

Enabling V8 engine debugging:

```
ascf debugger start-service
```

Disabling V8 engine debugging:

```
ascf debugger stop-service
```

Checking the current debugging status:

```
ascf debugger status
```

#### Opening the Debugging Page via Chrome

1. When the device running HarmonyOS 5.0 or later is connected and the **ascf debugger start -ct hdc** command is executed, enter **chrome://inspect/#devices** in the address box of Chrome on the PC and open the page.
  When the device running HarmonyOS 4 or earlier is connected and the **ascf debugger start -ct adb** command is executed, obtain the debug address by searching the logs for the keyword **start debug server url**, enter the debug address in the address box of Chrome on the PC, and open the page.
2. Configure the Chrome debugging tool.
  The web page to be debugged needs to be discovered from the local TCP ports 9222 and 9229. Therefore, ensure that **Discover network targets** is selected. Then, configure the network. Port 9222 corresponds to the Webview debugging window, and port 9229 corresponds to the V8 engine debugging window.
  (1) Click the **Configure** button.
  (2) Add **localhost:9222** and **localhost:9229** to **Target discovery settings**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/i4G-A4XFQ1--3DbPtHULbQ/en-us_image_0000002818195113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9DCDD4A8F9EFA02D390F65C4DB0A9BF9095572F9AAC094D27E2839AE8A6EB89)

#### Network Debugging

Open Chrome DevTools and click **Network**. The panel displays the resources requested by **has.download**, **has.upload**, **has.request**, and **has.getImageInfo**. Click a request on the panel to view detailed network request information.

Currently, network debugging is supported only on devices running HarmonyOS 4 or earlier.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/xcWF_gUfS7eJQCCYX6jgZw/en-us_image_0000002789035712.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=53E420C57486F2FD4A5D0212212287E6F3347CE3B6FF287BAA527FAC6C5CAF40)

#### Parameters Supported by the Debugging Function of ASCF Toolkit

You can run the following command to obtain the help information about the parameters of the CLI tool debugging function:

```
ascf debugger start --help
```

**Debugging**

| Option | Function |
| --- | --- |
| --bundleName | Name of the ASCF package to debug. Example: ascf debugger start --bundleName com.atomicservice.1234568789 |
| --open [chrome\|edge] | Browser to open the V8 engine debugging page. Chrome and Edge are supported. |
| --deviceId | ID of the device for debugging when the PC is connected to multiple devices. Example: ascf debugger start --deviceId 123456789 You can run the **hdc list targets** command to query all connected target devices. |
| -ct --connectorType | Type of the device debugging tool. Both **hdc** and **adb** are supported. The default value is **hdc**. When debugging on a device running HarmonyOS 4 or earlier, you need to set the type to **adb**. |

If the preceding commands are not supported, upgrade ASCF Toolkit to 1.0.5 or later, or perform the following operations:

- For details about how to enable Webview debugging, see [Debugging Frontend Pages by Using DevTools](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-debugging-with-devtools).
- To enable V8 engine debugging, set **debug=true** in **manifest.json**. You can configure **"ascfDebugger": "brk"** in **ascf.config.json** to enable breaking at the first executable line.
  To manually enable V8 engine debugging, run the **hdc fport tcp:9229 tcp:9225** command locally, visit **[http://localhost:9229/json](http://localhost:9229/json)**, and use the URL in the **devtoolsFrontendUrl** field to open the debugging page via a browser.

#### Handling Debugging Activation Failures

If you encounter debugging activation failures (error: getDebugger[fport]error; [fport]: defaulting to 9222/9229) and cannot address them even after troubleshooting as prompted by the logs, this may be due to the ASCF Toolkit version being 1.0.9 or earlier, where the PC resolves **localhost** to an IPv6 address, causing ASCF Toolkit to fail to detect the port correctly. Upgrade the ASCF Toolkit to version 1.0.10 or later and try again.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/wXtKA29cSNKs6pezAaELAQ/en-us_image_0000002818315047.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=3102BA1FA3FE7C7E1B6430DA3881A6DDF3F29DA54C2666CA81DB7029EB9BAA71)

#### ASCF Console

To view logs from the ASCF Console and information about calls to the **has** APIs, you can configure {"enableDevtools": true} in the **ascf.config.json** file to enable the debug panel.

If ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/LSYTTeccRzW3A94tIl-u6A/en-us_image_0000002789195650.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=72A6F578A4A2CCADBDF03689CE59AF18A8D11C171998BD47E4747DD9DD4B3F1B) is displayed on the page, the debug panel is successfully enabled.

Enabling the debug console may affect the page loading duration. Therefore, you are advised not to enable it in production environments.

The debug console mainly provides the following functions:

#### Console Logs

- Display console.log/info/warn/error records in real time.
- Enter keywords in the Filter text box to filter records.
- Use category tags such as All, Mark, Log, Errors, and Warnings to display records by category.
- Touch and hold a record to bring up the following operation options:
- Copy: Copy the record data.
- Unpin/Pin: Unpin or pin a record to the top. A maximum of three records can be pinned to the top.
- Unpreserve/Preserve: Preserving retains records so they are preserved and not cleared.
- Unpreserve all: Removes preservation for all preserved records.
- Unmark/Mark: Marking adds records to the Mark category for quick filtering via the filter bar.
- Unmark all: Remove marks from all marked records.

#### Api (API Calls and Network Requests)

- Display execution records for APIs under the has object in real time.
- Enter keywords in the Filter text box to filter records.
- Use category tags such as All, Mark, and XHR to display records by category.
- Touch and hold a record to bring up the following operation options:
- Copy: Copy the record data to the clipboard.
- The meanings of other operation options are similar to those in the Console panel
- Touch an entry to view its details.

#### Storage (Local Storage)

- Display storage records.
- Enter keywords in the Filter text box to filter records.
- The meanings of operation options displayed after touching and holding a record are similar to those in the Console panel
- Touch an entry and then the X button to delete it.
- Touch the refresh button on the left of the Filter text box to refresh all data.
- Touch an entry to view details.

#### Viewing ASCF Logs

In DevEco Studio, open the bottom log panel, select the atomic service you are developing, and search for the keywords **006F** or **ascf-app** to check for any warnings or errors.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/BrCHUBnDTR2WsjvrvLi5CQ/en-us_image_0000002818195115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB23A8FE882B98781D387C35CABCCA1A54EDEB826E8A60D37780119F0AF0D2BE)

To develop with ASCF Assistant in VS Code and view the developer-printed logs, see [Enabling HiLog](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/ascf-assistant#enabling-hilog).

If an error message contains "xxx is not defined," the corresponding API might not yet be implemented in the atomic service, and the API needs to be adapted.

#### Debugging with ASCF Assistant

1. Click the debug button at the bottom of VS Code to compile and run the atomic service and launch the debugging page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/EvRdWJTCTUae-GefDuICbw/en-us_image_0000002789035714.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AA0B3DA42BFC1FA20B8C1D32CFAB36AFF2D4591F1EF3E9B685BB0DDADE00173)
2. Debugging covers two layers: the view layer (Webview) and the logic layer (V8 engine). For details, see [Debugging and Running ASCF Source Code](#debugging-and-running-ascf-source-code).
  The logic layer (V8 engine) debugging will be initiated automatically in VS Code, as shown in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/HexvVkOqSpC7fQGpwFReDw/en-us_image_0000002818315049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=5250670FCC4240E5E2BB54864508EAEDDD430E107AED2EC46C23D9D0F06A278F)
  Open **chrome://inspect/#devices** in a browser to debug the view layer (Webview).
