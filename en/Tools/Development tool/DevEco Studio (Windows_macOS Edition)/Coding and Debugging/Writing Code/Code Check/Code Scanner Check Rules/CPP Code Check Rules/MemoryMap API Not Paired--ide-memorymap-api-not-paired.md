---
title: "MemoryMap API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-memorymap-api-not-paired
fileName: ide-memorymap-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# MemoryMap API Not Paired

Call **munmap()** in a timely manner after use to unmap the memory mapped via **mmap()**. Otherwise, the virtual address space cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "MemoryMap API Not Paired",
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

#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
void MapMemoryWithUnmap() 
{
    int fd = open("/path/to/file", O_RDONLY);
    if (fd == -1) return;
    
    void *mapped = mmap(nullptr, 4096, PROT_READ, MAP_PRIVATE, fd, 0);
    
    if (mapped == MAP_FAILED) {
        close(fd);
        return;
    }
    
    // Use the mapped memory.
    
    // Properly unmap the memory.
    munmap(mapped, 4096);
    close(fd);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
void MapMemoryWithoutUnmap() 
{
    int fd = open("/path/to/file", O_RDONLY);
    if (fd == -1) return;
    
    // Map the memory.
    void *mapped = mmap(nullptr, 4096, PROT_READ, MAP_PRIVATE, fd, 0);
    
    if (mapped == MAP_FAILED) {
        close(fd);
        return;
    }
    
    // Use the mapped memory.
    
    // Not unmapped - address space leak!
    close(fd);
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
