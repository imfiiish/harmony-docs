---
title: "What should I do if the Allow button is not displayed and browser does not redirect after entering a HUAWEI ID?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-3
fileName: faqs-signature-service-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:19"
---
# What should I do if the Allow button is not displayed and browser does not redirect after entering a HUAWEI ID?

**Symptom**

After you enter an authenticated HUAWEI ID on the browser, the **Allow** button is not displayed and the browser does not redirect.

**Solution**

This issue is caused by a compatibility problem with the browser. It is recommended that you use the Chrome, Internet Explorer 11, or Safari browser which has been proofed to be compatible. You can set the default browser to one of them.

1. Set or change the default browser.
  - Windows: Take Windows 10 as an example. Choose Control Panel > Programs > Default Programs > Set your default programs to change or set the default browser.
  - macOS: Take macOS 15 as an example. Choose System Preferences > General > Default web browser to change or set the default browser.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/Hq9KIuF-Tly8RPlh5FBQ7g/en-us_image_0000002523427811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C750C07EF414F12FD65F97B0884965DE51BF93E260AEE2E2E99DB67A445A52C)
    If the Safari browser is used, choose **Safari** > **Preferences** > **Privacy** and deselect **Prevent cross-site tracking** and **Block all cookies**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/eIB_LC-XTWidschli3aWZQ/en-us_image_0000002491108268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5CC37AAA81BD991C7566ACBA0CA48993C39E215C06F4928D15D3B15079E6A11)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/UkbsuDK-QtmCjlrfoxC91Q/en-us_image_0000002523268149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE6CEB2662F407972694060DAA67DBF1DCBE99CA2D5F1CD7D5BF500D28586A1B)
2. On the DevEco Studio page, click **Cancel** and perform login authorization again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/HrBUvLDnSWGehBuCTwkVnA/en-us_image_0000002229603917.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=8594D14369D574AE6225327383158C8ED027756F12E3BE41E401B8233ECFDED1)
