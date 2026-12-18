---
title: "2021 年秋季学期数字逻辑电路期末试卷（A 卷）参考解答"
---

# 2021 年秋季学期数字逻辑电路期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2021-fall-final) / **答案** / [试题+答案](/cs/digital-circuits/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-final.pdf)

</div>

## 一、逻辑函数化简与变换（本题 12 分）

<div class="exam-body" v-pre>
<p>（1）（2）卡诺图如下（左为 <span class="tex-math">Y_1'</span>，右为 <span class="tex-math">Y_2</span>）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>（1）<span class="tex-math">Y_1'=A'B'C'+BD+AD</span>，故 <span class="tex-math tex-display">Y_1=(A'B'C'+BD+AD)'.</span></p>
<p>（2）<span class="tex-math">Y_2=A'B'+AD'+A'D</span>.</p>
<p>（3）<span class="tex-math">Y_1\oplus Y_2=\sum m(0,1,4,5,6,7)+d(3,9,10)</span>（<span class="tex-math">Y_1'</span> 与 <span class="tex-math">Y_2</span> 相同项）。</p>
</div>

## 二、组合电路分析与设计（每题 10 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（1） <span class="tex-math tex-display">\begin{align*}
Y &amp;= \big((A+B+C)\cdot(ABC)'\big)'\\
  &amp;= ABC+(A+B+C)'\\
  &amp;= ABC+A'B'C'.
\end{align*}</span></p>
<p>（2）波形图原卷仅草绘、未画完整（略）。电路功能：检验 <span class="tex-math">A</span>、<span class="tex-math">B</span>、<span class="tex-math">C</span> 输入是否一致，一致则 <span class="tex-math">Y=1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）真值表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">A</span></th>
<th style="text-align: center;"><span class="tex-math">B</span></th>
<th style="text-align: center;"><span class="tex-math">C</span></th>
<th style="text-align: center;"><span class="tex-math">Z</span></th>
<th style="text-align: center;"></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td rowspan="2" style="text-align: center;"><span class="tex-math">Z=0</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td rowspan="2" style="text-align: center;"><span class="tex-math">Z=C'</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td rowspan="2" style="text-align: center;"><span class="tex-math">Z=1</span></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td rowspan="2" style="text-align: center;"><span class="tex-math">Z=C</span></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
</tbody>
</table>
</div>
<p>（2）如图：<span class="tex-math">D_0=0</span>，<span class="tex-math">D_1=C'</span>，<span class="tex-math">D_2=1</span>，<span class="tex-math">D_3=C</span>，<span class="tex-math">S'=0</span>（接地），<span class="tex-math">A_1=A</span>，<span class="tex-math">A_0=B</span>，输出 <span class="tex-math">Y=Z</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、时序电路分析与设计（每题 14 分，共 28 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Q_0^*=D=Q_0'\\[2pt]
Q_1^*=T\oplus Q_1=(Q_0\cdot Q_2')\oplus Q_1\\[2pt]
Q_2^*=JQ_2'+K'Q_2=Q_0\cdot Q_1\cdot Q_2'+Q_0'Q_2
\end{cases}
\qquad C=Q_0\cdot Q_2</span></p>
<p>状态转换表（原卷表左侧以虚线箭头标出 <span class="tex-math">101\to000</span>、<span class="tex-math">111\to010</span>）与状态转换图（<span class="tex-math">Q_2Q_1Q_0/C</span>）：</p>
<div class="center">
<div class="minipage">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">Q_2</span></th>
<th style="text-align: center;"><span class="tex-math">Q_1</span></th>
<th style="text-align: center;"><span class="tex-math">Q_0</span></th>
<th style="text-align: center;"><span class="tex-math">C</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
</tbody>
</table>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</div>
<p>无效状态 110、111 均能进入有效循环，电路可自启动。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）状态转换表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">A</span></th>
<th style="text-align: center;"><span class="tex-math">Q_1Q_0</span></th>
<th style="text-align: center;"><span class="tex-math">Q_1^*Q_0^*</span></th>
<th style="text-align: center;"><span class="tex-math">Y</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">00</td>
<td style="text-align: center;">00</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">01</td>
<td style="text-align: center;">01</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">00</td>
<td style="text-align: center;">01</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">01</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">00</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">01</td>
<td style="text-align: center;">1</td>
</tr>
</tbody>
</table>
</div>
<p>（2）由 <span class="tex-math">Q_1^*Q_0^*/Y</span> 的卡诺图（原卷记为 <span class="tex-math">Q_1^*Q_0^*/C</span>）：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">A</span> / <span class="tex-math">Q_1Q_0</span></th>
<th style="text-align: center;">00</th>
<th style="text-align: center;">01</th>
<th style="text-align: center;">11</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">00/0</td>
<td style="text-align: center;">01/0</td>
<td style="text-align: center;">11/0</td>
<td style="text-align: center;">10/0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">01/0</td>
<td style="text-align: center;">10/0</td>
<td style="text-align: center;">01/1</td>
<td style="text-align: center;">00/1</td>
</tr>
</tbody>
</table>
</div>
<p><span class="tex-math tex-display">\begin{cases}
Q_1^*=D_1=A'Q_1+AQ_1'Q_0\\[2pt]
Q_0^*=D_0=A'Q_0+Q_1Q_0+AQ_1'Q_0'
\end{cases}
\qquad Y=AQ_1</span></p>
<p>（3）逻辑图（略）。原卷仅画出两个下降沿触发的 <span class="tex-math">D</span> 触发器框架（时钟端均接 <span class="tex-math">CLK</span>，第一个触发器输出的下标原卷涂改）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 四、简答题（每题 8 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如图：<span class="tex-math">EP</span>、<span class="tex-math">ET</span> 及 <span class="tex-math">D_0</span>、<span class="tex-math">D_1</span>、<span class="tex-math">D_3</span> 接 1，<span class="tex-math">D_2</span> 接 0，<span class="tex-math">R_D'</span> 接 1；<span class="tex-math">Q_3</span> 经非门后与 <span class="tex-math">Q_2</span> 一起接入与非门，其输出接 <span class="tex-math">LD'</span>（即 <span class="tex-math">LD'=(Q_3'Q_2)'</span>）；<span class="tex-math">C</span> 端为进位信号输出端。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（记图 6（a）中或非门输出为 <span class="tex-math">X</span>，三个 MOS 管自上而下为 <span class="tex-math">T_1</span>、<span class="tex-math">T_2</span>、<span class="tex-math">T_3</span>；图 6（b）中 TG 输出端为 <span class="tex-math">X</span>。）</p>
<p>（a）<span class="tex-math">T_1</span>、<span class="tex-math">T_2</span> 串联，<span class="tex-math">X=(A+B)'=A'B'</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A=0,B=0</span>：<span class="tex-math">X=1</span>；<span class="tex-math">T_3</span> 导通，<span class="tex-math">Y_1=0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A=0,B=1</span>：<span class="tex-math">X=0</span>；<span class="tex-math">T_1</span>、<span class="tex-math">T_2</span> 导通，<span class="tex-math">Y_1=1</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A=1,B=0</span>：<span class="tex-math">X=0</span>；<span class="tex-math">T_1</span>、<span class="tex-math">T_3</span> 截止，<span class="tex-math">Y_1</span> 高阻态；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">A=1,B=1</span>：<span class="tex-math">X=0</span>；<span class="tex-math">T_1</span>、<span class="tex-math">T_3</span> 截止，<span class="tex-math">Y_1</span> 高阻态。</p>
</dd>
</dl>
<p>故 <span class="tex-math">A=0</span> 时 <span class="tex-math">Y_1=B</span>；<span class="tex-math">A=1</span> 时 <span class="tex-math">Y_1</span> 为高阻态。</p>
<p>（b）<span class="tex-math">C=1</span> 时 TG 导通，<span class="tex-math">X=A</span>；<span class="tex-math">C=0</span> 时 TG 截止，<span class="tex-math">X=1</span>。故 <span class="tex-math">C=1</span> 时 <span class="tex-math">Y_2=A\oplus B</span>；<span class="tex-math">C=0</span> 时 <span class="tex-math">Y_2=1\oplus B=B'</span>。 <span class="tex-math tex-display">\Rightarrow\ Y_2=(A\oplus B)C+B'C'.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Q_1^*=AQ_1'+1'Q_1=AQ_1', &amp; R_D'=Q_2'\\[2pt]
Q_2^*=Q_1Q_2'+1'Q_2=Q_1Q_2', &amp; R_D'=A
\end{cases}</span> （<span class="tex-math">CLK</span> 下降沿触发。）波形如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 五、综合题（本题 16 分）

<div class="exam-body" v-pre>
<p>（1）<span class="tex-math">v_{I1}</span>、<span class="tex-math">v_{O1}</span>、<span class="tex-math">v_{O2}</span> 波形如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\begin{gather*}
    T_1 = T_2 = R_F C \ln 3 = 99.97\,\mu\mathrm{s} \approx 100\,\mu\mathrm{s}, \qquad T = T_1 + T_2 = 200\,\mu\mathrm{s} \\
    V_{\mathrm{TH}} = 0.5\,V_{\mathrm{DD}}, \qquad f = \frac{1}{T} = 5\,\mathrm{kHz}
\end{gather*}</span></p>
<p>（2）右移。 <span class="tex-math tex-display">
\begin{array}{cccc|cccc}
    \hline
    Q_0 &amp; Q_1 &amp; Q_2 &amp; Q_3 &amp; Q_0^* &amp; Q_1^* &amp; Q_2^* &amp; Q_3^* \\
    \hline
    0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
    1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 0 \\
    1 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 1 &amp; 1 &amp; 0 \\
    1 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 1 &amp; 1 \\
    0 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 1 \\
    0 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 1 \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    \hline
\end{array}</span></p>
<p>（3）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-final-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">T_{\text{总}} = 8T = 1.6\,\mathrm{ms}</span></p>
</div>
