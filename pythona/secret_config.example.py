# -*- coding: utf-8 -*-
"""凭据配置模板。

使用方法：把本文件复制为同目录下的 secret_config.py，然后填入自己的值。
secret_config.py 已被 .gitignore 排除，不会被提交。
"""

# 起点中文网 cookie（b.py 小说抓取用），从浏览器开发者工具复制整条 cookie
QIDIAN_COOKIE = ""

# 电子书站点 WAF cookie（b.py 书籍列表用），取 cookie 里的 acw_tc 字段
EPUBIT_ACW_TC = ""

# 天气 API 凭据（m.py weather_report），到 tianqiapi.com 申请
TIANQI_APPID = ""
TIANQI_APPSECRET = ""

# oick.cn 接口密钥（m.py demo4 / demo5）
OICK_KEY_DUTANG = ""
OICK_KEY_LISHI = ""
