---
title: "Supporting SmartFill for HTML5 Within React Native"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-reactnative
fileName: scenario-fusion-reactnative
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill > Integrating SmartFill to Apps Using Third-Party Frameworks and HTML5"
updated: "2026-12-02 11:49:32"
---
# Supporting SmartFill for HTML5 Within React Native

**Note:**

Currently, only apps that use HarmonyOS-adapted third-party frameworks are supported.

Follow the official HarmonyOS-adapted [React Native environment setup guide](https://gitcode.com/openharmony-sig/ohos_react_native/tree/master/docs/en) to set up the environment.

#### Prerequisites

- The SmartFill function has been enabled on the user device. To enable the function, a user needs to go to **Settings** > **Privacy and security** > **SmartFill** on their device.
- The device has been connected to the Internet and a HUAWEI ID has signed in on the device.
- The app has integrated [SmartFill](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-to-smart-fill#requesting-to-integrate-smartfill).

#### Development Preparations

Configure a HarmonyOS-adapted React Native project.

#### Input Box Display Effect of React Native

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/HevOM209QtyG_xyDRH5GYg/en-us_image_0000002828550527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=A39D0CE51A1B2B1F08ED57CF6FA62FA7B2FD706CD37CD551878E5E629928B99A)

#### Sample Code

For the TextInput component of React Native, you need to set [textContentType](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-mappingrelationship#mapping-between-react-native-textcontenttype-and-harmonyos-contenttype) to support SmartFill. The sample code is as follows:

```
import React from 'react';
import { Text, TextInput, View, StyleSheet } from 'react-native';

const styles = StyleSheet.create({
  default: {
    borderWidth: StyleSheet.hairlineWidth,
    borderColor: '#0f0f0f',
    flex: 1,
    fontSize: 13,
    padding: 4,
    height: 80,
    width: 160,
  },
  labelContainer: {
    flexDirection: 'row',
    marginVertical: 2,
  },
  label: {
    width: 140,
    textAlign: 'right',
    marginRight: 10,
    paddingTop: 2,
    fontSize: 15,
  },
  inputContainer: {
    flex: 1,
  }
});
class WithLabel extends React.Component<$FlowFixMeProps> {
  render(): React.Node {
    return (
      <View style={styles.labelContainer}>
        <Text style={styles.label}>{this.props.label}</Text>
        <View style={styles.inputContainer}>{this.props.children}</View>
      </View>
    );
  }
}
const RNTesterApp = () : React.ReactNode=> {
  return (
    <View style={{width: '100%', height: '100%', paddingTop: 40}}>
      <WithLabel label="Nickname">
        <TextInput textContentType="nickname" style={styles.default} />
      </WithLabel>
      <WithLabel label="Name">
        <TextInput textContentType="name" style={styles.default} />
      </WithLabel>
      <WithLabel label="Phone">
        <TextInput textContentType="telephoneNumber" style={styles.default} />
      </WithLabel>
      <WithLabel label="Email">
        <TextInput textContentType="emailAddress" style={styles.default} />
      </WithLabel>
      <WithLabel label="ID number">
        <TextInput textContentType="idCardNumber" style={styles.default} />
      </WithLabel>
      <WithLabel label="Format Address">
        <TextInput textContentType="formatAddress" style={styles.default} />
      </WithLabel>
      <WithLabel label="Full Street Address">
        <TextInput textContentType="fullStreetAddress" style={styles.default}  />
      </WithLabel>
      <WithLabel label="Detail Info Without Street">
        <TextInput textContentType="detailInfoWithoutStreet" style={styles.default} />
      </WithLabel>
    </View>
  );
};
export default RNTesterApp;
```

#### HTML5 Page Input Box Display Effect of React Native

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/8wH5waVzS3WjtpFBj_xtng/en-us_image_0000002828670459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=185B4114657F8145AF6B5E7E7F0A34FA4BB54653853DC4F4D775E9FB1A17CF46)

For an HTML5 page loaded in the React Native framework, you can configure the [autocomplete](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-mappingrelationship#mapping-between-html5-autocomplete-and-harmonyos-contenttype) attribute for the input box (subnode of the form) to support SmartFill. The sample code is as follows:

```
import React,{ useEffect } from 'react';
import { View } from 'react-native';
import { WebView } from 'react-native-webview';
// ...

const RNTesterAppH5 = () : React.ReactNode => {
// ...

  return (
// ...
      <View style={{width: '100%', height: '100%', paddingTop: 40}}>
        <WebView
          source={require('./autofill_h5.html')}
          style={{flex: 1, paddingTop: 50}}
        />
      </View>
// ...
  );
};

export default RNTesterAppH5;
```

For details about the implementation of **autofill_h5.html**, please refer to the [sample code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-h5#sample-code-2).
