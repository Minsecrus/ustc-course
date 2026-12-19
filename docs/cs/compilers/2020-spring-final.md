---
title: "2020 年春季学期编译原理 B 期末试卷（A 卷）"
---

# 2020 年春季学期编译原理 B 期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/cs/compilers/2020-spring-final-answers) / [试题+答案](/cs/compilers/2020-spring-final-with-answers) · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2020-spring-final/2020-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在字母表 <span class="tex-math">\Sigma=\{0,1\}</span> 上，</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>手工构造识别语言“以 00 结尾的串”的 NFA，且非 DFA。</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>手工构造识别 a）中语言的最简 DFA。</p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>构造识别 a）中语言的正规式。</p>
</dd>
<dt><span>d)</span></dt>
<dd>
<p>手工构造识别语言：能被 3 整除的二进制数（不含空串）的最简 DFA。（15 分）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>根据以下递归下降的预测分析函数伪代码（其中，带引号的都表示终结符），</p>
<div class="minipage">
<pre><code>void S() {
    if (lookahead==&#39;for&#39;) {
        L(); S(); } }
void L() {
    if (lookahead==&#39;for&#39;) {
        match (&#39;for&#39;); E(); S();
        match(&#39;next&#39;); }
    else error();}</code></pre>
</div>
<div class="minipage">
<pre><code>void E() {
    if (lookahead==&#39;id&#39;) {
        match (&#39;id&#39;); match(&#39;=&#39;);
        match(&#39;num&#39;); match(&#39;to&#39;);
        match(&#39;num&#39;);}
    else error();}</code></pre>
</div>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>写出对应的文法。</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>写出所有非终结符的 first 集合与 follow 集合。</p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>构造该文法的 LL(1) 预测分析表。（15 分）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>为 <span class="tex-math">\{0,1\}</span> 构成的能被 2 整除的非空二进制串，</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>编写一个 LR 文法。（最好是 SLR 文法）</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>为该文法编写一个语法制导定义，判断该二进制串是否能够被 4 整除。</p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>为该文法编写一个语法制导定义，判断该二进制串是否能够被 8 整除。</p>
</dd>
<dt><span>d)</span></dt>
<dd>
<p>如果你编写的是 SLR 文法，请写出项目集，并构造 SLR 分析表；如果你编写的不是 SLR 文法，请找出其中的移进-规约和规约-规约冲突（如果有的话）。</p>
</dd>
</dl>
<p>提醒：0 是可以被 4 和 8 整除的。（20 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>简要说明什么是类型化语言？什么是类型检查？请列举类型化语言的优点（不少于 3 条）。（10 分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>访问链记录的是什么？用途是什么？C 语言为什么没有访问链？控制链记录的是什么？作用是什么？C 语言为什么需要控制链？（10 分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>程序片段 <code>int i=1; printf("%d, %d, %d, %d, ", i++, i++, i=2, i); printf("%d", i);</code> 在某编译环境下的执行结果为 <code>2, 2, 2, 1, 4</code>。请分析该编译器可能采取了什么策略，导致了这个结果？（10 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>在代码生成过程中，需要维护寄存器描述和名字的地址描述。请问，什么是寄存器描述？什么是名字的地址描述？它们是如何发挥作用的？（10 分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>有以下中间代码，该段代码之前已对 i 进行了赋值，之后仅变量 d 保持活跃。</p>
<div class="minipage">
<pre><code>    j=4
    k=50
    d=0
L1: t1=j*i
    if t1&gt;k goto L2
    t2=d+t1</code></pre>
</div>
<div class="minipage">
<pre><code>    d=t2
    t3=i+1
    i=t3
    goto L1
L2:</code></pre>
</div>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>划分程序块，并画出程序流图。</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>手工优化该代码。（10 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
