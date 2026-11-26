# -*- coding: utf-8 -*-
import csv

import requests
from bs4 import BeautifulSoup

# 不是新闻标题的链接文字，解析时跳过
SKIP_TITLES = {"专题", "视频", "图集", "更多", "查看更多"}


def get_html(url, time=10):
    """GET 请求通用函数：返回网页的文本内容"""
    try:
        r = requests.get(url, timeout=time)      # 发送请求
        r.encoding = r.apparent_encoding         # 设置返回内容的字符集编码
        r.raise_for_status()                     # 状态码不等于 200 抛出异常
        return r.text                            # 返回网页的文本内容
    except Exception as error:
        print("请求失败：", error)
        return ""


def parser(html):
    """解析函数：提取热点要闻的新闻标题和详情页链接"""
    soup = BeautifulSoup(html, "lxml")           # 将 HTML 转换为 soup 对象
    out_list = []                                # 解析函数输出数据的列表
    seen = set()                                 # 已经处理过的链接，用于去重
    # 热点新闻：class 为 hotnews 的 div；焦点新闻：紧跟在它后面的 ul.focuslistnews
    hot_links = soup.select("div.hotnews li a")
    focus_links = soup.select("div.hotnews + ul.focuslistnews li a")
    for a in hot_links + focus_links:
        title = " ".join(a.get_text(" ", strip=True).split())   # 去掉多余空白和换行
        href = a.get("href", "")
        # 过滤空链接、锚点链接、重复链接和非新闻标题
        if not title or href in ("", "#") or href in seen:
            continue
        if title in SKIP_TITLES:
            continue
        seen.add(href)
        out_list.append([title, href])
    return out_list


def save_csv(item, path):
    """数据存储：把列表数据写入 CSV 文件"""
    with open(path, "w+", newline="", encoding="utf-8-sig") as f:  # 新建 utf-8 编码文件
        csv_write = csv.writer(f)                # 创建写入对象
        csv_write.writerow(["新闻标题", "新闻链接"])
        csv_write.writerows(item)                # 一次性写入多行


if __name__ == "__main__":
    url = "http://www.bspider.top/baidunews/"
    html = get_html(url)                         # 获取网页数据
    out_list = parser(html)                      # 解析网页，输出列表数据
    print("共解析出 %d 条热点新闻" % len(out_list))
    save_csv(out_list, "baidu_news.csv")         # 数据存储
    print("已保存到 baidu_news.csv")
