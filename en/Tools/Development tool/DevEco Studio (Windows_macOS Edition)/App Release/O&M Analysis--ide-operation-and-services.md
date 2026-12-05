---
title: "O&M Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-operation-and-services
fileName: ide-operation-and-services
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > App Release"
updated: "2026-12-03 06:50:17"
---
# O&M Analysis

DevEco Studio allows you to locate and analyze issues such as crashes, app freezes, OOM, and resource leaks that occur during runtime of released apps, and view the trends and distribution of anomalies such as crashes, jank, frame loss, and energy consumption.

#### Constraints

Currently, this feature is available only in the Chinese mainland.

#### Page Layout

Choose **View** > **Tool Windows** > **Operation Analyzer** to access Operation Analyzer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/DsotBjRuRjed9D7ez8Og8g/en-us_image_0000002821743765.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9F8449F53C8C209DB6EB74B5C01145B7AD346C5FC7D9B6140DA8FCD58638370)

Click **Add account**, log in with your HUAWEI ID, and grant the required permissions to view the anomaly status of apps under your account.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/hVm48CXpToW3jNlKoTv88w/en-us_image_0000002821743737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=920F9C41311F4F9F1EC6636EE0156B82EFF67B02B58E481D87C734CA7E46C385)

The Operation Analyzer UI is divided into two sections. The left side is the menu bar, and the right side is the data display area.

1. Menu bar:
  1. Area 1: drop-down list from which you can select an app under the current account.
  2. Area 2: Reports area that displays data details for locating specific issues (Crash, OOM, APP Freeze, and Resource Leak).
  3. Area 3: Metrics area that shows the trend of abnormal data changes for Crash, Frame Loss, Launch, and Battery Usage.
2. At the top of the data display area, the following filters are available:
  1. Time: exceptions and data from the current day to the last month.
  2. App version: version of the app that has abnormal data.
  3. System version: version of the system that has abnormal data.
  4. Device type (modal): device types supported by the current app.
  5. Phone modal (version): model of the phone that has abnormal data.
  6. Release type: release type of the current system.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Wb3RtBV5RXmfl_WSW2kzLQ/en-us_image_0000002821823743.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB3BEEF72E48700D2F7E706DDCE2F665CB202E599BAFC382E222EB24EB39F869)

#### Reports

#### Crash

**Version 26.0.0 and later**

The **Crash** section displays crash details. The **Stack Info** tab displays stack logs of the crash. You can restore the stack and jump to the corresponding code line for troubleshooting. The **Context Data** tab displays context data of crash events. The **Symbol Table** tab allows you to upload symbol tables to the cloud and associate local symbol tables.

- Area 1: displays the crash event list.
- Area 2: displays the issue feature ID, fault fingerprint, device model, system version, event occurrence time, app version, and build number from top to bottom and from left to right.
- Area 3: allows you to search for a specific crash event by fault fingerprint.
- Area 4: allows you to close an issue. After the issue is closed, the button is dimmed, but the issue is not deleted.
- Area 5: allows you to switch between different exception points of the selected issue through pagination to locate the specific exception point.
- Area 6: displays crash event distribution by app version, device model, and system version in the upper section, and possible causes of the crash event and the best practice link in the lower section.
- Area 7: displays the details of a crash event, as described in the following.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/uoeBOTtkSMeR28IaQI1VOw/en-us_image_0000002821743769.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1701645F5EABED7CFB359A497A989A51AF76D65F5B20337B1F1443959BE30CDA)

- Stack Info: displays stack logs of the crash. You can restore the stack and jump to the corresponding code line for troubleshooting.
  - Raw Stack: displays the original stack information of the crash. Blue dots indicate system stacks, and green dots indicate app stacks.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/-bv7GF-OTEaLoXUskcK6SA/en-us_image_0000002792863826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7BB7A2CEB9AFA8EAAC5A1C5C11E8CA1B3DA566E9F7799E1A15FB042477002B1)
  - Symbolicated Stack: displays the restored stack information. To restore the stack, associate the local symbol table or upload the symbol table to the cloud for parsing. After the upload, the symbol table information is displayed on the Symbol Table tab. After the local symbol table is associated or the symbol table is successfully parsed and restored on the cloud, the following information is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/8kE1c2wtTtGmjwZ1igfglQ/en-us_image_0000002793023796.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5F60E7124EB01935800A64BAB49F8317678061BBA2900D9FD9B9A0CC61317F5)
    After the stack is restored, click **Select related project** in the upper-right corner to associate the project corresponding to the stack. You can jump to the corresponding source code via hyperlinks in the stack.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/36HtqLmURbmgQ5cETiICGg/en-us_image_0000002792863836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2667DFBDEF4FA87DE0A3B08A5DA9B951F0BC7C0867680590F3469AA8D2A2AFB5)
- Context Data: displays context data of crash events, including the stack address space, register information, FD information, and page tracing information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/PVMd_MKNTEuBn7B2aHvtMg/en-us_image_0000002821823753.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2014557870364198A57784B0B18B5221BACEBE64FF700723F6365E82B5D2666B)
- Symbol Table: displays the symbol tables on the cloud and the locally associated symbol tables. You can also upload symbol tables to the cloud and associate with local symbol tables within this tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/OLsPt5aFQBW8QJQrHQcpsg/en-us_image_0000002821743767.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=70A7586955B194C9B19F47B839D9C1E44581837FA8A560AD94E8971C6301DB63)

**Versions earlier than 26.0.0**

The **Crash** section displays crash details. The **Stack** tab allows deobfuscating code and navigating to specific code lines to identify issues. The **System load** tab displays CPU and memory information at the time of the crash. The **FaultLog** tab displays crash logs. After symbol tables are uploaded, the stack trace in the log can be restored.

- Area 1: displays the crash event list.
- Area 2: allows you to switch between detailed information for the stack trace, system load, and fault logs via different tabs.
- Area 3: allows you to switch between different exception points of the selected issue through pagination to locate the specific exception point.
- Area 4: provides a symbol table configuration button. Click the button to restore the selected stack to source code. Select a code line with a path, then click the Open in project button on the far right to jump to the issue location within the app.
- Area 5: displays the current device information.
- Area 6: allows you to switch between different device models and time periods to view the distribution of crash occurrences.
- Area 7: displays CPU and memory information from the crash log. This feature is supported since DevEco Studio 5.1.0 Release.
- Area 8: displays all information from the fault log and allows you to restore the stack to source code after the symbol table is uploaded. This feature is supported since DevEco Studio 5.1.0 Release.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/IQ8GoAVATAyJgn433kZyVg/en-us_image_0000002792863846.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE0CA534A10109BAF0FDF699BED4A4EF2DE93AF78E62C6441C24F465AEF91980)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/vcPY-Fl6QPer2E62CMGpSQ/en-us_image_0000002793023798.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2E27F750542942D8C7A089E19400E499E8FE74CD06BCA58060F473454555EE6)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/oTTukUDnQr2wFEPrvLSulw/en-us_image_0000002821743755.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB9793A5C10FF0DBD9302E169E4B2170EEB237A5B5AEE7CE4A7534FD202F4B89)

#### OOM

The OOM analysis capability is available since version 26.0.0, which displays details of OOM events. The **Stack Info** tab displays OOM stack logs. You can restore the stack and jump to the corresponding code line for troubleshooting. The **Context Data** tab displays OOM context data. The **Symbol Table** tab allows you to upload symbol tables to the cloud and associate local symbol tables.

- Area 1: displays the OOM event list.
- Area 2: displays the issue feature ID, fault fingerprint, device model, system version, event occurrence time, app version, and build number from top to bottom and from left to right.
- Area 3: allows you to search for a specific OOM event by fault fingerprint.
- Area 4: allows you to close an issue. After the issue is closed, the button is dimmed, but the issue is not deleted.
- Area 5: allows you to switch between different exception points of the selected issue through pagination to locate the specific exception point.
- Area 6: displays OOM event distribution by app version, device model, and system version in the upper section, and possible causes of the OOM event in the lower section.
- Area 7: displays the details of a memory leak event, as described in the following.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/dn3r7gSuQJaDwXZRTQ13-A/en-us_image_0000002792863842.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F02EF50563AE62F88577910567D7FAC6AA50EC49EEB811087E16B6F247EC57D)

- Stack Info: displays the stack information of the memory leak event. Blue dots indicate system stacks, and green dots indicate app stacks. Stack restoration is supported, and you can jump to a specific code line to locate the issue. For details, see #EN-US_TOPIC_0000002793022430__li37692225178.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/17euXmGCSF-RepWuWmUCXQ/en-us_image_0000002821743761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C7381A1DDF9C81EB5EC78C91D12CB3D45216FE2624F2BA2B335346DB2E55702)

- Context Data: displays context data of OOM events, including the page tracing information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/LSbYPiokTgSjCOchOu1UVA/en-us_image_0000002793023816.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1856E08935E09FE3419463581F94AF5BA7CC3CF43DE08BECC9080C37A298EBDD)
- Symbol Table: displays the symbol tables on the cloud and the locally associated symbol tables. You can also upload symbol tables to the cloud and associate with local symbol tables within this tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/XadvFhqXRV-lyQ3iFowOqg/en-us_image_0000002792863866.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D00C1769F9EFFBDDDE25BF086ED2FC8BD07C6F287EA53405B35FA7FE3F6D1B0)

#### App Freeze

The App Freeze analysis capability is available since version 26.0.0, which displays details of app freeze events. The **Evidence Chain** tab displays the evidence chain information of app freeze events, including the main thread stack traces at 3s and 6s. The **Context Data** tab displays context data of app freeze events. The **Sampled Stack Logs** tab displays the original and restored sampled stacks. The **Symbol Table** tab allows you to upload symbol tables to the cloud and associate local symbol tables.

- Area 1: displays the list of app freeze events and supports filtering and sorting by feature list and time-consuming function.
- Area 2: displays the issue feature ID, fault fingerprint, device model, system version, event occurrence time, app version, and build number from top to bottom and from left to right.
- Area 3: allows you to search for a specific app freeze event by fault fingerprint.
- Area 4: allows you to close an issue. After the issue is closed, the button is dimmed, but the issue is not deleted.
- Area 5: allows you to switch between different exception points of the selected issue through pagination to locate the specific exception point.
- Area 6: displays app freeze event distribution by app version, device model, and system version in the upper section, and possible causes of the app freeze event in the lower section.
- Area 7: displays the details of an app freeze event, as described in the following.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/m99FEUFpSe61YOvZoH9mVg/en-us_image_0000002821743731.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=89177EB7E72C91BBE1AE26A0031D6B186881E94544C3C2CEE672915E9E66F411)

The details page varies depending on the freeze type. The following uses **THREAD_BLOCK_6S** as an example.

- Evidence Chain: displays the evidence chain information of the app freeze event, including the main thread stack traces at 3s and 6s. Blue dots indicate system stacks, and green dots indicate app stacks.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/QVemcCk9SRaRl58mrq7zwQ/en-us_image_0000002821823763.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B583BC879DC85D7A3527874712A5FEA2F6219E56C300D3E3EB5AB7003A9C23A)
- Context Data: displays context data of the app freeze event, including the stack information (original stack and restored stack; for stack restoration, see #EN-US_TOPIC_0000002793022430__li37692225178), CPU information, memory information, thermal level information, and page tracing information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/iOmoVfmkQHq5D1CGDtfQ1Q/en-us_image_0000002792863852.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B4FB05A0CCFBA9C7CED11AADD640C2DD6D860DBE5BB1E3E863E0C99741E5F9D)
- Sampled Stack Logs: displays sampled stack logs of the app freeze event, including original and restored stacks.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/C2fIcAoBRuybIB6Ksg4zmA/en-us_image_0000002821823739.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=86703D89CD7F897BE474020174C81F1BD9A718DC2AABC22506661C1A7BF68B27)
- Symbol Table: displays the symbol tables on the cloud and the locally associated symbol tables. You can also upload symbol tables to the cloud and associate with local symbol tables within this tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/t9WXahydSWS7U6UZ-lil4A/en-us_image_0000002792863864.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD92D7B20529F5CD4F4A3F188D45BEF0E98AE912C077BFDC38461FC9FB0E475A)

#### Resource Leak

The Resource Leak analysis capability is available since version 26.0.0, which displays details of resource leak events. The **Evidence Chain** tab displays the evidence chain information of resource leaks, including primary and secondary leaked heap blocks, with each block containing primary and secondary leak methods. The **Context Data** tab displays context data of resource leaks. The **Symbol Table** tab allows you to upload symbol tables to the cloud and associate local symbol tables.

- Area 1: displays the resource leak event list and allows you to aggregate, filter, and sort the list by top issue or ArkTS leak object.
- Area 2: displays the issue feature ID, gray task ID, device model, system version, event occurrence time, app version, and build number from top to bottom and from left to right.
- Area 3: allows you to search for a specific resource leak event by gray task ID.
- Area 4: allows you to close an issue. After the issue is closed, the button is dimmed, but the issue is not deleted.
- Area 5: allows you to switch between different exception points of the selected issue through pagination to locate the specific exception point.
- Area 6: displays resource leak event distribution by app version, device model, and system version in the upper section, and possible causes of the resource leak event in the lower section.
- Area 7: displays the details of a resource leak event, as described in the following.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/nrwo4agkRMC2gQjFwnNIWg/en-us_image_0000002792863854.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABC636042E73C4F9705E30657382E0BC8A2F2D17D7908FEE5CF41C161E36D64E)

The details page varies depending on the leak type. The following uses **RSS_LEAK** as an example.

- Evidence Chain: displays the evidence chain information of the resource leak event, including primary and secondary leaked heap blocks, with each block containing primary and secondary leak methods. For each leak method, the stack allocation information, stack tree allocation, flame tree, and original/restored stack are displayed.
  Stack allocation information
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/IZ4S84J3R9-ae2f960gyug/en-us_image_0000002793023790.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAC3EACAC460CC756F778F4019626C2BB189BFA45ED67B48A706541ACE9B5FD4)
  Stack tree allocation
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/XFhSxg6xS--psO-mNAb2sQ/en-us_image_0000002793023802.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C93F32F3961582F2B2312D4A9137E37DA919C38E6767C28AB3A99359FF850D2)
  Flame tree
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/Rx_jqwyGSxKZILrzixjKvw/en-us_image_0000002793023814.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CAAF481A1D278ADD33080BE103C7BD31DEB4645E808688B56A7B89A5059632F)
  Original/Restored stack (stack restoration guide: [#EN-US_TOPIC_0000002793022430__li37692225178](#li37692225178).)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/cSAkF7-jQZGC0SBUp03XBg/en-us_image_0000002792863832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=85044A5EB78F1BA118FC5E5F63B8CC912168226D23313038D37351FB55303684)
- Context Data: displays context data of the resource leak event.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/9InAUNpmQzKdPmz1pWQ2Ww/en-us_image_0000002792863862.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=06B6B60E65B60AEAF1876B189B7352F246456726D845EEC585119F06B43D1D26)
- Symbol Table: displays the symbol tables on the cloud and the locally associated symbol tables. You can also upload symbol tables to the cloud and associate with local symbol tables within this tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/rXXdJ1IcT4SKSVPV4xG0zg/en-us_image_0000002821823749.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=598E91642DB872DEA57F4AF53AC8A1788999DD695A38DD338CACBC2D778FA958)

#### Metrics

#### Crash

Displays the number of app crashes and crash rate.

Area 1: You can switch between the following tabs to analyze the number of crashes and crash rates from different dimensions: **All**, **JsError** (JavaScript crash), **CppCrash** (C++ crash), **OOM** (crashes caused by memory), **ProcessKill** (system forced termination).

Area 2: A bar chart is used to show the proportion of different dimensions in all crash exceptions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/YbTy_jIYTniMFypiytcsMg/en-us_image_0000002821823737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCB7E60708C10700865D2E55DC62322E68FA87ECBFC4F4CD197B732A4D9BBD3D)

ProcessKill analysis data is presented through an interactive combination of bar and pie charts. Click the bar chart, and the pie chart will display the distribution of ProcessKill types for a specific time period.

#### Frame Loss

Presents multi-dimensional statistics on consecutive frame loss, helping you quickly pinpoint the root cause.

Area 1: The frame loss overview is used to collect statistics on the continuous frame loss rate in the maximum dimension.

- < 6: frame with minor stuttering (fewer than 6 consecutive frame drops)
- 6-15: frame with moderate stuttering (6 to 15 consecutive frame drops)
- > 15: frame with severe stuttering (more than 15 consecutive frame drops)

Area 2: displays the top N pages or scenes with the highest frame loss rate by page or scene. You can click an area in the pie chart to view the continuous frame loss rate of a specific page or scene.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/naHEG6fBSKmXWm6Z4G1dow/en-us_image_0000002793023808.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A004C861FABE94A8D6F8334B6E25AE426CBD7AFE8E582C9A374B431C3E9CCAAE)

#### Launch

Presents statistics on device startup in different dimensions, helping analyze the distribution of exceptions.

Area 1: features tabs for **All** (overall launch duration), **Cold Launch**, and **Hot Launch**, allowing you to switch between them and view their respective launch durations.

Area 2: displays the trend of overall duration in a line chart. The following figure is an example.

- AVG indicates the average duration of all launch stages at the current time point.
- P50 indicates that 50% of launch stages at the current time point complete within 579 ms.
- P75 indicates that 75% of launch stages at the current time point complete within 582 ms.
- P90 indicates that 90% of launch stages at the current time point complete within 585 ms.
- P99 indicates that 99% of launch stages at the current time point complete within 585 ms.

A bar chart alongside shows the reported quantity of anomalous duration instances.

Area 3: displays the duration of each launch stage. Clicking a stage name reveals its detailed duration metrics across different time periods.

Area 4: shows the duration trend of the currently selected launch stage over time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/oqOv7B2XQweJ4nHRiNrpkQ/en-us_image_0000002793023810.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=85CBD5D83198E47FAB9C7977EA808A7D341F23ECCCB14D1DC5CF0338727665FD)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/xR9OnL6sTQ6Z-oEj3FOLpQ/en-us_image_0000002821823767.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=34393717C9E2A011052603F82D5138DDECE72198DA436AAA00B7B0CA406E1905)

#### Battery Usage

Presents statistics on the total battery usage of devices, as well as the battery usage and usage duration in the foreground and background.

Area 1: energy consumption overview. A line chart is used to display total battery usage, foreground battery usage, and background battery usage.

Area 2: shows the distribution of foreground battery usage and usage duration across the top 5 device components.

Area 3: shows the distribution of background battery usage and usage duration across the top 5 device components.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/DL489uiZRHuyDMltwnsDWw/en-us_image_0000002793023806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DC978694509230A6B4F924189608AFDA2999B612010F8DA5F1D719B0EBEB8EA)
