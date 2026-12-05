---
title: "Downloading and Installing DevEco Studio"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-software-install
fileName: ide-software-install
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup"
updated: "2026-12-03 06:50:15"
---
# Downloading and Installing DevEco Studio

#### Downloading Software

Go to [Download Center](https://developer.huawei.com/consumer/en/download/deveco-studio), log in with your HUAWEI ID, download DevEco Studio, and verify the tool's integrity by following the instructions in **Tool Integrity**.

Follow the steps below to install DevEco Studio, depending on the operating system you are using.

#### Windows

#### System Requirements

To prepare for installation, make sure your computer meets the following requirements:

- Operating system: Windows 10 (64-bit) or Windows 11 (64-bit)
- Memory: 16 GB or above
- Hard disk: 100 GB or above
- Resolution: 1280 x 800 pixels or higher

#### Installation Procedure

1. After you have downloaded and decompressed the installation package, double-click **deveco-studio-xxxx.exe** in the package. In the dialog box shown below, choose a destination for the installation, either by keeping the default path (**C:\Program Files**) or by clicking **Browse…** to select a different path. Then click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/VmiOH0XXRSuTfjC1VZ3Ueg/en-us_image_0000002821822763.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=34BFDBBCCA2A0B0FC5BACB2795EA77689F3EF2EF9466E6F9D71287559D788E5E)
2. Select **DevEco Studio** under **Create Desktop Shortcut** and click **Next** until the installation is complete.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/tF4zmzzLSYa8bz3qb2YRcQ/en-us_image_0000002793022816.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=F48CE21DD3C1716C0054F0A7FB3EC676814DE03330768D3F0933110CAE2979BB)
3. Click **Finish**. After the installation, check and set up the development environment as instructed in [Setting Up the Proxy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-environment-config).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/_BUeyrf1R7aP6Wwkitc2fg/en-us_image_0000002821742753.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=036A903F57E0DCE712EB85ACC65DE77F6F50CDEEFD85D48160E1BD4966C8D0C5)
  - DevEco Studio offers an out-of-the-box development experience, integrating the HarmonyOS SDK, Node.js, Hvigor, ohpm, and Emulator into a single package, simplifying the installation and configuration process of DevEco Studio.
  - Since the HarmonyOS SDK is embedded in DevEco Studio, there is no need for separate downloads or configurations. You can find the HarmonyOS SDK in the DevEco Studio\sdk directory under the DevEco Studio installation path. For OpenHarmony app development, download the OpenHarmony SDK under File > Settings > OpenHarmony SDK.
  - If the Import DevEco Studio Settings dialog box is displayed when you run DevEco Studio for the first time, select Do not import settings and click OK.

#### macOS

#### System Requirements

To prepare for installation, make sure your computer meets the following requirements:

- Operating system: macOS (x86) 11/12/13/14/15/26 or macOS (Arm) 12/13/14/15/26
- Memory: 8 GB or above
- Hard disk: 100 GB or above
- Resolution: 1280 x 800 pixels or higher

#### Installation Procedure

1. On the installation page, drag **DevEco-Studio.app** to the **Applications** folder and wait until the installation is complete.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/bJS9x_q8RzCEmzW4r-Zg5w/en-us_image_0000002821822759.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=41A06BA2E78768480C65C01BB0767553AAC5B3DD169F065E3F6D96F161018AF0)
2. When the installation is finished, check and set up the development environment as instructed in [Setting Up the Proxy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-environment-config).
  - DevEco Studio offers an out-of-the-box development experience, integrating the HarmonyOS SDK, Node.js, hvigor, ohpm, and Emulator into a single package, simplifying the installation and configuration process of DevEco Studio.
  - Since the HarmonyOS SDK is embedded in DevEco Studio, there is no need for separate downloads or configurations. You can find the HarmonyOS SDK in the DevEco Studio\sdk directory under the DevEco Studio installation path. For OpenHarmony app development, download the OpenHarmony SDK under DevEco Studio > Preferences/Settings > OpenHarmony SDK.

#### Diagnosing the Development Environment

DevEco Studio comes with a diagnostic capability to check whether your development environment is fully set up. To initiate this process, simply click **Diagnose** on the welcome page, or choose **Help** > **Diagnostic Tools** > **Diagnose Development Environment** from the menu bar on the project page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/8tnK9WQ5SPOV6VnYbc4CUQ/en-us_image_0000002821742759.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=749ECF73A73A2FE7E973C32E4F90D2B0F8C58200A5E5A151466647A7C2C61C63)

The diagnosis items include the computer configuration, network connectivity, and installation of dependent tools. Fix the failed items, if any, based on the provided suggestions.

#### Enabling the Chinese Localization Plugin

Currently, this feature is available only in the Chinese mainland.

- Since DevEco Studio 6.0.0 Beta1, the Chinese localization plugin is enabled by default. To switch the UI language to Chinese, go to File > Settings... (DevEco Studio > Preferences/Settings on macOS) > Appearance & Behavior > System Settings > Language, select Chinese, and click Apply. In the displayed dialog box, click Restart to complete the language switch. If the Chinese language option is not available during selection, enable the Chinese localization plugin by following the steps for earlier versions, and then select it.
  In DevEco Studio 6.1.0 Beta1 and later versions, **Chinese** has been changed to **Chinese(Simplified)** (simplified Chinese).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/nqKnTmHrRduvgA_USp9PCA/en-us_image_0000002792862844.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FF5BE015F22267727F72D76D6FDEC4B9410B122D50024FE526365271998721D)

- For versions earlier than DevEco Studio 6.0.0 Beta1, go to File > Settings (DevEco Studio > Preferences/Settings on macOS) > Plugins via the menu bar, select the Installed tab, and enter Chinese in the search box. The result Chinese(Simplified) will appear. Click Enable on the right, then click OK. In the displayed dialog box, click Restart. The plugin will take effect after DevEco Studio restarts.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/9J866SkmTAacrNUPCvhkYQ/en-us_image_0000002792862846.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=4215439082BA0EA25BE0D70BF2B6A8F93A044F2CBAC62C6A78D73B4F5EA65C12)
