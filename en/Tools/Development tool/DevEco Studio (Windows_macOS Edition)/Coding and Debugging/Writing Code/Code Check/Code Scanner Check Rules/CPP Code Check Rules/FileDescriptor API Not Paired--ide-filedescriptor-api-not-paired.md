---
title: "FileDescriptor API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-filedescriptor-api-not-paired
fileName: ide-filedescriptor-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:56"
---
# FileDescriptor API Not Paired

Call **close()** in a timely manner after use to close the file descriptor opened via **open()**. Otherwise, the file descriptor cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "FileDescriptor API Not Paired",
           "severity": "error",
           "skip": false
         }
       ]
     }
   }
}
```

#### Example of Correct Code

```
// Positive example

#include <fcntl.h>
#include <unistd.h>
void OpenFileWithClose() 
{
    int fd = open("/path/to/file", O_RDONLY);
    
    if (fd == -1) {
        return;
    }
    
    // Read the file.
    
    // Properly close the file descriptor.
    close(fd);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <fcntl.h>
void OpenFileWithoutClose() 
{
    // Open the file.
    int fd = open("/path/to/file", O_RDONLY);
    
    if (fd == -1) {
        return;
    }
    
    // Read the file.
    
    // Not closed - file descriptor leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
