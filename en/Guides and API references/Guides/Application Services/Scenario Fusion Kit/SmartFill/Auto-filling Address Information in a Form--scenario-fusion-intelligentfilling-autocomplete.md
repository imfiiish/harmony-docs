---
title: "Auto-filling Address Information in a Form"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-autocomplete
fileName: scenario-fusion-intelligentfilling-autocomplete
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill"
updated: "2026-12-02 11:49:11"
---
# Auto-filling Address Information in a Form

If your app uses the province/city/district selector in the local region in scenarios that involve address form filling, you need to develop the fields in the form by yourself.

- Configure the approximate location permission [ohos.permission.APPROXIMATELY_LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionapproximately_location) in the **module.json5** file.
- [Enable Map Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc#enabling-map-kit) for the local address selector.
- Configure the [signing information and fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints).

#### Display Effect

Detailed address information in the address form can be automatically filled based on the local region. If the filled address information is incorrect, users can use the address selector to change it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/TrtVAlRIQKGMiJsZQRN34A/en-us_image_0000002828670457.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0793E4F8EBC1031CFA0D7CD0D93C6653DF8561F494F5F0BE7B355C43B877DAA)

#### Sample Code

```
import { util } from '@kit.ArkTS';
import { i18n } from '@kit.LocalizationKit';
import { sceneMap, site } from '@kit.MapKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { geoLocationManager } from '@kit.LocationKit';
import { abilityAccessCtrl, autoFillManager, common, PermissionRequestResult, Permissions } from '@kit.AbilityKit';
import { FunctionalInput, functionalInputComponentManager } from '@kit.ScenarioFusionKit';
import { TextInputModifier } from '@kit.ArkUI';

// Constant that has been granted with the permission.
const AUTHED = 0;
// Constant indicating the number of milliseconds to delay.
const TIME_OUT = 100;
// Default latitude. The latitude of Tiananmen Square in Beijing is used as an example.
const INIT_LAT = 39.5;
// Default longitude. The longitude of Tiananmen Square in Beijing is used as an example.
const INIT_LON = 116.2;
// English language constant.
const ENGLISH = 'en';
// Simplified Chinese constant.
const SIMPLIFIED_CHINESE = 'zh_CN';
// Permission for the app to access the approximate device location information.
const PERMISSIONS: Permissions[] = ['ohos.permission.APPROXIMATELY_LOCATION'];
// Level of the detailed address information. The level to be displayed is dynamically configured based on service requirements.
const ADMINISTRATIVE_REGION: string[] =
  ['countryName', 'adminLevel1', 'adminLevel2', 'adminLevel3', 'adminLevel4'];

interface PersonInfo {
  name?: string;
  phone?: string;
  email?: string;
  idCard?: string;
  region?: string;
  streetAddress?: string;
}

interface RequestParam {
  requestTag: string;
  requestText: string;
}

interface Location {
  latitude: number;
  longitude: number;
}

// Display the authorization pop-up.
async function reqPermissionsFromUser(permissions: Array<Permissions>,
  context: common.UIAbilityContext): Promise<PermissionRequestResult> {
  let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
  return await atManager.requestPermissionsFromUser(context, permissions);
}

// Debounce function.
function debounce(func: () => void, wait: number = TIME_OUT): Function {
  let timeout: number | null = null;
  return () => {
    timeout && clearTimeout(timeout);
    timeout = setTimeout(() => {
      func();
      clearTimeout(timeout);
    }, wait);
  };
}

@Extend(Text)
function textStyle() {
  .width(64)
  .textAlign(TextAlign.End);
}

@Entry
@Component
struct Index {
  @State personInfo: PersonInfo = {};
  @State isClicked: boolean = false;
  // Whether the user has activated information input.
  private isUserInput: boolean = false;
  private location: Location = {
    latitude: INIT_LAT,
    longitude: INIT_LON
  };
  private currentRequestTag: string = '';
  private handleAddressChange = (request: RequestParam) => {
    return debounce(async () => {
      this.autoCompleteAddress(request);
    });
  };

  aboutToAppear() {
    reqPermissionsFromUser(PERMISSIONS, this.getUIContext().getHostContext() as common.UIAbilityContext)
      .then((permissionRequestResult: PermissionRequestResult) => {
        if (permissionRequestResult.authResults[0] === AUTHED) {
          // The API for obtaining location information can be called only after authorization.
          geoLocationManager.getCurrentLocation((err, location: geoLocationManager.Location) => {
            if (err) {
              hilog.error(0x0000, 'testTag', `Failed to get location, code: ${err?.code}, message: ${err?.message}`);
              return;
            }
            hilog.info(0x0000, 'testTag', `Succeeded in obtaining the current location of the user`);
            this.location.latitude = location.latitude;
            this.location.longitude = location.longitude;
          });
        }
      })
      .catch((err: BusinessError) => {
        hilog.error(0x0000, 'testTag', `Failed request permissions, code: ${err?.code}, message: ${err?.message}`);
      });
  }

  public isUsLanguage(): boolean {
    let result: string = '';
    try {
      result = i18n.System.getSystemLanguage();
    } catch (error) {
      hilog.error(0x0000, 'testTag', 'Failed to get system language');
    }
    return result.toLowerCase() === 'en-latn-us';
  }

  async autoCompleteAddress(request: RequestParam): Promise<void> {
    try {
      let params: site.SearchByTextParams = {
        query: request.requestText,
        // Longitude and latitude to which search suggestions need to be biased.
        location: {
          latitude: this.location.latitude,
          longitude: this.location.longitude
        },
        language: this.isUsLanguage() ? ENGLISH : SIMPLIFIED_CHINESE,
        isChildren: true
      };
      const result = await site.searchByText(params);
      if (result.sites) {
        let region: string = '';
        let addressComponent = result.sites[0].addressComponent;
        // Traverse the administrative region levels of the current address.
        for (let item of ADMINISTRATIVE_REGION) {
          if (addressComponent[item] === undefined) {
            break;
          }
          region += addressComponent[item];
        }
        // Prevent repeated searches that may lead to inconsistent results.
        if (request.requestTag === this.currentRequestTag) {
          this.personInfo.region = region;
        }
      }
    } catch (error) {
      hilog.error(0x0000, 'testTag', `Failed to search location, code: ${error.code}, message: ${error.message}`);
    }
    hilog.info(0x0000, 'testTag', 'Succeeded in searching location');
  }

  onRegionClick(): void {
    // After an administrative region is selected, only the search results within the administrative region are displayed to prevent long query time.
    this.currentRequestTag = util.generateRandomUUID();
    let districtSelectOptions: sceneMap.DistrictSelectOptions = {
      countryCode: 'CN'
    };
    sceneMap.selectDistrict(this.getUIContext().getHostContext(), districtSelectOptions).then((data) => {
      hilog.info(0x0000, 'testTag', 'SelectDistrict', 'Succeeded  in selecting district.');
      let region = '';
      for (let i = 0; i < data?.districts?.length; i++) {
        region += data.districts[i].name;
      }
      this.personInfo.region = region;
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', `Failed to select district, code: ${err.code}, message: ${err.message}`);
    });
  }

  searchRegionByAddress(val: string): void {
    let tag: string = util.generateRandomUUID();
    this.currentRequestTag = tag;
    let param: RequestParam = {
      requestTag: tag,
      requestText: val
    };
    // In the user manual input scenario, jitter handling needs to be implemented. For automatic filling of SmartFill, query is performed directly.
    if (this.personInfo.region && this.personInfo.region !== '') {
      return;
    }
    if (this.isUserInput) {
      this.handleAddressChange(param)();
    } else {
      this.autoCompleteAddress(param);
    }
  }

  build() {
// ...
      Column({ space: 8 }) {
        Row({ space: 8 }) {
          Text('Name').textStyle()
          TextInput({ text: this.personInfo.name, placeholder: 'Name' })
            .layoutWeight(1)
            .contentType(ContentType.PERSON_FULL_NAME)
            .onChange((val: string) => {
              this.personInfo.name = val;
            })
        }

        Row({ space: 8 }) {
          Text('Phone').textStyle()
          TextInput({ text: this.personInfo.phone, placeholder: 'Mobile number' })
            .layoutWeight(1)
            .contentType(ContentType.PHONE_NUMBER)
            .onChange((val: string) => {
              this.personInfo.phone = val;
            })
        }

        Row({ space: 8 }) {
          Text('ID No.').textStyle()
          TextInput({ text: this.personInfo.idCard, placeholder: 'ID card information' })
            .layoutWeight(1)
            .contentType(ContentType.ID_CARD_NUMBER)
            .onChange((val: string) => {
              this.personInfo.idCard = val;
            })
        }

        Row({ space: 8 }) {
          Text('Email').textStyle()
          TextInput({ text: this.personInfo.email, placeholder: 'Email information' })
            .layoutWeight(1)
            .contentType(ContentType.EMAIL_ADDRESS)
            .onChange((val: string) => {
              this.personInfo.email = val;
            })
        }

        Row({ space: 8 }) {
          Text('Region').textStyle()
          FunctionalInput({
            params: {
              // InputType.SELECT_DISTRICT indicates the province/city/district selector input type.
              inputType: functionalInputComponentManager.InputType.SELECT_DISTRICT,
              textInputValue: {
                text: this.personInfo.region,
                placeholder: 'Province, city, district, street'
              },
              // Adjust the TextInput style.
              inputAttributeModifier: new TextInputModifier()
                .backgroundColor(Color.Transparent)
                .onChange((value) => {
                  if (value !== this.personInfo.region) {
                    this.personInfo.region = value;
                  }
                })
            },
            // When InputType is set to SELECT_DISTRICT, the callback must be onSelectDistrict.
            controller: new functionalInputComponentManager.FunctionalInputController().onSelectDistrict((err,
              data: functionalInputComponentManager.DistrictSelectResult) => {
              if (err) {
                // Error processing.
                hilog.error(0x0000, 'testTag', 'Failed to select district, error: %{public}d %{public}s', err.code, err.message);
                return;
              }
              // Success processing.
              hilog.info(0x0000, 'testTag', 'succeeded in selecting district');
              this.personInfo.region = data.inputContent;
            })
          })
        }

        Row({ space: 8 }) {
          Text('Address').textStyle()
          TextInput({ text: this.personInfo.streetAddress, placeholder: 'Street address' })
            .layoutWeight(1)
            .contentType(ContentType.DETAIL_INFO_WITHOUT_STREET)
            .onDidInsert(() => {
              // Triggered when a user enters information using the input method.
              this.isUserInput = true;
            })
            .onDidDelete((val: DeleteValue) => {
              // Triggered when a user deletes information using the input method.
              if (val?.deleteValue?.length > 0) {
                this.isUserInput = true;
              }
            })
            .onChange((val: string) => {
              this.personInfo.streetAddress = val;
              if (val && val.trim().length > 0) {
                this.searchRegionByAddress(val);
              } else {
                this.currentRequestTag = util.generateRandomUUID();
                this.personInfo.region = '';
              }
              this.isUserInput = false;
            })
        }

        Button('Save')
          .width('50%')
          .onClick(() => {
            if (!this.isClicked) {
              this.isClicked = true;
              autoFillManager.requestAutoSave(this.getUIContext(), {
                onSuccess: () => {
                  hilog.info(0x0000, 'testTag', 'Succeeded in saving request');
                },
                onFailure: () => {
                  hilog.info(0x0000, 'testTag', 'Failed to save request');
                }
              });
              setTimeout(() => {
                this.isClicked = false;
              }, 2000);
            }
          })
      }
      .padding({ left: 16, right: 16 })
      .backgroundColor($r('sys.color.ohos_id_color_list_card_bg'))
      .alignItems(HorizontalAlign.Center)
      .height('100%')
      .width('100%')
// ...
  }
}
```

In this example, the scenario-specific input component is used as the address selector in the local region. SmartFill supports filling for this address selector.
