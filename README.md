# python1

Python 练习代码合集，涵盖基础语法、GUI 小应用、网络爬虫、桌面自动化与数据分析。

## 目录结构

```
python1/
├── pythona/            # 主练习目录
│   ├── 表白神器.py      # PyQt5 + pygame 的图形化小程序
│   ├── a.py            # 基础输入输出
│   ├── b.py            # requests + BeautifulSoup 抓取音乐、小说、书籍
│   ├── chat.py         # pyautogui 自动发送消息
│   ├── d.py            # selenium 网页自动化
│   ├── e.py            # numpy + openpyxl 数据处理并导出 Excel
│   ├── m.py            # 天气查询、壁纸批量下载等小工具
│   ├── practice.py     # pyautogui 鼠标键盘练习
│   ├── secret_config.example.py  # 凭据配置模板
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
- 本地凭据文件 `pythona/secret_config.py`

## 凭据配置

`b.py`、`m.py` 用到的 cookie 与 API 密钥统一从 `pythona/secret_config.py` 读取，该文件不入库。首次使用：

1. 复制 `pythona/secret_config.example.py` 为 `pythona/secret_config.py`
2. 按文件内注释填入自己的 cookie 和密钥
3. 未配置时脚本仍可正常导入，只是对应接口请求会失败或返回空

天气、图片等第三方接口需自行申请密钥。
