---
title: "2018 年春季学期编译原理与技术期末试卷（A 卷）"
---

# 2018 年春季学期编译原理与技术期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/cs/compilers/2018-spring-final-answers) / [试题+答案](/cs/compilers/2018-spring-final-with-answers) · [下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2018-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2018-spring-final/2018-spring-final.tex)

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
</dd>
<dt><span>二、</span></dt>
<dd>
<p>计算下列文法各非终结符的开始符号集合和后继符号集合，并构造 LL(1) 分析表。（15 分） <span class="tex-math tex-display">\begin{align*}
S&amp;\to aBS\mid bAS\mid \varepsilon\\
A&amp;\to bAA\mid a\\
B&amp;\to aBB\mid b
\end{align*}</span></p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
