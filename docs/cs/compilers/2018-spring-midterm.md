---
title: "2018 年春季学期编译原理期中试卷"
---

# 2018 年春季学期编译原理期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/compilers/2018-spring-midterm-answers) / [试题+答案](/cs/compilers/2018-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/pdf/2018-spring-midterm.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2018-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/raw/2018-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>共（15 分）</p>
<p>构造识别正规式 <span class="tex-math">10\mid(0\mid 11)0^{*}1</span> 的极小化 DFA M。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>共（10 分）</p>
<p>针对正规集 <span class="tex-math">L=\{</span>0 和 1 的个数均为偶数的 0-1 串<span class="tex-math">\}</span>：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>先直接给出识别 <span class="tex-math">L</span> 的极小化 DFA M；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>再给出描述 <span class="tex-math">L</span> 的正规式 R。</p>
</dd>
</dl>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>共（20 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出产生可被 5 整除的二进制串集（含空串）的上下文无关文法 G0；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>并针对 G0，给出 First 与 Follow 集合，LL(1) 分析表；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>为 G0 设计相应的递归下降分析程序。</p>
</dd>
</dl>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>共（20 分）</p>
<p>文法 G1 和 G2 中有一个是二义性文法，另一个是非二义性文法。</p>
<div class="center">
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>针对其中的二义性文法，用串 abaabb（答卷上均手写更正为 aababb）证明其二义性；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>针对其中的非二义性文法，给出读过活前缀 aBaaBB 经过的所有 LR(0) 项目集簇。</p>
</dd>
</dl>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>共（20 分）</p>
<p>针对右图中的文法 G3，</p>
<div class="center">
<div class="minipage">
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 LR(1) 项目集簇；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>G3 是否为 SLR(1) 文法？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>G3 是否为 LALR(1) 文法？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>G3 是否为 LR(1) 文法？</p>
</dd>
</dl>
</div>
</div>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>共（15 分）</p>
<p>针对以下 C/C++ 程序：</p>
<pre><code>int j,a[10];
void main()
{
        int *p = a;
        for(j=0; j&lt;10 ;++j) a[j] = 0; //语句1
        for(j=0; j&lt;10 ;++j) _______________;//语句2
        for(j=0; j&lt;10 ;++j) cout &lt;&lt; a[j] &lt;&lt; &quot;  &quot;;//语句3
}</code></pre>
<p>在语句 2 的下划线处，分别进行如下三种操作：</p>
<p>(1) <code>*p++ = j * 10</code>(2) <code>++*p = j * 10</code>(3) <code>++*p++ = j * 10</code></p>
<p>试分别给出语句 3 的输出结果。</p>
</dd>
</dl>
</div>
