---
title: "(可选）一键生成Model Class"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-modelclass
fileName: agc-harmonyos-clouddev-modelclass
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 开发云侧工程 > 开发云数据库"
updated: "2026-11-28 01:35:11"
---
# (可选）一键生成Model Class

云数据库支持从端侧或者云侧云函数（含云对象）访问云数据库，代码涉及调用云数据库时，需引入对应云数据库对象类型的Model Class。当前支持为对象类型一键生成Server Model与Client Model，供您在端侧及云侧云函数（含云对象）开发时引用。

#### 生成Server Model

1. 右击需要调用的对象类型文件（以“Post.json”为例），选择“Generate Server Model”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/WEXwplDSSQCyAn46FVAFsA/zh-cn_image_0000002214704509.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=450A086C57D8670DF997BFC1F1E33E9DE99684432EF7CA082F71D0B2E7F01D6A)
2. 选择生成的Server Model文件存放的云函数（或云对象）目录，以“id-generator”为例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/M4mmly1QRPi_mV20MDc58A/zh-cn_image_0000002214704513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E274300ED4AD093C6F56B17A03AEFE36755441B0B7CF2DB221DDC720953DC610)
3. 点击“OK”。
  指定目录下生成对应对象类型的Server Model文件，后续您便可以在代码中方便地引用该Server Model 。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/St-Hn2unQT6XG9YtGPD4pQ/zh-cn_image_0000002179498268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=400924780E5B7AC141EBB059053B8E9F7DA4F104D9D19651BCF176FC9F8F665A)
4. 在云对象“id-generator”目录的package.json文件中引入@hw-agconnect/cloud-server依赖。
  ```
  "dependencies": {
    "@hw-agconnect/cloud-server": "latest"
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/9AyewmGOS4-ELub91j_kQg/zh-cn_image_0000002308906729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=86F84C4D1412C742B09A37BE50DFB6A457833B1792865BA136BF3809CF01E3E7)
5. 在云对象文件idGenerator.ts中添加如下代码，实现云函数访问云数据库。
  ```
  import { cloud } from '@hw-agconnect/cloud-server'; 
  import { Post } from './Post'; // Post是Server Model 
  
  // Demo是Post对象类型使用的存储区名
  const collection = cloud.database({ zoneName: 'Demo' }).collection(Post);
  
  // IdGenerator云对象，实现了对Post对象类型的查询和更新
  export class IdGenerator {
    query() {
      return collection.query().get();
    }
  
    upsert(posts: Post[]) {
      return new Promise((resolve, reject) => {
        collection.upsert(posts.map(post => Post.parseFrom(post)))
          .then(result => resolve({ result }))
          .catch(err => reject(err))
      });
    }
  }
  ```
  如果定义的云数据库表字段中包含ByteArray或Date类型的字段，在插入或者更新云数据库时需要使用Server Model的parseFrom方法将入参转化成API识别的类型，例如上述示例中的Post.parseFrom方法。

#### 生成Client Model

1. 右击需要调用的对象类型文件（以“Post.json”为例），选择“Generate Client Model”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/3qU6vFzeR-Cnvx0vv0SGNw/zh-cn_image_0000002214858901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7FABA4DBE6D46068FBD9E391B1475A89ECBD09FD92EBE93BAACDE73C1413024)
2. 选择生成的Client Model文件存放的端侧目录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/WkIjyIJjQ_OMulGNVrXwfQ/zh-cn_image_0000002214858897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AD59D6BF7F4250DCB8B617650C4056DF2548DF49DC5BF801ADEBA51798DA6CA)
3. 点击“OK”。
  指定目录下生成对应对象类型的Client Model文件，后续您便可以在端侧代码中方便地引用该Client Model，具体可参考端云一体化工程初始化代码中的Client Model示例（“ets/pages/CloudDb/Post.ts”）在CloudDb.ets以及DbInset.ets中的引用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/iWiRi_yaSY2pZ2tV8c2AGA/zh-cn_image_0000002179338564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B31660B0D3AB047DFC7E9115DC0290ED576ED0FDF754848E4D76219DB9D3B477)
