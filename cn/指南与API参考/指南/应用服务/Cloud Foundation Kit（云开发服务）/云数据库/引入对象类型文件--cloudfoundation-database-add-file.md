---
title: "引入对象类型文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-database-add-file
fileName: cloudfoundation-database-add-file
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 云数据库"
updated: "2026-11-30 07:08:08"
---
# 引入对象类型文件

#### 约束与限制

支持Phone、Tablet设备。并且从5.1.0(18)版本开始，新增支持Wearable设备；从5.1.1(19)版本开始，新增支持TV设备；从6.1.0(23)版本开始，新增支持PC/2in1设备。

#### 前提条件

- 已[新增对象类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-database-add-object)。
- 已[新增存储区](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-database-add-zone)。

#### 操作步骤

1. 将对象类型中导出的json格式文件命名为schema.json，拷贝到DevEco Studio项目的“AppScope/resources/rawfile”或者“entry/src/main/resources/rawfile”目录下。在编译构建过程中，AppScope目录下的资源文件会合入到模块的资源文件中，详细信息请参见[资源分类](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/resource-categories-and-access#资源分类)。
2. 按照HarmonyOS 开发者中心创建的对象类型“BookInfo”在代码工程“entry/src/main/ets/model”目录下创建BookInfo.ets文件，文件内容参考以下代码。
  在HarmonyOS 开发者中心创建的字段类型与ArkTS数据类型的匹配关系如下：
  - String、Text对应string。
  - Boolean对应boolean。
  - Byte、ByteArray对应Uint8Array。
  - Short、Integer、Long、Float、Double、IntAutoIncrement、LongAutoIncrement对应number。
  - Date对应Date。
  ```
  import { cloudDatabase } from '@kit.CloudFoundationKit';
  
  class BookInfo extends cloudDatabase.DatabaseObject {
    public naturalbase_ClassName(): string {
      return 'BookInfo';
    }
  
    public id: number | undefined;
    public bookName: string | undefined;
    public author: string | undefined;
    public price: number | undefined;
    public borrowerId: number | undefined;
    public borrowerName: string | undefined;
    public borrowerTime: Date | undefined;
  }
  
  export { BookInfo };
  ```
