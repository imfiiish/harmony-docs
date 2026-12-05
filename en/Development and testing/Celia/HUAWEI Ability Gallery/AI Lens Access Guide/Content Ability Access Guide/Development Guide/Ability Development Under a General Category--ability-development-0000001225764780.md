---
title: "Ability Development Under a General Category"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/ability-development-0000001225764780
fileName: ability-development-0000001225764780
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Lens Access Guide > Content Ability Access Guide > Development Guide"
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
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.90619762912771621361137544998879:50001231000000:2800:4697EA28BD555F91AA4FE96F0C7182A94629F18541DD1CF3E531FA808B757FB9.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID basic-template.
  **Grid**: displays one or more items through pictures. It is recommended for the following ability categories: search by picture, album, video, and movie.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.58448186257997255337285779108920:50001231000000:2800:EEB61F11A22912DFCA20D87531BE0F974A0857843883E2B6000AD665D3F8E6C1.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID grid-template.
  **Transaction**: highlights the price of an item. It is recommended for the following ability categories: entrance ticket, movie ticket, and commodity information.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.94051532378912031847301328512643:50001231000000:2800:F3737E3B3C523EC7EC936F8007290957182027867830B0D857A54B6DFDE3A953.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID transaction-template.
  **Briefing**: highlights a piece of key data or a summary. It is recommended for the following ability categories: navigation, stock details, walk step statistics, and taxis hailing.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.60931492036541422953201450360080:50001231000000:2800:88685B7D27202A2A2A232150C957B9B391E5F3F58DA357A81F94435AFE2BF991.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID data-template. **Schedule**: mainly displays the start and end time.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.27815942964855199680980165970305:50001231000000:2800:AF27A9C62ED91AB4B340A44AF2FA8AFDCCFFF5D2BDE140CF82FE3EFFE0911A78.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID schedule-template.
  **Serial control**: mainly displays interactive controls (such as icons, toggle buttons, and option buttons) for an item.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.25848632134365397261897753264880:50001231000000:2800:BEEEA9783CBA5A9054913AA6436637078A82EDDC80E7A91BC3913703AFE65048.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID serialControl-template.
  **Parallel control**: mainly displays multiple parallel interactive controls (such as icons and check boxes) for a topic.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.11056708149762197242164916739809:50001231000000:2800:CCEE4BC93548F6F73F1FD629753DE9D01EE970A9905C5C629FC27B39C260F22E.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID parallelControl-template.
  **Auxiliary**: supplements basic information about an item.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.10922272560327133865668429787741:50001231000000:2800:B62F678A37F4551449E601B526AC5C51E53DAA608F41C6593FC41B8F806A97F9.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry the template ID **auxiliary-template**.
  If a single card template is insufficient to encapsulate content for your ability, you can combine multiple card templates based on your requirements. The compound templates are divided into the following types:
  **List**: arranges multiple templates of the same type vertically. When multiple rounds of voice interaction are supported, a sequence number will be automatically added prefixing each template.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.70315509850842065433281914461363:50001231000000:2800:F26FBB27495E390D210F33C9728E36D62CBF37222E23C0824D00610FB7D37FA2.png?needInitFileName=true?needInitFileName=true)
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry IDs of all sub templates that are used. The template schema is the same as that of the sub templates.
  **Primary/Secondary**: arranges two types of templates vertically with the primary template places on the top. Multiple secondary templates of the same type are permitted.
- Template structure and example
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162852.34499192513994218121122795043706:50001231000000:2800:A3C0DCE51D5F61E1F3440939E49896E9FC3BE221543299E1380BD6C7031A3CD2.png?needInitFileName=true?needInitFileName=true)
  The slot IDs and components of the primary and secondary templates are used. The mandatory settings of the primary template are used.
- Template schema and example
  If this type of template is used, the message body of the response sent using the API must carry IDs of all sub templates that are used. The template schema is the same as that of the secondary template.
