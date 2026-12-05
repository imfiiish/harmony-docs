---
title: "What should I do if 'No Data' is displayed in trace-related lanes when Profiler is used to record data on macOS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-13
fileName: faqs-profiler-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:29"
---
# What should I do if "No Data" is displayed in trace-related lanes when Profiler is used to record data on macOS?

**Symptom**

When the Profiler is used to record data on macOS, trace-related lanes may display "No Data".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/1WHvY-vKRFicuADsMt0tuw/en-us_image_0000002516464433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2BE6B44E9650EE8CCB162B17CAAB941666BDC7742ADB4F7400988A5CE4270C0)

**Possible Causes**

The chip of the current macOS model does not support **trace_streamer** parsing. As a result, "No Data" is displayed in trace-related lanes when data is recorded.

**Root Cause Verification**

You can perform the following steps to verify:

1. Find the directory where trace_streamer.exe is located in the DevEco Studio installation directory on macOS.
2. Use the command line tool to run the trace_streamer.exe 1.htrace -e 1.db command to parse a trace file.
3. If the command output is zsh: bad CPU type in executable, the current macOS chip does not support trace_streamer parsing.

**Solution**

The provided **trace_streamer.exe** binary file is for the x86 architecture. If macOS uses the ARM architecture, the parsing is not supported. This issue can be resolved by installing Rosetta.
