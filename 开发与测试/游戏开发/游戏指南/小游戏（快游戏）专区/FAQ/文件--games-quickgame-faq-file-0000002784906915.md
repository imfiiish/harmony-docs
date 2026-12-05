---
title: "文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-file-0000002784906915
fileName: games-quickgame-faq-file-0000002784906915
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > FAQ"
updated: "2026-10-26 08:58:23"
---
# 文件

#### 调用FileSystemManager.rmdir删除目录，执行返回成功，但实际上并没有清除缓存，如何处理？

由于登录账号前后，对文件操作会存放在不同区域，建议登录账号后再对文件进行操作，不登录的话可能出现无法找到文件的问题。

#### 快游戏使用 FileSystemManager.readfile 读文件，日志显示file operate success，但没打印数据，如何处理？

使用[FileSystemManager.readFile](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-file-0000002399676805#section1364511142512)，若指定编码方式encoding为binary或者不指定，返回数据为ArrayBuffer数组类型，此时无法直接把数据打印在日志或用json.stringify转换。当指定编码方式encoding为utf8时，可以使用json.stringify转换数据打印在日志中。

#### 调用FileSystemManager.rmdirSync时出现“no such file or directory”的错误，如何处理？

传入参数dirPath直接设置用户目录路径，不需要加后缀/ 。

#### 调用FileSystemManager.copyFile将文件写入缓存，出现“no such file or directory”，如何处理？

**问题定位**

如果调用接口使用的源文件是临时文件，则该接口目前不支持此场景。

**解决方案**

需要先调用[FileSystemManager.saveFile](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-file-0000002399676805#section177563353918)接口将临时文件保存到本地，然后再调用copyFile接口写入缓存。

调用copyFile时传入的源文件路径应该是调用saveFile返回值中的uri。

详细示例代码如下：

```
var fileSystemManager = qg.getFileSystemManager();
var savedFilePath = '',
fileSystemManager.saveFile({
    tempFilePath: 'temp file path',
filePath: 'target file path',
    success : function(res) {
        console.log("saveFile success res = " + JSON.stringify(res));
savedFilePath = res;
    },
    fail : function(data) {
        console.log("saveFile fail " + JSON.stringify(data));
    },
    complete : function() {
        console.log("saveFile complete" );
    }
})
fileSystemManager.copyFile({
    srcPath : 'savedFilePath',  //源文件路径，填写saveFile函数success回调的地址
    destPath : 'target path',
    success : function() {
        console.log("copy success" );
    },
    fail : function(data) {
        console.log("copy fail " + JSON.stringify(data));
    },
    complete : function() {
        console.log("copy complete" );
    }
})
```

#### 调用FileSystemManager.saveFile接口时出现“{"errCode":6,"errMsg":"the maximum size of the file storage limit is exceeded"}”的错误，如何处理？

**问题定位**

本地数据缓存的总大小限制为10MB，单次存入缓存中的数据大小限制为1MB，超过大小则会报如上错误。

**解决方案**

建议控制单次文件写入时的大小。

#### 如果快游戏需要加载较大的本地资源文件，如何处理？

该功能适用不需要接入华为账号和支付的场景，主要用于海外版本快应用，如果快游戏要接入账号和支付，参见“[开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-dev-runtimegame-guide-0000002317894824)”。

#### 使用qg.downloadFile下载和解压远程压缩文件失败

**问题现象**

快游戏加载大量资源时，使用qg.downloadFile接口远程下载服务端的zip压缩文件资源，无法正常下载、解压。

**问题定位**

无法正常下载、解压文件可能有如下原因：

1. 调用downloadFile接口时，没有传入filePath，却未获取文件临时存放路径。
  filePath是选填参数，如果调用接口没有传入，文件存放于临时路径，需访问在success回调中获取的临时路径获取文件。
2. 传入的filePath仅仅是一个目录。
  filePath的格式要求为：文件存放路径+文件名称
3. 传入的filePath格式正确，但是传入的文件路径不是用户本地可以读取的路径。

**解决方案**

1. 如果没有传入filePath，通过success回调获取文件的临时存放路径，示例代码如下：
  ```
  success(res) {
          let filePath = res.tempFilePath;
  }
  ```
2. 如果filePath仅设置为目录，需在存放目录后再加上下载文件的文件名。
3. 如果filePath已设置为目录+文件名，确保文件目录是通过qg.env.USER_DATA_PATH获取的用户有读写权限的目录。示例代码如下：
  ```
  qg.downloadFile({
          url: "http://127.0.0.1:8080/docs/test.zip",     
          filePath:qg.env.USER_DATA_PATH +"/sdcard/Pictures/Screenshots/test.zip",                      
          success() {
                  console.log("success");
          },
          fail(e) {
                  console.error(e.errMsg);
          },
          complete() {
                  console.log("complete");
          }
  });
  ```
4. 成功获取文件后，使用qg.getFileSystemManager.unzip(Object object)接口进行解压，示例代码如下：
  ```
  var filePath = res.filePath        //获取的下载后的zip文件
  var fileSystemManager = qg.getFileSystemManager();
  fileSystemManager.unzip({
          zipFilePath: filePath,
          targetPath: qg.env.USER_DATA_PATH +"/test",
                  success(res) {
                          console.log("unzip success!");
                  },
                  fail(e) {
                          console.log("unzip fail :", e.errMsg);
                  }
  });
  ```
