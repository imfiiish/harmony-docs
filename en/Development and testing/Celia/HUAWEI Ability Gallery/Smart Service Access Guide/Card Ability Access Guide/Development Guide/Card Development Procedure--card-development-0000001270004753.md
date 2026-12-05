---
title: "Card Development Procedure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/card-development-0000001270004753
fileName: card-development-0000001270004753
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Card Development Procedure

#### **1. Card Development Description**

Before you start card development, contact hagservice@huawei.com for assistance and fill in the [Service information registration table](https://communityfile-drcn.op.hicloud.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20200722091225.61289708519118640935025810122767:50510722023310:2800:CFAEC2D24DA66D13EE731A15823C69F0745DD285D34B5D095B15DE3C80F6A95A.xlsx?needInitFileName=true) to ensure that your card complies with Huawei specifications.

Cards are developed by adopting the same IDE and syntax with quick apps. However, there are special restrictions on the resources, controls, and interfaces that are available to cards.

1. Resources: The public capability components defined in app.ux can not be used, but local image resource files cannot be referenced. This ensures that the .jsbundle file corresponding to the card can be independently rendered.

2. Component library sketch，For details, see [UX design](https://developer.huawei.com/consumer/en/doc/distribution/service/ux-0000001270084937#EN-US_TOPIC_0000001270084937__p8060118).

3. Controls: For details, see [Restrictions on UI Components](https://developer.huawei.com/consumer/en/doc/distribution/service/card-introduction-0000001225444856#section1862215965012).

4. Interfaces: For details, see [Restrictions on APIs](https://developer.huawei.com/consumer/en/doc/distribution/service/card-introduction-0000001225444856#section86392538416).

5. IDE download: [https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-installtool](https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-installtool)

6. Quick app development specifications: [https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-introduction](https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-introduction)

7.The widget file name extension is .ux. The file consists of three parts: template, style, and script.

#### **2. Card Development Procedure**

**Card Development Procedure**

#### **2.1 Creating a Widget**

**(1) Creating a Widget Project**

1. Start Huawei Quick App IDE as the administrator.
2. Press **Ctrl+Shift+J** or choose **File** > **New Project**> **New JS Widget Project**.
3. Enter the application name and RPK package name, and select the project workspace.
4. Select a widget template.
5. Click **OK** to create a widget project.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.82109471763706366758092713812410:50001231000000:2800:78AAE1C3875B44BF624042CC613080B129E6CB3FC65ABD4F86E63DDF3AC99239.png?needInitFileName=true?needInitFileName=true)

**Do not edit or delete widgetid on the widget page. Otherwise, the component dragging and simulated preview will be unavailable.**

**Widget project file structure:**

```
|—— .quickapp        Directory for storing the configuration file
|      |—— launch.json        Configuration file
|—— src Directory for storing project source files
|       |—— common  Directory for storing common resource files and component files
|             |—— component Directory for storing the component package referenced by a widget and for storing the dragged components
|             |—— css Directory for storing common styles
|                  |—— basic.scss Basic style library for Huawei widgets
|       |—— i18n   Directory for storing the internationalization (I18N) file
|       |—— empty  Directory for storing widget pages
|              |—— empty.ux        Page file, whose name can be different from that of its parent folder
|       |—— app.ux        App file (The file is automatically modified during compilation. Do not modify it.)
|       |—— manifest.json        Project configuration file (including application description, API declaration, or page routing)
```

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.64368700851414922753894587645306:50001231000000:2800:BE9825CA33639070441E57F11F57FFB333D41E415430F72221BB393867B460DE.gif?needInitFileName=true?needInitFileName=true)

**(2) Creating a Widget**

1. Create a widget by using one of the following methods:
  ● In the resource manager **EXPLORER** on the left, right-click the **src** folder and choose **New Widget** from the shortcut menu.
  ● On the menu bar, choose **File** > **New widget**.
  ● Click + next to **EXPLORER** and select **New Widget**.
2. Enter related information and select a widget template.
  In the **New Widget** dialog box that is displayed, enter the widget name, ID, and path, and select a widget template.
  Click **Options** and set the parameters. Click **OK**.
3. After the widget is created, you can view related widget configurations in the **manifest.json** and **launch.json** files.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.31659654535501868138023247301219:50001231000000:2800:2D87BE4822807D0467F108E4AA1888D1D1DECFFFDFE73022C1849BAFC81A48D4.gif?needInitFileName=true?needInitFileName=true)

#### **2.2 Widget Development**

**(1) Dragging a Component**

1. Move the cursor to the file or label to be edited.
2. In the automatic search results on the component panel, select a component and drag it to the desired position.
3. When a message indicating that the component can be edited is displayed, release the mouse button. The dragged component can be edited in the current file and the preview is updated immediately.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.01933416987933233855264802562054:50001231000000:2800:6A6B4D9F914A82B0552E2A06B36CE4F88F8179A796CED3F8E0659B5383D51515.png?needInitFileName=true?needInitFileName=true)

**1. If no prompt or warning information is displayed, the dragged component will not be added to the widget after the mouse button is released.**

**2. Do not change the names of component package files. Otherwise, the component dragging and editing will be unavailable.**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.50619465880421007412979435726471:50001231000000:2800:D57D3641E64C707F2C51BA9AE32DDC88701B0065C6DBA1BD17135F9E88F3D536.gif?needInitFileName=true?needInitFileName=true)

**(2) Basic Style Library**

The relative path of the **basic.scss** file in the widget file is **…****\common\css\basic.scss**.

You are advised to use the style declarations in the file to ensure that the widget UI is compatible with the EMUI:

The following figure shows how to use the declarations:

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.53754404520521207273862832559290:50001231000000:2800:48642FB665A6FF83D637F20B366989A1A680403A04FA97782B0B28E55BCD1060.png?needInitFileName=true?needInitFileName=true)

**(3) Intelligent Prompts**

- Style Attributes and Values
  Enter a style keyword or press **Alt+/** to trigger intelligent style prompts. The prompts are the styles supported by the current widget or component.
  Enter a colon (:) after a style key or press **Alt+/** to trigger value prompts for the style attribute. The prompts are the values supported by the current widget or component, as well as introduced variables.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.90545236855994888271263531577134:50001231000000:2800:A80D0530A4B8E36404FF37D5C39BF4B60277A6B57CFFDCE8D0CE5ACEA8373E76.gif?needInitFileName=true?needInitFileName=true)

- Variables
  Enter $ to trigger prompts for introduced variables.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.77867833561021602235131547172506:50001231000000:2800:9FC1A95B1E060EDC78BF20D151D2877321C30F4FC0E7AD487113E5BE9D06AD99.gif?needInitFileName=true?needInitFileName=true)
- Methods
  You are advised to reference the dpConvert method for values of the length or size styles, such as font-weight, margin, border-radius, and padding.
  Enter a style attribute keyword and some dpConvert keywords to trigger dpConvert method prompts. The input parameters of a method can be variables.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.55569499675329543591036736282687:50001231000000:2800:14B917900409610343D24844E5BB4AD4678427CB04344F75C7A9F8622E23E17C.gif?needInitFileName=true?needInitFileName=true)
- Style Fragments
  Enter **@include** and then enter a space to trigger introduced fragments.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.57400856949591745141147793860668:50001231000000:2800:24D5F769AF19EA7B32849D1EDF4DC80E0101C9AF3058E05FBAC2BBE90A7DD7EA.gif?needInitFileName=true?needInitFileName=true)

**(4) UX Check**

When you open a widget project, open a widget file, drag a widget, or edit a widget or component, the UX front-end specification check for the relevant widget is triggered immediately.

**① Real-time check**:

**a) Error locating**

Critical errors are marked with red wavy lines, and warning errors are marked with green wavy lines.

**b) Error information**

When you move the cursor to an error, the system displays the detailed error information and handling suggestions. The **PROBLEMS** panel displays information about errors in all the files that are opened (including the file information, number of errors, error information, row number, and column number).

**c) Error page redirection**

On the **PROBLEMS** panel, double-click an error to open the file where the error occurs and move the cursor to the error position.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.68284957444516852957501702039555:50001231000000:2800:25342E76BDB8498C71A95A2E9C89BE503AAC4C27E8F11FF45B4FF2F3A48B9E6B.gif?needInitFileName=true?needInitFileName=true)

**② Check scope:**

a) Widget template layout (from top to bottom: title, content, and button areas)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.19881047011377375160398129142769:50001231000000:2800:25E7A2309FF99986202342E9AAE1E1737B34D30605ACE45ED5E9824D19B94D0B.gif?needInitFileName=true?needInitFileName=true)

b) Layout components in the content area of the empty widget template

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.48537828219279125553173778647716:50001231000000:2800:A91F5E81A96DE09173EF600ACDEB7EABE30010D5F55DBE917877FD3CF7580E0D.gif?needInitFileName=true?needInitFileName=true)

c) font-size and font-weight

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.50898800672666063964547729960948:50001231000000:2800:3C22AFACDC94CFD2B806BB76ECC2A8EB0352540BF8D3E892A6DD4D7196390E40.gif?needInitFileName=true?needInitFileName=true)

d) color

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.20675368882051883009307466195683:50001231000000:2800:0C84A13160FA90F7956134A3F19FFDD11B525A58C6EC66B77DEC4A4D7D7C52B9.gif?needInitFileName=true?needInitFileName=true)

e) border-radius

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.88125908228173090099547353185759:50001231000000:2800:09339266106B9DCB51168C716E804FF84A97938174AABB344632263C5B03A334.gif?needInitFileName=true?needInitFileName=true)

f) margin and padding

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.48294068454506714094696995933325:50001231000000:2800:3213F8EAAA8AC55789B96C5232150C32A40220301BADA0CBB1039B44515C7688.gif?needInitFileName=true?needInitFileName=true)

**(5) Configuration**

**① Adding widget parameters**

1. On the menu bar, select **Config** from the drop-down list box. The configuration list page is displayed.
2. Select a widget, set the signature type and widget width, and click
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.00350032700226265296606196096621:50001231000000:2800:BDBEB45487306A46075FFC3EBC7B1689FD8084C9647DFDD6051BA9E4E22C3C92.png?needInitFileName=true?needInitFileName=true)next to **Startup Parameter List** to add a parameter.
3. Set the widget parameter and save the settings.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.59663205895632550879041796553031:50001231000000:2800:DDA85D20F454226D97DD7B581C99212B3730AF90D0ED6490989575B3EE6B50D0.gif?needInitFileName=true?needInitFileName=true)

**② Editing widget parameters**

1. On the menu bar, select**Config** from the drop-down list box. The configuration list page is displayed.
2. Select a widget, set the signature type and widget width, and click next to a widget parameter to set the parameter.
3. Modify the widget parameter and save the settings.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.09582125407900624116106058222099:50001231000000:2800:776CE941EA0F5376C95F9D891BCBDC9F62C1683533EDF27C648E5234592C8E65.gif?needInitFileName=true?needInitFileName=true)

**③ Deleting widget parameters**

Click the deletion button next to a widget parameter to delete the parameter and click **Save**.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.62924142519133727287114291959016:50001231000000:2800:5569854B6502C65454BFC3FFCD1B1BAC137E07146F854814E93FE8A3ECFCAE25.gif?needInitFileName=true?needInitFileName=true)

#### **2.3 Real-Time Preview**

**(1) Simulated Preview**

The simulated preview is enabled only when the current project has a widget page. By default, the simulated preview is displayed in the preview area. You can preview pages in real time, change the theme, and adjust the font size and display scale.

**(2) Preview on a Device**

1. Connect to a device. The preview area automatically switches to the local device.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.94687833168196545568932136890553:50001231000000:2800:332CF727046BEDFE2C4A62D23B896FE2392FC0E3519195FF25F127D6A6707EBA.gif?needInitFileName=true?needInitFileName=true)
2. Click the real-time preview button and wait until the real-time preview on the device is started.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.94807178768381313831560739710043:50001231000000:2800:4F60B5381D030B5DAC292DCFB93510B4A74A66C31BC7AC6D735EDE613F035B20.gif?needInitFileName=true?needInitFileName=true)
3. You can switch back to the stimulated preview from the **Preview** drop-down list box.
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.49210634934634066765798923854263:50001231000000:2800:587A2188C36F61B6C16A61B0EB059C6BAAEAD3D418DD6C1F4141EAD08ED72044.gif?needInitFileName=true?needInitFileName=true)

#### **2.4 Debugging**

Click the debugging icon on the toolbar to start widget debugging.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.34560967214761668435499467987364:50001231000000:2800:EC2E29154F3DBEE255D43EA194F17D6BCA7041A7515544301A62F6D5270C051D.gif?needInitFileName=true?needInitFileName=true)

#### **2.5 Building and Packaging**

1. Choose**Build** > **Run Release** from the main menu.
2. If a message prompting you to create a signature file is displayed in the lower right corner of the IDE window, click the signature creation button. In the displayed dialog box, customize the signature information and click **Create**.
3. In the displayed **Packaging Formal Versions** dialog box, customize the version information and click **Create**.
4. After the building and packaging are completed, the file resource manager where the RPK package is located is automatically opened.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162839.28142914028310139609090159786098:50001231000000:2800:D45041272D32CE235AB4AA767A64873B9A8BD0B5210FE31F7C85D021F51CB4FD.gif?needInitFileName=true?needInitFileName=true)

More details of card development procedures please refer to [Quick App Introduction](https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-introduction) and [Card development](https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-ide-user-guide#h1-1577434965500-0).
