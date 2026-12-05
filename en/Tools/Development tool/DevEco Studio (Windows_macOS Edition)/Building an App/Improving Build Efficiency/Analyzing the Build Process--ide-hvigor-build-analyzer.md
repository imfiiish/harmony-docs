---
title: "Analyzing the Build Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-analyzer
fileName: ide-hvigor-build-analyzer
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Improving Build Efficiency"
updated: "2026-12-03 06:50:48"
---
# Analyzing the Build Process

Build Analyzer visualizes key information during the build process for you to identify and troubleshoot performance and memory issues.

#### Accessing Build Analyzer

By default, Build Analyzer generates a report each time an app build task is created and displays the report in the **Build Analyzer** window.

After app build is complete, you can open the **Build Analyzer** window in any of the following ways:

- Choose Build > Build Analyzer.
- On the Build Output tab in the Build window, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/oG_vDUcGTBOpQljwWKSXQQ/en-us_image_0000002821822459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=03A209464E59002789C038D1BD3007145A614B30AC361E307FD44CFA1E11606F) on the left sidebar.
- After the build is successful, click the link below the log on the Build Output tab page in the Build window.

#### Viewing the Build History

You can find a list of historical build records in the **Build History** pane on the left of Build Analyzer. These records, including the historical build data of the current project and [imported log data](#section26761217305), are presented in a chronological order for easy tracking. Click any record to view its overview and visualized graphs.

The historical build data of the current project is stored in the **./hvigor/report** directory. If the number of build records exceeds 10, the earliest record will be automatically deleted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/hcbJ7xheSQK_ChorLCwpdQ/en-us_image_0000002792862556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=99AE73FA0A9EE930859EEB034CB08E9D2404DB2BF501569487D59C806AC0C92F)

#### Viewing the Build Task Timeline Graph

When you open Build Analyzer for the first time after the build is complete, the build analysis overview is displayed, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/5MFPO3nSShqKfVhMZg25kQ/en-us_image_0000002792862550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B42D6A4D73DD0CEE40EAF527B580727D477CD9FDB66D59D6D392E8E8CA889EB)

To view the build task timeline graph, choose **Tasks** from the drop-down list box. The build history, build task timeline graph, build logs, and log details are displayed in different blocks on the page, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/wthaXaItTVmWmOT1sjKGDA/en-us_image_0000002821742465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=35FE234B9CAAE0B69ED44B44988D06ED13813E77BC0CFD150F2F1B124F40B703)

Each build task occupies a certain length in the graph based on the proportion of each task duration to the total build duration. You can adjust the time range to view specific tasks and their durations.

By default, build subtasks in the graph are collapsed. You can click nodes in **Build TimeLine** to expand the build duration graphs of subtasks.

The graph is associated with log information. You can click the task information in the graph to view the corresponding log and log details. Similarly, when you click a log, the information displayed in the graph changes accordingly.

Build Analyzer does not display all tasks in a build operation. Instead, it preferentially displays the tasks that account for a great proportion of the total build duration.

Log information of each build is displayed by log level (Info, Debug, Warn, and Error), and log search is supported.

After you click a log, the information displayed in the upper graph and the **Details** block on the right changes accordingly.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/RwgcGC1LQLCujU9fWhkN3w/en-us_image_0000002821742469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=49AC1C948CA2CFAB36DA6A8F947D3CC8D8F2004DD29A79CAD5D007DEF3552A82)

#### Viewing the Build Task Proportion Graph

To analyze how build time is distributed among tasks, you can use the build task proportion graph. To view this graph: On the **Overview** page, click the links below **Common views into this build**; alternatively, select **Tasks** from the drop-down list and specify how you want to group the tasks. Tasks are grouped by modules, service categories, targets, targets within the same module, service categories within the same module, and service categories within the same target. Tasks in the chart are sorted by duration proportion in descending order. You can click a subtask to view its execution details.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/FdXWhI34SZaXQdAIuUaVZw/en-us_image_0000002792862560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2F39FE4FD631C7E9213061DE07528A539F67FB9C037048F2CFF3F434B333645)

1. Due to the existence of parallel threads, the duration sum of all task types may be longer than the actual total build duration.

2. In the pie chart, **configuration** indicates the proportion of tasks that are not recorded.

#### Viewing the Memory Usage Curve of the Build Process

To analyze the memory usage during the build process, you need to [set the build analysis mode to Advanced](#section207890565217) and enable memory monitoring. After the build is complete, a memory usage curve chart is generated. This feature is supported since DevEco Studio 5.1.1 Beta1.

Click **Memory Usage During Build** under **Common views into this build** on the overview page, or select **Tasks** and **Memory Usage** from the drop-down list to view the memory usage curve.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/u1icrk_bQMCDyyshZQv6Jw/en-us_image_0000002792862552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B61AFA25ECBD932E36727A91EB54D3E8ADE549A08D51BE017842D49D83104F37)

#### Exporting Logs

To export build logs, click **Export Report**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/-YbHNT0QQDy4aP5esCUJqg/en-us_image_0000002821822463.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=79A5FBF859DD7C6CD0F527E8C6A9C94B47D9F181560A5F376733D53ACDFD62F6)

The exported report includes:

- HTML file that analyzes and records statistics about this build
- build.log file
- daemon.log file
- report.json file that records build task duration details
- report-monitor.json file that records memory usage during the build process

#### Importing Logs

In Build Analyzer, you can directly access the build logs of historical or other projects by importing them. To do so, click **Upload** and upload the desired **report.json** file. Once uploaded, the file is stored in the **./hvigor/report/upload** directory of the project, and a record of it appears in the **Build History** pane. Be aware that the **upload** directory can contain a maximum of 10 files. If the number of files exceeds this limit, the system will automatically remove the oldest file to make room for the new one.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/3Y70MtNYSUyFbbYU97NuoQ/en-us_image_0000002793022528.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2202BA869C150057622A4403DCADC82BABEF61F10910E882A8434FF30CB9E3F1)

#### Setting the Build Analysis Mode

Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build, Execution, Deployment** > **Build Tools** > **Hvigor** and set **Use build analysis mode**.

- If you select this parameter, the options are as follows:
  - Normal (default): indicates the normal mode, in which only simple trace data is recorded for analysis.
  - Advanced: indicates the advanced mode, in which detailed trace data is recorded for analysis.
  - Ultrafine: indicates the ultra-fine mode. Compared with the Advanced mode, this mode records more detailed trace data during ArkTS compilation. However, enabling this mode may prolong the compilation and build time. This mode is supported since DevEco Studio 6.0.0 Beta1.
- If you deselect this parameter, no build data is recorded for analysis.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/CFfX7risSs2FiozYAQk9VQ/en-us_image_0000002793022522.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2934F46F92DA7DBC744D4DB75C13C6852FADB4DFFB5A0674FCF7D6B000ED9CBD)

#### Generating a Build Visualization HTML File

- Generate a build visualization HTML file through the command line. For example, to generate a build visualization HTML file for a HAP module, use the following command:
  ```
  hvigorw assembleHap --analyze=normal --config properties.hvigor.analyzeHtml=true
  ```
- Generate a build visualization HTML file by setting the properties.hvigor.analyzeHtml field in the hvigor-config.json5 file to true.
  ```
  {
    "properties": {
      "hvigor.analyzeHtml": true  // Generate a build visualization HTML file.
    }
  }
  ```
  Execute the build again, for example, by running the following command:
  ```
  hvigorw assembleHap --analyze=normal
  ```

After the preceding commands are executed, the corresponding HTML file is generated in the **.hvigor/report** directory of the project. The file can be opened in a browser.
