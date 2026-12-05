---
title: "What should I do if an error is reported when sdkmgr downloads the development package in commandline-tools-linux during pipeline setup?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-76
fileName: faqs-compiling-and-building-76
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What should I do if an error is reported when sdkmgr downloads the development package in commandline-tools-linux during pipeline setup?

**Symptom**

When the **commandline-tools** tool is used on Linux, the message "Failed to request URL https://devecostudio-dre.op.hicloud.com/sdkmanager/v5/hos/getSdkList" is displayed. Check whether the network connection is normal and ensure that the URL can be accessed. If the network is normal, update the **commandline-tools** tool to the latest version.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/bNvstvz3RNWVvrX5Uz7A4g/en-us_image_0000002229603881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EBA679EC26B3015408942258A6CAC3B3ABD9A723FDD01982DE7D5E4E499F192)

**Solution**

This issue occurs when the Linux country code is not set to China.

You can perform the following steps to resolve this issue.

1. Go to the folder where the sdkmgr script is located: *${Root directory of the command line tool}*/sdkmanager/bin.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/TpBPNyfORE2JawRIvF7BnA/en-us_image_0000002194158460.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1431F2C28661CE3AD1115A4FA2318F96CD9F2B89D436C5B50582464D03EE1C5)
2. Open the sdkmgr file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/hkGqiL-9QKKtRgWouGS2Ug/en-us_image_0000002229603849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=1421DD1C0B4F027CA0F90C472FB9A1AE91A05170227E1162C350AEE214913F21)
3. Add -Duser.country=CN after -Dfile.encoding=UTF-8 in the last line of the file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/bZHWkBU9T_CvCDP6f90CmQ/en-us_image_0000002194318088.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=32427C4FC16799E8D37415471EA2BB9C6BCF40C390D29121E2061F81D0AD1404)
4. Save the modification and run the sdkmgr command again.
