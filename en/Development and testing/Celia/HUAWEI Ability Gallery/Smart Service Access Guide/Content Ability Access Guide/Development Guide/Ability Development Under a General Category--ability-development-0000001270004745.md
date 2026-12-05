---
title: "Ability Development Under a General Category"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/ability-development-0000001270004745
fileName: ability-development-0000001270004745
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Ability Development Under a General Category

HUAWEI Ability Gallery provides a set of general card templates for presenting content abilities. The presentation styles of these templates are different. You can select templates matching your ability content so that proper UIs can be rendered. When developing a content ability, you are advised to use general card templates.

#### **1. Development Process**

1. Select a general template for each response based on service requirements (for details, please refer to Card Template Categories.
2. Develop APIs based on API definitions of the corresponding templates. Ensure that each response carries the template type and data structure.
3. Perform joint commissioning with HUAWEI Ability Gallery.
4. Release the ability.

#### **2. Template Types**

Currently, general card templates are divided into the following types:

**Text and image**: displays basic information about an item. It is recommended for the following ability categories: encyclopedia, express delivery, recipes, news, and email.

- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.02655222056335086656471733654711:50001231000000:2800:F9E56F21A4BAD45F9076D2B6B0B134ED293BEE0D760CEDA5BDC6EC61755CC427.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID basic-template.
  **Grid**: displays one or more items through pictures. It is recommended for the following ability categories: search by picture, album, video, and movie.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.55428893278225278425809578296841:50001231000000:2800:8FC07A7DC35D06C7E35E969D90CEB42A4735009026B4ED51E73AFA096410430D.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID grid-template.
  **Transaction**: highlights the price of an item. It is recommended for the following ability categories: entrance ticket, movie ticket, and commodity information.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.22707867561137384198575196725193:50001231000000:2800:3A245997FFA8ADAEF814A70C2CFAF03D76E72EA62CC70CDB628105541640BEE2.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID transaction-template.
  **Briefing**: highlights a piece of key data or a summary. It is recommended for the following ability categories: navigation, stock details, walk step statistics, and taxis hailing.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.49577651862255617938546900947898:50001231000000:2800:B839E847E0760F5526FB2C0713A3BD284FF3589CE0C0EFD4625C4530CBE6BB4C.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID data-template. Schedule: mainly displays the start and end time.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.00048402416795277446597737960049:50001231000000:2800:018D2657CDFBA484F50D08B3998C8E08D66F780D80B3BD20ADCE554A50B20F1A.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID schedule-template.
  **Serial control**: mainly displays interactive controls (such as icons, toggle buttons, and option buttons) for an item.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.82708806819935077195129273422318:50001231000000:2800:98B75FD30779085553E58D4BE77E0B3A82030624CF3FE2EB668F1F0A3ED94715.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID serialControl-template.
  **Parallel control**: mainly displays multiple parallel interactive controls (such as icons and check boxes) for a topic.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.84546286475696141252642435575071:50001231000000:2800:7993EC30FE7031E876E7EED8FC3BE99AD62A5DE2080D8D932F996184E67A6BE2.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID parallelControl-template.
  **Auxiliary**: supplements basic information about an item.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.19069708067216808319210893461699:50001231000000:2800:5A91FAD8F3D7714BEEA5899D86551A43ED7D4CE8D39730C4B183DBECB3F09147.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID **auxiliary-template**.
  If a single card template is insufficient to encapsulate content for your ability, you can combine multiple card templates based on your requirements. The compound templates are divided into the following types:
  **List**: arranges multiple templates of the same type vertically. When multiple rounds of voice interaction are supported, a sequence number will be automatically added prefixing each template.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.36157007371216850905766531692774:50001231000000:2800:BA0DF6DD5B18609B9DBC05FB0431D9DB85A22A7B82A1726E542C7AF9C6E57285.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry IDs of all sub templates that are used. The template schema is the same as that of the sub templates.
  **Primary/Secondary**: arranges two types of templates vertically with the primary template places on the top. Multiple secondary templates of the same type are permitted.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162819.33053747734930388751419060509366:50001231000000:2800:DC76C77EA8B6A08A76B8E200EA7E4175311EFFBC5634AFF12FA6D8EA5011A625.png?needInitFileName=true?needInitFileName=true)
  The slot IDs and components of the primary and secondary templates are used. The mandatory settings of the primary template are used.
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry IDs of all sub templates that are used. The template schema is the same as that of the secondary template.
