---
title: "How do I convert a JSON object into a HashMap?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-89
fileName: faqs-arkts-89
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:01"
---
# How do I convert a JSON object into a HashMap?

Refer to the code snippet below.

```
import { HashMap } from '@kit.ArkTS';

let str: string = '{\"common_params\": {' +
  '\"city_id\": 1,' +
  '\"nav_id_list\": \"\",' +
  '\"show_hook_card\": 2,' +
  '\"use_one_stop_structure\": 1,' +
  '\"version_tag\": \"homepageonestop\"' +
  '}' +
  '}';

let jsonObj: Object = JSON.parse(str);
let commObj = (jsonObj as Record<string, Object>);
let commRecord = (commObj['common_params'] as Record<string, Object>);
let keyStr = Object.keys(commRecord);

for (let index: number = 0; index < keyStr.length; index++) {
  commRecord[keyStr[index].toString()].toString();
}

let hashMapData: HashMap<string, Object> = new HashMap();
hashMapData.set('common_params', commRecord);

@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Button('JSON to HashMap')
          .onClick(() => {
            // common_params: {"city_id":1,"nav_id_list":"","show_hook_card":2,"use_one_stop_structure":1,"version_tag":"homepageonestop"}
            console.log('common_params:', JSON.stringify(hashMapData.get('common_params')));
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
