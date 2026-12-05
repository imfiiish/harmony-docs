---
title: "GL_Buffer API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-gl_buffer-api-not-paired
fileName: ide-gl_buffer-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:57"
---
# GL_Buffer API Not Paired

Call **glDeleteBuffers()** in a timely manner after use to delete the OpenGL buffer generated via **glGenBuffers()**. Otherwise, the GPU memory cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "GL_Buffer API Not Paired",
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

#include <GLES3/gl3.h>
void CreateGLBufferWithDelete() 
{
    GLuint buffer;
    
    glGenBuffers(1, &buffer);
    glBindBuffer(GL_ARRAY_BUFFER, buffer);
    glBufferData(GL_ARRAY_BUFFER, 1024, nullptr, GL_DYNAMIC_DRAW);
    
    // Use the buffer.
    
    // Properly delete the GL buffer.
    glDeleteBuffers(1, &buffer);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <GLES3/gl3.h>
void CreateGLBufferWithoutDelete() 
{
    GLuint buffer;
    
    // The buffer is generated but not deleted. - GPU memory leak!
    glGenBuffers(1, &buffer);
    glBindBuffer(GL_ARRAY_BUFFER, buffer);
    glBufferData(GL_ARRAY_BUFFER, 1024, nullptr, GL_DYNAMIC_DRAW);
    
    // Use the buffer.
    
    // Not deleted - GPU memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
