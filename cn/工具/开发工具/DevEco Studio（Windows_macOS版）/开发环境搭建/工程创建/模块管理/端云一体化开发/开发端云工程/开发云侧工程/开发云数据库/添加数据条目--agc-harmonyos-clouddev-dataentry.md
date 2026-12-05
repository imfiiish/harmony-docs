---
title: "添加数据条目"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-dataentry
fileName: agc-harmonyos-clouddev-dataentry
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 开发云侧工程 > 开发云数据库"
updated: "2026-11-28 01:35:05"
---
# 添加数据条目

创建完对象类型后，您可在对象类型内添加数据条目（DataEntry），并配置数据所在的存储区。

支持手动创建和自动生成数据条目文件。

#### 手动创建数据条目文件

1. 右击“clouddb/dataentry”目录，选择“New > Cloud DB Data Entry”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/3CkVHtFkT4WFh4Vu7E-daQ/zh-cn_image_0000002416495669.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=95E548BC4B31D79ECC14B6BB3D319DD8E36246D05AB9AA0F4695D9019AEFB025)

1. 在“Associated Cloud DB Object Type”栏选择需添加数据条目的对象类型，在“Enter Cloud DB Data Entry Name”栏定义数据条目文件名，完成后点击“OK”。
  例如，选择刚刚创建的对象类型“objecttype1”，数据条目文件取默认名“d_objecttype1”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/MODRWE4uTfSYq4WjQS-8gQ/zh-cn_image_0000002214858965.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=79309690872C06CF7F24AD99134122C4BC9762DBCAFA1821A1B76DE8F823A3D3)
  如下图，“clouddb/dataentry”目录下生成并打开新建的数据条目JSON文件“d_objecttype1”，该文件中已为您预置好所属对象类型名称（“objecttype1”）与对象类型的字段名（“id”、“bookName”、“author”、“price”、“publishTime”、“shadowFlag”）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/ijMrL4QwSf-l-_skg0vFDw/zh-cn_image_0000002214858961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=02F372690E072BCA65A2DF08A3FF13DAEFED0F342D25952E5F9CD9B1BB19E8D0)
2. 配置存储区和字段的值（即数据）。
  - “cloudDBZoneName”：配置存储区名称。上图示例中的“default”表示添加数据条目至default存储区。支持修改，如下图“cloudDBZoneName1”。另外，在使用API访问云数据库编码时需要引用该字段。
  - “objects”：配置当前对象类型中所有字段的值，即写入数据。一个对象（object）即为一条数据，您可以通过新建一个对象（object）来为字段赋新值，也可以修改某个对象（object）下字段的值（主键或加密字段的值不支持修改）。如下图，写入了两条数据。
    - 如果字段的数据类型为“String”，字段值最大长度为200个字符。
    - 如果字段的数据类型为“Text”，字段值最大长度为100000000个字符。
    | 字段 | 数据条目1 | 数据条目2 |
    | --- | --- | --- |
    | author | Nancy | Peter |
    | shadowFlag | true | false |
    | bookName | My Favorite Book | Your First English Book |
    | id | 10 | 20 |
    | price | 10.5 | 20.5 |
    | publishTime | 19961007 | 19961007 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/HphLKG7YRWiHNriuegGYsQ/zh-cn_image_0000002179338640.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8C8F4600DD8B6B4571EBF843CE39D2AA13DD1D3A86A0DAACE5AC0994DA588E8)

#### 自动生成数据条目文件

1. 右击对象类型JSON文件，选择“Generate Data Entry”。
  依旧以对象类型“objecttype1”为例，其包含了“id”、“bookName”、“author”、“price”、“publishTime”、“shadowFlag”六个字段。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/LSXAe0fvQKSkQTtVY7nrdw/zh-cn_image_0000002485251140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=21D0732917C6A9D486E54AAE969FDB281D439ED94A35229D8B1F0324BEBAB9C6)

1. 在弹出的“New Cloud DB Data Entry”框内，为即将生成的数据条目文件定义名称。此处取默认值“d_objecttype1”为例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/1K-yGst0SwCa5PCWJ0woUw/zh-cn_image_0000002179498336.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D3F8AB7BDB423F54E064EF662B8972D2E55A3710F9E0EBEF8D52C4B78F89E0F)
  如下图，“clouddb/dataentry”目录下自动为对象类型“objecttype1”生成数据条目文件“d_objecttype1”，该文件中已为您预置好所属对象类型名称（“objecttype1”）与对象类型的字段名（“id”、“bookName”、“author”、“price”、“publishTime”、“shadowFlag”）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/3S3_0qK4RAmH-2-xrqfj0Q/zh-cn_image_0000002179338636.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E4E68032E79A546736ACD633971EF05DC14546CA9AFB65785F646BD824FFE36)
2. 配置存储区和字段的值（即数据）。
  - “cloudDBZoneName”：配置存储区名称。上图示例中的“default”表示添加数据条目至default存储区。支持修改，如下图“cloudDBZoneName1”。另外，在使用API访问云数据库编码时需要引用该字段。
  - “objects”：配置当前对象类型中所有字段的值，即写入数据。一个对象（object）即为一条数据，您可以通过新建一个对象（object）来为字段赋新值，也可以修改某个对象（object）下字段的值（主键或加密字段的值不支持修改）。如下图，写入了两条数据。
    - 如果字段的数据类型为“String”，字段值最大长度为200个字符。
    - 如果字段的数据类型为“Text”，字段值最大长度为100000000个字符。
    | 字段 | 数据条目1 | 数据条目2 |
    | --- | --- | --- |
    | author | Nancy | Peter |
    | shadowFlag | true | false |
    | bookName | My Favorite Book | Your First English Book |
    | id | 10 | 20 |
    | price | 10.5 | 20.5 |
    | publishTime | 19961007 | 19961007 |
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/GBRD_QUzRg6I64d6GMkRTQ/zh-cn_image_0000002179338640.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB503A968802B58B16E4D1B4BFB8BC883FCFAE6F884CDF23A45033B95110C3CF)
