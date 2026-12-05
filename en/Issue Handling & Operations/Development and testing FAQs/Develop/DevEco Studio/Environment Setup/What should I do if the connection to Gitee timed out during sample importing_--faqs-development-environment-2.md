---
title: "What should I do if the connection to Gitee timed out during sample importing?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-2
fileName: faqs-development-environment-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:17"
---
# What should I do if the connection to Gitee timed out during sample importing?

**Symptom**

During sample importing, the error message "Failed to connect to gitee.com port 443: Time out" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/znDV4upBS5ueRMisCOp_eQ/en-us_image_0000002229758801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B75A3B5456DFA66DEC08DA3BFBE7B3FEFA32950F5D243FA86D17491208E8A3F)

**Solution**

Check the network connection. If the network is restricted, you need to access the network through a proxy server. Perform the following steps to configure the Git proxy information:

1. Go to the Git installation directory, which is **C:\\Program Files\\Git** by default, and double-click the **git-cmd.exe** file.
2. In the displayed CLI, run the following command to configure the proxy, replacing **proxyUsername**, **proxyPassword**, **proxyServer**, and **port** with the actual proxy information.
  If the password contains special characters, such as at signs (@), number signs (#), and asterisks (*), the settings may not take effect. As such, you are advised to replace the special characters with ASCII codes and add a percent sign (%) before the ASCII codes. Refer to the following for the mapping between common symbols and ASCII codes:
  - !: %21
  - @: %40
  - #: %23
  - $: %24
  - &: %26
  - *: %2A
  ```
  git config --global http.proxy http://proxyUsername:proxyPassword@proxy.server.com:port
  ```
3. When you are done, try again to import the sample.
