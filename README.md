# OI Public Library · 信息学竞赛资料库

按专题查阅算法讲义、历年论文和竞赛数据。第一次学算法，可以先做一道小题再读讲义。有了自己的程序，可以直接按题名找测试数据。

**[从第 1 道 C++17 练习开始](https://github.com/wanghuimin78/code/tree/main/problems/01-prefix)**　·　**[查 USACO 测试数据](USACO-INDEX.md)**　·　[按文件名搜索](https://github.com/wanghuimin78/OI-Public-Library/find/master)　·　[原项目](https://github.com/enkerewpo/OI-Public-Library)

## 从一个问题开始

| 我想弄懂 | 先写一题 | 再读一篇 | 读完后试一试 |
| --- | --- | --- | --- |
| 静态查询到动态维护 | [前缀和](https://github.com/wanghuimin78/code/tree/main/problems/01-prefix) → [树状数组](https://github.com/wanghuimin78/code/tree/main/problems/05-fenwick) | [统计的力量——线段树全接触](%E6%95%B0%E6%8D%AE%E7%BB%93%E6%9E%84%20DATA%20STRUCTURE/%E7%BB%9F%E8%AE%A1%E7%9A%84%E5%8A%9B%E9%87%8F%E2%80%94%E2%80%94%E7%BA%BF%E6%AE%B5%E6%A0%91%E5%85%A8%E6%8E%A5%E8%A7%A6%20-%20%E5%BC%A0%E6%98%86%E7%8E%AE.pdf) | 把区间求和改为区间最大值，思考前缀相减为什么失效 |
| 无权图到带权图 | [网格 BFS](https://github.com/wanghuimin78/code/tree/main/problems/03-grid) → [Dijkstra](https://github.com/wanghuimin78/code/tree/main/problems/07-relay) | [浅谈最短路径问题中的分层思想](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2008/Day1/8.%E5%90%95%E5%AD%90%E9%89%B7%E3%80%8A%E6%B5%85%E8%B0%88%E6%9C%80%E7%9F%AD%E5%BE%84%E8%B7%AF%E9%97%AE%E9%A2%98%E4%B8%AD%E7%9A%84%E5%88%86%E5%B1%82%E6%80%9D%E6%83%B3%E3%80%8B/%E6%B5%85%E8%B0%88%E6%9C%80%E7%9F%AD%E8%B7%AF%E5%BE%84%E9%97%AE%E9%A2%98%E4%B8%AD%E7%9A%84%E5%88%86%E5%B1%82%E6%80%9D%E6%83%B3.doc) | 如果能免费走一条边，怎样表示这次机会是否用过 |
| 背包与状态设计 | [登山装备](https://github.com/wanghuimin78/code/tree/main/problems/06-pack) | [背包九讲](%E5%8A%A8%E6%80%81%E8%A7%84%E5%88%92%20DYNAMIC%20PROGRAMMING/%E8%83%8C%E5%8C%85%E4%B9%9D%E8%AE%B2_v2%20-%20%E5%B4%94%E6%B7%BB%E7%BF%BC.pdf) | 将每种物品从限用一次改成不限次数，解释循环顺序 |
| 字符串匹配 | [重叠信号](https://github.com/wanghuimin78/code/tree/main/problems/08-signal) | [后缀数组——处理字符串的有力工具](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2009/%E7%BD%97%E7%A9%97%E9%AA%9E/%E5%90%8E%E7%BC%80%E6%95%B0%E7%BB%84%E2%80%94%E2%80%94%E5%A4%84%E7%90%86%E5%AD%97%E7%AC%A6%E4%B8%B2%E7%9A%84%E6%9C%89%E5%8A%9B%E5%B7%A5%E5%85%B7.pdf) | 固定一段长文本，比较查询一次和查询许多种模式的代价 |

## 专题书架

| 目录 | 可以从这里读起 |
| --- | --- |
| [动态规划](%E5%8A%A8%E6%80%81%E8%A7%84%E5%88%92%20DYNAMIC%20PROGRAMMING/) | [初探数位 DP](%E5%8A%A8%E6%80%81%E8%A7%84%E5%88%92%20DYNAMIC%20PROGRAMMING/%E5%88%9D%E6%8E%A2%E6%95%B0%E4%BD%8Ddp.pdf) · [树形 DP 选讲](%E5%8A%A8%E6%80%81%E8%A7%84%E5%88%92%20DYNAMIC%20PROGRAMMING/%E6%A0%91%E5%BD%A2DP%E9%80%89%E8%AE%B2%20-%20%E9%A1%BE%E9%80%B8%E5%AE%8F.pdf) · [状态压缩](%E5%8A%A8%E6%80%81%E8%A7%84%E5%88%92%20DYNAMIC%20PROGRAMMING/%E5%8A%A8%E6%80%81%E8%A7%84%E5%88%92%E4%B9%8B%E7%8A%B6%E6%80%81%E5%8E%8B%E7%BC%A9%20-%20%E5%91%A8%E4%BC%9F.pdf) |
| [图论](%E5%9B%BE%E8%AE%BA%20GRAPH%20THEORY/) | [二分图](%E5%9B%BE%E8%AE%BA%20GRAPH%20THEORY/%E7%BB%8F%E5%85%B8%E7%AE%97%E6%B3%95%E4%B9%8B%E4%BA%8C%E5%88%86%E5%9B%BE%20-%20%E4%BD%95%E6%8C%AF%E8%B1%AA.pdf) · [网络流](%E5%9B%BE%E8%AE%BA%20GRAPH%20THEORY/%E7%BB%8F%E5%85%B8%E7%BD%91%E7%BB%9C%E6%B5%81%E6%95%99%E7%A8%8B.pdf) · [最小费用流](%E5%9B%BE%E8%AE%BA%20GRAPH%20THEORY/%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%B5%81%E7%AE%97%E6%B3%95%20-%20%E5%BC%A0%E6%98%86%E7%8E%AE.pdf) |
| [数据结构](%E6%95%B0%E6%8D%AE%E7%BB%93%E6%9E%84%20DATA%20STRUCTURE/) | [莫队算法](%E6%95%B0%E6%8D%AE%E7%BB%93%E6%9E%84%20DATA%20STRUCTURE/%E8%8E%AB%E9%98%9F%E7%AE%97%E6%B3%95%E8%AF%A6%E8%A7%A3%20-%20anudeep2011.pdf) · [可持久化数据结构](%E6%95%B0%E6%8D%AE%E7%BB%93%E6%9E%84%20DATA%20STRUCTURE/%E5%8F%AF%E6%8C%81%E4%B9%85%E5%8C%96%E6%95%B0%E6%8D%AE%E7%BB%93%E6%9E%84%E7%A0%94%E7%A9%B6%20-%20%E9%99%88%E7%AB%8B%E6%9D%B0.pdf) · [后缀自动机](%E6%95%B0%E6%8D%AE%E7%BB%93%E6%9E%84%20DATA%20STRUCTURE/%E5%90%8E%E7%BC%80%E8%87%AA%E5%8A%A8%E6%9C%BA%20-%20%E9%99%88%E7%AB%8B%E6%9D%B0.pdf) |
| [数学](%E6%95%B0%E5%AD%A6%20MATHEMATICS/) | [容斥原理](%E6%95%B0%E5%AD%A6%20MATHEMATICS/%E5%AE%B9%E6%96%A5%E5%8E%9F%E7%90%86%20-%20%E5%BC%A0%E5%9D%A4%E9%BE%99.pdf) · [快速傅里叶变换](%E6%95%B0%E5%AD%A6%20MATHEMATICS/%E5%BF%AB%E9%80%9F%E5%82%85%E9%87%8C%E5%8F%B6%E5%8F%98%E6%8D%A2%E5%AD%A6%E4%B9%A0%E6%80%BB%E7%BB%93%20-%20Voiphon.pdf) |
| [模板与复习](%E6%A8%A1%E6%9D%BF%20TEMPLATES/) | [NOIP 复习手册](%E6%A8%A1%E6%9D%BF%20TEMPLATES/NOIP2017%E6%A8%A1%E6%9D%BF%E5%A4%8D%E4%B9%A0%E6%89%8B%E5%86%8C%20-%20Kvar_ispw17.pdf) · [计算几何](%E6%A8%A1%E6%9D%BF%20TEMPLATES/%E8%AE%A1%E7%AE%97%E5%87%A0%E4%BD%95%E6%A8%A1%E6%9D%BF%20-%20%E5%90%89%E5%A6%82%E4%B8%80.md) |
| [英文资料](%E8%8B%B1%E6%96%87%E8%B5%84%E6%96%99%20ENGLISH%20MATERIALS/) | [DAG 最长路](%E8%8B%B1%E6%96%87%E8%B5%84%E6%96%99%20ENGLISH%20MATERIALS/Longest%20Path%20on%20DAG.pdf) · [最长公共子序列](%E8%8B%B1%E6%96%87%E8%B5%84%E6%96%99%20ENGLISH%20MATERIALS/Longest%20common%20subsequence.pdf) |
| [其他专题](%E5%85%B6%E4%BB%96%20OTHERS/) | [CDQ 分治](%E5%85%B6%E4%BB%96%20OTHERS/CDQ%E5%88%86%E6%B2%BB%E5%85%A5%E9%97%A8%E7%BB%8F%E5%85%B8.pdf) · [博弈论](%E5%85%B6%E4%BB%96%20OTHERS/%E5%8D%9A%E5%BC%88%E8%AE%BA%E7%9B%B8%E5%85%B3%20-%20%E6%9D%8E%E6%99%93%E6%BD%87.pdf) |

## 测试数据与赛后复盘

**[USACO 训练数据索引](USACO-INDEX.md)** 覆盖 93 个题目目录，按文件名识别出 914 对输入与答案。8 个目录存在缺配，索引中已标明具体文件名。这个统计不代表所有答案都已通过验证。

- **我有程序，想跑数据。** 打开索引，按题名选择目录。用 [sample-lab](https://github.com/wanghuimin78/sample-lab#readme) 的 `--usaco` 模式直接读取旧文件名。
- **我在出题，想核查数据。** 用 [dupe-audit](https://github.com/wanghuimin78/dupe-audit#readme) 的 `--inputs-only` 检查自己整理的 `.in` 文件。保留能揭示不同错误的测试点。
- **我想找历史比赛。** [USACO 月赛资料（2001–2007）](USACO/%E3%80%90%E7%94%B1%20BirDOR%20%E6%95%B4%E7%90%86%E3%80%91USACO%202001-2007%20%E6%9C%88%E8%B5%9B%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE%2B%E9%A2%98%E7%9B%AE%2B%E9%A2%98%E8%A7%A3/) · [2021 大学生算法设计超级联赛](%E6%AF%94%E8%B5%9B%20CONTEST/2021%E2%80%9CMINIEYE%E6%9D%AF%E2%80%9D%E4%B8%AD%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E7%AE%97%E6%B3%95%E8%AE%BE%E8%AE%A1%E8%B6%85%E7%BA%A7%E8%81%94%E8%B5%9B/)。

## IOI 中国国家候选队论文

[1999](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/1999/) · [2000](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2000/) · [2001](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2001/) · [2002](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2002/) · [2003](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2003/) · [2004](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2004/) · [2005](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2005/) · [2006](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2006/) · [2007](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2007/) · [2008](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2008/) · [2009](IOI%E4%B8%AD%E5%9B%BD%E5%9B%BD%E5%AE%B6%E5%80%99%E9%80%89%E9%98%9F%E8%AE%BA%E6%96%87/2009/)

早期目录里有些文件只写了作者姓名。知道年份时直接点上方年份，再找作者。文件名搜索不会检索正文。遇到无法预览的文件，可以单独下载，无需克隆整个资料库。

## 一起整理资料

欢迎通过 Pull Request 修正分类、补全作者信息，或写一篇能帮助后来者入门的导读。推荐材料时，写清楚**适合谁读、需要哪些基础、读完能解决什么问题**。

- 遇到错误数据，请附题名、文件名和最小反例。补充历史数据时请注明可靠出处，避免直接把某个程序的输出当作标准答案。
- 请尊重作者与赛事规则，仅分享有权公开的内容。授权不明确时，请提供原作者或出版方公开的页面链接。
- 本仓库基于 [enkerewpo/OI-Public-Library](https://github.com/enkerewpo/OI-Public-Library) 整理。原有资料归各自作者所有，新增导航和索引用于学习检索。
