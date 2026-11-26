# 实验（网页解析）：中国大学排名爬取 & 百度新闻爬取

《大数据采集与处理》第 4 章网页解析课内实验，对应教材 4.2 节（P73）和 4.3 节（P77）。

| 案例 | 目标网址 | 源文件 | 输出 |
| --- | --- | --- | --- |
| 案例1 中国大学排名 | http://www.bspider.top/gaosan/ | `case1_school_rank.py` | `school.csv`（820 条） |
| 案例2 百度新闻热点要闻 | http://www.bspider.top/baidunews/ | `case2_baidu_news.py` | `baidu_news.csv`（10 条） |

## 目录结构

```
spider_lab3/
├── case1_school_rank.py    # 案例1：request 取网页 + BeautifulSoup 解析表格 + 写 CSV
├── case2_baidu_news.py     # 案例2：解析百度新闻首页热点要闻（标题 + 链接）
├── school.csv              # 案例1 运行结果（学校名称、总分、全国排名、星级排名、办学层次）
├── baidu_news.csv          # 案例2 运行结果（新闻标题、新闻链接）
├── requirements.txt
└── .gitignore
```

## 运行环境

- Python 3.14
- requests、beautifulsoup4、lxml

```bash
pip install -r requirements.txt
python case1_school_rank.py    # 生成 school.csv
python case2_baidu_news.py     # 生成 baidu_news.csv
```

## 实现要点

两个案例都按 **网页数据获取 → 网页解析 → 数据存储** 三步编写，并封装成可复用函数：

1. `get_html(url, time=10)`：`requests.get()` 发送 GET 请求，`r.encoding = r.apparent_encoding` 解决中文乱码，`raise_for_status()` 判断状态码，`try…except` 捕获网络异常。
2. `parser(html)`：
   - 案例1 用 `soup.select("table > tbody > tr")` 取出所有数据行，再在行内二次查找 `td`，按顺序取学校名称、总分、全国排名、星级排名、办学层次；用 `td[0].text.isdigit()` 跳过表头行。
   - 案例2 用 `div.hotnews li a` 与相邻兄弟选择器 `div.hotnews + ul.focuslistnews li a` 定位热点要闻，取 `a` 的文本作标题、`href` 作链接，并过滤锚点链接、重复链接和“专题”等非新闻条目。
3. `save_csv(item, path)`：`csv.writer` 写入文件，`newline=""` 避免空行，`encoding="utf-8-sig"` 让 Excel 正常显示中文。

## 运行结果

- 案例1：页面 821 行（含表头），解析出 **820 条**高校排名写入 `school.csv`。
- 案例2：解析出 **10 条**热点要闻写入 `baidu_news.csv`。
