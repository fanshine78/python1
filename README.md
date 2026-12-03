# python1

Python 练习代码合集，涵盖基础语法、GUI 小应用、网络爬虫、桌面自动化与数据分析。

## 目录结构

```
python1/
├── pythona/            # 主练习目录
│   ├── 表白神器.py      # PyQt5 + pygame 的图形化小程序
│   ├── a.py            # 基础输入输出
│   ├── chat.py         # pyautogui 自动发送消息
│   ├── d.py            # selenium 网页自动化
│   ├── e.py            # numpy + openpyxl 数据处理并导出 Excel
│   ├── practice.py     # pyautogui 鼠标键盘练习
│   ├── w.py            # while 循环练习
│   └── x.py            # 函数定义练习
└── pythonb/            # 第二批练习
    ├── a.py            # tkinter + colorsys 颜色工具
    ├── h.py            # Jupyter 操作笔记
    └── l.py            # matplotlib 折线图
```

## 运行环境

- Python 3.10+
- 按脚本所需安装依赖：`pyqt5`、`pygame`、`pyautogui`、`selenium`、`pandas`、`numpy`、`openpyxl`、`matplotlib`

## 说明

本仓库只收录源代码。以下内容未纳入版本库（详见 `.gitignore`）：

- 个人数据文件（`*.xlsx` 等），其中包含涉及他人隐私的表格，不对外发布
- 打包产物（`build/`、`dist/`、`*.exe`）与体积较大的图片、音视频素材
- 含第三方账号凭据的脚本，未随仓库发布

脚本中涉及的天气、图片等第三方接口需自行申请密钥后配置。
