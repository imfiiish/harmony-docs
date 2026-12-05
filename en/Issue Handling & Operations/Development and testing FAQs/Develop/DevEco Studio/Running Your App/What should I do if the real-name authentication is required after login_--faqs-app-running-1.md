---
title: "What should I do if the real-name authentication is required after login?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-1
fileName: faqs-app-running-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:17"
---
# What should I do if the real-name authentication is required after login?

**Symptom**

To use the local Emulator, you need to sign in with a developer account that has completed real-name authentication. If the account has not been authenticated, the local Emulator will remind you to complete real-name authentication.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/W2Dp7sWLQ_euzjZJHOwaSw/en-us_image_0000002194158868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFD0375D7E3726F0AD8C73D0D71E78E7D1D5E4BDBA428C1101F5FCD532D8348C)

**Solution**

The possible causes are as follows:

- If you haven't performed real-name authentication, perform the following steps.
- If your real-name authentication result has not taken effect yet, perform step 4 to clear the browser cookies and try again.

1. Click **Verify Identity** to go to HUAWEI Developers for real-name authentication.
2. Perform real-name authentication as prompted. For details, see [Identity Verification](https://developer.huawei.com/consumer/en/doc/start/ibca-0000001062388135). Individual developers can perform authentication using their bank card or ID card.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/6ruODlzARZKT7EoxYcVs3g/en-us_image_0000002194318476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBA12A670931A767AFEF6FCD77B017B9E1A74234A856CB672D152F3F3CFF78CD)
3. After the authentication is complete, click the profile picture in the upper-right corner of the DevEco Studio UI, click **Sign out**, and log in to DevEco Studio again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/CdfazpdTTDih0RstUCEs7A/en-us_image_0000002194318480.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5999047393C1B8DD1E33386C92A6372CF4189E53C539918183B6177BD0E9701)
4. (Optional) If the system still prompts you to perform real-name authentication after you have done it, clear the browser **Cookie** (by pressing **Ctrl+Shift+Del**) and try again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/7RNLK8dGRDOF8G_D_FxrqA/en-us_image_0000002229604249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=B42B3B143F96345D1E576F61534606AC60CC99DAE19ED70B8EAF2946D5CD4A06)
