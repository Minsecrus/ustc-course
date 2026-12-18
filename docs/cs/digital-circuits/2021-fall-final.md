---
title: "2021 年秋季学期数字逻辑电路期末试卷（A 卷）"
---

# 2021 年秋季学期数字逻辑电路期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/digital-circuits/2021-fall-final-answers) / [试题+答案](/cs/digital-circuits/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-final.pdf)

</div>

## 一、逻辑函数化简与变换（本题 12 分）

<div class="exam-body" v-pre>
<p>已知四变量函数 <span class="tex-math">Y_1</span> 和 <span class="tex-math">Y_2</span>： <span class="tex-math tex-display">\begin{align*}
Y_1(A,B,C,D) &amp;= \sum m(2,3,4,6,8,10,12,14)\text{；}\\
Y_2(A,B,C,D) &amp;= \sum m(0,1,2,5,7,8,12,14)+d(3,9,10)
\end{align*}</span> （1）求 <span class="tex-math">Y_1</span> 的最简“与或非”式；（2）求 <span class="tex-math">Y_2</span> 的最简“与或”式；</p>
<p>（3）求复合函数 <span class="tex-math">Y_1\oplus Y_2</span> 最小项之和的形式。</p>
</div>

## 二、组合电路分析与设计（每题 10 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分析图 1 所示的组合逻辑电路。（1）写出输出逻辑函数式；（2）画出波形图，说明电路功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设计一组合电路，该电路有三个输入端 <span class="tex-math">A,B,C</span> 和一个输出端 <span class="tex-math">Z</span>。当 <span class="tex-math">A\oplus B=(BC)'</span> 时，<span class="tex-math">Z=1</span>。（1）列出真值表；（2）用 4 选 1 的数据选择器实现该电路，4 选 1 数据选择器的功能表和框图见表 1 和图 2。（注：要求 <span class="tex-math">A_1A_0=AB</span>）</p>
<div class="center">
<div class="minipage">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">S'</span></th>
<th style="text-align: center;"><span class="tex-math">A_1</span></th>
<th style="text-align: center;"><span class="tex-math">A_0</span></th>
<th style="text-align: center;"><span class="tex-math">Y</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">D_0</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">D_1</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">D_2</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">D_3</span></td>
</tr>
</tbody>
</table>
<p>表 1数据选择器功能表</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 2</p>
</div>
</div>
</dd>
</dl>
</div>

## 三、时序电路分析与设计（每题 14 分，共 28 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>时序逻辑电路如图 3 所示，写出电路的驱动方程、状态方程和输出方程，列出状态转换表，画出状态转换图，检查电路能否自启动。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 3</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用下降沿触发的 <span class="tex-math">D</span> 触发器和逻辑门设计一个同步时序逻辑电路，该电路的状态转换图如图 4 所示。（1）列出状态转换表；（2）求电路的状态方程、输出方程和驱动方程；（3）画出逻辑图。（注：状态变量用 <span class="tex-math">Q_1Q_0</span> 表示）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>图 4</p>
</div>
</dd>
</dl>
</div>

## 四、简答题（每题 8 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>将同步十六进制计数器 74163 接成 2421 码十进制计数器，标出进位输出端。2421 码的编码规则如表 2，74163 的功能表如表 3，74163 的框图如图 5 所示。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">十进制数</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">9</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">2421 码</td>
<td style="text-align: center;">0000</td>
<td style="text-align: center;">0001</td>
<td style="text-align: center;">0010</td>
<td style="text-align: center;">0011</td>
<td style="text-align: center;">0100</td>
<td style="text-align: center;">1011</td>
<td style="text-align: center;">1100</td>
<td style="text-align: center;">1101</td>
<td style="text-align: center;">1110</td>
<td style="text-align: center;">1111</td>
</tr>
</tbody>
</table>
<p>表 2 码的编码表</p>
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">CLK</span></th>
<th style="text-align: center;"><span class="tex-math">R_D'</span></th>
<th style="text-align: center;"><span class="tex-math">LD'</span></th>
<th style="text-align: center;"><span class="tex-math">EP</span></th>
<th style="text-align: center;"><span class="tex-math">ET</span></th>
<th style="text-align: center;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">置零</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">预置数</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">保持</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">保持（但 <span class="tex-math">C=0</span>）</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">计数</td>
</tr>
</tbody>
</table>
<p>表 3 功能表</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p>图 5</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>图 6 中门电路均为 CMOS 逻辑门，求输出 <span class="tex-math">Y_1</span> 和 <span class="tex-math">Y_2</span> 的逻辑函数式。</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p>图 6（a）</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p>图 6（b）</p>
</div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>电路如图 7(a) 所示。试对应图 7(b) 所示时钟信号 <span class="tex-math">CLK</span> 和输入 <span class="tex-math">A</span> 的波形，画出输出 <span class="tex-math">Q_1</span> 和 <span class="tex-math">Q_2</span> 的波形，设触发器的初始状态均为 0。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
<p>图 7（a）</p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
<p>图 7（b）</p>
</div>
</div>
</dd>
</dl>
</div>

## 五、综合题（本题 16 分）

<div class="exam-body" v-pre>
<p>图 8 是用 10 位的 D/A 转换器 AD7520、ROM、移位寄存器 74HC194A 和多谐振荡电路组成的波形发生器。表 4 是移位寄存器的功能表；表 5 是 ROM 的数据表。</p>
<p>（1）多谐振荡电路中，<span class="tex-math">G_1</span> 和 <span class="tex-math">G_2</span> 是 CMOS 反相器，输出电阻可忽略不计，阈值电压 <span class="tex-math">V_{TH}=0.5V_{DD}</span>。已知 <span class="tex-math">R_P=100\,\mathrm{k}\Omega</span>，<span class="tex-math">R_F=9.1\,\mathrm{k}\Omega</span>，<span class="tex-math">C=0.01\,\mu\mathrm{F}</span>。定性画出 <span class="tex-math">v_{I1},v_{O1},v_{O2}</span> 各点的电压波形（标出关键点）；计算电压 <span class="tex-math">v_{O2}</span> 的振荡频率。</p>
<p>（2）已知 74HC194A 的初态是 <span class="tex-math">Q_0Q_1Q_2Q_3=0000</span>，列出 74HC194A 的状态转换表。</p>
<p>（3）画出 <span class="tex-math">v_{O3}</span> 的波形，计算波形上各点电压的幅值，并求电压 <span class="tex-math">v_{O3}</span> 的周期。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
<p>图 8</p>
</div>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">R_D'</span></th>
<th style="text-align: center;"><span class="tex-math">S_1</span></th>
<th style="text-align: center;"><span class="tex-math">S_0</span></th>
<th style="text-align: center;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">X</td>
<td style="text-align: center;">X</td>
<td style="text-align: center;">置零</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">保持</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">右移</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">左移</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">并行输入</td>
</tr>
</tbody>
</table>
<p>表 4移位寄存器 74HC194A 功能表</p>
<table>
<thead>
<tr>
<th colspan="4" style="text-align: center;">地址</th>
<th colspan="4" style="text-align: center;">数据</th>
<th colspan="4" style="text-align: center;">地址</th>
<th colspan="4" style="text-align: center;">数据</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">A_3</span></td>
<td style="text-align: center;"><span class="tex-math">A_2</span></td>
<td style="text-align: center;"><span class="tex-math">A_1</span></td>
<td style="text-align: center;"><span class="tex-math">A_0</span></td>
<td style="text-align: center;"><span class="tex-math">D_3</span></td>
<td style="text-align: center;"><span class="tex-math">D_2</span></td>
<td style="text-align: center;"><span class="tex-math">D_1</span></td>
<td style="text-align: center;"><span class="tex-math">D_0</span></td>
<td style="text-align: center;"><span class="tex-math">A_3</span></td>
<td style="text-align: center;"><span class="tex-math">A_2</span></td>
<td style="text-align: center;"><span class="tex-math">A_1</span></td>
<td style="text-align: center;"><span class="tex-math">A_0</span></td>
<td style="text-align: center;"><span class="tex-math">D_3</span></td>
<td style="text-align: center;"><span class="tex-math">D_2</span></td>
<td style="text-align: center;"><span class="tex-math">D_1</span></td>
<td style="text-align: center;"><span class="tex-math">D_0</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
<p>表 5ROM 数据表</p>
</div>
</div>
