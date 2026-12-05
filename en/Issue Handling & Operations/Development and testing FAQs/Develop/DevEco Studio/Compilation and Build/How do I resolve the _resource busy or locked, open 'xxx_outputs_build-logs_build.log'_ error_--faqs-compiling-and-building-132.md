---
title: "How do I resolve the 'resource busy or locked, open 'xxx\outputs\build-logs\build.log'' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-132
fileName: faqs-compiling-and-building-132
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "resource busy or locked, open 'xxx\outputs\build-logs\build.log'" error?

**Symptom**

After DevEco Studio is upgraded to version 5.0.3.403, opening a historical project sometime results in the following error message "resource busy or locked, open 'xxx\outputs\build-logs\build.log'."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/1VrM22wbS1KO2wUx70ndZA/en-us_image_0000002194158364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B8B9EF83A3FB09280521694DED1FA99F0A05CFA243A5983933DD6E7292CCDD3)

**Possible Causes**

The error is likely due to a conflict in log writing during initialization, where the **build-log** file in the **.hvigor** directory is being used by another process.

**Solution**

- Method 1: Click Sync Now at the top of the editor window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Lf5IXtjsSI6Bmf6yYPVf7w/en-us_image_0000002194317984.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCC963F19004BF9F09C4DFCADAABCD419B3801059B5D29B2C35699D482FEAA55)
- Method 2: Choose File > Sync and Refresh Project from the toolbar.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/KHHUghOwQdCd1aKkzrHGfg/en-us_image_0000002229758229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DE9BF356AFA0E052D80865614122981FA44A089170B043EDF049516F2A74B9E)
- Method 3: If the issue persists, manually delete the .hvigor directory in the project directory and restart the sync.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/o33qQwcZT2WjJ48vNXKWXA/en-us_image_0000002229758233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCC12CBE3C26E26138702EE13291F8908ADB7ED0569A87C33C9847E94EDF6EE6)
