---
title: "Shared Data Storage Between Atomic Services and Widgets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-form-share-storage-data
fileName: atomic-service-form-share-storage-data
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process > Developing Service Widgets"
updated: "2026-11-19 02:50:11"
---
# Shared Data Storage Between Atomic Services and Widgets

When atomic services need to exchange data with widgets, you can follow the guidance below for development.

#### Use Case

When widgets need to retrieve information from atomic services, or when atomic services need to respond to actions on widgets, shared data storage can be used. For example, in a ride-hailing scenario, users can make a phone call directly from the widget. The driver's phone number displayed on the widget is obtained from the atomic service.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/oi87aDPGQy2vyyPECN3YUA/en-us_image_0000002818195101.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=E75034F8A0EB24B310EB64A22EF38192046CA9522DEE60E1D3432858B4AD025B)

#### How to Develop

Shared data storage between atomic services and widgets can be implemented using Preferences. Both the atomic service and the widget should specify the same name for the **Preferences** instance. Note that once an app calls the **getPreferences** API to obtain a **Preferences** instance, that instance is cached. Subsequent calls to **getPreferences** will retrieve the instance directly from the cache, not from the persistent file. Therefore, when multiple processes hold the same preferences file, they need to subscribe to inter-process data change events. In the **on('multiProcessChange')** callback, call **removePreferencesFromCache** to remove the specified **Preferences** instance from the cache, and then obtain a new **Preferences** instance.

The following figure shows the process of shared data storage between atomic services and widgets.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/GFprEBaQTTSfM78yIh3rdA/en-us_image_0000002789035702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE129A5F840E2D09851886363E6F539C1473827975592B01F35D4DAA94A9C4E7)

- It may take more than 5 seconds for widgets to obtain the latest value when data is updated by atomic services.
- The data stored on the widget is obtained through a data caching API in the atomic service. Therefore, it is recommended that the data stored on the widget be serialized using JSON.stringify, and the maximum length of data stored for a single key should not exceed 1 MB.

The following code snippet shows a case where an atomic service and a widget share a random number:

ASCF code for the atomic service:

```
<!-- index.hxml -->
<view class="content">
  <view class="text-wrap">
    <text class="text">Random number: {{ randomNumber }}</text>
  </view>
  <button class="mb-40 btn read-btn" bindtap="readRandomNumber">Read random number</button>
  <button class="mb-40 btn update-btn" bindtap="updateRandomNumber">Update random number</button>
</view>
```

```
// index.js
const RANDOM_NUMBER_KEY = 'localRandomNumber'
Page({
  data: {
    randomNumber: ''
  },
  readRandomNumber() {
    const localRandomNumber = has.getStorageSync(RANDOM_NUMBER_KEY, 0);
    this.setData({ randomNumber: localRandomNumber });
  },
  updateRandomNumber() {
    const randomNumber = Math.floor(Math.random() * 101);
    has.setStorageSync(RANDOM_NUMBER_KEY, randomNumber);
    this.setData({ randomNumber });
  }
})
```

Widget code:

```
// EntryFormAbility.ets
import { formBindingData, FormExtensionAbility, formProvider } from '@kit.FormKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { preferences } from '@kit.ArkData';

// Preferences name defined in ASCF code. It cannot be customized.
const PREFERENCES_NAME: string = '__^ascf_preferences$__';
const RANDOM_NUMBER_KEY: string = 'localRandomNumber';
const PREFERENCES_OPTIONS: preferences.Options = { name: PREFERENCES_NAME };

interface MessageOptions {
  messageName: string;
}

export default class EntryFormAbility extends FormExtensionAbility {
  currentFormId: string = '';
  currentMessage: string = '';
  dataPreferences: preferences.Preferences | undefined;

  onAddForm() {
    const formData = '';
    return formBindingData.createFormBindingData(formData);
  }

  onFormEvent(formId: string, message: string) {
    this.currentFormId = formId;
    this.currentMessage = message;
    this.disposeCardEvent();
  }

  getPreference(): preferences.Preferences {
    if (this.dataPreferences) {
      return this.dataPreferences;
    }
    const applicationContext = this.context.getApplicationContext();
    this.dataPreferences = preferences.getPreferencesSync(applicationContext, PREFERENCES_OPTIONS);
    // Obtain the Preferences instance and subscribe to inter-process data change events.
    this.dataPreferences.on('multiProcessChange', () => {
      // Call removePreferencesFromCache to remove the specified Preferences instance from the cache.
      preferences.removePreferencesFromCacheSync(applicationContext, PREFERENCES_OPTIONS);
      this.dataPreferences = undefined;
    });
    return this.dataPreferences;
  }

  disposeCardEvent() {
    const option: MessageOptions = JSON.parse(this.currentMessage);
    let text: string = '';
    if (option.messageName === 'get') {
      text = this.getPreference().getSync(RANDOM_NUMBER_KEY, '0').toString();
      this.updateCard(text);
    } else {
      text = Math.floor(Math.random() * 101).toString();
      this.getPreference().putSync(RANDOM_NUMBER_KEY, text);
      this.getPreference().flushSync();
      this.updateCard(text);
    }
  }

  updateCard(text: string) {
    class WidgetCardData {
      randomNumber: string = text;
    }

    const formData = new WidgetCardData();
    const formInfo: formBindingData.FormBindingData = formBindingData.createFormBindingData(formData);
    formProvider.updateForm(this.currentFormId, formInfo).then(() => {
      console.info('formProvider updateForm success');
    }).catch((err: BusinessError) => {
      console.error('formProvider updateForm  fail', err);
    });
  }
};
```

Code for widget view UI:

```
// WidgetCard.ets
const storageUpdateByMsg = new LocalStorage();

@Entry(storageUpdateByMsg)
@Component
struct WidgetCard {
  @LocalStorageProp('randomNumber') randomNumber: ResourceStr = '0';
  readonly actionType: string = 'router';
  readonly abilityName: string = 'EntryAbility';
  readonly message: string = 'add detail';

  build() {
    Column() {
      Column() {
        Text('Random number: ' + this.randomNumber)
          .fontColor('#000000')
          .fontSize(36)
          .margin({ top: '8%', left: '10%' });
      }.width('100%').height('40%')
      .alignItems(HorizontalAlign.Start);

      Column() {
        Button() {
          Text('Read random number')
            .fontColor('#ffffff')
            .fontSize(18);
        }
        .width(150)
        .height(40)
        .margin({ bottom: 20 })
        .backgroundColor(Color.Orange)
        .borderRadius(16)
        .onClick(() => {
          postCardAction(this, {
            action: 'message',
            params: { messageName: 'get' }
          });
        });

        Button() {
          Text('Update random number')
            .fontColor('#45A6F4')
            .fontSize(18);
        }
        .width(150)
        .height(40)
        .margin({ bottom: 10 })
        .backgroundColor(Color.Blue)
        .borderRadius(16)
        .onClick(() => {
          postCardAction(this, {
            action: 'message',
            params: { messageName: 'update' }
          });
        });
      }
      .width('100%').height('40%');
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Start)
    .backgroundImageSize(ImageSize.Cover)
    .onClick(() => {
      postCardAction(this, {
        action: this.actionType,
        abilityName: this.abilityName,
        params: {
          message: this.message
        }
      });
    });
  }
}
```
