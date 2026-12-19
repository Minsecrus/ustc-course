---
title: "2020 年春季学期编译原理 B 期末试卷（A 卷）参考解答"
---

# 2020 年春季学期编译原理 B 期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/cs/compilers/2020-spring-final) / **答案** / [试题+答案](/cs/compilers/2020-spring-final-with-answers) · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2020-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2020-spring-final/2020-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>a）（4 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2020-spring-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>b）（4 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2020-spring-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="exam-note">（注：原图中第三个（接受）状态的标号即为“0”）</span></p>
<p>c）<span class="tex-math">(0|1)^*00</span>（4 分）</p>
<p>d）（3 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2020-spring-final-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>a) <span class="tex-math tex-display">\begin{align*}
S&amp;\to LS\mid\varepsilon\\
L&amp;\to \mathbf{for}\ E\ S\ \mathbf{next}\\
E&amp;\to \mathbf{id} = \mathbf{num}\ \mathbf{to}\ \mathbf{num} \qquad\text{（4 分）}
\end{align*}</span></p>
<p>b) <span class="tex-math tex-display">\begin{gather*}
\mathrm{first}(S)=\{\mathbf{for},\varepsilon\},\quad \mathrm{follow}(S)=\{\mathbf{next},\$\}\\
\mathrm{first}(L)=\{\mathbf{for}\},\quad \mathrm{follow}(L)=\{\mathbf{for},\mathbf{next},\$\}\\
\mathrm{first}(E)=\{\mathbf{id}\},\quad \mathrm{follow}(E)=\{\mathbf{for},\mathbf{next}\}\qquad\text{（6 分）}
\end{gather*}</span></p>
<p>c)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;"><strong>for</strong></th>
<th style="text-align: center;"><strong>next</strong></th>
<th style="text-align: center;"><strong>id</strong></th>
<th style="text-align: center;"><span class="tex-math">=</span> <span class="tex-math">|</span> <strong>num</strong> <span class="tex-math">|</span> <strong>to</strong></th>
<th style="text-align: center;"><span class="tex-math">\$</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">S</span></td>
<td style="text-align: center;"><span class="tex-math">S\to LS</span></td>
<td style="text-align: center;"><span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">S\to\varepsilon</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">L</span></td>
<td style="text-align: center;"><span class="tex-math">L\to\mathbf{for}\ E\ S\ \mathbf{next}</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">E</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">E\to\mathbf{id}=\mathbf{num}\ \mathbf{to}\ \mathbf{num}</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>（5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>a) SLR 文法：<span class="tex-math">S\to L0</span>； <span class="tex-math">L\to L1\mid L0\mid\varepsilon</span>（5 分）</p>
<p>b) <span class="tex-math tex-display">\begin{align*}
&amp;L\to L1\mid\varepsilon\quad\{L.len=0;\}&amp;\\
&amp;L\to L_10\quad\{L.len=L_1.len+1\}&amp;\\
&amp;S\to L0\quad\{\text{if }(L.len\ge1)\ \text{print(“能被 4 整除”); else print(“不能被 4 整除”);}\}&amp;
\end{align*}</span> （5 分）</p>
<p>c) <span class="tex-math tex-display">\begin{align*}
&amp;L\to L1\mid\varepsilon\quad\{L.len=0;\}&amp;\\
&amp;L\to L_10\quad\{L.len=L_1.len+1\}&amp;\\
&amp;S\to L0\quad\{\text{if }(L.len\ge2)\ \text{print(“能被 8 整除”); else print(“不能被 8 整除”);}\}&amp;
\end{align*}</span> （5 分）</p>
<p>d) <span class="tex-math">S'\to S</span>； <span class="tex-math">S\to L0</span>； <span class="tex-math">L\to L1\mid L0\mid\varepsilon</span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">I_0</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_1</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_3</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S'\to\cdot S</span></td>
<td style="text-align: left;"><span class="tex-math">S'\to S\cdot</span></td>
<td style="text-align: left;"><span class="tex-math">S\to L0\cdot</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot L0</span></td>
<td style="text-align: left;"><span class="tex-math">I_2</span>:</td>
<td style="text-align: left;"><span class="tex-math">L\to L0\cdot</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">L\to\cdot L1</span></td>
<td style="text-align: left;"><span class="tex-math">S\to L\cdot 0</span></td>
<td style="text-align: left;"><span class="tex-math">I_4</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">L\to\cdot L0</span></td>
<td style="text-align: left;"><span class="tex-math">L\to L\cdot 1</span></td>
<td style="text-align: left;"><span class="tex-math">L\to L1\cdot</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">L\to\cdot</span></td>
<td style="text-align: left;"><span class="tex-math">L\to L\cdot 0</span></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;"><span class="tex-math">\$</span></th>
<th style="text-align: center;"><span class="tex-math">S</span></th>
<th style="text-align: center;"><span class="tex-math">L</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">r, <span class="tex-math">L\to\varepsilon</span></td>
<td style="text-align: center;">r, <span class="tex-math">L\to\varepsilon</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">acc</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;">s3</td>
<td style="text-align: center;">s4</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;">r, <span class="tex-math">L\to L0</span></td>
<td style="text-align: center;">r, <span class="tex-math">L\to L0</span></td>
<td style="text-align: center;">r, <span class="tex-math">S\to L0</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: center;">r, <span class="tex-math">L\to L1</span></td>
<td style="text-align: center;">r, <span class="tex-math">L\to L1</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>（5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>类型化语言是为每种运算的各运算对象和运算结果都定义了所允许的类型的语言。（2 分）</p>
<p>类型检查是检查程序中运算对象和运算结果是否符合类型系统定义，发现类型错误。（2 分）</p>
<p>优点是：编译时尽早发现错误；程序多模块可以相互独立的开发；更有效地安排空间和访问方式。（6 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>访问链记录了名字作用域覆盖到本函数/过程的函数/过程的活动记录在活动记录栈中的位置，以便访问它们的名字。（3 分）</p>
<p>C 语言只有全局变量和局部变量之分。在函数内只能访问本活动记录的名字和全局的名字，因此不需要访问链。（2 分）</p>
<p>控制链用于记录调用本函数/过程的上一级函数/过程的活动记录基地址，以便函数/过程返回时恢复基地址。（3 分）</p>
<p>C 语言支持函数间调用，因此需要控制链来恢复活动记录栈中的基地址。（2 分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>该编译器计算实参时，按照从右到左的顺序执行，导致第一个 printf 语句的后两个显示结果为 2，1，并且 i 的值改为了 2。在处理 ++ 运算时，先取值，后运算，而该运算延迟到了 printf 函数执行之后才进行。因此第一个 printf 语句的前两个 i++ 的取值均取为 2。在 printf 函数后，两次 ++ 执行，i 的值改为 4。因此第二个 printf 语句的结果为 4。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>寄存器描述记录了每个寄存器当中保存了哪些名字的值。（3 分）</p>
<p>名字的地址描述记录了每个名字的值可以在哪些位置找到。（3 分）</p>
<p>生成目标代码时，可以通过名字的地址描述找到适合取值的地址，通过寄存器描述来优化分配寄存器，来提高所生成代码的执行效率。（4 分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<div class="minipage">
<p>a)</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2020-spring-final-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>（5 分）</p>
</div>
<div class="minipage">
<p>b)</p>
<pre><code>    t1=4*i
    d=0
L1: if t1&gt;50 goto L2
    d=d+t1
    t1= t1+4
    goto L1
L2:</code></pre>
<p>（5 分）</p>
</div>
</dd>
</dl>
</div>
