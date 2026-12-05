---
title: "Running Your App on a Local Real Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device
fileName: ide-run-device
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging"
updated: "2026-12-03 06:50:18"
---
# Running Your App on a Local Real Device

Install and run your HarmonyOS app/atomic service on a local real device in either USB or wireless mode.

Wearables (excluding lite wearables) support only wireless debugging.

#### Prerequisites

- The device operating system is HarmonyOS NEXT Developer Beta1 or later.
- On the HarmonyOS real device, check whether Developer options exists in Settings > System. If it does not exist, choose Settings > Device name, tap the software version number seven times in quick succession until a prompt like "Enable developer options" appears. Tap the confirm button and enter the PIN (if set). The device will automatically restart. Wait until the restart is complete.
- The app/atomic service has been signed. For details, see Configuring a Debug Signature.

#### In USB Mode

1. Use a USB cable to connect the real device to the computer.
2. Choose **Settings** > **System** > **Developer options** and enable **USB debugging** (this option is available only when the device is connected through a USB cable).
3. When a USB debugging authorization prompt appears on the real device, click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/Dmo7kJ1KTrmWxP_-z0UTtg/en-us_image_0000002792864012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=B62A5C5467371BBD2CFEE8218B9B0C65E459E300E211DACD6EF7F3EC1565F733)
4. On the menu bar, choose **Run** > **Run '***module name***'** or click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/ncQ2kdYSTJi5_MvSw-3xiQ/en-us_image_0000002793023966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE177405C9D3B184DF311B2CB3F01E7AE240DD1C9EA93AAEDC6900317C1C4979), or press **Shift+F10** (**Control+R** on macOS).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/7Z7UsBLHTZ-MavsptzsDIA/en-us_image_0000002821823917.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C02B2ECC8CFC4C982C2B6D740E27F382955461848E4189DA74DEC5A0BE0ECE7)
5. DevEco Studio will start to build and install the HAP on the device. The device will automatically run your app/atomic service once it is installed.

#### Troubleshooting with the Device Connection Assistant

Since DevEco Studio 5.1.1 Beta1, if DevEco Studio cannot detect the device after it is connected, the message "No Devices" or "No Available Devices" is displayed. You can use the device connection assistant for troubleshooting.

**DevEco Studio 6.1.1 Release or later**

Click the run or debug button to directly open the device connection assistant. Alternatively, click the device drop-down menu and choose **Troubleshoot Device Connections**.

You can view the device status and perform initial troubleshooting as prompted, or click **Restart hdc** to restart the hdc service and re-detect the device.

If the device is still not detected after the restart, see [What should I do if a real device cannot be identified in DevEco Studio after it is connected](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-3).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/JjvQXZsdRiS3YjhtCgqszQ/en-us_image_0000002793023970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=995016A41C3E2B606D4797B77409E416E0AF3343384F6AC88BE28D3BCAFD0D11)

**Versions earlier than DevEco Studio 6.1.1 Release**

Click the device drop-down menu and select **Troubleshoot Device Connections** to enable it. This initiates a three-step diagnostic process. Click **Next** after completing each step.

1. Connect your device via USB. Click Rescan Devices to refresh the connected device list. Ensure your target device appears in the results.
2. Enable USB debugging. Verify the OS version of your device. Enable Developer options and USB debugging on your device.
3. Restart the hdc service. If DevEco Studio still cannot detect the device, click Restart hdc Service. This forces hdc to re-detect connected devices. If the device is still not detected after the restart, see What should I do if a real device cannot be identified in DevEco Studio after it is connected.

#### In Wireless Mode

1. Connect the real device and the PC to the same WLAN.
2. Choose **Settings** > **System** > **Developer options** and enable **Wireless debugging** or **Debug via WLAN** (for wearables) and obtain the IP address and port number of the device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/OkC6WAcnQnStfbSelMx71g/en-us_image_0000002792864010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF9F70F3761A02FDB5093F78AEACB048C6A6ADA86230B819777721B67A33CC6F)
3. Connect the device in either of the following ways:
  - Using DevEco Studio
    - For 6.1.1 Release or later, choose Tools > IP Connection via the menu bar, or click IP Connection in the device drop-down list. Enter the IP address and port number of the device in the format of "IP:port," and click Connect to connect to the device. After the connection is successful, the device is displayed in the list. By default, the screen is always on.
      After screen always-on is enabled, DevEco Studio will continuously send screen-on instructions to the device to keep the screen on. Even if the device is manually locked, the screen will automatically turn back on. This is the normal behavior of DevEco Studio sending screen-on instructions to keep the screen on.
      To disable the screen always-on mode, use either of the following methods:
      - Method 1: Click Disable Screen Always-On in the IP Connection panel.
      - Method 2: Disconnect the device.
      After disabling, DevEco Studio will stop sending screen-on instructions, and the device can enter the sleep mode normally.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/Wf-09SjLQGm33uAsv_C2YQ/en-us_image_0000002821743915.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=54855AB10B2ED7909B7FA27A5B9C51F9F9D1420D55073D4EF50C7FBB6B33E6BA)
    - For versions earlier than 6.1.1 Release, choose Tools > IP Connection via the menu bar, enter the IP address and port number of the device to be connected, and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/U7wwZ4THT1uTiif9081oSw/en-us_image_0000002821743911.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D21E6D716E4D52E8C099C56C1CDC3A09C45A5B90891BE12492D008411DE70D5). After the connection is successful, the device status is online.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/LSPY8qwQT2KqxiwizSbqUw/en-us_image_0000002821823913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D4D521C2AB3583C8F7CCCE5E96397EDB1B7AC0ABB8B3BC0D630071D7646DDF4)
  - Using the hdc tool (see hdc)
    ```
    hdc tconn device IP address:port number
    ```
4. On the menu bar, choose **Run** > **Run '***module name***'** or click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/DloZqhApQ52kEmgQL53Msg/en-us_image_0000002821743913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=678C17388D68F5B35C835153499A8D61F98ED8B917B1B20FBAD1EE199047480F), or press **Shift+F10** (**Control+R** on macOS).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/8heLfTapR7aWm3VaY2V1OQ/en-us_image_0000002793023968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=863F9903FCEB2F1723160ADA648A730422F257D8F8EC25F8DAC414A9B81DA234)
5. DevEco Studio will start to build and install the HAP on the device. The device will automatically run your app/atomic service once it is installed.

#### Running a Lite Wearable App on Wearables

Since version 26.0.1, DevEco Studio allows you to push a lite wearable app package to wearables that support dual modes (Standard mode and Battery saver mode, which can be viewed under **Settings** > **Battery mode**). However, debugging is not supported.

When your app runs on wearables, only manual signing is supported. To obtain the debug profile required for signing, run the **hdc shell hidumper -s 4606 -a "-b hybrid mcuUdid"** command to obtain the UDID of the device.
