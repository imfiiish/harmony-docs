---
title: "App Multiplier"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-easygo-parallel
fileName: bpta-easygo-parallel
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Compatibility Solution"
updated: "2026-11-23 13:50:03"
---
# App Multiplier

#### Overview

App Multiplier is a system-level compatibility solution that implements the split-view display for wide-screen and large-screen devices based on the standard configuration when apps are not adapted to the [split-view layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section11897247142110). When App Multiplier is enabled and the split-view display is used, two pages are displayed in one window at the same time. By default, each page occupies half of the window, as shown in the following figure. Starting from API version 23, you can configure this feature.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/BVp8L2NiTY2zjhvFJIQCQQ/en-us_image_0000002795405026.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=33CA409DEF965AC5EAAB0CB58B226B8FA9349D5854A139658784A62543150CD9)

App Multiplier is applicable to apps that require frequent page switching, such as office, email, IM, and e-commerce apps. Currently, App Multiplier supports two routing modes: navigation mode and shopping mode. The following uses a shopping app running on a dual-fold phone as an example:

- Navigation mode: The home page (product category page) on the left remains unchanged, and the products of the selected category or the details of a specific product are displayed on the right. Subsequent operations are performed on the right.
- Shopping mode: During page routing and redirection, the page on the right is always pushed to the left. The page at the top of the navigation stack is displayed on the right, and the page next to the top page is displayed on the left.

| Route Mode | Navigation Mode | Shopping Mode |
| --- | --- | --- |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/gp1inoFNTxOb3jxSurQNHw/en-us_image_0000002795564958.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=80F6D90D71D77BEDF2024A52E7C52D1D172EBB9288B05205CD4C39F71FEACEB9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/7VHSWVLhQGK7Mn0Eob-2IA/en-us_image_0000002823965003.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=55FE8495B92D264AC3F6373F9810EC44F3B770C63A613DBCBC22E72A3441784F) |

This topic is intended for intermediate and senior developers. Before learning this topic, complete the following preparations:

1. Environment: Install the latest DevEco Studio. Ensure that the SDK version is 6.1.0(23) or later.
2. Knowledge: Understand the basics of HarmonyOS development and master the knowledge of split-view layout and setting component navigation and page routing.

This topic covers the following content:

1. How to Develop: describes the complete adaptation process of App Multiplier for API version 23 and later versions.
2. Configuration Description: explains the meanings, value ranges, and setting rules of key parameters in the App Multiplier core configuration file, providing clear and standard setting guidance for you.
3. Typical Development Scenarios: provide reusable solutions for high-frequency App Multiplier use scenarios based on the shopping apps implemented using Navigation.
4. FAQs: sort out high-frequency issues in App Multiplier development, analyze the main causes of these issues, and provide solutions and suggestions to help you efficiently resolve issues in practice.
5. Sample Code: provides project code that can be directly run, downloaded by you, and used together with this document.

#### How to Develop

1. Add the configuration file.
  Create the configuration file **easy_go.json** of the compatibility solution in the **profile** directory. The file name is an example and can be customized. Add the **easyGo** field to the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file). This field points to the **easy_go.json** configuration file to be referenced. Currently, this configuration can be performed only in the entry module. After the configuration, it takes effect at the app level. The following figure shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/m-Ij9FaESSOx0aeHq24M2A/en-us_image_0000002824004999.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C670EB3F63DCC579F941C841CB497F5262571FC67496E7A84E54D3DB745454C)
2. Configure App Multiplier attributes in the easy_go.json file. For details, see Configuration Description.

#### Configuration Description

**easy_go.json** is a standard object file in JSON format. It consists of two layers. The first layer configures the device type, and the second layer configures the display mode for the corresponding device type.

#### Device Type

The first layer configures the display mode of App Multiplier on different types of devices.

```
{ 
  "common": {},
  "phone": {},
  "tablet": {}
}
```

| Field | Description | Optional | Type |
| --- | --- | --- | --- |
| common | General device configuration, which is the basic default configuration provided for all device types. | No | displayModeOptions |
| phone | Configuration that takes effect on phones. After this configuration is set, the **common** configuration does not take effect on phones. | Yes | displayModeOptions |
| tablet | Configuration that takes effect on tablets. After this configuration is performed, the **common** configuration does not take effect on tablets. **Note:** App Multiplier is not supported in free-from multi-window mode. | Yes | displayModeOptions |

#### Display Mode

The second layer configures the **displayModeOptions** field, which indicates the display mode of App Multiplier. The internal fields are as follows.

| Field | Description | Optional |
| --- | --- | --- |
| wideWindowMode | Display mode of the app in a rectangular window (width >= 600 vp, width/height > 1.2) that is wider than a bar-type phone. | No |
| squareWindowMode | Display mode of the app in a square window (width >= 600 vp, height/width <= 1.2, width/height <= 1.2) that is wider than a bar-type phone. | Yes |
| routerSplitOptions | Configuration when the **Router** component is used to implement split-view display of App Multiplier. | Yes |
| navigationSplitOptions | Configuration when the **Navigation** component is used to implement split-view display of App Multiplier. | Yes |

Internal fields of **wideWindowMode** and **squareWindowMode**

| Field | Description |
| --- | --- |
| navigationSplit | The app routing is implemented by the **Navigation** component. This field must be used together with the **navigationSplitOptions** field. |
| routerSplit | The app routing is implemented by the **Router** component. This field must be used together with the **routerSplitOptions** field. |
| original | Disables the compatible running behavior of the window display mode. |

The following table describes the fields that can be contained in **routerSplitOptions** and **navigationSplitOptions**.

| Field | Description | Data Type | Optional |
| --- | --- | --- | --- |
| homePage | Name of the home page. If this parameter is not set, the system uses the default policy to identify the home page. **Note:** For **Navigation**, if **NavDestination** is used as the home page, set this parameter to the name of **NavDestination**. If the **Navigation** home page is used as the home page, set this parameter to **navBar**. You are advised to set **homePage** to the actual home page of **Navigation**. For **Router**, set this parameter to the absolute path of the page, which is provided by the **pages** list in the configuration file, for example, **pages/index**. | Character string | Yes |
| relatedPage | Name of the related page. If this parameter is not set, the page association capability is unavailable. **Note:** The content format must be the same as that of **homePage**.The **relatedPage** parameter can be set only when the **homePage** parameter exists.Parameter transfer is not supported. You are advised to configure a static page that does not require dynamic parameters as the related page. | Character string | Yes |
| enableReducedContainerSize | Whether to enable the virtual container capability. The default value is **false**. - **false**: The logical pixel unit, horizontal breakpoints on the page, window width, and screen width are calculated based on the original size. - **true**: The logical pixel unit, horizontal breakpoints on the page, window width, and screen width are calculated based on the reduced ratio of the original size on the right of the page. **Note:** After this feature is enabled, it takes effect in the entire app when the App Multiplier is in split-view display mode.This feature automatically becomes invalid when the App Multiplier exits the split-view display mode (for example, when the full-screen page is displayed).When the split-screen mode is configured to support App Multiplier, the screen width is calculated based on the original size. | Boolean | Yes |
| fullScreenPages | Array of pages that support full-screen display. When a page in the array is redirected to, the split-view display mode is exited. By default, the value is an empty array. **Note:** Each item in the array must have the same format as that of **homePage**, but their content cannot be the same as that of **homePage** or **relatedPage**. | Array of strings | Yes |
| supportLandscapeFullscreen | Whether to display the app in full screen when the app requests landscape mode. The default value is **true**. - **true**: When the app requests the landscape mode, the app exists split-view display and enters full-screen display. - **false**: When the app requests landscape mode, the App Multiplier effect is retained. | Boolean | Yes |
| dialogSupportSplit | Whether the dialog supports split-view display. The default value is **true**. - **false**: The dialog is displayed in the center. - **true**: The dialog is displayed on the right half of the screen. | Boolean | Yes |
| wideSplit | Configuration parameter for a rectangular window (width >= 600 vp, width/height > 1.2) wider than a bar phone, including the **ratio** and **isDraggable** fields. This tag is supported starting from API version 26.0.0. | Object | Yes |
| squareSplit | Configuration parameter for a square window (width >= 600 vp, height/width <= 1.2, width/height <= 1.2) wider than a bar phone, including the **ratio** and **isDraggable** fields. This tag is supported starting from API version 26.0.0. | Object | Yes |
| mode | Routing mode. The value is an integer. The default value is **1**. - **0**: shopping mode - **1**: navigation mode This tag is supported starting from API version 26.0.0. | Number | Yes |
| pagePairs | Page redirection relationship pairs, which take effect only in navigation mode. Each object in the array is a redirection relationship pair in **{from, to}** format, which is used to configure the split-screen mode that is triggered when the user is redirected from the **from** page to the **to** page (the **from** page is on the left and the **to** page is on the right). This tag is supported starting from API version 26.0.0. | Object array | Yes |
| transPages | Transition pages. This parameter takes effect in shopping mode. The page configured with this tag is always displayed on the right and cannot be pushed from the right to the left. By default, the value is an empty array. **Note:** Pages whose **NavDestination** type is set to **NavDestinationMode.DIALOG** (for details, see [NavDestinationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navdestinationmode11)) are transition pages by default. Each item in the array must have the same format as that of **homePage**, but their content cannot be the same as that of **homePage**, **relatedPage**, or **fullScreenPages**. This tag is supported starting from API version 26.0.0. | Array of strings | Yes |
| splitDividerColor | Color of the divider line. The light and dark modes are supported (the **light** and **dark** fields). This tag is supported starting from API version 26.0.0. | Object | Yes |
| drawableRectHook | Whether to enable the page-level container capability for the [WindowProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#windowproperties).drawableRect. The default value is **false**. - **false**: **Window.drawableRect** will be calculated using the original size. - **true**: **Window.drawableRect** will be calculated based on the reduced ratio of the original size on the right page. This tag is supported starting from API version 26.0.0. | Boolean | Yes |
| enableInSplitScreen | Whether to support App Multiplier in split-view mode. The default value is **false**. - **false**: App Multiplier is not supported in split-view mode. - **true**: If the window width and height meet the requirements in split-screen view, App Multiplier is supported. This tag is supported starting from API version 26.0.0. | Boolean | Yes |

**navigationSplitOptions** can contain the following additional fields.

| Field | Description | Data Type | Optional |
| --- | --- | --- | --- |
| homeNavigationId | [ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id) of the **Navigation** component (common component attribute) used to implement split-view display. If this field is not set, the outermost **Navigation** component is used to implement split-view display. You are advised to set this parameter to the ID of the **Navigation** component for global routing. If this parameter is set to another value, the layout may be abnormal. | Character string | Yes |
| disablePlaceholder | Whether to disable the placeholder page. The default value is **false**. - **false**: enable the placeholder page. - **true**: disable the placeholder page. | Boolean | Yes |
| disableDivider | Whether to disable the divider. The default value is **false**. - **false**: enable the divider. - **true**: disable the divider. | Boolean | Yes |

Internal fields of **wideSplit** and **squareSplit**

| Field | Description | Data Type | Optional |
| --- | --- | --- | --- |
| ratio | Ratio of the left page to the right page. The value is in the format of "positive integer \| positive integer". The value ranges from 1:2 to 2:1. If this field is not set, the default value **1:1** is used. If the value is out of the range, the boundary value is used by default. This tag is supported starting from API version 26. | Character string | Yes |
| isDraggable | Whether to enable dragging in the split-view mode. The default value is **false**. - **false**: disable dragging in the split-view mode. - **true**: enable dragging in the split-view mode. After this feature is enabled, the **ratio** field becomes invalid. The default split-view ratio is 1:1, and three levels of snapping are used. You can drag the item between 1:2, 1:1, and 2:1 levels. This tag is supported starting from API version 26.0.0. | Boolean | Yes |

The **pagePairs** field can contain multiple pairs of **from** and **to** fields, which must appear in pairs.

| Field | Description | Data Type | Optional |
| --- | --- | --- | --- |
| from | Source page that triggers split-view display. The format is the same as that of **homePage**. This tag is supported starting from API version 26.0.0. | Character string | No |
| to | Destination page that triggers split-view display. The format is the same as that of **homePage**. The value indicates any page. This tag is supported starting from API version 26.0.0. | Character string | No |

Internal fields of **splitDividerColor**

| Field | Description | Data Type | Optional |
| --- | --- | --- | --- |
| light | Color in light mode. The value is a hexadecimal string in the format of #AARRGGBB. This tag is supported starting from API version 26.0.0. | Character string | Yes |
| dark | Color in dark mode. The value is a hexadecimal string in the format of #AARRGGBB. This tag is supported starting from API version 26.0.0. | Character string | Yes |

- routerSplitOptions and navigationSplitOptions cannot exist at the same time. After App Multiplier is enabled, using both Router and Navigation may cause some abnormal behaviors. Therefore, you are advised not to use both routing frameworks in apps with App Multiplier enabled.
- Light and dark modes are supported for divider lines by default. If your app does not adapt to the dark mode, set light and dark to the same value.

#### Configuration Example

1. Configure the App Multiplier effect for common devices using Router.
  - Configure the App Multiplier effect for common devices through common.
  - Set wideWindowMode and squareWindowMode to routerSplit, indicating that the app routing is implemented by the Router component.
  - Configure the routerSplitOptions field and set the home page, related page, and full-screen page as required.
  ```
  {
    "common": {
      "displayModeOptions": {
        "wideWindowMode": "routerSplit",
        "squareWindowMode": "routerSplit",
        "routerSplitOptions": {
          "homePage": "pages/Index",
          "relatedPage": "pages/CategoryPage",
          "fullScreenPages": [
            "pages/FullScreenImagePage"
          ],
          "supportLandscapeFullscreen": true,
          "enableReducedContainerSize": true
        }
      }
    }
  }
  ```
2. Configure the App Multiplier effect for common devices using Navigation.
  - Configure the App Multiplier effect for common devices through common.
  - Set the wideWindowMode and squareWindowMode fields to navigationSplit, indicating that the app routing is implemented by the Navigation component.
  - Configure the navigationSplitOptions field and set fields such as the home page, related page, full-screen page, and routing mode as required. Set the left-to-right screen ratio to 1:2 for rectangular windows of tablets and tri-fold phones, and to 1:1 for square windows of bi-fold phones.
  ```
  {
    "common": {
      "displayModeOptions": {
        "wideWindowMode": "navigationSplit",
        "squareWindowMode": "navigationSplit",
        "navigationSplitOptions": {
          "homePage": "navBar",
          "relatedPage": "CategoryPage",
          "fullScreenPages": [
            "FullScreenImagePage"
          ],
          "supportLandscapeFullscreen": true,
          "enableReducedContainerSize": true,
          "wideSplit": {
            "ratio": "1 | 2"
          },
          "squareSplit": {
            "ratio": "1 | 1"
          },
          "mode": 0,
          "splitDividerColor": {
            "light": "#33FFFFFF",
            "dark": "#33000000"
          },
          "drawableRectHook": true,
          "enableInSplitScreen": true
        }
      }
    }
  }
  ```
3. The following uses the Navigation component as an example to describe how to disable App Multiplier for tablets.
  - Add tablet configurations.
  - Set the wideWindowMode and squareWindowMode fields to original to disable the compatible running behaviro of the window display mode.
  ```
  {
    "common": {
      "displayModeOptions": {
        "wideWindowMode": "navigationSplit",
        "squareWindowMode": "navigationSplit",
        "navigationSplitOptions": {
          "homePage": "CategoryPage",
          "fullScreenPages": [
            "FullScreenImagePage"
          ],
          "supportLandscapeFullscreen": true,
          "enableReducedContainerSize": false
        }
      }
    },
    "tablet": {
      "displayModeOptions": {
        "wideWindowMode": "original",
        "squareWindowMode": "original"
      }
    }
  }
  ```

#### Typical Development Scenarios

With a shopping app implemented using the **Navigation** component as an example, this topic describes the following typical scenarios in App Multiplier adaptation development and how to perform configuration through the **easy_go.json** file.

#### Configuring Home Page and Related Page

**When to use**

By default, the system identifies a page of the app as the home page. However, the home page may fail to be accurately identified with this mechanism in some scenarios. You are advised to configure the home page. If necessary, you can also configure the related page.

For example, in a shopping app, you can set the home page as the main page and the first product category page as the related page.

| Scenario | Configuring the Home Page and Related Page | Configuring Only the Home Page |
| --- | --- | --- |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/-J9jEUKQRS2Bo3Xks51E7Q/en-us_image_0000002795564966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C513563A3AB27DDAD5567C8C5D45549395DE562FB964AACDE88DDFE4B1D25B8E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/arsmH_M4Rr2QGIrhzzNQkw/en-us_image_0000002795405018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=41D32C720599A7320D31C78ADD239AA8DB055D313952861AF5911ECE3E570E17) |

**How to implement**

App Multiplier provides the capability of configuring the home page and related page. Set the home page using **homePage** and the related page using **relatedPage**.

**How to develop**

In the **easy_go.json** file, set **homePage** to **navBar**, indicating that the **Navigation** home page is set as the main page. Set **relatedPage** to **CategoryPage**, indicating that the category page is set to the related page. The configuration file is as follows:

```
{
  "common": {
    "displayModeOptions": {
      "wideWindowMode": "navigationSplit",
      "squareWindowMode": "navigationSplit",
      "navigationSplitOptions": {
        "homePage": "navBar",
        "relatedPage": "CategoryPage"
      }
    }
  }
}
```

#### Configuring the Route Mode

**When to use**

In shopping apps, users usually browse products in a hierarchical manner. They start from a product category, go to the product list for filtering and comparison, and finally access the product details page to make a selection. Compared with the navigation mode where the home page on the left remains unchanged, the shopping mode allows the right page to always push to the left during page routing and redirection. The page at the top of the route stack is displayed on the right, and the page next to the top page is displayed on the left, providing a browsing experience that is more aligned with the idea of "dive deeper and return at any time." The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/7XBIa5DbTJSTdQA-DA-0-g/en-us_image_0000002824005003.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CA6F7F99DCB88ECD4DA142FBE5F1278EE4E853E669188EE76B2B9BB4B830461)

**How to implement**

Since API version 26.0.0, App Multiplier supports setting the route mode using the **mode** field.

**How to develop**

In the **easy_go.json** configuration file, set the **mode** attribute to **0**, indicating that the route mode is set to the shopping mode. The configuration file is as follows:

```
{
  "common": {
    "displayModeOptions": {
      "wideWindowMode": "navigationSplit",
      "squareWindowMode": "navigationSplit",
      "navigationSplitOptions": {
        "homePage": "navBar",
        "relatedPage": "CategoryPage",
        "mode": 0
      }
    }
  }
}
```

#### Configuring a Transition Page

**When to use**

In the shopping mode, during page routing and redirection, the page on the right is always pushed to the left. The page at the top of the navigation stack is displayed on the right, and the page next to the top page is displayed on the left. However, some pages (such as the address editing page) are for temporary editing. Fixing such pages on the right and keeping the content on the left unchanged provides a more coherent interaction experience. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/IfpCceHiSuGJOLSl5gGKVw/en-us_image_0000002824004991.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A8AA6B440A948A207931E96800509CBD5DFB0256A4ADE46AD6A921029642BBA)

**How to implement**

Starting from API version 26.0.0, App Multiplier provides the capability of configuring transition pages. Configure a transition page using the **transPages** attribute.

**How to develop**

Add the address editing page to the **transPages** field in the **easy_go.json** file. The configuration file is as follows:

```
{
  "common": {
    "displayModeOptions": {
      ...
      "navigationSplitOptions": {
        "homePage": "navBar",
        "relatedPage": "CategoryPage",
        "mode": 0,
        "transPages": [
          "AddressEditPage"
        ]
      }
    }
  }
}
```

#### Requesting Full-Screen Display During Route Redirection

**When to use**

On the product details page, to clearly display product details, the product image needs to be displayed in full screen after a user taps the image. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/yPmAqQakQyiiVwHLN4ImdQ/en-us_image_0000002824005005.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=42B812239DA21D6A021DF5A9A91B3F42998092DE22792262A31F8D83B0508249)

**How to implement**

App Multiplier provides the full-screen page capability, which allows you to specify a full-screen page using the **fullScreenPages** field. After the configuration, the corresponding page will temporarily exit the split-view mode and switch to the full-screen view. When the page is hidden, the split-view mode is restored.

**How to develop**

Add the image browsing page to the **fullScreenPages** field in the App Multiplier configuration file.

```
{
  "common": {
    "displayModeOptions": {
      "navigationSplitOptions": {
        ...
        "fullScreenPages": [
          "FullScreenImagePage"
        ]
      }
    }
  }
}
```

#### Requesting Landscape Display During Route Redirection

**When to use**

On the product details page, images of parameter comparison and configuration table often need to be displayed in landscape mode because the font size is too small in portrait mode. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/ldd2sRcMQcmrfC-VtraDDw/en-us_image_0000002824004997.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0F7DA214F32203788A1CF94DAC2C89E188069FBF6DF7B357D403CDF2858FD13)

**How to implement**

App Multiplier supports full-screen display of pages in landscape mode by configuring the **supportLandscapeFullscreen** field. After this parameter is set to **true** in the **easy_go.json** file, when the app requests landscape mode, the split-view mode exits and the page is displayed in full screen.

**How to develop**

In the **easy_go.json** file, set the **supportLandscapeFullscreen** attribute to **true**. After the configuration, when the app requests landscape mode, it will exit the split-view mode and switch to the full-screen view.

```
{
  "common": {
    "displayModeOptions": {
      "navigationSplitOptions": {
        ...
        "supportLandscapeFullscreen": true
      }
    }
  }
}
```

#### Enabling the Virtual Container Capability

**When to use**

When App Multiplier is enabled and the split-view display is used, two pages are displayed in one window at the same time. By default, each page occupies half of the window. If the window width is used for the element layout on the page, the UI elements may exceed the page scope and get truncated. In this case, you can enable the virtual container capability. When this capability is enabled, the logical pixel unit, horizontal breakpoints on the page, window width, and screen width are calculated based on half of the original size.

**How to develop**

In the **easy_go.json** file, set **enableReducedContainerSize** to **true** to obtain the breakpoints after App Multiplier is enabled.

```
{
  "common": {
    "displayModeOptions": {
      "navigationSplitOptions": {
        ...
        "enableReducedContainerSize": true
      }
    }
  }
}
```

#### Triggering In-App Split-Screen in App Multiplier Scenarios

**When to use**

On a large-screen device such as a tablet or a triple-screen tri-fold (in G state), when an app is displayed in split-view mode (the home page on the left and the product details page on the right) of App Multiplier, if the user wants to open another page to compare prices or check logistics information while browsing product details, you can provide a split-screen entry at the top of the product details page. After the user taps the entry, the system window is displayed in split-screen mode as the main window. The App Multiplier effect is maintained in the split-screen window, enabling multitasking within the app. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/EhE2F-A-TaurjK8I9vDPzA/en-us_image_0000002795564952.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E2BA107F8DB7011B778ECCF7B2688AEC213BD9E79760A98584D0DACA67D1348)

**How to implement**

By default, App Multiplier does not take effect in the split-screen window scenario. App Multiplier provides the **enableInSplitScreen** field. If this field is set to **true**, when the app enters the split-screen window scenario, the App Multiplier effect is maintained if the width and height of the split-screen window meet the requirements.

**How to develop**

1. In the easy_go.json file, set the enableInSplitScreen attribute to true. After the configuration, if the width and height of the app meet the requirements in the split-screen window scenario, the App Multiplier effect is maintained.
  ```
  {
    "common": {
      "displayModeOptions": {
        "navigationSplitOptions": {
          ...
          "enableInSplitScreen": true
        }
      }
    }
  }
  ```
2. Add the split-screen button to the top of the product details page. Use the isEasySplit() API to check whether the current page is in the App Multiplier split-view mode, and use the windowStatusType API to check whether the page is in the split-screen mode. The button is displayed only when the page is in the App Multiplier split-screen mode and is not in the split-screen mode.
  ```
  Row() {
    Image($r('app.media.ic_split_screen'))
      .width(24)
      .height(24)
  }
  // ...
  .onClick(() => {
    this.startSplitScreen();
  })
  .visibility(this.mainWindowInfo.windowStatusType !== window.WindowStatusType.SPLIT_SCREEN &&
    this.getUIContext().isEasySplit() ? Visibility.Visible : Visibility.None)
  ```
3. In the button tap event, call startAbility() to start a new instance of the app, and specify the split-screen mode and the proportion of the main window to the screen. In this way, the app enters the split-screen mode as the main window.
  ```
  private startSplitScreen(): void {
    try {
      const context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      context.startAbility({
        bundleName: CommonConstants.BUNDLE_NAME,
        abilityName: 'EntryAbility',
      }, {
        windowMode: AbilityConstant.WindowMode.WINDOW_MODE_SPLIT_PRIMARY,
        splitRatio: window.SplitRatioPreference.PRIMARY_DOMINANT
      }).then(() => {
        hilog.info(0x0000, 'testTag', 'Succeeded in starting split screen mode.');
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'testTag', `Failed to start split screen mode. Code: ${err.code}, message: ${err.message}`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `Failed to start split screen mode. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```

#### FAQs

#### UI Elements Exceed the Page Scope and Get Truncated

**Symptom**

When App Multiplier is enabled and the split-view display is used, UI elements on the page exceed the page scope and get truncated, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/S38tUv3yT3-wr328S8mw6g/en-us_image_0000002823965009.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EA032E869CF58262D64AAFE952A2A57454AC485363F65FF80CFCAB24B7D5393)

**Possible causes**

When App Multiplier is enabled and the split-view display is used, two pages are displayed in one window at the same time. By default, each page occupies half of the window. If the window width is used for the element layout on the page, the UI elements may exceed the page scope and get truncated.

**Solution**

You are advised to take the following measures:

1. Preferentially use the adaptive layout capability of system components.
2. Enable the virtual container capability by setting enableReducedContainerSize to true in the App Multiplier configuration file. In this case, the logical pixel unit, horizontal breakpoints on the page, window width, and screen width are calculated based on half of the original size.
3. Use the API for obtaining the page size and imperceptible monitoring capabilities:
  [on('navDestinationUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnavdestinationupdate11): listens for status changes of the [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) component. In API version 23 and later, the returned status of the **NavDestination** component includes its size.
  [on('routerPageUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onrouterpageupdate11): listens for status changes of **routerPage**. In API version 23 and later, the returned information of **routerPage** includes its size.
  [onRouterPageSizeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onrouterpagesizechange23)(): This callback function is triggered when the size of the visible router page changes.
  [onNavDestinationSizeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnavdestinationsizechange23)(): This callback function is triggered when the size of the visible **NavDestination** changes.

#### Same Resource Is Displayed Only on One Page in the Component Reuse Scenario

**Symptom**

On the left and right pages, the same resource is displayed only on one page, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/axBObfwHSRqFGDOQh1SYGA/en-us_image_0000002824004987.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B61589E834DECE3269D268C996E819355486FDBB20648CEDD1902BB0DADB5C8)

**Possible causes**

If the left and right pages share the same UI resource using the component reuse mechanism (for example, [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer)) of ArkUI, the corresponding resource can be displayed on only one page at a time.

**Solution**

It is recommended that the left and right pages use independent UI resources that do not affect each other. For details, see [Development Practices of Custom Component Reuse](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-component_reuse).

#### Invalid Page-level Window Policy

**Symptom**

In the App Multiplier scenario, when the [preferredOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#preferredorientation19) attribute provided by the **NavDestination** component is used to set the page orientation, the setting does not take effect.

**Possible causes**

In the App Multiplier scenario, the left and right pages are displayed at the same time, and the orientations of the two pages must be the same.

**Solution**

You are advised to use the window-level solution and set the window policy through the [setPreferredOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9)() API provided by the **Window** component.

#### Transition Effects Such as Long-Take Animations Set by the App Do Not Take Effect

**Symptom**

In the App Multiplier scenario, transition effects such as [long-take animations](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/transition-animation-0000001750078488#section76611627132514) set by the app do not take effect.

**Possible causes**

After an app accesses App Multiplier, the system will block or modify some animation effects in certain scenarios. For example:

1. For App Multiplier of the Router type, the system will block all custom transitions.
2. For App Multiplier of the Navigation type, when the main page is redirected to the level-2 page for the first time or the level-2 page is back to the home page, the system will block all transitions, and there is no animation by default. In shopping mode, the system will block custom transitions, and pushes the page on the right to the left or the page on the left to the right to implement translation transition by default.

**Solution**

In the App Multiplier scenario, if the preceding transition scenarios are involved, you are advised to disable custom transitions and follow the default system effect.

#### Unable to Predict the App Multiplier Split-View Mode During Runtime Based on Configuration Only

**Symptom**

During app runtime, you need to determine whether the App Multiplier split-view mode is in use.

**Possible causes**

The split-view mode of App Multiplier is determined by both the App Multiplier configuration and the device window form. During app runtime, operations such as window size changes and screen splitting may cause the split-view mode to switch. As a result, you cannot predict the split-view mode during runtime based on static configuration alone.

**Solution**

Use the [isEasySplit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#iseasysplit24)() API provided by UIContext to query the mode during runtime. This API is supported since API version 24. It returns a Boolean value: the value **true** indicates that the split-view mode is used, and **false** indicates that the split-view mode is not used.

#### Sample Code

[App Multiplier](https://gitcode.com/HarmonyOS_Samples/easygo-parallel-shopping/blob/master/README.en.md)
