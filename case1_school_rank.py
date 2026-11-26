# -*- coding: utf-8 -*-
import csv

import requests
from bs4 import BeautifulSoup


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
    """解析函数：把 HTML 中的排名表格解析成二维列表"""
    soup = BeautifulSoup(html, "lxml")           # 将 HTML 转换为 soup 对象
    out_list = []                                # 解析函数输出数据的列表
    for row in soup.select("table > tbody > tr"):  # 循环遍历每一行 tr
        td_html = row.select("td")               # 在行内二次查找 td
        if len(td_html) < 6:                     # 列数不足，不是数据行
            continue
        if not td_html[0].text.strip().isdigit():  # 跳过表头行（名次不是数字）
            continue
        # 学校名称、总分、全国排名、星级排名、办学层次
        row_data = [td.text.strip() for td in td_html[1:6]]
        out_list.append(row_data)
    return out_list


def save_csv(item, path):
    """数据存储：把列表数据写入 CSV 文件"""
    with open(path, "w+", newline="", encoding="utf-8-sig") as f:  # 新建 utf-8 编码文件
        csv_write = csv.writer(f)                # 创建写入对象
        csv_write.writerow(["学校名称", "总分", "全国排名", "星级排名", "办学层次"])
        csv_write.writerows(item)                # 一次性写入多行


if __name__ == "__main__":
    url = "http://www.bspider.top/gaosan/"
    html = get_html(url)                         # 获取网页数据
    out_list = parser(html)                      # 解析网页，输出列表数据
    print("共解析出 %d 条高校排名数据" % len(out_list))
    save_csv(out_list, "school.csv")             # 数据存储
    print("已保存到 school.csv")
