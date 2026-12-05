---
title: "What should I do if the MacOS cannot identify hdc commands?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-42
fileName: faqs-performance-analysis-kit-42
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:55"
---
# What should I do if the MacOS cannot identify hdc commands?

1. Solution for problems related to environment variables:
  1. Click the apple icon on the top left of the screen and choose System Settings > Users & Groups.
  2. Hold down the Ctrl key, click the user account name in the left pane, and select Advanced Options.
  3. Select /bin/bash from the Login Shell drop-down list to set bash as the default shell.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/uNkmRZkMTWubeKi3nJDcSw/en-us_image_0000002194318532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=2025242252BBB77F7252B0D3D736352210FC12D3AC89F5D8628667A4AFF8CD1C)
2. Solution for problems not related to environment variables:
  1. Open the terminal and input cd ~.
  2. Run the sudo vim.bash_profile command to edit the file.
  3. Input the following at the bottom of the file:
    export PATH=${PATH}:Sdk/default/base/toolchains
    Press **Esc** to exit, and input **:wq** to save the settings and exit.
  4. Run the source.bash_profile command to load environment variables.
  5. Run hdc -v. If the version information is displayed, the hdc command can be used.
  **Reference**
  [FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc#faqs)
