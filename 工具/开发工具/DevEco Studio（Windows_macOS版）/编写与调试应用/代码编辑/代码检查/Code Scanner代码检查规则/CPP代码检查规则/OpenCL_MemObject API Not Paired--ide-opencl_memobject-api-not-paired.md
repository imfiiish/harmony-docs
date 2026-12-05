---
title: "OpenCL_MemObject API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-opencl_memobject-api-not-paired
fileName: ide-opencl_memobject-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:48"
---
# OpenCL_MemObject API Not Paired

使用clCreateBuffer()或clCreateImage()创建的OpenCL内存对象，使用完毕后，需及时调用clReleaseMemObject()进行释放，避免内存对象无法回收，造成内存泄漏。

#### 规则配置

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "OpenCL_MemObject API Not Paired",
           "severity": "error",
           "skip": false
         }
       ]
     }
   }
}
```

#### 正例

```
// 正例代码

#include <CL/cl.h>

void SecureBuffer(cl_context context)
{
    cl_int err;
    size_t bufferSize = 1024 * 1024;
    // 创建 Buffer
    cl_mem buffer = clCreateBuffer(context, CL_MEM_READ_WRITE, bufferSize, nullptr, &err);
    // 使用 buffer...
    
    // 正确销毁
    clReleaseMemObject(buffer);
}
void SecureImage(cl_context context)
{
    cl_image_format format = { CL_RGBA, CL_UNORM_INT8 };
    cl_image_desc desc = { CL_MEM_OBJECT_IMAGE2D, 1920, 1080, 0, 0, 0, 0, 0, 0, nullptr };
    cl_int err;
    // 创建 Image 对象（引用计数 = 1）
    cl_mem image = clCreateImage(context, CL_MEM_READ_WRITE, &format, &desc, nullptr, &err);
    // 使用 image...
    // 正确销毁
    clReleaseMemObject(image);
}
```

#### 反例

```
// 反例代码

#include <CL/cl.h>

void LeakBufferExample(cl_context context)
{
    cl_int err;
    size_t bufferSize = 1024 * 1024;
    // 创建 Buffer
    cl_mem buffer = clCreateBuffer(context, CL_MEM_READ_WRITE, bufferSize, nullptr, &err);
    // 使用 buffer...
    
    // 未释放 - 内存泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)
