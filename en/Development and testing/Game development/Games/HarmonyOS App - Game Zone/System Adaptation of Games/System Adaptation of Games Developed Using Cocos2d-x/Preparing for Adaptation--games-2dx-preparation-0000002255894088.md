---
title: "Preparing for Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-preparation-0000002255894088
fileName: games-2dx-preparation-0000002255894088
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x"
updated: "2026-11-17 12:20:03"
---
# Preparing for Adaptation

#### Tool Preparation

#### Preparing the Cocos2d-x Environment

1. Download the engine and sample code.
  Open the [Cocos2d-x code repository](https://github.com/cocos2d/cocos2d-x/) on GitHub, copy the SSH link of the code repository, and run the **git clone** command to copy the code repository files to the new project directory.
2. Download the dependency code.
  1. Go to cocos2d-x/external, open the config.json file, and view the dependency information.
  2. Search for the dependency repository in the Cocos2d-x project and select the corresponding version.
  3. Copy the SSH link of the code repository and run the git clone command to copy the dependency code to the cocos2d-x/external folder.
3. Download the project template.
  1. Go to cocos2d-x/tests and click proj.oh to go to the home page of the HarmonyOS template project code repository.
  2. On the code repository home page, select the version information, copy the SSH link of the template project code repository, and run the git clone command to copy the code repository files to the corresponding directory of the local project.
  3. Add the cpp-tests, lua-tests, and js-tests template project files in sequence.
  4. Modify the cmakelist file in the js-tests/project directory.

After the preceding steps are complete, the Cocos2d-x environment is ready.

The **Classes** directory in the **cpp-tests** directory contains the source code of the C++ sample project. The entry of the corresponding HarmonyOS project is the **proj.oh** directory in the **cpp-tests** directory.

#### Installing DevEco Studio

1. Go to Download Center, sign in with your HUAWEI ID, download the latest version of the DevEco Studio (Release) tool, and verify the tool's integrity by following the instructions in Tool Integrity.
2. Diagnose the development environment.
  To initiate this process, simply click **Diagnose** on the welcome page, or choose **Help** > **Diagnostic Tools** > **Diagnose Development Environment** from the menu bar on the project page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/o4H1l8ZnQyCeBrsIY_LfnQ/en-us_image_0000002635185112.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A913F8ECB0D9064C03D2F7EE10BD4B4D2D3076068619B02A00B48D34BBAF98D)

#### Knowledge Preparation

#### Learning ArkTS

ArkTS is the official high-level language for game development. ArkUI provides a comprehensive infrastructure for game UI development, including a simple UI syntax and a wide range of UI functions. For more information about ArkTS, please refer to [Learning ArkTS](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/learning-arkts).

#### Understanding the Stage Model

Understanding the stage model helps developers better understand the architecture and design of applications, and gain a clearer understanding of the application package forms in different phases, improving the development efficiency and performance of HarmonyOS 5.0 and later versions. For more information about the stage model, please refer to [Stage Model Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-models).

#### Preparations in HarmonyOS Developer Center

#### Registering a Developer Account

If you do not have a Huawei developer account that has passed identity verification, register a developer account and complete identity verification. For details, please refer to [Registration and Verification](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148).

#### Creating a Project and Adding a Game to the Project

Go to HarmonyOS Developer Center and create a game app. For details, please refer to [Creating a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506). Relevant parameters need to be set as follows:

- App type: Select HarmonyOS app.
- Level-1 app category: Select Game.

It is recommended that the name of the game package for official release not contain words such as **test** and **dev**.

#### Obtaining the Game Package Name

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, select a project and a game under the project from the project list, and obtain the game package name.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/pXNpFSTrQNO0yH9XrJhusg/en-us_image_0000002818040757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F6A4E7418A774001F8B63760D47A3F47C28D16B31D9A3E601F4C87B599DE26F)
