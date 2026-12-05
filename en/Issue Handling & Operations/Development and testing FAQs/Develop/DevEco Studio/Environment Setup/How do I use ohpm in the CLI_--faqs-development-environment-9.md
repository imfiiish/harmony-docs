---
title: "How do I use ohpm in the CLI?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-9
fileName: faqs-development-environment-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:24"
---
# How do I use ohpm in the CLI?

Make sure Node.js 18 or later has been installed, and environment variables have been configured.

The default decompression path for ohpm is as follows: **<DevEco Studio installation directory>*\tools\ohpm** or **<command line tools installation directory>*/command-line-tools/ohpm**.

**Symptom 1**

After ohpm is installed on Windows, the ohpm commands do not work in the CLI.

**Solution 1**

1. On Windows, right-click **This PC** and choose **Properties** > **Advanced system settings** > **Environment Variables** > **Path**, click **Edit** to add the **bin** directory generated after the ohpm package is decompressed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/2QGaAQKjR6KCrj1-KE_huw/en-us_image_0000002229604141.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=34DD808EA2F6C6BEEFC2456078B1B0624AF3D1A00099089022D67ABCC624E500)
2. After the variable is added, restart the CLI and run the **ohpm -v** command to check the ohpm version. If the terminal outputs the version number information (for example, 1.0.0), the operation is successful.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/XjbSXH76T3C47fEd-NctIg/en-us_image_0000002194318368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=51BA12061C631800E8A3154544C1F46BF5D59D4FDF2B41380C7843C480814619)

**Symptom 2**

After ohpm is installed on Linux or macOS, the ohpm commands do not work in the CLI.

**Solution 2**

In the configuration file, add the path to the **bin** folder in the ohpm directory to the **PATH** environment variable. The following uses the macOS Zsh command line tool as an example.

1. Open the terminal and edit the **~/.zshrc** file.
  ```
  vi ~/.zshrc
  ```
2. At the end of the file, add the following line to add the aforementioned **bin** directory (**/home/tctAdmin/ohpm/bin** in this example) to the **PATH** environment variable:
  ```
  export PATH="/home/tctAdmin/ohpm/bin:$PATH"
  ```
3. Save the **~/.zshrc** file and exit the editor.
4. Run the following command to make the changes take effect, or close the current CLI and open a new CLI:
  ```
  source ~/.zshrc
  ```
5. Run the **ohpm -v** command to check the ohpm version number. If the terminal outputs the version number information (for example, 1.0.0), the operation is successful.
  ```
  ohpm -v
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/14CXfxkmROuVwIRifnzleA/en-us_image_0000002194318372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=821F5CD0A077F680EAAD3E236AC5FE28F66CB27A178DD7ADFE027C5A9B2AE740)
