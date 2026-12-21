# 60s 微信插件中转

微信插件直接抓 60s-api.viki.moe 会被 Cloudflare 验证页拦下。
本仓库由 GitHub Actions 每天定时从源数据仓库的静态 JSON 抓取排版，生成 latest.txt，
微信插件的「自定义文字 Api」订阅：
https://cdn.jsdmirror.com/gh/JCJDI/60s-wechat@main/latest.txt
