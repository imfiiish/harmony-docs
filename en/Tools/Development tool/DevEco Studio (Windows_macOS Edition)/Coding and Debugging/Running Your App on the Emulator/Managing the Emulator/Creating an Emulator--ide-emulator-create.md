---
title: "Creating an Emulator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-create
fileName: ide-emulator-create
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Managing the Emulator"
updated: "2026-12-03 06:51:15"
---
# Creating an Emulator

When Internet access is available, follow the steps below to create an emulator. For offline environments, refer to the instructions in [Deploying an Emulator Offline](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-no-network).

On macOS, you may find in the activity monitor that the memory occupied by the emulator process exceeds the configured value. However, the **Memory** metric displayed in the activity monitor does not reflect the actual physical memory consumed by the emulator process. For more details, see [FAQs About Starting and Running a Local Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-23).

#### Using a Preconfigured Emulator

Since version 6.1.0 Beta2, DevEco Studio provides preconfigured emulators that you can use directly without manual creation (if no emulator exists locally).

Currently, this feature is available only in the Chinese mainland.

1. In the device selection box, select a preconfigured emulator.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/rgMUnQfpRCawaosCAXq7aQ/en-us_image_0000002821822081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A888625127B674C44305FF523D75F141CE481A68ABAE0F16B1325B9D4842E91)
2. Download the image. If you are using the emulator for the first time, download the emulator image using either of the following methods:
  - Method 1: Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/wROJCPapSWSvEMtWm3mbvw/en-us_image_0000002792862202.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE2584D8DF5DF4EB3357980744AEFCC790AB2517ED53AE1859EB138A8FFA6838) and download the image as prompted.
  - Method 2: Choose Tools > Device Manager on the menu bar and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/xzzQiEPRQ1KTFle-oymrgQ/en-us_image_0000002821742089.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC6BE46B47167C0FD16489CB2265B2E90A2545568791A5C41BBAA12C52EB4675) to download the image.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/3dlnORJ0R7yYwdTYEsFlPQ/en-us_image_0000002821742125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0399D910A3D1924C0D2CD5EF82DF2C5BA4E73C64C82DB4DE45B7DF1E8886A539)
3. After the image is downloaded, click the run button to start the emulator, build the project, and deploy the application or atomic service in one step.

#### Creating an Emulator

If you cannot select a device type supported by the Emulator, check whether your computer environment or HUAWEI ID is in a country or region supported by the Emulator, or whether DevEco Studio has been upgraded to the required version. For details about the countries and regions supported by the Emulator and the earliest supported versions for each device type, see [Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-devicetype).

1. Choose **Tools** > **Device Manager** from the menu bar, and click **Edit** in the lower right-corner to set the storage path (**Local Emulator Location**) of the emulator instance. On macOS, emulator instances are stored in **~/.Huawei/Emulator/deployed** by default. On Windows, emulator instances are stored in **C:\Users\*xxx*\AppData\Local\Huawei\Emulator\deployed** by default.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/bGv0eDKbRsClq29yDiBhQw/en-us_image_0000002821822129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E0553602EE044000C7B79595F9B423178ED095A1E7A4788F0EE5EAE5C00E6DC)
2. On the **Local Emulator** tab, click **New Emulator** in the lower-right corner to create an emulator.
  On the emulator configuration page, you can select a default device template. If this is your first time using the device, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/wIfzjjFZRveHyxCUjBmOzw/en-us_image_0000002821742061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=5132D8127C7697490977994483D25171E11A9106CFA98DCBCED629F576F960BC) on the right of the device to download the emulator image. You can also update or delete the emulator image for different devices on this page.
  Click **Edit** to set the path for storing the image files. By default, these files are stored in **~/Library/Huawei/Sdk** for macOS and **C:\Users\*xxx*\AppData\Local\Huawei\Sdk** for Windows.
  If the configuration page is not displayed properly (for example, the device list is empty), close DevEco Studio, go to the **~/Library/Huawei** directory (or **C:\Users\*xxx*\AppData\Local\Huawei** on Windows), and delete the **DevEcoStudio*x.x** folder (for example, **DevEcoStudio6.0**; the exact folder name depends on the installed DevEco Studio version) to clear the cache.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/a9cJEkduTVSEORheQKOdMA/en-us_image_0000002792862140.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=07F11AFCF053975BB9EBF30B778CDED10466BB6C39E323EFF3B2DAC9CE0743AD)
3. Click **Next** and set device parameters.
  - Name: name of the emulator.
  - Screen Profile: profile that defines screen-related parameters for a device. Since DevEco Studio 6.0.0 Beta1, certain devices support selection of preset device configurations or custom screen configurations. For details about the supported devices, see Customizing the Virtual Device Screen. You can select a preset device configuration from the drop-down list or click Customize to define your own configuration. In custom mode, you can modify the screen size, resolution, and DPI by following on-screen prompts.
    For telematics devices, you can also add or delete screens. For details about the multi-screen capability, see [Multi-Screen Capability of Telematics Device Emulators](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-more-features#section5710121118389).
    - Screen size: diagonal length of the screen, in inches.
    - Resolution: resolution, including the width and height, in pixels.
    - DPI: pixels per inch. A higher DPI indicates that more pixels are occupied by UI components, leading to sharper details.
  - Boot options: boot mode of the emulator. This field is supported since DevEco Studio 6.1.0 Beta1.
    - Cold boot: cold start, which restarts the emulator as a full power-on boot.
    - Quick boot: hot start, which loads the snapshot saved at the last shutdown during startup and restores the emulator to its previous state.
  - Memory: memory of the emulator.
  - Storage: storage size of the emulator.
  After confirming all parameters, click **Finish** to create an emulator.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/Lg2fsMzoTf-Dt75wNby05w/en-us_image_0000002792862104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=151A6ABFDB5BCAC541F92D985B91BF7A60D4A2AE6C1832C7DC861A1352C8A673)
4. Start the emulator in either of the following ways:
  - Since DevEco Studio 6.1.0 Beta2, created emulators are displayed in the device list (up to ten emulators). Select one and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/f-9X1oEcQRuADCztbPLPEA/en-us_image_0000002792862214.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=232D3A38C267A8F668DC8C8773D995F3C8D76A4B3328365B7DE8D5325FC50477) to start the emulator, build the project, and deploy the app or atomic service in one step.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/kL99Y7lRRhaN9GaZ6yeh-A/en-us_image_0000002821822069.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B155289B11B3D429455C4766E4BE49990D1D928D0A758884A799C4357307740)
  - On the Your Devices page, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/snP66wDQSO-IkV8sgiix9w/en-us_image_0000002792862092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=257AE89612774CEBBD0C0332BBB2CECF2C3BC6C1226E6964FA955AECD8865AC1) to start the emulator.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/08uUugH4T_Ovn_frlSsGYA/en-us_image_0000002821822037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CFAAEB86C0EFBE95203405AB492C0409F391A7600208C9AB620DC1360ADBEA6)
5. Choose **Run** > **Run '*Module name*'** or click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/dG-2ERjxTiWuR0MFD0LhYQ/en-us_image_0000002821742015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB7B99302433BB61F4C9A8CF01FCA4B73A0ADB3D0A53BEF87CDEBF963FCD308) in DevEco Studio.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/xvtOkv2qQJy1_cFtpWzNBw/en-us_image_0000002792862108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EABB47923CD204E94F03ED1787BB3383F9E6DCB281FFF28D99A9B9B1C06A50E)
6. Once DevEco Studio has finished building and deploying the app/atomic service, the app/atomic service can run on the emulator.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Oml06wZYTH2gRNV9OAVLVQ/en-us_image_0000002792862154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=62B8FA38C23080C4F1B300E87E46D42929D302B4DB58C2C182950C83666B011C)
