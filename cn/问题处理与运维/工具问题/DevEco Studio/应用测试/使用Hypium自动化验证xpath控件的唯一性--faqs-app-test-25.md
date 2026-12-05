---
title: "使用Hypium自动化验证xpath控件的唯一性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-25
fileName: faqs-app-test-25
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:55"
---
# 使用Hypium自动化验证xpath控件的唯一性

#### 问题现象

Hypium自动化在定位器中，通过XPath语法写的XPath路径，在定位器的哪里验证该XPath是否唯一？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/koEnwnDWSVy2xZ-qrvTVIA/zh-cn_image_0000002628569454.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E82CDA37792A3004C2CA06B2B0899E50EBAD31F96E3CFEC7CEC37E6A13AD8710)

#### 背景知识

- DevEco Testing Hypium插件会在PyCharm界面右边缘的ToolWindow区域生成UiViewer标签，点击后会展开UiViewer面板。UiViewer功能目前分为4个界面：设备选择界面、单设备控件查看界面、单设备投屏界面、双设备投屏界面。
- XPath方式查找匹配的控件：部分控件没有唯一定位的属性，同时通过相对定位的方式也无法准确定位，此时可以使用XPath语法来进行更精确的控件定位。使用BY.xpath匹配器可以支持通过XPath语法来查找控件。详情请参考API使用方法。

#### 解决方案

- 用户可以根据控件的key、text、type内容来搜索指定控件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/tKIhLlxATg-BQ3lcpcZ-1g/zh-cn_image_0000002658928773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=780A012ECEA59E192ACA9F09FBD4FE4028FEAF08FEAAF00FF23393BC43FEA6D5)
- 通过API方法实现XPath语法验证控件是否唯一。
  ```
  from devicetest.core.test_case import TestCase, Step, MESSAGE
  from hypium import UiDriver, BY
  class TC_001(TestCase):
      def __init__(self, configs):
          self.TAG = self.__class__.__name__
          super().__init__(self.TAG, configs)
          self.driver = UiDriver(self.device1)
          self.driver_width, self.driver_height = self.driver.get_display_size()
      def setup(self):
          Step('1.回到桌面')
          self.driver.swipe_to_home()
      def process(self):
          Step('2.启动设置应用')
          self.driver.start_app("com.huawei.hmos.settings")
          Step("步骤1:验证控件是否存在且唯一")
          comp = self.driver.find_all_components(BY.xpath("//*[@text='WLAN']"))
          MESSAGE('component is ' + str(comp))
      def teardown(self):
          pass
  ```

#### 常见FAQ

Q：WebView页面是否支持验证XPath表达式？

A：WebView页面可以通过浏览器自带的检测功能进行检测，按F12打开浏览器开发者工具按Ctrl+F键查找。

Q：使用“hdc shell uitest dumpLayout”指令获取到的控件树如何实现UI自动化？

A：控件树中类型为空串的节点代表当前的屏幕信息，类型为root和WindowScene和当前屏幕的对应关系可以通过UiViewer查看，如果想实现UI自动化，推荐使用[DevEco Testing Hypium](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section16890204264419)的UiViewer插件，可以对控件树进行可视化和获取控件的信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/b6D03cssTJeJqycFnVeOwA/zh-cn_image_0000002658808825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AC9AB2539BF5BBA4F3B39CC370D7D5AA6C4E93D8DDD66C22D32D43BD2E567EB)
