---
title: "VulkanMemory API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-vulkanmemory-api-not-paired
fileName: ide-vulkanmemory-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:59"
---
# VulkanMemory API Not Paired

Call **vkFreeMemory()** in a timely manner after use to release the Vulkan memory allocated via **vkAllocateMemory()**. Otherwise, the GPU memory cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "VulkanMemory API Not Paired",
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

#include <vulkan/vulkan.h>
void AllocateVulkanMemoryWithFree(VkDevice device) 
{
    VkMemoryAllocateInfo allocInfo = {};
    allocInfo.sType = VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO;
    allocInfo.allocationSize = 1024;
    
    VkDeviceMemory memory;
    
    vkAllocateMemory(device, &allocInfo, nullptr, &memory);
    
    // Use the memory.
    
    // Properly release the Vulkan memory.
    vkFreeMemory(device, memory, nullptr);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <vulkan/vulkan.h>
void AllocateVulkanMemoryWithoutFree(VkDevice device) 
{
    VkMemoryAllocateInfo allocInfo = {};
    allocInfo.sType = VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO;
    allocInfo.allocationSize = 1024;
    
    VkDeviceMemory memory;
    
    // Allocate memory.
    vkAllocateMemory(device, &allocInfo, nullptr, &memory);
    
    // Use the memory.
    // Not released - GPU memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
