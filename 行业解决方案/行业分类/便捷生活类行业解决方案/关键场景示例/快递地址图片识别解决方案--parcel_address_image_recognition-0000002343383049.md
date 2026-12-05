---
title: "快递地址图片识别解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/parcel_address_image_recognition-0000002343383049
fileName: parcel_address_image_recognition-0000002343383049
lang: cn
section: "行业解决方案 > 行业分类 > 便捷生活类行业解决方案 > 关键场景示例"
updated: "2026-11-25 03:48:44"
---
# 快递地址图片识别解决方案

#### 场景介绍

在快递收寄件场景中，地址录入不是简单打字填写，而是面单转抄、聊天截图导入、地址簿快速维护的入口。围绕高频地址录入场景，本示例提供“拍完即用、自动识别、结构化录入”的地址识别能力：

- 拍照识单：拍摄快递面单或地址卡片，自动识别图中文字，免去逐字转抄，现场录入更快、错漏更少。
- 相册导入：地址藏在聊天截图等图片里时，可直接从相册选图识别，解决“地址在图里、录入靠手敲”的问题。
- 智能填充：自动从识别文本中抽取姓名、电话、地址等关键信息填入表单，地址按“区”拆分为地址与详细地址，减少人工分拣与错填。
- 表单维护：识别结果可人工修正，姓名、电话、地址、详细地址四项齐全后方可保存，兼顾录入效率与地址质量。

本示例使用[文字识别](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-text-recognition-api)技术提取图片中的文字信息，使用[文本处理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/natural-language-text-processing-api)技术对提取的文字进行结构化处理，智能提取关键信息（如姓名、电话、地址等），实现自动化信息录入功能。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/1Sp-R7JaSnq8ypwbhML6jw/zh-cn_image_0000002793316352.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=21484179C5608D5A41707C89AB851153F48B2836067C129D82F74528E9A9C637)

#### 实现思路

1. 基于Core Vision Kit的文字识别，识别图片中的文本信息。
  1. 添加文字识别textRecognition初始化和释放方法，页面在aboutToAppear和aboutToDisappear生命周期中成对调用，避免服务泄漏。
    ```
    // Initialize the text recognition service
    static async init(): Promise<void> {
      let initResult: boolean = await textRecognition.init();
      // ...
    }
    
    // Release the text recognition service
    static async release(): Promise<void> {
      await textRecognition.release();
      // ...
    }
    ```
  1. 获取图片资源，将图片转换为PixelMap类型，并在解码完成后释放图片源与文件句柄。
    ```
    export class ImageUtil {
      /**
       * Load the image at the given uri as a PixelMap.
       * try/finally guarantees the ImageSource and the file handle
       * are always released after decoding.
       */
      static async loadPixelMap(uri: string): Promise<PixelMap> {
        let fileSource: fileIo.File = await fileIo.open(uri, fileIo.OpenMode.READ_ONLY);
        try {
          let imageSource: image.ImageSource = image.createImageSource(fileSource.fd);
          try {
            return await imageSource.createPixelMap();
          } finally {
            await imageSource.release();
          }
        } finally {
          fileIo.closeSync(fileSource);
        }
      }
    }
    ```
  2. 调用textRecognition.recognizeText接口，识别图片文字信息，并对识别结果进行处理。
    ```
    /**
     * Recognize text in the image and return the recognized content;
     * returns an empty string when the result is empty.
     * Throws BusinessError on failure (service error), to be handled by the caller.
     */
    static async recognize(pixelMap: PixelMap): Promise<string> {
      let visionInfo: textRecognition.VisionInfo = {
        pixelMap: pixelMap
      };
      let textConfiguration: textRecognition.TextRecognitionConfiguration = {
        isDirectionDetectionSupported: false
      };
      let result: textRecognition.TextRecognitionResult =
        await textRecognition.recognizeText(visionInfo, textConfiguration);
      return result?.value ?? '';
    }
    ```
2. 基于Natural Language Kit的文本处理，从文本中自动识别并抽取关键信息（如姓名、电话、地址等），并将其自动填充至地址信息表单。
  1. 调用实体抽取textProcessing.getEntity接口，抽取文本关键信息。
    ```
    /**
     * Text entity extraction wrapper: recognizes key information
     * such as name, phone and address from text.
     */
    export class EntityExtractor {
      static async extract(text: string): Promise<textProcessing.Entity[]> {
        return await textProcessing.getEntity(text, {
          entityTypes: [EntityType.NAME, EntityType.PHONE_NO, EntityType.LOCATION]
        });
      }
    }
    ```
  2. 将实体抽取结果（姓名、电话、地址等关键信息）显示到对应文本输入框。
    ```
    // Format recognition results
    private formatEntityResult(entities: textProcessing.Entity[]): void {
      // ...
      for (let entity of entities) {
        if (entity.type === EntityType.NAME) {
          // Name
          this.name = entity.text;
        } else if (entity.type === EntityType.PHONE_NO) {
          // Phone
          this.phone = entity.text;
        } else if (entity.type === EntityType.LOCATION) {
          // Address
          let parsedAddress: AddressParseResult = AddressParser.parse(entity.text);
          this.address = parsedAddress.address;
          this.detailAddress = parsedAddress.detailAddress;
        }
      }
      this.updateSaveButtonState();
    }
    ```
  3. 地址实体按“区”拆分为地址与详细地址，无“区”时整段作为地址，多“区”时剩余部分合并为详细地址。
    ```
    /**
     * Address parse result: address (province/city/district) and detailed address.
     */
    export interface AddressParseResult {
      address: string;
      detailAddress: string;
    }
    
    /**
     * Address parsing: splits the LOCATION entity on the district suffix '区'.
     * - Without '区': the whole text becomes the address, with no '区' appended.
     * - Multiple '区': everything up to and including the first '区' becomes the address;
     *   the remainder is joined back as the detailed address.
     * Note: '区' is the administrative district suffix of Chinese addresses.
     * It is business logic and does not change with the UI language.
     */
    export class AddressParser {
      private static readonly DISTRICT: string = '区';
    
      static parse(location: string): AddressParseResult {
        let parts: string[] = location.split(AddressParser.DISTRICT);
        if (parts.length < 2) {
          let noDistrictResult: AddressParseResult = {
            address: location,
            detailAddress: ''
          };
          return noDistrictResult;
        }
        let parsedResult: AddressParseResult = {
          address: parts[0] + AddressParser.DISTRICT,
          detailAddress: parts.slice(1).join(AddressParser.DISTRICT)
        };
        return parsedResult;
      }
    }
    ```
3. 页面组装与表单复用。页面由myTitle、myIdentification、myDetail三个@Builder组合而成；四个地址表单字段复用AddressFieldRow组件，识别结果通过@Prop fieldText单向回填至输入框，用户输入经onTextChange回调同步给页面。
  ```
  /**
   * Address form row: required label + text input + divider + optional trailing icon.
   * fieldText is synced one-way from the parent via @Prop (OCR backfill relies on this);
   * user input is reported to the parent through the onTextChange callback.
   */
  @Component
  export struct AddressFieldRow {
    @Prop fieldText: string = '';
    label: string | Resource = '';
    placeholder: string | Resource = '';
    inputType: InputType = InputType.Normal;
    icon: Resource | undefined = undefined;
    onTextChange: (value: string) => void = () => {
    };
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets                         // 代码区
│  ├──common
│  │  ├──AddressParser.ets                    // 地址解析
│  │  ├──CommonConstants.ets                  // 常量
│  │  ├──EntityExtractor.ets                  // 实体抽取
│  │  ├──ImageUtil.ets                        // 图片加载工具
│  │  └──OcrService.ets                       // 文字识别服务
│  ├──components
│  │  └──AddressFieldRow.ets                  // 地址表单行组件
│  ├──entryability
│  │  └──EntryAbility.ets
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets  
│  └──pages
│     └──Index.ets                            // 主页面
└──entry/src/main/resources                   // 应用资源目录
```

#### 参考文档

[textRecognition（文字识别）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/core-vision-text-recognition-api)

[textProcessing（文本处理）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/natural-language-text-processing-api)

#### 示例代码

[快递地址图片识别解决方案示例代码](https://gitcode.com/scenario_samples/CourierAddressIdentification)
