---
title: "Generating a Project of HarmonyOS 5.0 or Later"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-generate-project-0000002296123910
fileName: games-2dx-generate-project-0000002296123910
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x > Building a Project"
updated: "2026-11-17 12:20:06"
---
# Generating a Project of HarmonyOS 5.0 or Later

HAPs of HarmonyOS 5.0 or later need to be built using a DevEco project. Therefore, you need to generate a DevEco project for your game.

You can [build HAPs in DevEco Studio](#section410919387581), or [use the project build tool](#section827164516582) to automatically generate a project of HarmonyOS 5.0 or later in the Cocos game project.

#### Method 1: Building HAPs in DevEco Studio (Recommended)

On the top menu bar of DevEco Studio, choose **Build** > **Build Hap(s)/APP(s)** > **Build Hap(s)**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/nc3EO3YMRkicgkHo4FIRCw/en-us_image_0000002640904178.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=D844692AB68650343C6BC5C01D6E42E4C3CB26686F11A31724B116066CA73AC2)

Two types of HAPs will be generated in the following path:

```
Module name/build/outputs/default/Module name-default-signed.hap
```

The differences between the two types of HAPs are as follows.

| HAP Type | Development Mode | Whether a Signature Needs to Be Configured |
| --- | --- | --- |
| *-unsigned.hap | Debug mode | No signature needs to be configured. An unsigned package is automatically generated after compilation. |
| *-signed.hap | Release mode | A signature needs to be configured. A signed package is generated after the signature is configured. |

#### Method 2: Using the Project Build Tool on Windows

You can use the project build tool to automatically generate a project of HarmonyOS 5.0 or later in the Cocos game project.

#### Procedure

1. Download the OpenHarmony project build tool package and decompress it to a local PC.
  The project build tool does not support macOS.
2. Place the build.bat, gulpfile.js, and package.json files in the tool package to the same directory as the game project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/xKEsHNWcQr2WGJo-OxFnPQ/en-us_image_0000002586251673.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B1B4C95F5A3F7AC3ECA800B3814A6CA2743EE04D63BDAEEA494EFB24E1BB9E5)
3. Open the build.bat file in text mode and modify the following parameters:
  ```
  ::Set the path of the cpp-tests or lua-tests template of the local Cocos engine.
  set tempPath=D:\***\cocos2d-x-3.17.2-ohos\tests\cpp-tests
  
  ::Set the path for generating the HarmonyOS project.
  set openHarmonyPath=D:\***-client\code\proj.ohos
  
  set buildMode=ab
  ```
  | Parameter | Description |
  | --- | --- |
  | **tempPath** | Local path of the sample template in the HarmonyOS adaptation code, which is generally in the **tests** directory. If your game uses C++, set this parameter to the path of **cpp-tests**, for example, **D:\***\cocos2d-x-3.17.2-ohos\tests\cpp-tests**.If your game uses Lua, set this parameter to the path of **lua-tests**, for example, **D:\***\cocos2d-x-3.17.2-ohos\tests\lua-tests**. |
  | **openHarmonyPath** | Local path of the generated HarmonyOS project, for example, **D:\***-client\code\proj.ohos**. |
  | **buildMode** | Build mode. Set this parameter to **ab** to generate a HarmonyOS project. For details about the values of **buildMode**, please refer to [Build Mode Description](#section31998554552). |
4. Manually modify the game-related configuration in .\proj.ohos\entry\src\main\cpp\CMakeLists.txt based on the actual situation of the game. For example, add links to third-party game libraries and configure special compilation options.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/MPwrsVjQRDuqvh_Ao1ohuw/en-us_image_0000002555851712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAA299777B6111F7ABDC5295ACA9B7A97E435E75C8F1D3D2C6553FF3ACBA86D1)
5. Manually modify the SDK path configuration in .\proj.ohos\local.properties.
  - nodejs.dir: local installation path of Node.js, which can be viewed under File > Settings > Build, Execution, Deployment > Node.js and npm in the DevEco project.
  - hwsdk.dir: local installation path of the HarmonyOS SDK, which can be viewed under File > Settings > SDK.
6. Double-click build.bat.
  After **build.bat** is executed successfully, view the generated project of HarmonyOS 5.0 or later in the specified directory.

#### Build Mode Description

| Value of buildMode | Implemented Function |
| --- | --- |
| buildMode=a | Copy the project of HarmonyOS 5.0 or later from the engine sample. |
| buildMode=b | Download and install the Gulp dependency and execute **gulpfile.js**. |
| buildMode=c | Perform automatic signing and generate a HAP package. |
| buildMode=ab | Copy the project of HarmonyOS 5.0 or later from the engine sample.Download and install the Gulp dependency and execute **gulpfile.js**. |
| buildMode=bc | Download and install the Gulp dependency and execute **gulpfile.js**.Perform automatic signing and generate a HAP package. |
| buildMode=abc | Copy the project of HarmonyOS 5.0 or later from the engine sample.Download and install the Gulp dependency and execute **gulpfile.js**.Perform automatic signing and generate a HAP package. |

#### Project Structure of HarmonyOS 5.0 or Later

Open a project of HarmonyOS 5.0 or later in DevEco Studio. The project directory structure is shown as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/2uSR9ndBSaKqWqxUU_uJrQ/en-us_image_0000002654349774.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=7320681B135ACCAEB363BE5ABBEE1DC998A79374EF8F92C4A276945F557C3E67)
