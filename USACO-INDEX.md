[资料库首页](README.md) · [原始目录](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/)

# USACO 训练数据索引

**93 个题目目录 · 914 对同编号文件**。其中 85 个目录的已识别文件全部配对，共 851 组。其余目录见表中标注，仍可单独使用已配对的文件。

用浏览器查找题名。历史目录可能有重复题号，请以题名为准。这里只检查文件名，不校验答案内容和数据范围，也不展开压缩包。部分题目还需要词典等附加文件。

## 选一题在本地自测

1. 打开题目目录，将该题的输入和答案保存到本地 `cases` 文件夹。请保留原文件名。
2. 下载 [sample-lab](https://github.com/wanghuimin78/sample-lab#readme)，进入该工具根目录，将 `cases` 放在这里，准备好你自己用标准输入输出编写的解法。
3. 在文件已配对时执行下面的命令。只运行可信的本地程序，不必运行目录中的旧脚本。

```bash
g++ -std=c++17 -O2 solution.cpp -o solution.exe
python -B sample_lab.py --usaco cases -- ./solution.exe
```

**TXT** 使用 `input1.txt` 与 `output1.txt`，**旧式** 使用 `gift1.in1` 与 `gift1.ou1` 这样的同前缀文件。遇到缺配时，改用单组命令，例如 `python -B sample_lab.py cases/input1.txt cases/output1.txt -- ./solution.exe`。

## 按原始目录查找

| 题目目录 | 格式 | 已配对 | 文件名检查 |
| --- | --- | ---: | --- |
| [1.1.2 Greedy Gift Givers](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.1.2%20Greedy%20Gift%20Givers/) | 旧式 | 9 | 已配对 |
| [1.1.3 Friday the Thirteenth](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.1.3%20Friday%20the%20Thirteenth/) | TXT | 8 | 已配对 |
| [1.1.4 Broken Necklace](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.1.4%20Broken%20Necklace/) | 旧式 | 8 | 已配对 |
| [1.2.1 Milking Cows](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.2.1%20Milking%20Cows/) | TXT | 8 | 缺 `output9.txt`、`output10.txt` |
| [1.2.2 Transformations](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.2.2%20Transformations/) | TXT | 7 | 缺 `input8.txt` |
| [1.2.3 Name That Number](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.2.3%20Name%20That%20Number/) | TXT | 15 | 已配对 |
| [1.2.4 Palindromic Squares](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.2.4%20Palindromic%20Squares/) | TXT | 8 | 缺 `output9.txt`、`output10.txt`、`output11.txt`、`output12.txt`、`output13.txt`、`output14.txt`、`output15.txt` |
| [1.2.5 Dual Palindromes](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.2.5%20Dual%20Palindromes/) | TXT | 8 | 缺 `output9.txt`、`output10.txt`、`output11.txt`、`output12.txt`、`output13.txt`、`output14.txt`、`output15.txt` |
| [1.3.1 Mixing Milk](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.3.1%20Mixing%20Milk/) | 旧式 | 8 | 已配对 |
| [1.3.2 Barn Repair](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.3.2%20Barn%20Repair/) | 旧式 | 10 | 已配对 |
| [1.3.3 Calf Flac](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.3.3%20Calf%20Flac/) | TXT | 8 | 缺 `output9.txt`、`output10.txt`、`output11.txt`、`output12.txt`、`output13.txt`、`output14.txt`、`output15.txt` |
| [1.3.4 Prime Cryptarithm](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.3.4%20Prime%20Cryptarithm/) | TXT | 7 | 已配对 |
| [1.4.1 Packing Rectangles](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.4.1%20Packing%20Rectangles/) | TXT | 21 | 已配对 |
| [1.4.2 The Clocks](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.4.2%20The%20Clocks/) | TXT | 9 | 已配对 |
| [1.4.3 Arithmetic Progressions](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.4.3%20Arithmetic%20Progressions/) | TXT | 9 | 已配对 |
| [1.4.4 Mother's Milk](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.4.4%20Mother%27s%20Milk/) | TXT | 10 | 已配对 |
| [1.5.1 Number Triangles](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.5.1%20Number%20Triangles/) | TXT | 9 | 缺 `output10.txt` |
| [1.5.2 Prime Palindromes](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.5.2%20Prime%20Palindromes/) | 旧式 | 9 | 已配对 |
| [1.5.3 Superprime Rib](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.5.3%20Superprime%20Rib/) | TXT | 5 | 已配对 |
| [1.5.4 Checker Challenge](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/1.5.4%20Checker%20Challenge/) | TXT | 8 | 已配对 |
| [2.1.1 The Castle](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.1.1%20The%20Castle/) | TXT | 8 | 已配对 |
| [2.1.2 Ordered Fractions](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.1.2%20Ordered%20Fractions/) | TXT | 11 | 已配对 |
| [2.1.3 Sorting a Three-Valued Sequence](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.1.3%20Sorting%20a%20Three-Valued%20Sequence/) | TXT | 8 | 已配对 |
| [2.1.4 Healthy Holsteins](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.1.4%20Healthy%20Holsteins/) | TXT | 10 | 已配对 |
| [2.1.5 Hamming Codes](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.1.5%20Hamming%20Codes/) | TXT | 11 | 已配对 |
| [2.2.1 Preface Numbering](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.1%20Preface%20Numbering/) | TXT | 8 | 已配对 |
| [2.2.2 Subset Sums](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.2%20Subset%20Sums/) | TXT | 7 | 已配对 |
| [2.2.3 Runaround Numbers](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.3%20Runaround%20Numbers/) | TXT | 7 | 缺 `output8.txt`、`output9.txt`、`output10.txt`、`output11.txt` |
| [2.2.3 Zero Sum](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.3%20Zero%20Sum/) | TXT | 7 | 已配对 |
| [2.2.4 Money Systems](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.4%20Money%20Systems/) | TXT | 13 | 已配对 |
| [2.2.4 Party Lamps](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.4%20Party%20Lamps/) | TXT | 8 | 缺 `output10.txt`、`output11.txt` |
| [2.2.5 Controlling Companies](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.2.5%20Controlling%20Companies/) | TXT | 9 | 已配对 |
| [2.3.1 Longest Prefix](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.3.1%20Longest%20Prefix/) | TXT | 6 | 已配对 |
| [2.3.2 Cow Pedigrees](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.3.2%20Cow%20Pedigrees/) | TXT | 12 | 已配对 |
| [2.4.1 The Tamworth Two](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.4.1%20The%20Tamworth%20Two/) | TXT | 9 | 已配对 |
| [2.4.2 Overfencing](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.4.2%20Overfencing/) | TXT | 10 | 已配对 |
| [2.4.3 Cow Tours](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.4.3%20Cow%20Tours/) | TXT | 9 | 已配对 |
| [2.4.4 Bessie Come Home](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.4.4%20Bessie%20Come%20Home/) | TXT | 9 | 已配对 |
| [2.4.5 Fractions to Decimals](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/2.4.5%20Fractions%20to%20Decimals/) | TXT | 9 | 已配对 |
| [3.1.1 Agri-Net](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.1.1%20Agri-Net/) | TXT | 10 | 已配对 |
| [3.1.2 Score Inflation](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.1.2%20Score%20Inflation/) | TXT | 12 | 已配对 |
| [3.1.3 Humble Numbers](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.1.3%20Humble%20Numbers/) | TXT | 12 | 已配对 |
| [3.1.4 Shaping Regions](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.1.4%20Shaping%20Regions/) | TXT | 11 | 已配对 |
| [3.1.5 Contact](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.1.5%20Contact/) | TXT | 7 | 已配对 |
| [3.1.6 Stamps](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.1.6%20Stamps/) | TXT | 13 | 已配对 |
| [3.2.1 Factorials](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.2.1%20Factorials/) | TXT | 10 | 已配对 |
| [3.2.2 Stringsobits](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.2.2%20Stringsobits/) | TXT | 13 | 已配对 |
| [3.2.3 Spinning Wheels](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.2.3%20Spinning%20Wheels/) | TXT | 8 | 已配对 |
| [3.2.4 Feed Ratios](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.2.4%20Feed%20Ratios/) | TXT | 6 | 已配对 |
| [3.2.5 Magic Squares](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.2.5%20Magic%20Squares/) | TXT | 8 | 已配对 |
| [3.2.6 Sweet Butter](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.2.6%20Sweet%20Butter/) | TXT | 10 | 已配对 |
| [3.3.1 Riding the Fences](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.3.1%20Riding%20the%20Fences/) | TXT | 8 | 已配对 |
| [3.3.2 Shopping Offers](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.3.2%20Shopping%20Offers/) | TXT | 12 | 已配对 |
| [3.3.3 Camelot](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.3.3%20Camelot/) | TXT | 19 | 已配对 |
| [3.3.4 Home on the Range](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.3.4%20Home%20on%20the%20Range/) | TXT | 7 | 已配对 |
| [3.3.5 A Game](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.3.5%20A%20Game/) | TXT | 16 | 已配对 |
| [3.4.1 Closed Fences](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.4.1%20Closed%20Fences/) | TXT | 11 | 已配对 |
| [3.4.2 American Heritage](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.4.2%20American%20Heritage/) | TXT | 9 | 已配对 |
| [3.4.3 Electric Fence](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.4.3%20Electric%20Fence/) | TXT | 12 | 已配对 |
| [3.4.4 Raucous Rockers](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/3.4.4%20Raucous%20Rockers/) | TXT | 12 | 已配对 |
| [4.1.1 Beef McNuggets](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.1.1%20Beef%20McNuggets/) | TXT | 7 | 已配对 |
| [4.1.2 Fence Rails](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.1.2%20Fence%20Rails/) | TXT | 12 | 已配对 |
| [4.1.3 Fence Loops](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.1.3%20Fence%20Loops/) | TXT | 9 | 已配对 |
| [4.1.4 Cryptcowgraphy](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.1.4%20Cryptcowgraphy/) | TXT | 10 | 已配对 |
| [4.2.1 Drainage Ditches](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.2.1%20Drainage%20Ditches/) | TXT | 12 | 已配对 |
| [4.2.2 The Perfect Stall](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.2.2%20The%20Perfect%20Stall/) | TXT | 9 | 已配对 |
| [4.2.3 Job Processing](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.2.3%20Job%20Processing/) | TXT | 12 | 已配对 |
| [4.2.4 Cowcycles](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.2.4%20Cowcycles/) | TXT | 8 | 已配对 |
| [4.3.1 Buy Low, Buy Lower](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.3.1%20Buy%20Low%2C%20Buy%20Lower/) | TXT | 10 | 已配对 |
| [4.3.2 The Primes](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.3.2%20The%20Primes/) | TXT | 10 | 已配对 |
| [4.3.3 Street Race](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.3.3%20Street%20Race/) | TXT | 11 | 已配对 |
| [4.3.4 Letter Game](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.3.4%20Letter%20Game/) | TXT | 12 | 已配对 |
| [4.4.1 Shuttle Puzzle](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.4.1%20Shuttle%20Puzzle/) | TXT | 10 | 已配对 |
| [4.4.2 Pollutant Control](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.4.2%20Pollutant%20Control/) | TXT | 12 | 已配对 |
| [4.4.3 Frame Up](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/4.4.3%20Frame%20Up/) | TXT | 9 | 已配对 |
| [5.1.1 Fencing the Cows](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.1.1%20Fencing%20the%20Cows/) | TXT | 8 | 已配对 |
| [5.1.2 Starry Night](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.1.2%20Starry%20Night/) | TXT | 5 | 已配对 |
| [5.1.3 Musical Themes](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.1.3%20Musical%20Themes/) | TXT | 15 | 已配对 |
| [5.2.1 Snail Trails](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.2.1%20Snail%20Trails/) | TXT | 12 | 已配对 |
| [5.2.2 Electric Fences](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.2.2%20Electric%20Fences/) | TXT | 12 | 已配对 |
| [5.2.3 Wisconsin Squares](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.2.3%20Wisconsin%20Squares/) | TXT | 1 | 已配对 |
| [5.3.1 Milk Measuring](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.3.1%20Milk%20Measuring/) | TXT | 10 | 已配对 |
| [5.3.2 Window Area](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.3.2%20Window%20Area/) | TXT | 11 | 已配对 |
| [5.3.3 Network of Schools](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.3.3%20Network%20of%20Schools/) | TXT | 11 | 已配对 |
| [5.3.4 Big Barn](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.3.4%20Big%20Barn/) | TXT | 15 | 已配对 |
| [5.4.1 All Latin Squares](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.4.1%20All%20Latin%20Squares/) | TXT | 6 | 已配对 |
| [5.4.2 Canada Tour](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.4.2%20Canada%20Tour/) | TXT | 11 | 已配对 |
| [5.4.3 Character Recognition](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.4.3%20Character%20Recognition/) | TXT | 9 | 已配对 |
| [5.4.4 Betsy's Tour](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.4.4%20Betsy%27s%20Tour/) | TXT | 7 | 已配对 |
| [5.4.5 Telecowmunication](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.4.5%20Telecowmunication/) | TXT | 11 | 已配对 |
| [5.5.1 Picture](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.5.1%20Picture/) | TXT | 10 | 已配对 |
| [5.5.2 Hidden Password](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.5.2%20Hidden%20Password/) | TXT | 14 | 已配对 |
| [5.5.3 Towfive](USACO/USACO%E5%85%A8%E9%83%A8%E6%B5%8B%E8%AF%95%E6%95%B0%E6%8D%AE/5.5.3%20Towfive/) | TXT | 12 | 已配对 |

由 [索引脚本](tools/usaco_index.py) 生成。恢复完整目录后，在仓库根目录运行 `python tools/usaco_index.py` 更新。
