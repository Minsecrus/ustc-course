---
pageClass: material-page
title: "基础数学修课指南（2020 年版导读）"
---

# 基础数学修课指南（2020 年版导读）

<div class="exam-links">

[全部资料](/materials/) · [下载 PDF（148 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-topics/pdf/math-study-guide-2020.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-topics/math-study-guide-2020.tex)

</div>

> **导读**　按原书页码查找数学分析、线性代数、本科课程及五个进阶方向的知识衔接与参考书。 据山顶洞投资研究中心《USTC 基础数学修课指南》第三版第一稿（2020 年 9 月 26 日）选编，补充自检例题。课程安排以当期培养方案为准。

<div class="exam-body" v-pre>
<p>原编者为山顶洞投资研究中心。本文据 2020 年 9 月 26 日《USTC 基础数学修课指南》第三版第一稿选编。页码均指原书印刷页码，封面与前言不计入。课程名称和书目反映当时的学习经验。实际的课程要求、开课学期和资源访问方式，请查阅所在年级的培养方案与当期开课信息。</p>
</div>

## 怎样用这份指南

<div class="exam-body" v-pre>
<p>原书按学习顺序、资料查找、本科基础课、本硕衔接专题展开。第一次读，可以从一个具体目标回查。例如想读懂 Hatcher 对曲面基本群的计算，先查第 86 页的代数拓扑，再回到第 16 页的拓扑学和第 22 页的近世代数。算基本群时需要商拓扑、道路同伦、自由群与群的表示，算整数同调时再补主理想整环上有限生成模的结构定理。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">原书页段</th>
<th style="text-align: left;">可以查到的内容</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">1–6</td>
<td style="text-align: left;">基础课顺序、资料检索、文献管理与排版工具</td>
</tr>
<tr>
<td style="text-align: left;">7–15</td>
<td style="text-align: left;">数学分析和线性代数的学习方法</td>
</tr>
<tr>
<td style="text-align: left;">16–45</td>
<td style="text-align: left;">本科课程的衔接、教材与练习建议</td>
</tr>
<tr>
<td style="text-align: left;">46–80</td>
<td style="text-align: left;">分析、调和分析、偏微分方程</td>
</tr>
<tr>
<td style="text-align: left;">81–105</td>
<td style="text-align: left;">黎曼几何、代数拓扑、复几何与相关专题</td>
</tr>
<tr>
<td style="text-align: left;">106–163</td>
<td style="text-align: left;">同调代数、交换代数、几何与数论、表示论</td>
</tr>
<tr>
<td style="text-align: left;">164–170</td>
<td style="text-align: left;">图论、代数图论、概率方法与算术组合</td>
</tr>
<tr>
<td style="text-align: left;">171 起</td>
<td style="text-align: left;">高等概率论、随机过程、鞅与极限理论</td>
</tr>
</tbody>
</table>
</div>
</div>

## 先学会辨认一个问题需要什么

### 数学分析（第 7–11 页）

<div class="exam-body" v-pre>
<p>原书以常庚哲、史济怀《数学分析教程》为主线，另列张筑生《数学分析新讲》。初学时可用一本书掌握定义与基本定理，遇到难点再比较另一本的例子和证明。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>单变量部分从数列极限开始，依次看函数极限、连续、微分和积分。写出定义时标出每个量可以依赖哪些参数。学习中值定理时，分别检查区间端点和内部所需的条件。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>多变量部分应能在一点算出微分，说明它作为线性映射的含义。隐函数与反函数定理给出局部结论。做约束极值时，先判断约束的微分是否满秩，再用乘子法。多重积分换元应能解释雅可比行列式及积分区域的变化。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>学函数项级数时，重点看极限与求和、积分、微分能否交换。比如 <span class="tex-math">f_n(x)=x^n</span> 在 <span class="tex-math">[0,1]</span> 上逐点收敛，极限在 <span class="tex-math">1</span> 处不连续。在 <span class="tex-math">[0,a]</span> 上，<span class="tex-math">0&lt;a&lt;1</span> 时有 <span class="tex-math">\sup |f_n|=a^n\to0</span>。这个例子可用来检查对“一致”的理解。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>学傅里叶级数时，把系数的计算、部分和的收敛方式和函数的光滑性分开记录。后面读热方程的分离变量法时可以再回看这一节。</p>
</dd>
</dl>
</div>

### 线性代数（第 12–15 页）

<div class="exam-body" v-pre>
<p>原书列出李尚志《线性代数》、柯斯特利金《代数学引论》第二卷、李炯生等《线性代数》等。解线性方程组要熟练，同时练习在具体矩阵和抽象映射之间来回转换。换基是检验这种转换是否清楚的好办法。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">对象</th>
<th style="text-align: left;">新矩阵</th>
<th style="text-align: left;">应关注的量</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">两个空间之间的线性映射</td>
<td style="text-align: left;"><span class="tex-math">Q^{-1}AP</span></td>
<td style="text-align: left;">秩、核与像的维数</td>
</tr>
<tr>
<td style="text-align: left;">同一空间的线性变换</td>
<td style="text-align: left;"><span class="tex-math">P^{-1}AP</span></td>
<td style="text-align: left;">特征多项式、最小多项式</td>
</tr>
<tr>
<td style="text-align: left;">实向量空间的对称双线性型</td>
<td style="text-align: left;"><span class="tex-math">P^{\mathsf T}AP</span></td>
<td style="text-align: left;">秩、正负惯性指数</td>
</tr>
</tbody>
</table>
</div>
<p>这里 <span class="tex-math">P,Q</span> 的列为新基在旧基下的坐标。复习 Jordan 标准形时，可以反过来用一串核的维数还原各块的大小。若 <span class="tex-math">d_k=\dim\ker(A-\lambda I)^k</span> 且 <span class="tex-math">d_0=0</span>，则 <span class="tex-math">d_k-d_{k-1}</span> 等于属于 <span class="tex-math">\lambda</span> 的大小至少为 <span class="tex-math">k</span> 的块数。算出一个例子后，试着只用每个块上幂零算子的作用证明这个公式。</p>
</div>

## 本科阶段的几条学习路线

<div class="exam-body" v-pre>
<p>以下按知识依赖重组原书第 16–45 页。各条路线可并行，箭头表示后文会用到的概念。</p>
</div>

### 拓扑学、微分流形与古典微分几何

<div class="exam-body" v-pre>
<p>拓扑学可从尤承业《基础拓扑学讲义》或 Munkres 的 <em>Topology</em> 入手。先用开集理解连续、紧致与连通，再看积空间和商空间。把正方形的两对对边分别粘合，检查粘合映射什么时候连续，能为后面的曲面与胞腔分解做准备。</p>
<p>微分流形把分析中的局部结论放到坐标图中。可参考 Tu 或 Lee 的流形教材，从坐标变换、切空间与微分开始，再学向量场、微分形式和积分。古典微分几何可看陈卿、彭家贵《微分几何》，通过曲线曲率和曲面第一、第二基本形式区分内蕴与外在信息。把同一平面卷成圆柱面，比较长度、面积和法向量如何变化。</p>
</div>

### 近世代数与代数学

<div class="exam-body" v-pre>
<p>群论用左乘、共轭等作用串起轨道、稳定子和 Sylow 定理。用小阶群分类练习时，先列可能的 Sylow 子群个数，找出正规子群，再问商群如何作用。环论要会辨认整环、主理想整环、唯一分解整环，熟悉多项式不可约性判别法。域论可以从一个具体多项式出发，逐步求出分裂域、扩张次数和自同构群。</p>
<p>原书列欧阳毅《代数学 II》、Rotman 的 <em>Advanced Modern Algebra</em> 和 Morandi 的域论教材。进阶时回头看线性变换。令 <span class="tex-math">t</span> 在向量空间 <span class="tex-math">V</span> 上按 <span class="tex-math">A</span> 作用，就把 <span class="tex-math">V</span> 变为 <span class="tex-math">k[t]</span> 模。有限生成挠模的分解给出标准形，也解释了为何多项式环会出现在这里。</p>
</div>

### 实分析、泛函分析与复分析

<div class="exam-body" v-pre>
<p>实分析先建立可测集、可测函数和积分的定义。把单调收敛定理、Fatou 引理和控制收敛定理的假设分别写清楚，给出少一项假设时失败的例子。再学 <span class="tex-math">L^p</span> 空间、微分定理和乘积测度。原书建议配合 Stein 与 Shakarchi、Folland 的实分析教材阅读。</p>
<p>泛函分析用线性代数和度量空间的语言研究无限维空间。逐项检查完备性、算子的有界性和紧性。可先在 <span class="tex-math">\ell^2</span> 中用单位向量说明闭单位球的非紧性，再学弱收敛和紧算子。原书列 Reed 与 Simon 第一卷及 Brezis 等教材。</p>
<p>复分析可以按 Cauchy 积分理论、Weierstrass 级数理论与 Riemann 几何观点三条线阅读。以史济怀、刘太顺《复变函数》为起点，接着看解析开拓、共形映射。一个贯穿的问题是如何从圆周上的函数值控制圆内各阶导数。</p>
</div>

### 常微分方程与古典偏微分方程

<div class="exam-body" v-pre>
<p>常微分方程可参照丁同仁、李承治《常微分方程教程》。解一个初值问题时，分别记录解的局部存在性、唯一性和最大存在区间。在线性系统中，用矩阵指数把特征值与相图联系起来。研究古典偏微分方程时，比较波动、热传导和 Laplace 方程，分别问需要哪些初值或边值，解对数据的依赖能否由能量或最大值原理控制。</p>
</div>

### 概率论、随机过程与组合数学

<div class="exam-body" v-pre>
<p>概率论先熟悉随机变量、分布、期望与独立性，再比较几乎处处收敛、依概率收敛与依分布收敛。特征函数把独立和的分布转成乘积，适合用来理解中心极限定理。进一步学习马尔可夫链时，在小状态空间里实际计算平稳分布和首达概率。原书列 Grimmett 与 Stirzaker、Durrett 的教材。</p>
<p>组合数学可从二项式恒等式、双计数和抽屉原理开始，再进入极值问题。给同一组关联对换两个计数顺序，往往比直接变形公式更容易看出组合意义。参考 Jukna 的极值组合教材和 Diestel 的图论教材。</p>
</div>

## 从一门基础课走向一个专题

<div class="exam-body" v-pre>
<p>原书进阶部分篇幅很长。下面选取各方向最常用的入口，保留章节位置，方便按问题补课。</p>
</div>

### 分析与微分方程（第 46–80 页）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>第 53 页起讨论欧氏空间或环面上的调和分析。要研究卷积和极大算子的估计，先检查自己是否熟悉 <span class="tex-math">L^p</span> 不等式、傅里叶变换和测度论中的覆盖方法。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 59 页起讨论现代偏微分方程。以 Evans 教材第 5、6 章为入口，先读弱导数、Sobolev 空间及椭圆方程。将 <span class="tex-math">-\Delta u=f</span> 乘以测试函数并分部积分，自然得到弱形式 <span class="tex-math">\int\nabla u\cdot\nabla v=\int fv</span>。这一步解释了泛函分析中的表示定理、弱收敛和紧性为何重要。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>几何测度论、多复变和偏微分方程专题各有独立书目。原书对半经典分析、微局部分析和微分动力系统有暂缺标记。</p>
</dd>
</dl>
</div>

### 几何与拓扑（第 81–105 页）

<div class="exam-body" v-pre>
<p>黎曼几何从流形上的度量开始，用局部坐标和张量学习联络、测地线与曲率。代数拓扑则从同伦出发，把空间映到群和链复形。可用同一个环面分别练习基本群和胞腔同调，再比较两种计算。原书从第 88 页起还介绍黎曼曲面、复几何、拓扑补充材料和 Floer 理论。</p>
</div>

### 代数与数论（第 106–163 页）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>同调代数从正合列、复形与函子开始。交换代数重点看素理想、局部化、整扩张和有限性条件。原书分别列 Rotman、Atiyah 与 Macdonald 的教材。学习代数几何时可随时回查这些概念。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>代数数论以域扩张与 Galois 理论为起点，再按需补交换代数和拓扑。解析数论用初等数论、复分析与傅里叶分析研究整数的分布。原书分别列冯克勤《代数数论》和 Apostol 的解析数论入门书。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>群表示论先把群作用写成可逆线性变换，读 Serre 的有限群表示教材时可以配合小群的特征标表。李代数部分从第 131 页开始，另有较长的深入介绍。</p>
</dd>
</dl>
</div>

### 组合与概率（第 164 页起）

<div class="exam-body" v-pre>
<p>图论可以先学匹配、连通性、平面图与染色，再按兴趣转向谱方法、概率方法或算术组合。概率论的进阶路线从实分析与基础概率论出发，进入条件期望、鞅和随机过程。研究随机积分前，先弄清过滤、适应性以及鞅收敛定理的条件。第 174 页列有 Karatzas 与 Shreve、Le Gall 等人的参考书。</p>
</div>

## 读书与做题的记录办法

<div class="exam-body" v-pre>
<p>原书第 2–6 页讨论文献、数学问答与排版工具。下面给出一个可直接使用的记录格式，作为本导读的整理补充。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写下书名、版本、章节与题号。记录引用定理时所用的确切假设，特别是空间的完备性、有限维性与紧性。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>先写一个算得出的例子，再写一个接近失败的例子。遇到困难时，把已证部分和卡住的一步单独列出，方便检索或提问。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用 LaTeX 留下完整证明。计算软件可用于检验具体矩阵、作图或发现猜想，最后标明哪些步骤已有证明。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一周后合上书重做一题。若卡在前置概念，回到本导读相应页段补读，再回到原题检验。</p>
</dd>
</dl>
</div>
