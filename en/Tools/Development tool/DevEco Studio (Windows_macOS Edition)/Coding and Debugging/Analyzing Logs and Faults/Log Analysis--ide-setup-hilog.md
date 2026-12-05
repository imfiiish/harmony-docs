---
title: "Log Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-setup-hilog
fileName: ide-setup-hilog
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults"
updated: "2026-12-03 06:50:35"
---
# Log Analysis

For details about how to print logs, see [Using HiLog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-guidelines-arkts).

You can choose **Log** > **HiLog** to view the real-time logs of all apps on a device. The default log information displayed in the **HiLog** window contains the following:

| Column 1 | Column 2 | Column 3 | Column 4 | Column 5 | Column 6 |
| --- | --- | --- | --- | --- | --- |
| Timestamp of the log. | Process ID and thread ID. | Service domain and tag of the log. | Application bundle name. | Level of the log. | Content of the log. |

You can filter logs by app bundle name, log level, and keyword, customize the log display format, export logs, and display the latest logs.

The buttons on the left of the **HiLog** window are described as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/dBydFjZ9Tnm_vC7xnVCdfQ/en-us_image_0000002793023874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=16283272D9948104EEA2F839AF15701E4C0B611051855FBC529C770FF7F64C16): goes to the previous page and stops automatic scrolling of the log window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/7z0ynFR7QtWJ17-Va75XHw/en-us_image_0000002821743815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=23488A73322B2D16EA24BE1C265765464D6DF80043F08E343130DDDF928FD449): goes to the next page and stops automatic scrolling of the log window. If the log window has reached the bottom, it automatically scrolls.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/NWyVpkAPS32xRGptFCUvbQ/en-us_image_0000002821743805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D07F1AE2E9577B035CC4170816442241E2CED597049E0AC3BFC3983B9FEDDE9F): adds line feeds when necessary. If this icon is not selected, logs are displayed line by line.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/rgwj3UPBRjami48d6Xha4Q/en-us_image_0000002792863904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FFB16BD92DF2FA6433745D1C65093A7D581F4EBDF2946C339CBAC1534DABD44): automatically scrolls logs to the bottom of the window. If this icon is not selected, the window stays at the current log.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/QTsJjqNfToex70PHg-oykg/en-us_image_0000002821823805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C2BA00AB1CAA39223E15DD12D84652ED0009B15D8852AF0812E4CC5BD6E6C86): starts reloading logs from the device log buffer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/cJ-SZ9nXQDmNP5i6e07QUQ/en-us_image_0000002792863894.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=48B0B9CFC3CD19CCD4D36B2CD621AC7C9EFBE3918AD8E46CBFC2F76452138AAC): clears the device cache and HiLog window logs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/FiTA_gz5ThqPfG1a6pGhzQ/en-us_image_0000002792863910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C68F9CA969CFD36050C242592AAC2DFC5FFD4123AD93D5FC304E530D1313EC27): takes a screenshot of the selected device and saves it locally.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/99AAWNVxQc-v8wLpqBaqxg/en-us_image_0000002821823807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F44E59CFBD8BFC07EE498337EC7C79DB3EE8EB2BFE6486B0D1C4499B30946CA): records the screen of the selected device and saves the recording locally.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/XyIjagyxRBiwf-w3vH8vxA/en-us_image_0000002792863896.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=873886B4E8C41D473B233F58CD52A60C92465C00846891E1A2C8E7BD7E553603): saves cached logs to a specified file for online logs, or to save the logs as an offline log file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/4c-tItTQSq23dLAs41dRbQ/en-us_image_0000002793023872.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B01F3391B06E4F08B71E369F602DF0D2F7DF297B0383DE8B1BB4DEFE3FD970C): automatically selects and switches connected devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/lvWyjfqTSpOyHWcqf4C25A/en-us_image_0000002821823795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=578D775E42545AEA71229D7765ADBB961E4C71F3BC45DCD6C09CE0838E498819): switches the log view and customizes the log display format.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/PRmJ4VMpRSqWNxLMcRK7kw/en-us_image_0000002792863898.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9201702BA624115706DFD28E2598B0F3EBABEC0C5E34D9C4A8CEE26BA050276): closes the current log window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/wNUtcxePTGeyx6ei8-7R-A/en-us_image_0000002793023830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B96D57076A2BC512559EECBF0373D5B083CAA82DC2491E10EB30D658536749E): goes to the online help document related to HiLog.

#### Filtering Logs

#### Filtering Logs by Keyword

Enter the keyword in the HiLog search box. All logs containing the keyword are displayed.

You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/ZdOoeTHDTx6eXt0PEh3V7Q/en-us_image_0000002821823815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=642CF62C508606E855EC5439F5115A9D05D925D7ACCDD3AF35F637416DEE75F4) to enable or disable case sensitivity for filtering, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/RueNUt2uQrmE5tN8YihM1g/en-us_image_0000002821823831.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6DD4B05AA99A006F0CB5CC2F56C1A2E53FD8ECA07D22473F3D905FDFE9C0A67) to enable or disable regular expression matching for filtering, and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/RGSO_8tFQMCVvemlxlo9xg/en-us_image_0000002793023834.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C2E1CD8CF98CBF16B21E5C67E11CC0C48BDB78A5EEECAF72CFF2F8C703EAB44) to enable or disable keyword highlighting.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/FmqOFUemTU-vWAo43jlZFg/en-us_image_0000002792863872.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=626DECD50A8DD40AA7DEE8F59B05896F2C7A0E6516B04505A1254C6D9A225E02)

Since DevEco Studio 6.0.2 Beta1, you can use the logical operator & to concatenate multiple keywords for precise log searching. Note that spaces must be included before and after the & character.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/CW6Fikq6Qq6ll4nqTfB2nQ/en-us_image_0000002792863912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BFED7F6CC25ED887352CA85C85DD2A1B4B9ACB3F6CC5AA8622558C29D4CC944)

#### Filtering Logs by Default Option

You can use the options provided by HiLog to filter logs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/GdxpdV8vQRCsplBNTSxmsg/en-us_image_0000002792863870.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB49FD915B6BFDEDDBD864C949A11EF63B31386EDA0CB3CF2E2A56EA9BFFEE38)

- All logs of selected app: displays all logs based on the selected app.
- User logs of selected app: displays only user logs of the selected app.

When **All logs of selected app** or **User logs of selected app** is selected, you can select a process from the process drop-down box.

If USB debugging is not enabled when the device starts, some system apps may not register properly, and the HiLog list will not display these unregistered system apps. To view the logs from these apps, you can [filter logs by keywords](#section1264082914019) in HiLog or keep USB debugging enabled and restart the device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/OKAOuD2HSharI6r_-W84rA/en-us_image_0000002792863908.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=4279199568C949BAF12566D6477D89F322213B0F02A457345217113D0B451A62)

You can also enter a PID or a keyword of the app name in the process drop-down box to search for the process to be filtered.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/QXpYh1qIT6WN2m6fAY9ooA/en-us_image_0000002793023846.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB4676C66E30B20280DACF3607DB824A86ABAFA6BDBC279179EB1BF4CDF91A27)

#### Filtering Logs by Log Level

HiLog provides logs of the following levels: **Debug**, **Info**, **Warn**, **Error**, and **Fatal**. You can specify the log level to filter, and the system displays logs of the specified level and higher levels.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/2Xq413ATRmWMj5x_aBRhEA/en-us_image_0000002821823803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D14B48523B467E090708DB6D82ED9280A839C39206DCBEE6C7CB3B3CD6E3CB3)

For example, if you select the **Warn** level, logs of the **Warn**, **Error**, and **Fatal** levels are displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/mN8pJDHlTiqgWmkW4jXi_Q/en-us_image_0000002821743821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E64EEAE246F4AEE1A4C05C50F5EC9839F8FC2092003B966E2A8486E3D24C85B)

#### Filtering Logs by Log Tag

Since version 26.0.0, logs can be filtered by log tag. Multiple tags are supported and separated by commas (,). If a tag contains special characters, enclose the tag in quotation marks ("").

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/KoYRsSLbQH-wnTiBbtJCfw/en-us_image_0000002821823783.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=5141D110D66A1DF5B346B826E3EA81DDD5DA375EC64325871F0E2B4F6E1C6796)

#### Filtering Logs by Custom Option

In addition to default filtering options, HiLog also allows you to customize and save filtering options for reuse.

To customize a filtering option, select **Config custom filter**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/ubVe50_2RZ-d3GNLH15NYw/en-us_image_0000002821743813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B13D3A285A8D8646DDB70A244A06220FD9A7CAC8FA2AEBDF1AB51F5B0FEA12E8)

In addition to the filtering options described above, you can configure the following:

- Set to all projects: Select this option to filter logs of the current project and all other projects.
- Package name: Select this option to filter logs by app bundle name.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/G9YBschST_2mm7kMORci1g/en-us_image_0000002821743787.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE19A61DC51B1B1E54A8B8873C604FB38B0CCDC71E27EBBE120F73BED09E84B7)

After the configuration, the custom filtering option configured is automatically applied.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/aKHOvzNEQZadEATp-HFMEw/en-us_image_0000002821743795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E4DF84DB707393EBBC0A7C95ABEE4C09452E4531F61FAD4956B06C084B5577B)

Now, the logs are filtered based on the specified keyword, log level, and custom filtering option.

#### Setting the Log Display Format

You can customize the log display format to filter out unnecessary information.

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/TP8zdkRsQtmINAwHm0U6tA/en-us_image_0000002792863892.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=92683D7B334C29D65639B20FF44B1EB9E092D3149B49DBB9D59122D2E290A4A5) on the left, and set the log display format as required:

- Standard Views: displays all information.
- Compact Views: displays only the log levels and log information.
- Modify Views: customizes the log display format in the Hilog Format window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/BT2Qu9rJTKiondA4mikc1w/en-us_image_0000002793023856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=65B5967A10F45E35371A5E071E46F3EC40D64EAC6540E163D4D2218334F22217)

Customize the log display format in **Hilog Format**.

- Use as default view for new windows: If you select this option, the customized log view will be used as the default log view. You can still change the log view as required.
- Show timestamp: To display the log timestamp, select this option and set Format.
  **Format**: To display date and time, select **Datetime**; to display time only, select **Time**.
- Show process id: To display the process ID, select this option.
  **include thread id**: To display the thread ID, select this option.
- Show domain/processname/tags: You can configure the following three options to determine whether to show the domain, process name, and tag.
  **Show domains**: To display the domain, select this option.
  **Show processnames**: To display the process name, select this option.
  **Show tags**: To display the tag, select this option.
  **Total column width**: Set the maximum width of the **domain**/**processname**/**tags** column. Excessively long information will be abbreviated in the column and displayed in full via a tooltip.
- Show package names: To display the app bundle name, select this option and set Package column width.
  **Package column width**: Set the maximum width of the bundle name column. If the bundle name exceeds the maximum column width, complete bundle name is displayed in a tooltip.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/3Tzr6waUSfi50P6ayvumyQ/en-us_image_0000002792863902.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC126CB7C7176A7792290C530AA8728BF80C35F3A71A1A9669C57C3D6D87AA24)

#### Wrapping Long Logs

If a log message cannot be displayed completely in the log window, you need to drag the scroll bar to view the log message. To wrap lines, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/RfNA-l8sTteo3NF_y1t69g/en-us_image_0000002821823781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4FC222313C7BAB4A318214DCC94042A98A053F696503EBB7D0794D179A8876D) **Soft-Wrap**.

**Figure 1**Line-wrapping disabled 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/D2LIi9pwT8uzjrNwiqFbsA/en-us_image_0000002792863920.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4667535F88DA92055B63DC0F1D4D2A05163C5DD96A9F8C7BC7BF0FB1737CEB5)

**Figure 2**Line-wrapping enabled 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/3mU2RtkfQqyx9yj1BSgQ8g/en-us_image_0000002821823787.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFD9D08E55237ED65A78720857656D58C2DC46DE650E739B8FA2CC08C2799E1B)

#### Displaying the Latest Logs

HiLog displays logs in real time, with the newest entries appearing at the bottom of the window. To enable the view to automatically navigate to the latest logs, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/axCIuW3rSZuFQ72in6vDLA/en-us_image_0000002821823809.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=28E52F137CA43910C75DC3F6B844CE5A3AD832C4A95F92B131F27A52B7069E08) **Scroll to End**. To stop the automatic scrolling and stay on the current line, just click on the **HiLog** window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/r7-ZNI3US2aA88_7sGVd_w/en-us_image_0000002792863888.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=11807CCEAB81312A5FB25D6EF20301FFA9F5EFD05C4A26B55E58BEEB5A547C82)

#### Exporting Logs

You can save the filtered logs to a local file for further analysis.

Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/rjslgfq7T4i-3nOFzJcZ4Q/en-us_image_0000002793023838.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F650AA08F794490B6F48506B733B4FDF8DD3CF8304B0316E3406DE9E018D1A26) **Export HiLog**. In the **Export HiLog To** dialog box, specify the directory for saving the logs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/WaLP9MBDStmJazLKeVGv1g/en-us_image_0000002821743785.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C0B245AA1AA069C884FBA42607257DE43F1A8A2734FA02E7143F9B7504BD195)

#### Clearing Logs

There are two log-related buffers: device log buffer and HiLog console buffer (buffer of the **HiLog** window).

The process for printing logs on HiLog is as follows:

1. Apps output logs to the device log buffer.
2. The Log component dumps the logs from the device log buffer to the HiLog console buffer.
3. The HiLog window displays the logs stored in the HiLog console buffer based on the filtering criteria.

To clear logs, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/2-vnTzyVSj2yK-4BW-6mAA/en-us_image_0000002821743781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=195133BF316E5FA41936EFBC79E88112CF279624CE532A31D303DD6B7456654E) **Clear All**. The device log buffer and HiLog window buffer, as well as the logs that have been printed, are cleared. Then, the **HiLog** window displays the logs that are newly output to the device log buffer after the clear operation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/dwarImHWRTa5Zg8oC8guaQ/en-us_image_0000002793023842.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=14DCD99FDB00DEA260DA4BBA5C59E93A0D56FE7E4AFA309C75A6D030A902EE94)

#### Setting the HiLog Console Buffer Size

The logs displayed in the **HiLog** window are stored in the console buffer. The buffer size determines the maximum number of logs that can be displayed in this window. When the number of logs reaches the maximum, the earliest logs will be automatically cleared. You can set the size of the HiLog console buffer.

Choose **Settings** > **Buffer**. The buffer settings window is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/R6gkpn70QWmF2voFguI2Dw/en-us_image_0000002793023868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E80E794AF10E6207DC2872AAB431EE3B3AAC361BDB2DAEBF3F9121D291C4AE9)

Select **Override console cycle buffer size** and enter the buffer size. The default buffer size is 4096 KB. If you change the buffer size, restart the **HiLog** window for the change to take effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/hAPyH8b4Ry-4wvUGXaCkPA/en-us_image_0000002793023852.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=97FC525A10221F0BE07C72B5E76AE10D3F891463A960ADDD58E0EA1795383CB3)

To restart the **HiLog** window, click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/01JnzS55S66wC7CvvxqQEQ/en-us_image_0000002821743797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=19986C1398D8A34941E75488D3D9888FAC47AA3C0378B599230A0F14D8050A27) button in the lower part and then choose ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Earh_YpkQyOx0fj-W-Bpdg/en-us_image_0000002793023832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=6578AA75D5399D1453C69CC2564E97E901CCCFF1D6A95621497DE6BAFA3C7DFC) > **Online Log** in the upper part.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/GZSp5MkLQNynOqCZmAfEAQ/en-us_image_0000002821743773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=65DABDB6BA0D5833DE7E2E5A5E6BD9AD4CECF4D6D03F379F2DA22A8C7D1F9BDB)

When the number of logs reaches the maximum, the earlier logs displayed in the upper part of the window are continuously cleared and keeps scrolling. To view the log information, right-click in the window and choose **Pause Output** from the shortcut menu to pause log printing. After viewing the log information, deselect **Pause Output** to resume log printing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/QmkogFxlSP6n7PzFSNz0Bw/en-us_image_0000002792863914.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=81526431BD1E5B4FA8491B6ED0931D83A0658B7A32B4EE441977FF59C2A0C58D)

#### Setting the Device Log Buffer Size

To view the size of the device log buffer, run the **hdc shell hilog -g** command. The default buffer size is 256 KB.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/TDfdtTNqSZ6mqhXbGXLqjw/en-us_image_0000002821743811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2573286BE0C685977CA4E4B1EBC840FBD0753C8FE5EFC48D84ACE9624B1FEE0D)

To change the log buffer size, run the **hdc shell hilog -G** command.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/LloSp23yQWGB7OiqcjMwBw/en-us_image_0000002793023878.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB7639E77F983D20AD1314CDB56E2562F619FFEB2A467C1D216DC5AAA8DDD739)

To set the buffer size for a certain type of logs, run the **hdc shell hilog -G** command with the parameter **-t**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/HEdqzaYvTACGSpa_-ZOyEg/en-us_image_0000002821743799.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E87B0698A7F3C18B849E9905DE47DCE3ED38D8FAF2680128B4EA472FE523140)

Once the maximum device buffer size is reached, historical logs are saved to the **data/log/hilog** directory of the device. You can download historical logs from this directory for log analysis.

#### Viewing or Exporting Device Offline Logs

In DevEco Studio, you can view offline device logs located at **/data/log/hilog** from the offline log window, which displays the logs after they have been parsed and formatted.

Click **New** in the upper left corner of the **HiLog** window, and then click **Offline Log** to open the offline log window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/1CQP1ZhaRJSwC30sRDQXwQ/en-us_image_0000002793023862.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=34F3168B58CD6D794130CDFFBE72BA29D4CF21D8A2AAEDE5E57D1B3635AA6C21)

The offline log window provides the same functionality as the online log window, except that the device drop-down list box only supports the selection of real devices and emulators.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/i3AHgRDdT--mTGW31DSKJg/en-us_image_0000002821743801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B56794F5D800B69DADF17004D938A0FA3647C795816F773A01B1F93DADA75CE3)

Offline logs can be filtered by time, with the default time range being the 30 minutes before the window is opened. In addition to the displayed format, you can also enter time in yyyyMMddHHmm format.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/1Bj_9nbuSl-3xBuMEhIoOg/en-us_image_0000002821823785.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9902E07F218200E6F8D7B6DC942CBF8EF215A0A3F011CBAF75DF5E7CE4EE79E)

After you enter the time, the log file list will refresh, and clicking a file will download it from the device and automatically parse and output it to the offline log window.

The content of the latest log file continues to be updated until it reaches the specified size. If you reopen the offline log window or change the time setting, the list of logs refreshes, leading to the download and parsing of additional content from the latest log file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/GcWsrpr3QTWQYJOjIUrZPA/en-us_image_0000002821743793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F56887BB9303090FC71559E88A27A3A1CBF1ECDA558964A894D82284DE46742C) You can set the amount of text that can be output in the offline log window by referring to [Setting the HiLog Console Buffer Size](#section106741332995). If the value is set too small, not all logs of the selected file can be displayed. The recommended buffer size is 6 MB (6144 KB).

If the complete logs cannot be displayed due to the buffer size limit of the window, click the Save button in the left toolbar to export offline logs. The exported file contains the original parsed logs that are not formatted by DevEco Studio, so you can view the complete logs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/KzPcFIfZTqe0QWqZdHQ9mA/en-us_image_0000002793023840.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EADF4C3C96211652F0494B4BC0C0A216A8333E9D148BE7BD28F81793882F6A23)

#### Stopping an App

Since DevEco Studio 6.0.0 Beta5, you can right-click the **HiLog** window and choose **Force Stop App** to terminate the app process associated with the log. This feature is unavailable for system apps or apps signed with a release certificate.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/f3tI_7XkRCK3V3v-QNAmqw/en-us_image_0000002821823825.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DBBBC9425E17F013DFF119183AA6236BA576FD317CB6F7D6CFFC8EEF5935158)
