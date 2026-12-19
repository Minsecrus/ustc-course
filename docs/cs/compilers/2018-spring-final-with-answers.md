---
title: "2018 年春季学期编译原理与技术期末试卷（A 卷）及参考解答"
---

# 2018 年春季学期编译原理与技术期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/compilers/2018-spring-final) / [答案](/cs/compilers/2018-spring-final-answers) / **试题+答案** · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2018-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2018-spring-final/2018-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>构造一个最简的 DFA，它接受所有能被 3 整除的二进制非负整数（包含空串）。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>画出最简 DFA 结构。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出对应的上下文无关文法。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>写出对应的正规式。（15 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>2、（5 分） <span class="tex-math tex-display">\begin{align*}
S&amp;\to 0S\mid 1A\mid \varepsilon\\
A&amp;\to 0B\mid 1S\\
B&amp;\to 0A\mid 1B
\end{align*}</span></p>
<p>3、（5 分） <span class="tex-math tex-display">(0\mid 1\,(01^*0)^*\,1)^*</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>计算下列文法各非终结符的开始符号集合和后继符号集合，并构造 LL(1) 分析表。（15 分） <span class="tex-math tex-display">\begin{align*}
S&amp;\to aBS\mid bAS\mid \varepsilon\\
A&amp;\to bAA\mid a\\
B&amp;\to aBB\mid b
\end{align*}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
\mathrm{FIRST}(S)=\{a,b,\varepsilon\},\quad \mathrm{FIRST}(A)=\{a,b\},\quad \mathrm{FIRST}(B)=\{a,b\}\\
\mathrm{FOLLOW}(S)=\{\$\},\quad \mathrm{FOLLOW}(A)=\{a,b,\$\},\quad \mathrm{FOLLOW}(B)=\{a,b,\$\}
\end{gather*}</span> （每个 1 分）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;"><span class="tex-math">a</span></th>
<th style="text-align: center;"><span class="tex-math">b</span></th>
<th style="text-align: center;"><span class="tex-math">\$</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">S</span></td>
<td style="text-align: center;"><span class="tex-math">S\to aBS</span></td>
<td style="text-align: center;"><span class="tex-math">S\to bAS</span></td>
<td style="text-align: center;"><span class="tex-math">S\to\varepsilon</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">A</span></td>
<td style="text-align: center;"><span class="tex-math">A\to a</span></td>
<td style="text-align: center;"><span class="tex-math">A\to bAA</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">B</span></td>
<td style="text-align: center;"><span class="tex-math">B\to aBB</span></td>
<td style="text-align: center;"><span class="tex-math">B\to b</span></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>（每空 1 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>由文法 <span class="tex-math">E\to E{=}E\mid E+E\mid (E)\mid \mathbf{num}\mid \mathbf{id}</span> 产生的表达式包括赋值表达式，即 <code>a=5</code> 的语义是将 5 赋给 <code>a</code>，而 <code>a=(b=5)</code> 把 5 赋给 <code>b</code>，然后再赋给 <code>a</code>。</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>写一个语法制导定义，利用属性“.val”完成值的运算和赋值，利用属性“.var”检查赋值表达式的左部是否为左值。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>修改该文法，使得赋值表达式的左部必然是左值。要求该文法是 SLR 的，且至多只引入两个新的非终结符。（15 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、（10 分）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">E\to\mathbf{num}</span></td>
<td style="text-align: left;"><code>E.val=num; E.var=FALSE;</code></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">E\to\mathbf{id}</span></td>
<td style="text-align: left;"><code>E.val=id.val; E.var=TRUE;</code></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">E\to(E_1)</span></td>
<td style="text-align: left;"><code>E.val=E1.val; E.var=E1.var;</code></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">E\to E_1+E_2</span></td>
<td style="text-align: left;"><code>E.val=E1.val+E2.val; E.var=FALSE;</code></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">E\to E_1=E_2</span></td>
<td style="text-align: left;"><code>if (E1.var) E.val=E2.val; E1.val=E2.val; E.var=FALSE; else</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"><code>print("error");</code></td>
</tr>
</tbody>
</table>
<p>2、（5 分） <span class="tex-math tex-display">\begin{align*}
E&amp;\to V{=}E\mid T+E\mid T\\
T&amp;\to (E)\mid \mathbf{num}\mid V\\
V&amp;\to \mathbf{id}
\end{align*}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>关于活动记录（按高地址在下的格式，<code>long</code> 为 8 个字节）</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>分别画出 C 语言和 Pascal 语言的活动记录结构。解释两者差异的原因。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>若某 C 语言函数中有程序段 <code>{long i=4; long a[0][4]; long j=8;}</code>，且通过了编译。请画出该函数被调用时，这三个局部数据的内存分配情况（假设为它们分配地址前，栈顶地址为 <code>***100</code>）。并回答：<code>sizeof(a)</code> 的值是多少？<code>a[0][0]</code> 的值是多少？并解释理由。（15 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、（8 分）</p>
<div class="minipage">
<p>C 语言活动记录结构</p>
<table>
<thead>
<tr>
<th style="text-align: left;">临时数据</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">局部数据</td>
</tr>
<tr>
<td style="text-align: left;">机器状态</td>
</tr>
<tr>
<td style="text-align: left;">控制链</td>
</tr>
<tr>
<td style="text-align: left;">返回值</td>
</tr>
<tr>
<td style="text-align: left;">参数</td>
</tr>
</tbody>
</table>
</div>
<div class="minipage">
<p>Pascal 语言活动记录结构</p>
<table>
<thead>
<tr>
<th style="text-align: left;">临时数据</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">局部数据</td>
</tr>
<tr>
<td style="text-align: left;">机器状态</td>
</tr>
<tr>
<td style="text-align: left;">访问链</td>
</tr>
<tr>
<td style="text-align: left;">控制链</td>
</tr>
<tr>
<td style="text-align: left;">返回值</td>
</tr>
<tr>
<td style="text-align: left;">参数</td>
</tr>
</tbody>
</table>
</div>
<p>C 语言没有访问链，因为 C 语言的函数声明不能嵌套，运行时只能访问全局变量（静态数据区）和局部变量（栈顶活动记录），因此无须使用访问链。</p>
<p>2、（7 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><code>sizeof(a)=0</code>。因为 <code>sizeof</code> 的定义是元素个数乘上元素类型长度。</p>
<p><code>a[0][0]=4</code>。因为 <code>a</code> 指向 <code>***0F8</code>，但未实际分配存储单元。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>为 C 语句 <code>x=(a-b)+(a-c)</code> 产生代码（汇编语言），假定所有变量都是静态的，有 R0、R1 两个寄存器可用于保存中间计算结果。</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>写出三地址中间代码（不做优化）。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>写出代价最小的目标代码，并计算总代价。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>对应（2）中产生的每一条目标代码，给出该代码执行后的<strong>每个寄存器</strong>的寄存器描述，以及该代码执行后<strong>发生了变化</strong>的名字地址描述。（20 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1、（4 分）</p>
<pre><code>t1=a-b
t2=a-c
t3=t1+t2
x=t3</code></pre>
<p>2、（6 分）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><code>MOV a, R0</code></td>
<td style="text-align: left;">代价 2</td>
</tr>
<tr>
<td style="text-align: left;"><code>MOV R0, R1</code></td>
<td style="text-align: left;">代价 1</td>
</tr>
<tr>
<td style="text-align: left;"><code>SUB b, R0</code></td>
<td style="text-align: left;">代价 2</td>
</tr>
<tr>
<td style="text-align: left;"><code>SUB c, R1</code></td>
<td style="text-align: left;">代价 2</td>
</tr>
<tr>
<td style="text-align: left;"><code>ADD R0, R1</code></td>
<td style="text-align: left;">代价 1</td>
</tr>
<tr>
<td style="text-align: left;"><code>MOV x, R1</code></td>
<td style="text-align: left;">代价 2</td>
</tr>
</tbody>
</table>
<p>总代价 10</p>
<p>3、（10 分）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: left;">寄存器描述</th>
<th style="text-align: left;">名字地址描述</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><code>MOV a, R0</code></td>
<td style="text-align: left;">R0 中含 a，R1 未用</td>
<td style="text-align: left;">a 在 a 和 R0 中</td>
</tr>
<tr>
<td style="text-align: left;"><code>MOV R0, R1</code></td>
<td style="text-align: left;">R0,R1 中含 a</td>
<td style="text-align: left;">a 在 a,R0,R1 中</td>
</tr>
<tr>
<td style="text-align: left;"><code>SUB b, R0</code></td>
<td style="text-align: left;">R0 中含 t1，R1 中含 a</td>
<td style="text-align: left;">a 在 a,R1 中，t1 在 R0 中</td>
</tr>
<tr>
<td style="text-align: left;"><code>SUB c, R1</code></td>
<td style="text-align: left;">R0 中含 t1，R1 中含 t2</td>
<td style="text-align: left;">a 在 a 中，t2 在 R1 中</td>
</tr>
<tr>
<td style="text-align: left;"><code>ADD R0, R1</code></td>
<td style="text-align: left;">R0 中含 t1，R1 中含 t3</td>
<td style="text-align: left;">t3 在 R1 中</td>
</tr>
<tr>
<td style="text-align: left;"><code>MOV x, R1</code></td>
<td style="text-align: left;">R0 中含 t1，R1 中含 t3</td>
<td style="text-align: left;">x 在 x 和 R1 中</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>考虑如下程序流图，进行如下针对“循环”的分析：</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>设计一个数据流问题来计算每个节点的支配节点集合，包括相应的迁移函数、合流方程、边界条件、各节点的初始化条件。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>根据定义直接写出程序块 B1、B2、B3、B4、B5 的支配节点集合。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>列出流图中的所有回边，并写出对应的自然循环。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>流图中给出了部分程序代码，优化它们（k2 在 B3、B5 块均有引用，其它变量没有其它使用）。（20 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1、（5 分）</p>
<p>迁移函数：<span class="tex-math">\mathrm{OUT}[B]=\mathrm{IN}[B]\cup B</span></p>
<p>合流方程：<span class="tex-math">\mathrm{IN}[B]=\bigcap_{\text{对 }B\text{ 的所有前驱 }P}\mathrm{OUT}[P]</span></p>
<p>边界条件：<span class="tex-math">\mathrm{OUT}[\mathit{ENTRY}]=\emptyset</span></p>
<p>各节点的初始化条件：<span class="tex-math">\mathrm{OUT}[B]=U</span></p>
<p>2、（5 分）</p>
<p>B1 的支配节点集合为 {B1}</p>
<p>B2 的支配节点集合为 {B1、B2}</p>
<p>B3 的支配节点集合为 {B1、B2、B3}</p>
<p>B4 的支配节点集合为 {B1、B2、B3、B4}</p>
<p>B5 的支配节点集合为 {B1、B5}</p>
<p>3、（4 分）</p>
<p>回边 B4<span class="tex-math">\to</span>B3，对应的循环为 {B3,B4}</p>
<p>回边 B5<span class="tex-math">\to</span>B1，对应的循环为 {B1,B2,B3,B4,B5}</p>
<p>4、（6 分）</p>
<pre><code>B2: k2=4
B3: k2=k2+2
B4: if k2&lt;24 goto B3</code></pre>
</dd>
</dl>
</div>
