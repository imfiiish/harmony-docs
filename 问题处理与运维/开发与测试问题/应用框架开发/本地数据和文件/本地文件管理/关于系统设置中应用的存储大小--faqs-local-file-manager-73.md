---
title: "关于系统设置中应用的存储大小"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-73
fileName: faqs-local-file-manager-73
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:30"
---
# 关于系统设置中应用的存储大小

#### 问题现象

系统设置-存储-应用大小页面如下，其中“应用”、“数据”、“缓存”这三个存储数据的值分别表示什么含义？开发者如何查询本应用的这三个存储数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/iFNMAMp9TWyAwllMNNBODQ/zh-cn_image_0000002629059028.png?HW-CC-KV=V1&HW-CC-Date=20261205T121434Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECD602114971D98B976497AC8647DC095275EAC64B142E9D354219D744C46F34)

#### 解决方案

1. 系统设置-存储-应用大小页面中的“应用”、“数据”、“缓存”这三个存储数据分别对应BundleStats中的appSize、dataSize、cacheSize。可以参考官网应用及文件系统空间统计章节的表2应用空间统计。
  | 设置中的存储显示 | BundleStats属性 | 含义 | 统计路径 |
  | --- | --- | --- | --- |
  | 应用 | appSize | 应用安装文件大小（单位为Byte） | 应用安装文件保存在以下目录：/data/storage/el1/bundle |
  | 缓存 | cacheSize | 应用缓存文件大小（单位为Byte） | 应用的缓存文件保存在以下目录： /data/storage/${el1-el5}/base/cache /data/storage/${el1-el5}/base/haps/${moduleName}/cache 说明：${el1-el5}指的是[el1，el2，el3，el4，el5目录](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-sandbox-directory#应用文件目录与应用文件路径)。${moduleName}是模块名。 |
  | 数据 | dataSize | 应用文件存储大小（除应用安装文件）（单位为Byte） | 应用文件通常由本地文件、分布式文件、数据库文件等部分组成。 本地文件保存在以下目录（注意缓存文件目录为以下目录的子目录）： /data/storage/${el1-el5}/base 分布式文件保存在以下目录： /data/storage/el2/distributedfiles 数据库文件保存在以下目录： /data/storage/${el1-el5}/database 说明：${el1-el5}指的是[el1，el2，el3，el4，el5目录](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-sandbox-directory#应用文件目录与应用文件路径)。 |
2. 开发者可以通过storageStatistics.getCurrentBundleStats查询本应用的“应用”、“数据”、“缓存”这三个存储数据。示例代码如下：
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { storageStatistics } from '@kit.CoreFileKit';
  
  @Entry
  @Component
  struct QueryAppStorageSize {
    @State appSize: number = 0;
    @State cacheSize: number = 0;
    @State dataSize: number = 0;
    @State totalSize: number = 0;
  
    aboutToAppear(): void {
      this.getCurrentBundleStats();
    }
  
    getCurrentBundleStats() {
      storageStatistics.getCurrentBundleStats((err: BusinessError, bundleStats: storageStatistics.BundleStats) => {
        if (err) {
          console.error(`Invoke getCurrentBundleStats failed, code is ${err.code}, message is ${err.message}`);
        } else {
          console.info(`Invoke getCurrentBundleStats succeeded`);
          this.appSize = bundleStats.appSize; // 应用安装文件大小
          this.cacheSize = bundleStats.cacheSize; // 应用缓存文件大小
          this.dataSize = bundleStats.dataSize; // 应用文件存储大小（除应用安装文件）
          this.totalSize = this.appSize + this.dataSize;
        }
      });
    }
  
    build() {
      Column({ space: 20 }) {
        Text(`应用安装文件大小：${this.appSize} Byte`);
        Text(`应用缓存文件大小：${this.cacheSize} Byte`);
        Text(`应用文件存储大小（除应用安装文件）：${this.dataSize} Byte`);
        Text(`应用总计大小：${this.totalSize} Byte`);
      }
      .width('100%')
      .alignItems(HorizontalAlign.Center);
    }
  }
  ```
  运行效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/5kUNq_N1S1aWZ0NRGttP4g/zh-cn_image_0000002659258331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121434Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB5DFA1A7A7F59DCC053DFE0BB6DDF4EA64EBDFA73B490AA25E4DE1E2E4FC7C6)
3. 如果需要继续查询对应存储空间下的文件信息，可以参考获取文件大小和文件类型。
