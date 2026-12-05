---
title: "Using Extended Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-more-features
fileName: ide-emulator-more-features
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Using the Emulator"
updated: "2026-12-03 06:51:31"
---
# Using Extended Features

The Emulator supports extended capabilities such as battery, GPS, and virtual sensors. For specific usage instructions, refer to the following description. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/Sd4_00s5Sr2QGyyaAwpI9Q/en-us_image_0000002821742145.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BE7A2A7254FD31752A2A75F422840470388728FC1B210093810B9DDC08B293E) on the menu bar of the emulator to open the extensions menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/Lkv50i6uS06Yob7NydpHLQ/en-us_image_0000002792862316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DAC8036AAA6932B9DE2234D45FA8A1204C895D62D8A25CAE68FEE360F562E0A)

#### Battery Emulation

The Emulator supports emulation of various battery states. On the extensions menu of an emulator, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/qsejADB0Rx-BZjUgsGfw8w/en-us_image_0000002792862238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD84CEEADAA0C6B2757E89260AAE5C282EB6563BF8EFF25B89A9544FB7A5DF0F) to open the battery emulation page. On this page, you can manually enter a value or drag the slider to change the battery percentage. You can also click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/MnXHRGl4Q3WjZMcQIEL3iQ/en-us_image_0000002821822243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=06083F220A551EDD420C1679DD70E767012E8C7633994B4F3D7A16F98B23EF58) to switch the battery between charging and discharging states. The battery has the following three charging states:

- ENABLE: The charging option is enabled. In this state, the battery is being charged and not fully charged.
- NONE: The charging option is disabled. In this state, charging stops.
- FULL: The charging option is enabled, and the battery level is 100% (fully charged).

In your app, the [@ohos.batteryInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-battery-info) module can be used to query the remaining battery level and charging state of the emulator.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/LccFAbBWQOqQMsGj7QT3kw/en-us_image_0000002792862172.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C31D41D11636CB9A2DB7EA0F9C02568777A3B09DB359B8EEA6891F211871556)

#### GPS Positioning

The emulator supports the device location emulation. You can open the extensions menu and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/JAPzGptEQz--NUxi4wH7RQ/en-us_image_0000002792862290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F75D564AC08E423752C0EA6CD253E41598C87136E2210B1F996766EC63D83E57) to set the location. The emulator supports the following modes:

- Manual: On this tab, you can manually enter the longitude, latitude, altitude, and azimuth of the location, or click the city drop-down list to quickly locate the selected city.
- Replay: On this tab, you can import continuous location information for a given time period. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/kHzNeG4YT-O5oIyYHpoh6w/en-us_image_0000002793022262.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4FAE1C47D39371183D82328554E5BFDA3CA8A87C299B48EE4F1B592FD9BEA89) to import a local GPX file, and then click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/sGwO9I6_Qsuj9Zn2vQWWBg/en-us_image_0000002793022276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1EEB9963AF6EC3310D371662980C83B470C0CF8E0B870741D6FBB6E8BE267E0) to start emulating the track in the GPX file. In addition, you can select different replay rates to change the moving speed.
- Scenario: On this tab, you can select a preset GPX file if no local GPX file is available. Preset GPX files provided for an emulator cover the following scenarios: outdoor running, outdoor cycling, and driving navigation. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/LaKKwtILQ-moZga6vWAb3w/en-us_image_0000002821822193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD8DF9ABC5F7328F83DA965960C4C12A929046267D2BA0C20677567781C9A87D) to start track simulation.
  Currently, scenario simulation is supported only in the Chinese mainland.

In the app, you can obtain the location information of the emulator through the [@ohos.geoLocationManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager) module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/qEZRiwKMTymKUrjwSh_RCw/en-us_image_0000002792862340.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB49B3AC2E99DFE0572C719B71ED5B427FBA6F43FA11C3A75655B3F0812E0110)

#### Virtual Sensor

The emulator provides virtual sensors to emulate the capabilities of hardware sensors. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/MNcNpMOiScK5a-yrQKWzPw/en-us_image_0000002821742095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=900DA018FFCE8804B8DF0AB74DE57DB9139054AC37D623CDF6823802CE6A63F0) on the extension menu to open the **Activate Virtual sensor emulation** page. On this page, you can adjust different sensors to test your app and use the [@ohos.sensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor) module to monitor changes of sensor values. The emulator provides the following virtual sensors:

- Pedometer sensor: Measures the step count. Corresponding sensor ID: PEDOMETER.
- Ambient light sensor: Measures the light intensity. Corresponding sensor ID: AMBIENT_LIGHT.
- Heart rate sensor: Measures the heart rate. Corresponding sensor ID: HEART_RATE. Since DevEco Studio 6.1.0 Beta1, wearables support the heart rate sensor.

You can adjust values by dragging the sliders or entering them directly into the text boxes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/VWHOUqwlTaufbeNeSkBjfQ/en-us_image_0000002792862210.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=59B881CAC661FB3101F6A0AF2C86739AC0FCE13E3DDAD1EADFE429E5F6FE7817)

#### Network

The network function of the emulator allows you to configure proxy servers and DNS addresses. Open the extensions menu and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/xNe8UzKzTfiH4pOPw4Uk7w/en-us_image_0000002793022180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E38636B09ED9327011E8993B93A9204DC81806D84EF8BB6CA1929FB87DA736A) to open the network settings page.

The proxy and DNS settings cannot be enabled simultaneously.

**Proxy settings**

The Emulator can proxy network requests to a proxy server, which then forwards requests to the target server. In this way, the following development scenarios are met:

- You are on the intranet and want to access the Internet by setting a proxy.
- You have configured the network proxy in DevEco Studio and want to avoid reconfiguring it in the emulator.
- You need to proxy network requests to third-party packet capture tools for easy request information viewing.

The emulator provides the following proxy modes:

- DevEco Studio proxy: Reads and applies the network proxy configuration from DevEco Studio.
  When the DevEco Studio proxy is used, the emulator does not support the following capabilities:
  - Automatic detection of proxy settings (auto-detect proxy settings) and SOCKS proxy. In these cases, the mode automatically switches to no proxy mode.
  - No proxy for under HTTP proxy.
- No proxy: Does not use a proxy. Network requests are sent directly to the target server.
- Manual proxy configuration: Requires you to configure the proxy server information to proxy network requests to the proxy server.

After configuring the proxy, you can click **Check Connection** to verify the current proxy configuration and click **Apply** to save the configuration. When HTTPS requests are sent, you need to install the website's digital certificate. For details, see [How do I install a digital certificate for initiating HTTPS requests](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-27).

**DNS settings**

Since DevEco Studio 6.1.0 Beta2, the DNS settings function has been added, allowing you to manually configure DNS servers for domain name resolution. Click **Apply** to save the settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/3HzT2vdTQeuh584TAC6suw/en-us_image_0000002792862328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD2336EE589C53280A31598C71785686554BA0849DBB0E5E5DD06646F0E7D7FD)

#### Shake

The emulator can emulate the Shake operation performed by the user on the device. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/HWM-F5ZNRwqjSWveerXrKg/en-us_image_0000002821742119.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5088ED988DD69D9118FE57E404251BD52D46A7AD820FB5D76BBD349F1115B59) on the toolbar to emulate a 1-second shake. Your app can listen for changes in the accelerometer via the [@ohos.sensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor) module. When the acceleration variation reaches the preset threshold, the service logic for the Shake feature is triggered.

Currently, Shake is available only on phones and tablets.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/0gipQ3PATySuViVkA4PdIg/en-us_image_0000002793022192.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A941AD32442725D99474B1821C4E64B232103B619AA3DBB9916832CEAF13E23B)

#### Audio Input

The Emulator supports audio input capabilities provided by Audio Kit. You can use the microphone on your local computer to transmit audio data to an emulator. Procedure:

1. Ensure that the local computer is connected to a microphone.
2. Have your app call the APIs (such as **AudioCapturer** and **OHAudio**) provided by Audio Kit to start receiving audio data.
3. Use the local microphone for audio input.

When the app on the emulator calls related APIs, the audio stream information in the following table is recommended to ensure clear and smooth audio quality.

| Audio Stream Information | Recommended Configuration |
| --- | --- |
| samplingRate | 48000 Hz |
| channels | 2 |
| sampleFormat | Signed 16-bit integer |
| encodingType | PCM encoding |

#### Camera

Since DevEco Studio 5.1.0 Release, the emulator supports the use of the local computer's camera. For example, by calling the APIs provided by Camera Kit, you can implement photo capture and camera preview on emulators. Using Scan Kit, you can implement barcode/QR code scanning on emulators running API version 20 or later. For other Kits that depend on camera capabilities, refer to the emulator support information in their respective Kit introductions.

The development steps for using the camera on the emulator are as follows:

1. Ensure that there is an available camera on the local computer. Since version 26.0.0, external USB cameras are supported, but only 720p cameras are supported.
2. The app calls the relevant APIs provided by the corresponding kits to implement functions such as preview, photo capture, and code scanning using the computer-hosted camera.

- When developing camera features using an emulator, use the following camera configuration: RGBA_8888 format and 1280 × 720 resolution.
- In external USB camera scenarios, if the USB camera is plugged or unplugged during use, you need to clear the app data and restart the app in the emulator for the USB camera to be recognized again.

For camera-less scenarios, the Emulator supports the virtual camera feature since version 26.0.0. By loading the preset image as the camera input source, you can fully simulate the camera capture pipeline in camera-less environments, completing camera-related app development and debugging.

1. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/DA-8IED_Sei9lPmZod9cxA/en-us_image_0000002793022184.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=091C2FD563F793E65334AD6E58FF769E411300D197BC2F5A50661051AFCBD754) on the extensions menu of the emulator to open the Virtual Camera Setting page. Upload an image that meets the specifications as the preset image. The uploaded image will be cropped to 720p. For image upload specifications, refer to the on-screen prompts.
2. Call the camera capture API in your app. When the camera is launched, the camera preview displays the preset image. Perform a capture. The app retrieves the preset image and saves it to the specified output path.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/j4koips5QkOYHaLOsGQ45g/en-us_image_0000002821742175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4543CBBCE4253575A23C8DEF1CD9845C79D3354F0AF654267419B9EFF7D77CBB)

#### Crown

The wearable emulator can emulate the crown functionalities.

- Clicking the crown with the mouse: navigates to the watch face or home screen based on the current page.
- Double-clicking the crown with the mouse: accesses the multitasking management page.
- Scrolling the mouse wheel on the screen: simulates crown rotation. Since version 26.0.0, you can also use the mouse wheel in the crown area to simulate crown rotation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/8ndt2932RUiH9UiYbDjrFQ/en-us_image_0000002793022140.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C65A14AB496E559E2757ABF27F8776D74862723DD0767397161E9D3545655AB)

#### Settings

The Emulator supports theme and language settings, as well as configuration of the screenshot save path. Open the extensions menu and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/10N9HSgpTT2CpSVbjdXeug/en-us_image_0000002821742231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEFA7A88685A3DF698EA901011001A1C94F5BE05BAC974AB1F371F1C29F9DF6E) to open the settings panel.

- Theme: Supports both light and dark themes.
- Language:
  - UI Language: Sets the language of the emulator toolbar. Since DevEco Studio 6.1.0 Beta2, the UI language setting takes effect for all emulators.
  - OS Language: Since DevEco Studio 6.1.0 Beta2, you can set the language in the emulator image. The OS language setting here has the same effect as the language setting in Settings > System of the emulator.
  When the emulator is started for the first time, the UI language and OS language of the emulator are initialized based on the current system language of the host computer. If the computer's system language is not within the emulator's supported language list, English is used as the default language.
  To reset the OS language, click **Wipe User Data**. The UI language cannot be reset and can only be modified again.
- Screenshot save location: Sets the save path for screenshots taken using the screenshot function in the emulator toolbar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/ejALlVOtRu61Ef4BjPrgvQ/en-us_image_0000002821742255.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D78967EB4944649B6CA86983FDEC6296FFACB0B15E4B5733359FDBD22069F599)

#### Multi-Screen

Since DevEco Studio 6.0.0 Beta1, the Emulator supports the multi-screen mode. This allows you to create multi-screen emulators with different screen resolutions and DPIs from a single base image, facilitating rapid testing of UI layouts and other elements across different screen configurations.

#### Constraints

- Screen rotation and multi-screen capabilities are mutually exclusive and cannot be used simultaneously.
- In multi-screen mode, secondary screens do not support the picture-in-picture (PiP) functionality or mouse wheel operations.
- The multi-screen mode is available for phone emulators.
- Since DevEco Studio 6.0.1 Beta1, tablet emulators support the multi-screen mode.
- Since version 26.0.0, telematics device emulators support the multi-screen mode. For details, see Multi-Screen Capability of Telematics Device Emulators.

#### Adding a Screen

1. Start the emulator and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/sH4UssX5RMiHjwILiEuRDg/en-us_image_0000002821822233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=11ACD9770510F6F85161B3DA5CD53E7E75E9D475EB04D2B759FC9676A8829C0B) in the toolbar to open the multi-screen management UI.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/IM2mHQzBTwSvlLC5exxxvA/en-us_image_0000002821742181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F2665A43E82EAF19832C8530C4A50BEF0ACD4E168B5F4817D948D5DF03E045E)
2. Click Add, select a product model (such as Mate series, Pura series, and nova series), and click Apply to add the corresponding screen.
  By default, all screens are dragged and scaled together as a group. To drag and scale individual screens separately, check the option **Secondary displays are shown in separate windows** on the UI and click **Apply**. This feature is supported since DevEco Studio 6.0.1 Beta1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/MIC29MX5TVma7tdDF9nbdw/en-us_image_0000002792862252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F135F7B5C5BF81F5C044CBFD73D03CA7A95013BE4445D0FC2FAE50407EF17178)
3. To start an app simultaneously on multiple screens, set launchType in module.json5 to multiton as prompted. For details, see UIAbility Launch Type.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/BXu2LqMbSam7BBuSIB5RSA/en-us_image_0000002792862302.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD95A06BE3C3D8054606FAB08A6077676A1C9A2BE22E37A51755CA36A72D85FA)

#### Modifying Screen Parameters

To customize the screen resolution, DPI, or size, you can modify the screen parameters on the multi-screen UI (valid ranges are provided as prompts) and click **Apply**.

- Width: width, in pixels.
- Height: height, in pixels.
- DPI: pixels per inch. A higher DPI indicates that more pixels are occupied by UI components, leading to sharper details.
- Size: diagonal length of the screen, in inches.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/3IyWR8HJRVOZTNH8HfhGQA/en-us_image_0000002821822207.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=168CCE237E3D88627F4B5583C292208E7201273F787E7EE64FB7A9098BD21B5E)

#### Using a Secondary Screen

- Click the secondary screen, and then click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/y8scIIjsQv2m1grabVHS8g/en-us_image_0000002821822181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=24A07090FF753BB0833F12614A0044DFDE9411B8D1C5E929BAFEB4D087DC7D9C) in the emulator toolbar to navigate back. The ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Hyi1LpKaQ6aI-j43KcfTVg/en-us_image_0000002821822099.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=803540DE44FC66B85D11640C973C20C3668EB3FDFF90BAECF69DBFA84226D3BE) and ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/hJaHJJdnTZa8tnnzRYpGdw/en-us_image_0000002793022240.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5517F8DC841ED112E6B98DCA2ACC949E22A4D215CE0D5A256CCFE326834E415) buttons are not supported on secondary screens.
- Swipe up from the bottom of a secondary screen to clear the current app.

#### Deleting a Screen

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/tsoDUx16QMyN5RaCfFntQQ/en-us_image_0000002793022302.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=66C0B45A0B3B54C8BED3C22092CDC0814A9C50BBD75D6DED64DEF4E70E1E34CA) on the multi-screen UI, and click **Apply** to delete a screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/-7LhSrXdS7qtDCwQJeJs_g/en-us_image_0000002793022210.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AB19C9173BF19AA2A643B00868820C7E79175FAA01B6ECD55A6042B68A2466F)

#### Using HiCar

Since version 26.0.1, phone emulators support HiCar projection. With the multi-screen UI, you can simulate the development scenario where a phone is connected to a head unit, helping your app adapt to the HiCar mode

**Constraints**

- HiCar is available only for bar phones and cannot be used together with the function of adding a secondary screen.
- Only one HiCar display is supported, which moves and scales together with the primary screen as a whole.
- In HiCar mode, the rotation function is unavailable, and the extended screen does not support PiP or mouse wheel operations.
- This feature is available only in the Chinese mainland.

**Adding a HiCar display**

1. Start the emulator and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/mmo5wjpbQ32Ao24bIGZEkQ/en-us_image_0000002821822255.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=75BD49D488921374F869369D23CAF8C39508A975BF3486AA414EBD60E1D160EA) in the toolbar to open the multi-screen management UI.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/W_NQ6b-CSUu_cp5jzFp3aw/en-us_image_0000002793022162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EBC3CB5EC8F422401B6F500B34D5634C776AD5EE8E427B637E8DD57BD5B5E4F)
2. Select the HiCar mode and click Add. You can add the default HiCar display or customize the display parameters. Directly modify the display parameters on the multi-screen UI (valid ranges are provided as prompts) and click Apply.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/Zkfi_ZL7Rt-9XMQUw_DVjg/en-us_image_0000002793022230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=150D484C5F91A8ED8268AEA157E071ABE3AC1931D29280DC048940795383CFB4)
3. After the HiCar display is created, you can start app debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/FErAoujoTNCYgVIy73yFEA/en-us_image_0000002821822133.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB4F71A0299643C535B36CFD527AC73491C9C590BADB7A7A48F062CB16BC2DCE)

#### Multi-Screen Capability of Telematics Device Emulators

Since version 26.0.0, telematics device emulators support the multi-screen capability. By adding a secondary screen, you can simulate scenarios with a cockpit main display and a front passenger display.

When creating a telematics device emulator, you can add or delete screens. For details, see [Creating an Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-create). After a screen is added, the secondary screen is automatically displayed when the emulator is started.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/DMT8NSiPSE-jLnTTX_TLKg/en-us_image_0000002821742169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF6149E3F4492E287CE70D0E4F0BE8A3328941FE0B27A9C2DF21BB5F9DDC27C4)

Each screen of the telematics device emulator corresponds to an independent user. Operations on the main and secondary screens are independent of each other. For example, app installation, debugging, and uninstallation must be performed independently on each screen.

- App installation: You can install apps on both the main and secondary screens simultaneously via drag-and-drop, or install them separately using hdc commands with the -u parameter specifying the user ID (100 for the main screen and 101 for the secondary screen).
- App debugging: By default, debugging is performed for apps on the main screen. To debug apps on the secondary screen, perform attach debugging separately.

After adding a screen, if you do not need to show the secondary screen during usage, click the multi-screen button ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/McBZvO-xQEe_vtDdUily4g/en-us_image_0000002821742141.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D65E0E5EE41ABCDF04E6A1C0B388B59F9E18811D544569818205A16FE47C087) on the emulator toolbar, clear the checkbox for the corresponding screen, and click **Apply**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/q37JMQ-5SECIxhzOu3cvxw/en-us_image_0000002821822085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=80CD1ECA8461588EA70759F7CC00A04FF582A4F25B273E142E4CF1DA7A9F77F4)

The telematics device emulator supports two layout modes: page-style stacked layout and tiled layout. Switch between them via the multi-screen button on the toolbar, and click **Apply**.
