---
title: "System Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-system-settings
fileName: ide-ohpm-system-settings
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:57"
---
# System Settings

**System setting** is used to manage the ohpm-repo system. Currently, the **oh-package.json5 validation rule** and **System safety** functions are supported.

#### oh-package.json5 Validation Rule

**oh-package.json5 validation rule** is used by ohpm-repo to verify the **oh-package.json5** file of the uploaded package. Currently, rules are set for the **category**, **repository**, and **name** fields.

**Whitelist of category**: If this parameter is left empty, the system does not verify the **category** field. If this parameter is set, the value of **category** must exist in the allowlist.

**Is repository required**: determines whether the **repository** field is mandatory in the **oh-package.json5** file. If this parameter is set to **Yes**, the **oh-package.json5** file must contain the **repository** field when the package is uploaded.

**Whether the name field must contain the organization**: indicates whether the **name** field in the **oh-package.json5** file must contain the organization name. If this parameter is set to **Yes**, the **name** field must contain an organization name when a package is uploaded. Otherwise, the package uploading fails.

The following figure shows the page effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/1x7EgfikT9S4btqPXKEtyg/en-us_image_0000002821743499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA1D01F37F110DC9112684388CF9D529B03E99D3C23072A54CE19B0711996321)

#### System Safety

On the **System safety** page, you can reset system password and configure whether to support anonymous access, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/_W7zNZQYR6OPo5ETNwo5FQ/en-us_image_0000002821743501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=595D12A6802EA5A9D418DEB27514DFB5D905E870A4B9193F0FE85D41B5803101)

1. Resetting the System Password
  The system password is used to re-encrypt the public key uploaded by the user in the ohpm-repo service and the network proxy password of uplinks. The system password cannot be reset when ohpm-repo is deployed across multiple instances. Click **Reset system password**. A message is displayed for you to confirm the resetting. Click **Yes**, and the password text box is displayed, as shown in the following figure. You need to enter the password of the current login account for authentication because resetting the system password is a sensitive operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/4xQ5KG6IRW2-eOfYE24Nmg/en-us_image_0000002821743495.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE3559A04D7D962B6D02B8C264F996831E070214347C7789AB005304B97147BA)
2. Configuring anonymous access
  ohpm-repo 5.0.5 and later versions support anonymous access. By default, anonymous access is enabled. To disable anonymous access, click **No** and then click **Submit**, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/RuXG60FWTM6fd1npIJfINw/en-us_image_0000002793023548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB6449E3108BD62B686D643AE2E14CCAEE667DB661BE0DF06C31B4FC48E2955A)
  - When anonymous access is disabled, users can access the package list page and package details page from the ohpm-repo management home page only after logging in. In addition, the home page does not provide a user registration option and displays only the login entry.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/2PnxYm5sQvCuHY-QgrNwBA/en-us_image_0000002793023556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1648662682C302CE76D67AE6626C1A96480F4E63BC25C5F1E0172C3BB289664B)
  - When anonymous access is disabled, ohpm cannot execute the install, info, and update commands that require the read permission if the access token authentication is not properly configured in the .ohpmrc file. The read-write or read-only AccessToken authentication information must be correctly configured in the .ohpmrc file.
  - When anonymous access is disabled, if the authentication plugin template of a version earlier than ohpm-repo 5.0.5 is used, the authentication plugin must be upgraded and the authWithReadOnly method must be added for read-only AccessToken authentication method.
