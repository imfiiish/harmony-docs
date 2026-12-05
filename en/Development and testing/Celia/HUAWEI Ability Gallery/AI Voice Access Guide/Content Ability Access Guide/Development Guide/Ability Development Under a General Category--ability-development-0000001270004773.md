---
title: "Ability Development Under a General Category"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/ability-development-0000001270004773
fileName: ability-development-0000001270004773
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > Content Ability Access Guide > Development Guide"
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162904.71747192925083244661862266680428:50001231000000:2800:1CE84DE28ED4CAA4F1982FF774D1CE6C79FD5BAA19F5AE93074D608C4C48B4DB.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID basic-template.
  **Grid**: displays one or more items through pictures. It is recommended for the following ability categories: search by picture, album, video, and movie.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162904.65477607945978182870134299803224:50001231000000:2800:5EF1D6DDC75638882B5D4D4BE44536F01ADE5D81F197BB641C8066B18C50E139.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID grid-template.
  **Transaction**: highlights the price of an item. It is recommended for the following ability categories: entrance ticket, movie ticket, and commodity information.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162904.67515703932776408760590694892554:50001231000000:2800:6D2D778D1D80B7D71E0317CC9A3A43903005998C8B1F35A8498A296307E3FF06.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID transaction-template.
  **Briefing**: highlights a piece of key data or a summary. It is recommended for the following ability categories: navigation, stock details, walk step statistics, and taxis hailing.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.40159064055062212780111991735854:50001231000000:2800:63F5CEFADB1CFC90677F5D53A6880F565F1E502B0593073EB15E0D4BF8862A5E.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID data-template. **Schedule**: mainly displays the start and end time.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.08765552131136497759390111079744:50001231000000:2800:1F3CC25598B0E8039CDB3DFEF53FCE6C617556FC10BB8E7D8ECFF441F3AEB938.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID schedule-template.
  **Serial control**: mainly displays interactive controls (such as icons, toggle buttons, and option buttons) for an item.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.27136533289571109016318970276791:50001231000000:2800:5A83D409480EF40DAC177726D2FDAAD0A1EEC2D13820E6D31074A648E499334C.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID serialControl-template.
  **Parallel control**: mainly displays multiple parallel interactive controls (such as icons and check boxes) for a topic.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.09375656684676961790503362453441:50001231000000:2800:B32EDF767827621991CB2D6284BD012EE335631EB982D6D1D6E5B1F78F6CDC8B.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID parallelControl-template.
  **Auxiliary**: supplements basic information about an item.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.13308589625864879795629511105042:50001231000000:2800:64F567DFDB8729CBE1331F9891E20D00AE7D7EABB88B10EDE6650F77BE53B0BA.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID **auxiliary-template**.
  If a single card template is insufficient to encapsulate content for your ability, you can combine multiple card templates based on your requirements. The compound templates are divided into the following types:
  **List**: arranges multiple templates of the same type vertically. When multiple rounds of voice interaction are supported, a sequence number will be automatically added prefixing each template.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.99113461088438874209778152997475:50001231000000:2800:53CEF2D966EA89B471DFE065D0ABCF751AE79B1A7FAF3483F1BFB8308C7EB361.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry IDs of all sub templates that are used. The template schema is the same as that of the sub templates.
  **Primary/Secondary**: arranges two types of templates vertically with the primary template places on the top. Multiple secondary templates of the same type are permitted.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162905.84322734739045635987099364715395:50001231000000:2800:0425D04ABCE65AFDE1D6A6C61C33D2EAD4DF46D6038E91063739F90CACE81215.png?needInitFileName=true?needInitFileName=true)
  The slot IDs and components of the primary and secondary templates are used. The mandatory settings of the primary template are used.
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry IDs of all sub templates that are used. The template schema is the same as that of the secondary template.
