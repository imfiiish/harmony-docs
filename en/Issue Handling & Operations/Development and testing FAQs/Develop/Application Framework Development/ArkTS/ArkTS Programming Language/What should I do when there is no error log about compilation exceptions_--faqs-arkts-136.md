---
title: "What should I do when there is no error log about compilation exceptions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-136
fileName: faqs-arkts-136
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# What should I do when there is no error log about compilation exceptions?

**Symptom**

The error message "Failed to execute es2abc" is displayed, but no specific error log is provided. As a result, the problem is difficult to locate and analyze.

**Background**

A large amount of deeply nested code is used, such as hundreds of layers of if-else statements, type conversions, and nested parentheses. During compilation, recursive calls exceed the stack capacity limit, leading to a crash of es2abc without any related error logs.

**Locating**

On Windows, you can open the Event Viewer, choose **Windows Logs** > **Application**, and look for the corresponding timestamp. If you find the crash log for es2abc.exe and the exception code is 0xc00000fd, it indicates that the crash is caused by a stack overflow.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Q314QbneS76x2p7mSfEDjQ/en-us_image_0000002229604157.png?HW-CC-KV=V1&HW-CC-Date=20261205T130706Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE4C1DDCD6F2E150B6B8FCC819E64D98DBC401F048AC6A890C56BDD4B3892B20)

On macOS, access Console, navigate to **Crash Reports**, find **es2abc**, and double-click it to view the crash log.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/e3MqyyyRSj2LlJRwIRFQbg/en-us_image_0000002194318388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130706Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFF053D8CF4A4CBDDAD391D7934E90546FB25BAB8DBBCAA10CE1B7125A4419E1)

If the following information is displayed, the call stack repeatedly calls the same function. It indicates that excessive recursion has led to a stack overflow.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/Iqn6RS_qTlqKEv6Yzuk4VQ/en-us_image_0000002194158780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130706Z&HW-CC-Expire=31536000000&HW-CC-Sign=99937F5CCEFECD18D13A4B2B010E27305FAD081B071518596F604012C9DDFA05)

**Solution**

Check the code to identify any instances of extensive nested structures, like hundreds of layers of if-else statements, type conversions, and nested parentheses, and then proceed to break them down or enhance their efficiency.

Defective code example

An example of deeply nested code is as follows:

```
if (condition) {
     if (condition) {
         if (condition) {
             if (condition) {
                 if (condition) {
                     if (condition) {
                         ...
                     }
                 }
             }
         }
     }
 } 
[
     [
         [
             [
                 [
                     [
                         [
                             [
                                 ... 
                            ]
                         ]
                     ]
                 ]
             ]
         ]
     ]
 ]
```

```
!!!!!!!!!! 
!!!!!!!!!! 
... 
!!!!!a
```

```
var a = 1
a as Int as Int as Int as Int as Int ...
```
