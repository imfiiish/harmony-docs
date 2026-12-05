---
title: "Debugging and Verification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_verification
fileName: wearengine_verification
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit"
updated: "2026-12-02 11:52:47"
---
# Debugging and Verification

The test cases are classified by preset condition.

**Preset condition 1:**

1. The HUAWEI Health app has been installed on a phone and you have signed in to the app with a HUAWEI ID.
2. Your app has been installed on the phone.

| Test Case | Procedure | Expected Result |
| --- | --- | --- |
| Launching the user authorization screen | 1. Open your app on the phone and call the user authorization API. 2. On the user authorization screen, select the required permissions. 3. Confirm the authorization at the bottom of the screen. 4. Call the APIs corresponding to the permissions granted in step 3. | - In step 2, the user authorization screen is displayed. - In step 4, the error message "The HUAWEI ID is not authorized" is not returned when an API is called. |

**Preset condition 2:**

1. The HUAWEI Health app has been installed on a phone and you have signed in to the app with a HUAWEI ID.
2. Your app has been installed on the phone.
3. Your app has been installed on the wearable.
4. The wearable has been paired with and connected to the HUAWEI Health app.
5. Permissions have been granted to your app.

| Test Case | Procedure | Expected Result |
| --- | --- | --- |
| Obtaining paired wearables | Your phone app calls the API for obtaining paired wearables. | The API call succeeds, returning information about the paired wearables. |
| Launching the wearable app from the phone | Your phone app calls [startRemoteApp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#startremoteapp) to launch the wearable app. | The API call succeeds, the wearable app is launched, and result code 201 or 202 is returned. |
| Pinging the phone from the wearable | Your wearable app calls the **ping** API to ping your phone app. | The API call succeeds, your phone app responds to the ping, and result code 205 is returned. |
| Sending a message from the phone to the wearable | 1. Your wearable app calls the API to register a message receiver. 2. Your phone app calls the message sending API to send a message to your wearable app. 3. Check whether the message received by your wearable app matches the message sent from the phone. 4. Your wearable app calls the API to unregister the message receiver. 5. Your phone app calls the message sending API to send a message to the wearable. 6. Check whether the wearable has received the message. | - In step 2, your phone app sends the message successfully, the sending progress reaches 100, and result code 207 is returned. - In step 3, the message received by your wearable app matches the message sent from your phone app. - In step 5, your phone app fails to send the message, and result code 206 is returned. - In step 6, your wearable app does not receive the message. |
| Sending a file from the phone to the wearable | 1. Your wearable app calls the API to register a file receiver. 2. Your phone app calls the file sending API to send a file to your wearable app. 3. Check whether the file received by your wearable app matches the sent file. 4. Your wearable app calls the API to unregister the file receiver. 5. Your phone app calls the file sending API to send a file to the wearable. 6. Check whether the wearable has received the file. | - In step 2, your phone app sends the file successfully, the sending progress reaches 100, and result code 207 is returned. - In step 3, the file received by your wearable app matches the file sent from the phone. (The demo on the wearable is used.) - In step 5, your phone app fails to send the file, and result code 206 is returned. - In step 6, your wearable app does not receive the file. |
| Sending a message from the wearable to the phone | 1. Your phone app calls the API to register a message receiver. 2. Your wearable app calls the message sending API to send a message to your phone app. 3. Check whether the message received by your phone app matches the message sent from the wearable. 4. Your phone app calls the API to unregister the message receiver. 5. Your wearable app calls the message sending API to send a message to the phone. 6. Check whether the phone has received the message. | - In step 2, your wearable app sends the message successfully, the sending progress reaches 100, and result code 207 is returned. - In step 3, the message received by your phone app matches the message sent from the wearable. - In step 5, your wearable app fails to send the message, and result code 206 is returned. - In step 6, your phone app does not receive the message. |
| Sending a file from the wearable to the phone | 1. Your phone app calls the API to register a file receiver. 2. Your wearable app calls the file sending API to send a file to your phone app. 3. Check whether the file received by your phone app matches the file sent from the wearable. 4. Your phone app calls the API to unregister the file receiver. 5. Your wearable app calls the file sending API to send a file to the phone. 6. Check whether the phone has received the file. | - In step 2, your wearable app sends the file successfully, the sending progress reaches 100, and result code 207 is returned. - In step 3, the file received by your phone app matches the file sent from the wearable. (The demo on the phone is used.) - In step 5, your wearable app fails to send the file, and an error code starting with 199 is returned. - In step 6, your phone app does not receive the file. |
| Querying the wearable status | Using battery level and wearing status queries as examples: 1. Your phone app calls the API to query the wearable's battery level. 2. Put on the wearable. 3. Your phone app calls the API to query the wearable's wearing status. 4. Take off the wearable. 5. Your phone app calls the API to query the wearable's wearing status. | - In step 1, the battery level of the wearable is retrieved. - In step 3, the status queried by your phone app is that the wearable is worn. - In step 5, the status queried by your phone app is that the wearable is not worn. |
| Subscribing to the wearable status | Using connection status and wearing status subscriptions as examples: 1. Your phone app calls the API to subscribe to the wearable connection status. 2. Move the phone away from the wearable until they disconnect. 3. Reconnect the phone and the wearable. 4. Your phone app calls the API to subscribe to the wearable wearing status. 5. Put on the wearable. 6. Take off the wearable. 7. Your phone app unsubscribes from the connection status and wearing status. 8. Take off the wearable and move the phone away from it until they disconnect. | - In step 2, your phone app receives a wearable disconnection event. - In step 3, your phone app receives a wearable connection event. - In step 5, your phone app receives a wearable worn event. - In step 6, your phone app receives a wearable removal event. - In step 8, your phone app does not receive a wearable removal or disconnection event. |
| Sending a notification from the phone to the wearable | 1. Your phone app calls the API to send a notification to the wearable. 2. Check whether the notification received on the wearable matches the notification sent from the phone. | In step 2, the notification received by the wearable matches the notification sent from the phone, including the message content, title, and buttons. |

**Preset condition 3:**

1. The HUAWEI Health app has been installed on a phone and you have signed in to the app with a HUAWEI ID.
2. Your app has been installed on the phone.
3. Your app has been installed on the wearable.
4. The wearable has been paired with and connected to the HUAWEI Health app.
5. Permissions have been granted to your app.

| Test Case | Procedure | Expected Result |
| --- | --- | --- |
| Obtaining the list of sensors on the wearable | Your phone app calls the API to obtain the list of sensors on the wearable. | The API call succeeds and returns the sensor list (such as ACC), including the sensor name, ID, type, accuracy, and resolution. |
| Reading the sensor data of the wearable | 1. Your phone app calls the API to read wearable sensor data. 2. Your phone app calls the API to stop reading wearable sensor data. | - In step 1, the API call succeeds, and your phone app receives the data reported by the wearable, including data values and timestamps. - In step 2, the API call succeeds, and your phone app no longer receives data reported by the wearable. |
