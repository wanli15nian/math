# 第2、5、6、7章课件构建

从 [课程总入口](../index.html) 使用课件。交付内容包含30课、16份分类练习卷、270题及独立老师指导。

## 生成

在仓库根目录执行：

```bash
python courseware/_build/build.py
```

只需 Python 3。内容在四个 `*_data.py` 文件；`common.py` 提供页面、题目和 SVG 辅助函数；`style.css`、`deck.js` 是共同界面。生成的每份 HTML 将内容、样式和代数判题库全部内嵌，不依赖服务器或 CDN。

`build.py` 也生成章节目录、教学指导、资料说明和总入口；为既有章节目录添加返回总入口链接，不改动既有课件。`manifest.json` 是自动生成的验证清单。生成器与输出一同保留，便于修订后重建。

## 验证

安装 Python 包 `playwright` 和 `sympy`，并准备 Chromium 后执行：

```bash
python courseware/_build/math_check.py
python courseware/_build/validate.py
```

浏览器检查覆盖所有46份新增翻页文档：标准答案、错误/空白输入、精确等价表达式、区间开闭、回车检查、修改重查、输入框方向键、翻页作答保留、离线状态与本地链接。逐页检查1366×768和390×844屏幕，并核对题干未被比较符号误解析为HTML。

当前机器的浏览器依赖如未在系统路径中，可使用已存在的本地依赖：

```bash
LD_LIBRARY_PATH=/tmp/math-browser-libs/usr/lib/x86_64-linux-gnu python courseware/_build/validate.py
```

这只是开发验证环境的设置；课件使用者无需安装这些工具。

## 来源与限制

各章 `sources.html` 记录教材代码、原件和转换版链接、考纲覆盖、补充内容及阅读限制。未逐页核验的原始DOC/PPT与图像课件不记为已通读。最终答案均独立核算，老师指导保留每道题的来源说明。

本地代数库沿用第4章的 Nerdamer 1.1.13，许可见 [THIRD-PARTY-LICENSE.txt](THIRD-PARTY-LICENSE.txt)。
