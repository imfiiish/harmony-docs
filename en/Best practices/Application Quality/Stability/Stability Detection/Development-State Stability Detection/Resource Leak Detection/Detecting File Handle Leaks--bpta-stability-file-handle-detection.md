---
title: "Detecting File Handle Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-file-handle-detection
fileName: bpta-stability-file-handle-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Resource Leak Detection"
updated: "2026-11-23 13:53:46"
---
# Detecting File Handle Leaks

#### Overview

A handle leak occurs when a program obtains a system resource handle during execution but fails to properly release it after use. As a result, the system resource is occupied for an extended period and cannot be reused by other programs or the system itself. A handle is a private resource of a process, and the operating system limits the maximum number of handles for a single process. However, the actual resource to which a handle points may be global, and the entire system may also have restrictions on the use of this resource. Therefore, a handle leak may cause exceptions in the entire system, not just in the app itself.

Common system calls that can generate handles include **open**, **pipe**, and **socket**.

To prevent a handle leak, remember to call the **close** method to close the file descriptor (FD) after using it.

#### How to Implement

After a process opens a handle, the operating system generates a link file in the **/proc/pid/fd** directory. The name of this link file is the handle number (a unique value within the process). By traversing the **/proc/pid/fd** directory of each process, you can count the number of files (number of process handles) in the directory. If the number of handles of a process exceeds the preset threshold, a handle leak occurs in the process.

#### Constraints

Currently, the stack maintenance and debugging information of the leak point is available only when the developer options are enabled and handle leak is detected. In this case, you can use **HiDebug.setAppResourceLimit** to set a lower FD leakage threshold to facilitate the obtaining of maintenance and debugging logs.

When the developer options are disabled, only common maintenance and debugging information is available, which includes the number of handles after clustering by handle type. This information can help you roughly determine the type of handle leak.

#### Detection Procedure

If you do not know the specific reproduction steps, try the following operations:

1. Enable System resource leak log in Developer options.
2. Call HiDebug.setAppResourceLimit in the app to set the upper limit of FD leakage. The default value is 5000. To quickly reproduce the problem, you are advised to set the value to about 2000. (You are advised not to set the value to less than 1000 because the system framework opens many file handles by default. If the value is too small, false positives may occur.)
3. Start DevEco Testing to perform a stability test. You can select the app exploration test. If an exception is detected, you can obtain the exception log from the tool.

If you know the specific reproduction steps, try the following operations:

1. Modify the app code to create a test button. Click this button to enumerate all handles of the process.
  ```
  import { fileIo, ListFileOptions } from '@kit.CoreFileKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    build() {
      RelativeContainer() {
        Text(this.message)
          .id('HelloWorld')
          .fontSize($r('app.float.page_text_font_size'))
          .fontWeight(FontWeight.Bold)
          .alignRules({
            center: { anchor: '__container__', align: VerticalAlign.Center },
            middle: { anchor: '__container__', align: HorizontalAlign.Center }
          })
          .onClick(() => {
            this.message = 'Welcome';
            let listFileOption:ListFileOptions={};
            listFileOption.recursion = false;
            listFileOption.listNum = 10000;
            fileIo.listFile("/proc/self/fd", listFileOption, (err: BusinessError, fileNames: Array<string>) => {
              if (err) {
                console.error("list file failed, message:", err.message + ", code:" + err.code);
              } else {
                console.log("count:", fileNames.length);
                fileNames.forEach(fileName => {
                  let fd: number = Number(fileName);
                  try {
                    let actName = fileIo.dup(fd);
                    console.info('fd:', fd);
                    console.info('path:', actName.path);
                    fileIo.close(actName);
                  } catch(e) {
                    console.info(e);
                  }
                });
              }
            });
          })
      }
      .height('100%')
      .width('100%')
    }
  }
  ```
2. Try to reproduce the problem, click the test button corresponding to the preceding code, and analyze the log output to check which handles are added. If the number of handles does not increase significantly, repeat this step.
  The demo code can only print the file path of the app sandbox directory. Files in other system paths may not be printed due to permission issues. Therefore, this code can only be used to locate file handle leaks in the sandbox directory.
