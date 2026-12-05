---
title: "request上传下载参数校验问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/core-file-kit-faq-0002
fileName: core-file-kit-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理 > 常见问题"
updated: "2026-11-25 08:18:31"
---
# request上传下载参数校验问题排查

**Q：报错“the parameters check fails this is fail path”如何解决？**

**A：**

```
public static timelineReceivedResult(path: string): void {
  if (!path) {
    console.error('Invoke empty file path')
    return;
  }
  let filename = path.substring(path.lastIndexOf("/") + 1);
  let uri = fileUri.getUriFromPath(path);
  let header = new Map<Object, string>();
  let files: Array<request.File> = [
    {
      filename: filename,
      name: 'test',
      uri: uri,
      type: 'txt'
    }
  ]
  let data: Array<request.RequestData> = []; // { name: 'name', value: 'value' }
  let uploadConfig: request.UploadConfig = {
    url: 'http://xx.xx.xx.xx:8800',
    header: header,
    method: 'POST',
    files: files,
    data: data
  }

  // Upload the local application file to the web server.
  try {
    request.uploadFile(context, uploadConfig)
      .then((uploadTask: request.UploadTask) => {
        uploadTask.on('complete', (taskStates: Array<request.TaskState>) => {
          for (let i = 0; i < taskStates.length; i++) {
            console.info(`upload complete taskState: ${JSON.stringify(taskStates[i])}`);
          }
        });
      })
      .catch((err: BusinessError) => {
        console.error(`Invoke uploadFile failed, code is ${err.code}, message is ${err.message}`);
      })
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    console.error(`Invoke uploadFile failed, code is ${err.code}, message is ${err.message}`);
  }
}
```

当参数检查失败时，系统会进入错误处理路径。

请尝试在cache里上传，当前仅支持“internal”协议，对应在cache目录下。

参考链接：[@ohos.request (上传下载)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request)。

**Q：[request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request)上传文件后通过[on('headerReceive')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request#onheaderreceive7)获取headerReceive内容：**

```
{ "headers": {},"body": "{"code ":0,"msg ":"操作成功","data ":{"name ":"file.png ","url ":"","path ":""}}"}
```

使用JSON序列化解析，报错Error message:Unexpected Object in JSON：

```
let headerObject: RequestUploadHeaderInterface = JSON.parse(headersStr)
```

如何解决？

**A：**通过JSON校验工具可以看出，需要序列化的内容不是正规的JSON字符串，若在已知响应内容的情况下，通过属性名的字符串形式获取body对象的属性，再用JSON序列化，如：JSON.parse(headersStr["body"])。
