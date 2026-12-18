---
title: "2015 年秋季学期数字逻辑电路期末试卷（A 卷）"
---

# 2015 年秋季学期数字逻辑电路期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/digital-circuits/2015-fall-final-answers) / [试题+答案](/cs/digital-circuits/2015-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2015-fall-final.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2015-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2015-fall-final.pdf)

</div>

## 一、填空题（每空 1 分，共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>十进制数 95.73 对应的 8421BCD 码为<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>逻辑函数式中的无关项是<span class="blank"></span>项和<span class="blank"></span>项的统称。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>触发器按触发方式可分为<span class="blank"></span>触发器、<span class="blank"></span>触发器和<span class="blank"></span>触发器；其中<span class="blank"></span>触发器抗干扰能力最强。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>函数 <span class="tex-math">F=AB+BC+AC</span> 和 <span class="tex-math">G=\overline{A}\,\overline{B}+\overline{B}\,\overline{C}+\overline{A}\,\overline{C}</span> 之间的逻辑关系是<span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>单稳态触发器的主要用途是<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 是逻辑变量，则 <span class="tex-math">A\oplus 1=</span><span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>256K<span class="tex-math">\times</span>16 位的 RAM 芯片，其地址线是<span class="blank"></span>条，数据线是<span class="blank"></span>条。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>石英晶体多谐振荡器的输出脉冲频率取决于<span class="blank"></span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>三态门能够输出的三种状态是<span class="blank"></span>、<span class="blank"></span>和<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、简答题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）将十进制数 465.375 转换为二进制数和十六进制数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分）用公式化简法将函数 <span class="tex-math">F=((XY)'((X\oplus Y)Z)')'</span> 化简为最简与或式。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（6 分）试用卡诺图法将下列函数化简为最简与或式： <span class="tex-math tex-display">F=A'D'+AB'C'+B'C'D+A'B'D,\qquad \text{约束条件：}AB+AC=0</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）什么是组合逻辑电路中的竞争—冒险现象？有哪些方法可以消除竞争—冒险现象？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（6 分）CMOS 电路如下图所示，试分析其功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（6 分）如图所示的主从 JK 触发器电路中，已知 <span class="tex-math">CLK</span> 和 <span class="tex-math">A</span> 的电压波形如图所示，试画出 <span class="tex-math">Q</span> 端对应的电压波形。设触发器的初始状态为 <span class="tex-math">Q=0</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）用置数法将两片 74160（同步 10 进制计数器）接成 37 进制计数器。74160 的功能表如下表所示，74160 的框图如下图所示。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">CLK</span></th>
<th style="text-align: center;"><span class="tex-math">R_D'</span></th>
<th style="text-align: center;"><span class="tex-math">LD'</span></th>
<th style="text-align: center;"><span class="tex-math">EP</span></th>
<th style="text-align: center;"><span class="tex-math">ET</span></th>
<th style="text-align: left;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">置零</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">预置数</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: left;">保持（但 <span class="tex-math">C=0</span>）</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: left;">计数</td>
</tr>
</tbody>
</table>
<p>74160 功能表</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（6 分）如下图所示为用 555 定时器接成的电路，<span class="tex-math">v_{CO}</span> 为输入，<span class="tex-math">v_O</span> 为输出，试分析该电路功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、设计题（共 32 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（14 分）设 A、B、C 为保密锁的 3 个按键，当 A 键单独按下时，锁既不打开也不报警；只有当 A、B、C 或者 A、B 或者 A、C 分别同时按下时，锁才能被打开，当不符合上述组合状态时，将发出报警信息，请设计此保密锁的逻辑电路。</p>
<p>（1）求该逻辑电路的最简与或式；（2）用与非门实现该电路；（3）用 4 选 1 的数据选择器实现该电路。4 选 1 数据选择器的框图如下图所示，在 <span class="tex-math">S'=0</span> 时输出的逻辑函数式为：<span class="tex-math">Y=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（18 分）某计数器的输出波形如下图所示。（1）试确定该计数器的计数循环中有几个状态？（2）列出状态转换表、画出状态转换图。（3）若使用 D 触发器实现该计数器，写出驱动方程。（4）画出计数器电路图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
