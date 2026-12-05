---
title: "Setting Up the Development Environment Offline"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-no-network
fileName: ide-no-network
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup"
updated: "2026-12-03 06:50:20"
---
# Setting Up the Development Environment Offline

If you are using a computer without Internet access, set up the development environment by following the instructions below.

#### Installing hypium

As the project-level **oh-package.json5** file in the project templates has Hypium configured as a dependency by default, you need to install Hypium. If you have other dependencies configured, you can follow similar steps to install them.

On the computer that has Internet access, create an empty folder (for example,

third_library

) and in it create the

oh-package.json5

file. Add Hypium under

dependencies

in the file. The sample code is as follows:

```
{
  "dependencies": {
    "@ohos/hypium": "1.0.18"
  }
}
```

[Configure environment variables and open the CLI](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commandline-get#section17776863449). Run the **ohpm install** command to generate the **oh_modules** folder and the **oh-package-lock.json5** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/F6kK-VtURaOMivTnFFywDA/en-us_image_0000002821743869.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=D532D75182F2DDBF3B394633ED979AD5931B93A2B8025900677AD82EAC70A435)

Copy the **oh_modules** folder and the **oh-package-lock.json5** file to the root directory of the project on the computer where Internet access is denied.

The ohpm versions must be consistent across environments with or without Internet access; otherwise, the **oh-package-lock.json5** file may not take effect due to version mismatch.

#### Installing a Third-Party Library

You can install a third-party library using either of the following methods:

- Method 1: Use ohpm-repo to set up a private repository, publish the required third-party library dependency to that repository, and replace the value of registry in the .ohpmrc file with the private repository address.
- Method 2: On the computer that has Internet access, create an empty folder (for example, third_library) and in it create the oh-package.json5 file. Add the third-party library dependency to the dependencies in the file:
  ```
  {
    "dependencies": {
      "@ohos/hypium": "1.0.17",
      "@ohos/lottie": "^2.0.0" 
    }
  }
  ```
  Open the CLI and run the **ohpm install** command. The **oh_modules** folder and the **oh-package-lock.json5** file are automatically generated.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/qNcSy9OqTlGCFozNL2Pclw/en-us_image_0000002821823875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF63E42371CDAF3469EA3B45629EBA16C3274A554313AEF1E3679FC9A4E64F71)
  Copy the **oh_modules** folder and the **oh-package-lock.json5** file to the root directory of the project on the computer without Internet access.
  When using method 2, ensure that the ohpm versions are consistent across environments with or without Internet access; otherwise, the **oh-package-lock.json5** file may not take effect due to version mismatch.

#### Deploying an Emulator

For details, see [Deploying an Emulator Offline](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-no-network).
