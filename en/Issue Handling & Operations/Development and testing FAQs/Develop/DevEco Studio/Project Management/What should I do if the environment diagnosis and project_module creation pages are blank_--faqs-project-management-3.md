---
title: "What should I do if the environment diagnosis and project/module creation pages are blank?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-3
fileName: faqs-project-management-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:19"
---
# What should I do if the environment diagnosis and project/module creation pages are blank?

**Symptom**

The environment diagnosis window, the window for project or module template selection, or the project preview window is blank.

**Possible Causes**

These pages are rendered using JCEF. When JCEF fails to start, this problem occurs.

**Possible Cause 1**

The GPU compatibility of the JCEF window component is abnormal.

**Solution**

Disable GPU rendering of JCEF.

Resolve the GPU compatibility issue of the JCEF window component. Click the magnifier icon in the upper-right corner.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/4nAojAvdTSqAMpajBw2fEQ/en-us_image_0000002327307086.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DCBC1BAD1532797FC70A2E3F950DF4FD1EE845358DE578BFF691E192F6E7BA9)

Enter **registry** and click **Registry...** under it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/I3MNvUvdTk6EpVE2hpH41g/en-us_image_0000002327147458.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=043C210AE77F4F29D23654B4006D01FD810B5596C603448407DDA8F90FF51419)

Search for **gpu**, find **ide.browser.jcef.gpu.disable**, select it, and restart DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ReuapSVQQuOdE80n5UCq2g/en-us_image_0000002361065777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=47583EBEE1E57B342EB078ED7A7CDE0D45FFC1827879FB546648F85FA56176C6)

**Possible Cause 2**

IntelliJ IDEA is not authorized to start JCEF.

**Solution**

DevEco Studio may have insufficient permissions. In this case, find the DevEco Studio startup icon, right-click the icon, and choose **Properties** > **Compatibility**, select to run this program as an administrator, and click **OK**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/iGPNFnEOSLClPmPakxBYkA/en-us_image_0000002327319882.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D8D1745122EF179178BE8D87CB67F98771288917C513683E1EC603883C1B824)

**Possible Cause 3**

The JCEF file is missing, which may be deleted by the antivirus software.

**Solution**

Check whether the JCEF file is missing.

If the JCEF file is missing, it may be deleted by the antivirus software. As a result, the JCEF process cannot be started. Check whether the two files exist. If they do not exist, reinstall the DevEco Studio.

${DevEco Studio installation directory}/jbr/bin/server/jvm.dll

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/8Z2ancKAQey-x3GWlA8qUg/en-us_image_0000002327180308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BC213D3090F4B9B7688FEC73407CF89B1DF0AE4E999D45796AC114C0F907744)

${DevEco Studio installation directory}/jbr/bin/chrome_elf.dll

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/JD-ntalDR-2DhdGWyQbYzQ/en-us_image_0000002327341312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=98BA7FD5933C7977E5984D50A2594228937539BE82ED3154644D03A6AE4FDA23)

**Possible Cause 4**

The JCEF sandbox environment conflicts with the current computer environment.

**Solution**

The JCEF sandbox environment conflicts with the current computer environment. As a result, JCEF cannot work properly.

Click the magnifier icon in the upper-right corner.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/s9R9RH8XTYi4FKJqq-wzZw/en-us_image_0000002361164509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B49CFD51922A9B6E00FBD47DCD7BDFC1027EA45CF9B7533F4738F06385E0FA6)

Enter **registry** and click **Registry...** under it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/jqInlDc4Qqi-fb0Ochyf0w/en-us_image_0000002361164813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=496C68B7908799D0DA755FF284693D65753F6231B145B468BD52C0DD7E086A5A)

Search for **sandbox**, find **ide.browser.jcef.sandbox.enable**, deselect it, and restart DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/lhUA13jjQraZ0_cJ8h9Mxw/en-us_image_0000002361165633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=44FD27B5CA94BCD6EA69A35DF1E811320776E3076FE1FC4F223CAE096C8F2A09)
