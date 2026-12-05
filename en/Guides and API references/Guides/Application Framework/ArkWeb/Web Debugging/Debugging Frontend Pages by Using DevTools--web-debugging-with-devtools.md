---
title: "Debugging Frontend Pages by Using DevTools"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-debugging-with-devtools
fileName: web-debugging-with-devtools
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Web Debugging"
updated: "2026-12-02 11:49:49"
---
# Debugging Frontend Pages by Using DevTools

The **Web** component supports debugging of web frontend pages by using DevTools, a web frontend development and debugging tool that allows you to debug an application's frontend pages on a PC. Before you do this, use [setWebDebuggingAccess()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setwebdebuggingaccess) to enable frontend page debugging for the **Web** component and make sure the test device connected to the PC runs 4.1.0 or a later version.

#### Wireless Debugging

Since API version 20, the wireless debugging API [setWebDebuggingAccess20+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setwebdebuggingaccess20) can be used to simplify the debugging process.

#### Enabling Web Debugging for Application Code

Before debugging a web page, call the **setWebDebuggingAccess()** API to enable the web debugging feature.

If the web debugging function is not enabled, DevTools cannot detect the web page to be debugged.

1. To enable the web debugging feature in application code, call the [setWebDebuggingAccess20+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setwebdebuggingaccess20) API to set the TCP socket port and enable the web debugging feature.
  ```
  import { webview } from '@kit.ArkWeb';
  import { BusinessError } from '@kit.BasicServicesKit';
  const DEBUGGING_PORT: number = 8888;
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    aboutToAppear(): void {
      try {
        // Enable wireless web debugging and specify the TCP socket port.
        webview.WebviewController.setWebDebuggingAccess(true, DEBUGGING_PORT);
      } catch (error) {
        console.error(`ErrorCode: ${(error as BusinessError).code},  Message: ${(error as BusinessError).message}`);
      }
    }
  
    build() {
      Column() {
        Web({ src: 'www.example.com', controller: this.controller })
      }
    }
  }
  ```
  Port 8888 used in the sample code is for reference only. You must ensure that the port number can be used by applications in practice. If the port cannot be used because the port is occupied or the application does not have the permission to use the port, the API throws an exception or the ArkWeb cannot enable the debugging mode.
2. To enable the debugging feature, you need to add the following permission to the **module.json5** file of the application's HAP in DevEco Studio. For details, see [Declaring Permissions in the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#declaring-permissions-in-the-configuration-file).
  ```
   "requestPermissions":[
     {
       "name" : "ohos.permission.INTERNET"
     }
   ]
  ```

#### Opening the Debugging Tool Page in Chrome

1. Input chrome://inspect/#devices in the address box of Chrome on the PC and open the page.
2. Configure the Chrome debugging tool.
  Select **Discover network targets** to discover the web page to be debugged based on the specified IP address and port number.
  (1) Click the **Configure** button.
  (2) In **Target discovery settings**, add the IP address of the device to be debugged and the port specified in the [setWebDebuggingAccess20+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setwebdebuggingaccess20) API, for example, **192.168.0.3:8888**.

The debugging tool and the device to be debugged must be in the same LAN and can access each other. If the device to be debugged has multiple IP addresses, use the IP address that is in the same network segment as the IP address of the debugging tool.

#### Waiting for the Page to Be Debugged

If the preceding steps are successful, the Chrome debugging page displays the web page to be debugged.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/Km5nmI1DSYCh-8-eQd4XNg/en-us_image_0000002828549537.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=F17C9BC6322FEBEA7AFB99E43EB34EF47C8623A99962B04503B7BBA8C7F1C61C)

#### Starting Web Page Debugging

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/jwT2MvVFQ7qZz-uDXmVZkw/en-us_image_0000002828669465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C7F7290FA076E3EDC951978C619719FF8AD3A0779C263783CFE99C6473E6587)

#### USB Debugging

#### Enabling Web Debugging for Application Code

Before debugging a web page, call the [setWebDebuggingAccess()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setwebdebuggingaccess) API to enable the web debugging feature.

If the web debugging function is not enabled, DevTools cannot detect the web page to be debugged.

1. Enable web frontend page debugging in the application code.
  ```
  import { webview } from '@kit.ArkWeb';
  
  @Entry
  @Component
  struct WebComponent {
    controller: webview.WebviewController = new webview.WebviewController();
  
    aboutToAppear() {
      // Enable web frontend page debugging.
      webview.WebviewController.setWebDebuggingAccess(true);
    }
  
    build() {
      Column() {
        Web({ src: 'www.example.com', controller: this.controller })
      }
    }
  }
  ```
2. To enable the debugging feature, you need to add the following permission to the **module.json5** file of the application's HAP in DevEco Studio. For details, see [Declaring Permissions in the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#declaring-permissions-in-the-configuration-file).
  ```
  "requestPermissions":[
    {
      "name" : "ohos.permission.INTERNET"
    }
  ]
  ```

#### Connecting the Device to a PC

Connect the device to a PC and enable Developer mode for subsequent port forwarding operations.

1. Enable Developer mode and USB debugging on your device.
  (1) Choose **Settings** > **System** and check whether **Developer options** is available. If not, go to **Settings** > **About** and touch the version number for seven consecutive times until the message "Enable developer mode?" is displayed. Touch **OK** and enter the PIN (if set). Then the device will automatically restart.
  (2) Connect the device to the PC using a USB cable. Choose **Settings** > **System** > **Developer options** and enable USB debugging. In the displayed dialog box, touch **Allow**.
2. Run the hdc command to connect to the device.
  Run the following command in the CLI to check whether hdc can discover the device.
  ```
  hdc list targets
  ```
  - If the command returns the device ID, hdc is connected to the device.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/xnrPH9wTR_iuP1NIb5ilnQ/en-us_image_0000002800269582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D5AD676C2E001A31B6C6A7DD362808398F6BD9A1044CC4F013955AEE1373F97)
  - If the command returns [Empty], hdc has not discovered the device.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/_Eg0JBWRR9WG4gZhPdBJbA/en-us_image_0000002800109646.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3634319D9DBE6618A35E9849F28DA8E6F2B02B1E13CD07C01720F1ABBFD412C)
3. Enter the hdc shell.
  After the device is connected, run the following command to enter hdc shell:
  ```
  hdc shell
  ```

#### Port Forwarding

When the application code calls setWebDebuggingAccess() to enable the Web debug switch, the ArkWeb kernel starts listening on a domain socket, thereby enabling DevTools debugging of webpages.

However, Chrome cannot directly access the domain socket on the device. Therefore, the domain socket on the device needs to be forwarded to the PC.

**You are advised to [automatically map WebView debugging links](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-debug-configurations#section48387420516).**

If the DevEco Studio version is earlier than the required version, perform the following steps:

1. Run the following command in hdc shell to obtain the domain socket created by ArkWeb on the device.
  ```
  cat /proc/net/unix | grep devtools
  ```
  - If the preceding steps are correct, the command output shows the domain socket port used for querying.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/SgWYjMTBQGaJUH85GHJdNA/en-us_image_0000002828549539.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D53E289BD41E404CC7099F02DB17001066013AF606AC04ED87E139D4331538F)
  - If no result is returned, check again.
    (1) The web debugging switch is enabled for the app.
    (2) The app uses the **Web** component to load the web page.
2. Exit hdc shell, and run the following command to forward the obtained domain socket to TCP port 9222 of the PC.
  Run the **exit** command to exit the hdc shell.
  ```
  exit
  ```
  Run the following command to forward the port:
  ```
  hdc fport tcp:9222 localabstract:webview_devtools_remote_38532
  ```
  The number following **webview_devtools_remote_** indicates the process ID of the application where the **Web** component is located. The number is not fixed. Change the number following **webview_devtools_remote_** to the obtained value.
  If the process ID of the application changes (for example, the application is restarted), configure port forwarding again.
  The following figure shows a successful command execution:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/5EYXodGGSB6jLg6UHzYsnA/en-us_image_0000002828669467.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D957D1F1DF0A0C5CF339D53BC06D297365521929DD03F757356EA7EAD33DA00)
3. Run the following command to check whether the port is successfully forwarded.
  ```
  hdc fport ls
  ```
  - If a port forwarding task is returned, the port is successfully forwarded.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/q1iQKKsPS42hArBjMe7n5w/en-us_image_0000002800269584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=891EEB1D0A0DF060E03B70135461BB16DF2C2DDF5C5F3E8EC2B634FB93796736)
  - If [Empty] is returned, port forwarding fails.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/XCY9vCM_THSExAs-MrSbqQ/en-us_image_0000002800109648.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F1B0E15A962A81D81E581DF3E489026270AD6C746CBC867E468B5FDC9B63D53)

#### Script

**On Windows**

Copy the following information to create a .bat file, enable application debugging, and run the file.

```
@echo off
setlocal enabledelayedexpansion

:: Initialize port number and PID list
set PORT=9222
set PID_LIST=

:: Get the list of all forwarded ports and PIDs
for /f "tokens=2,5 delims=:_" %%a in ('hdc fport ls') do (
    if %%a gtr !PORT! (
        set PORT=%%a
    )
    for /f "tokens=1 delims= " %%c in ("%%b") do (
        set PID_LIST=!PID_LIST! %%c
    )
)

:: Increment port number for next application
set temp_PORT=!PORT!
set /a temp_PORT+=1
set PORT=!temp_PORT!

:: Get the domain socket name of devtools
for /f "tokens=*" %%a in ('hdc shell "cat /proc/net/unix | grep devtools"') do (
    set SOCKET_NAME=%%a

    :: Extract process ID
    for /f "delims=_ tokens=4" %%b in ("!SOCKET_NAME!") do set PID=%%b

    :: Check if PID already has a mapping
    echo !PID_LIST! | findstr /C:" !PID! " >nul
    if errorlevel 1 (
        :: Add mapping
        hdc fport tcp:!PORT! localabstract:webview_devtools_remote_!PID!
        if errorlevel 1 (
            echo Error: Failed to add mapping.
            pause
            exit /b
        )

        :: Add PID to list and increment port number for next application
        set PID_LIST=!PID_LIST! !PID!
        set temp_PORT=!PORT!
        set /a temp_PORT+=1
        set PORT=!temp_PORT!
    )
)

:: If no process ID was found, prompt the user to open debugging in their application code and provide the documentation link
if "!SOCKET_NAME!"=="" (
    echo No process ID was found. Please open debugging in your application code using the corresponding interface. You can find the relevant documentation at this link: [https://gitcode.com/openharmony/docs/blob/master/en/application-dev/web/web-debugging-with-devtools.md]
    pause
    exit /b
)

:: Check mapping
hdc fport ls

echo.
echo Script executed successfully. Press any key to exit...
pause >nul

:: Try to open the page in Edge
start msedge chrome://inspect/#devices

:: If Edge is not available, then open the page in Chrome
if errorlevel 1 (
    start chrome chrome://inspect/#devices
)

endlocal
```

**On Linux or macOS**

Copy the following information to create an .sh file. Note that you need to run the **chmod** command and convert the file format. Enable the application debugging and run the file.

This script deletes all port forwarding rules first. If other tools (such as DevEco Studio) are also using the port forwarding function, they will be affected.

```
#!/bin/bash

# Get current fport rule list
CURRENT_FPORT_LIST=$(hdc fport ls)

# Delete the existing fport rule one by one
while IFS= read -r line; do
    # Extract the taskline
    IFS=' ' read -ra parts <<< "$line"
    taskline="${parts[1]} ${parts[2]}"

    # Delete the corresponding fport rule
    echo "Removing forward rule for $taskline"
    hdc fport rm $taskline
    result=$?

    if [ $result -eq 0 ]; then
        echo "Remove forward rule success, taskline:$taskline"
    else
        echo "Failed to remove forward rule, taskline:$taskline"
    fi

done <<< "$CURRENT_FPORT_LIST"

# Initial port number
INITIAL_PORT=9222

# Get the current port number, use initial port number if not set previously
CURRENT_PORT=${PORT:-$INITIAL_PORT}

# Get the list of all PIDs that match the condition
PID_LIST=$(hdc shell cat /proc/net/unix | grep webview_devtools_remote_ | awk -F '_' '{print $NF}')

if [ -z "$PID_LIST" ]; then
    echo "Failed to retrieve PID from the device"
    exit 1
fi

# Increment the port number
PORT=$CURRENT_PORT

# Forward ports for each application one by one
for PID in $PID_LIST; do
    # Increment the port number
    PORT=$((PORT + 1))

    # Execute the hdc fport command
    hdc fport tcp:$PORT localabstract:webview_devtools_remote_$PID

    # Check if the command executed successfully
    if [ $? -ne 0 ]; then
        echo "Failed to execute hdc fport command"
        exit 1
    fi
done

# List all forwarded ports
hdc fport ls
```

#### Opening the Debugging Tool Page in Chrome

1. Input **chrome://inspect/#devices** in the address box of Chrome on the PC and open the page.
2. Configure the Chrome debugging tool.
  The web page to be debugged needs to be discovered from the local TCP port 9222. Therefore, ensure that **Discover network targets** is selected. Then, configure the network.
  (1) Click the **Configure** button.
  (2) Add **localhost:9222** to **Target discovery settings**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/9uARq19cRxGxF6G2ZL1oLA/en-us_image_0000002828549541.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=D10789582B23DE66064C0EFFA391F0D083D54CE9FE5155446D6ADC506014BC8D)
3. To debug multiple applications at the same time, add multiple port numbers in **Configure** of the **Devices** option on the Chrome debugging tool page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/HKd4muurRRK-Xd0pEv-now/en-us_image_0000002828669469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8C474F002CE739B63DD086E880FDDD3E2ED7BB07F739878E8A2849D01EA97C5)

#### Waiting for the Page to Be Debugged

If the preceding steps are successful, the Chrome debugging page displays the web page to be debugged.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/KztbWNleQDGq2MjsvRc1Hg/en-us_image_0000002828549537.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEC872F175D367C3187669DE93DE1981117CB3916B085F146DF8B0044B0A689D)

#### Starting Web Page Debugging

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/8Xa_JsYWQqCNKFSpUuiAuA/en-us_image_0000002828669465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3946C77176CCCFD64D0B3F83F4E878F3F61511CC9B70D71AB546617A01A8D90)

#### FAQs

#### Can I debug web pages opened in the system browser?

It depends on whether the web debugging feature is enabled for the system browser.

- If yes, follow the steps in USB Debugging.

#### What should I do if hdc cannot discover devices?

**Symptom**

The device ID is not displayed after the following command is executed.

```
hdc list targets
```

**Solution**

- Ensure that USB debugging is enabled on the device.
- Ensure that the device is connected to the PC.

#### What should I do if "unauthorized" is displayed in the hdc command output?

**Symptom**

When the hdc command is executed, the system displays a message indicating that the device is "unauthorized".

**Possible Causes**

The PC is not authorized to debug the device.

**Solution**

When a device with USB debugging enabled is connected to an unauthorized PC, a dialog box is displayed, asking you whether to allow USB debugging. In this case, select **Allow**.

#### What should I do if the domain socket of DevTools cannot be found?

**Symptom**

1. After the following command is executed in the hdc shell, no result is returned.
  ```
  cat /proc/net/unix | grep devtools
  ```
2. The error 'Failed to retrieve PID from the device' is reported when the script is run.

**Solution**

- Ensure that the step of Enabling Web Debugging for Application Code is performed.
- Ensure that the application uses the Web component to load the web page.

#### Failed to Delete the Port Forwarding Task

**Symptom**

The error 'Failed to remove forward rule, taskline:' is reported when the script is run.

**Solution**

- Run hdc kill to stop the hdc service, and then run hdc start to restart it.
- Run hdc list targets to check the device online status. If the result is empty, reconnect the device.

#### What should I do if port forwarding fails?

**Symptom**

1. After the following command is executed in the command line, the previously configured forwarding task is not listed.
  ```
  hdc fport ls
  ```
2. The error 'Failed to execute hdc fport command' is reported when the script is run.

**Solution**

- Ensure that the domain socket exists on the device.
- Ensure that **tcp:9222** on the PC is not occupied.
  If **tcp:9222** is occupied, forward the domain socket to another TCP port that is not occupied, for example, **tcp:9223**.
  If the domain socket is forwarded to a new TCP port, you need to change the port number in **Target discovery settings** of Chrome on the PC.

#### What should I do if the web page to be debugged cannot be found in Chrome on the PC after port forwarding is successful?

**Symptom**

The web page to be debugged cannot be found in Chrome on the PC.

**Possible Causes**

The port forwarding may be invalid due to the following reasons:

- The device is disconnected from the PC. As a result, all forwarding tasks in hdc are cleared.
- The hdc service is restarted. As a result, all forwarding tasks in hdc are cleared.
- The process ID of the application on the device is changed (for example, the application is restarted). As a result, the previous forwarding tasks in hdc become invalid.
- Exceptions occur when multiple forwarding tasks are forwarded to the same port.

**Solution**

- Ensure that the local **tcp:9222** (or other configured port) on the PC is not occupied.
- Ensure that the domain socket exists on the device.
- Ensure that the process ID in the domain socket name is the same as that of the application to be debugged.
- Delete unnecessary forwarding tasks from hdc.
- After the domain socket is successfully forwarded, open http://localhost:9222/json using the Chrome on the PC. Change 9222 in the URL to the actual TCP port number.
  - If the web page has content, port forwarding is successful. In this case, wait for the page to be debugged to appear on the Chrome debugging page. See [Waiting for the Page to Be Debugged](#waiting-for-the-page-to-be-debugged).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/QETvzOh5Sb6mTro8KjOCNQ/en-us_image_0000002800269586.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C7CCA55ED3741FAE1DFF778571EFE00F592035F16425E23B7C06DD0F0919438)
  - If an error web page is displayed, port forwarding fails. See the solution in [What should I do if port forwarding fails?](#what-should-i-do-if-port-forwarding-fails).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/ST68ijNiRhOOwsV5e1cHyg/en-us_image_0000002800109650.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=04BFD0EFCBF4BDCC6E3F181460354B652FE0958201EC219851EAEA3EF67CF61D)
- If the http://localhost:9222/json page is normally displayed on Chrome, but the debugging target cannot be found on the Chrome debugging page, perform the following operations:
  - Ensure that the port number in Configure on the Chrome debugging page is the same as the TCP port number specified for port forwarding.
  - In this topic, the default TCP port number is **9222**.
    If you use another TCP port number (for example, **9223**), change the TCP port number in [port forwarding](#port-forwarding) and the port number in [Configure on the Chrome debugging tool page](#opening-the-debugging-tool-page-in-chrome) accordingly.

#### What should I do if the Chrome browser on the PC cannot find the web page to be debugged after the wireless debugging mode is enabled?

**Symptom**

After the wireless debugging mode is enabled for ArkWeb, the Chrome on the PC cannot detect the web page to be debugged.

**Possible Causes**

- The wireless debugging mode is not enabled.
- The network between the debugging tool and the device to be debugged is disconnected.

**Solution**

- Ensure that the port can be used by applications.
- Ensure that the debugging tool and the device to be debugged are in the same LAN and the network between them is normal.

#### What should I do if the Web component cannot be debugged using DevTools?

**Symptom**

The web page to be debugged cannot be found in Chrome on the PC.

**Possible Causes**

- When both hdc and ADB are used, ADB interferes with the WebSocket connection between DevTools and the device.

**Solution**

- In this case, stop the ADB process and ensure that DevTools establishes a WebSocket connection with the device.

#### What should I do if error 404 is reported when DevTools is used for debugging?

**Symptom**

When a web page is debugged in the Chrome browser on the computer, the error message "HTTP/1.1 404 Not Found" is displayed.

**Possible Causes**

- The Chrome browser version is too early to support DevTools debugging.

**Solution**

- Solution 1: Upgrade the Chrome browser to the latest version.
- Solution 2: If you do not want to upgrade the browser, manually combine the URL. The complete URL is devtools://devtools/bundled/inspector.html?ws=localhost:9222/devtools/page/xxx.
  - The URL consists of two parts. The first part devtools://devtools/bundled/inspector.html is fixed. The second part ?ws=localhost:9222/devtools/page/xxx needs to be modified based on the actual configuration.
  - After the port forwarding is successful, use Chrome to open the http://localhost:9222/json page. Replace 9222 in the URL with the actual TCP port number. Then, obtain the value "?ws" and the following part of "devtoolsFrontendUrl".
