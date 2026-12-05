---
title: "Deploying an Emulator Offline"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-no-network
fileName: ide-emulator-no-network
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator"
updated: "2026-12-03 06:51:10"
---
# Deploying an Emulator Offline

If you are using a computer without Internet access, set up the development environment by following the instructions below.

**On a computer with Internet access**

Download and install DevEco Studio, then download the required emulator image. For details, see [Creating an Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-create).

For example, to download a phone image on a Windows computer and specify the save path as **D:\Sdk**, the actual full image path would be **D:\Sdk\system-image\HarmonyOS-xxx\phone_all_x86**.

If the save path is not specified, use the default path. For details, see [Creating an Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-create).

**On a computer without Internet access**

1. Copy DevEco Studio and the emulator image files to the offline computer. The subfolder path for the image files (such as system-image\HarmonyOS-xxx\phone_all_x86) must be consistent between the computers with and without Internet access.
  Create a directory (such as **D:\No-network\Sdk**) on the offline computer to store the copied image files. Under this directory, create a subfolder for the image files **system-image\HarmonyOS-xxx\phone_all_x86**, and copy all files from the **phone_all_x86** folder on the computer with Internet access to this subfolder path on the offline computer.
2. Create an emulator on the offline computer. During creation, change the image path to the one used in the previous step (such as D:\No-network\Sdk). For specific steps, see Creating an Emulator. Once created successfully, the emulator is ready for use.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/bLlbVCnYTk-s5CHda4pFLg/en-us_image_0000002821741951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5EE8EBF3BCAA7DEC9CD217873F376027FBDC9599F0A4BA977BFDC9E9613A7F9)
