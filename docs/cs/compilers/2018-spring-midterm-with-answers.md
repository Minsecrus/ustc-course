---
title: "2018 年春季学期编译原理期中试卷及参考解答"
---

# 2018 年春季学期编译原理期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/compilers/2018-spring-midterm) / [答案](/cs/compilers/2018-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/pdf/2018-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2018-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/raw/2018-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>共（15 分）</p>
<p>构造识别正规式 <span class="tex-math">10\mid(0\mid 11)0^{*}1</span> 的极小化 DFA M。</p>
<p><strong>【解答】</strong> 首先构造识别该正规式的 NFA：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>用子集构造法构造对应 DFA：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;">子集</td>
<td style="text-align: center;">DFA 状态</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{S_0\}</span></td>
<td style="text-align: center;"><span class="tex-math">S_0</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{S_3,S_4,S_5\}</span></td>
<td style="text-align: center;"><span class="tex-math">S_1</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{S_1,S_2\}</span></td>
<td style="text-align: center;"><span class="tex-math">S_2</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{S_4,S_5\}</span></td>
<td style="text-align: center;"><span class="tex-math">S_3</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{S_6\}</span></td>
<td style="text-align: center;"><span class="tex-math">S_4</span></td>
</tr>
</tbody>
</table>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>对该 DFA 应用极小化方法：</p>
<p>有划分 <span class="tex-math">I_0=\{0,1,2,3\}</span>，<span class="tex-math">I_4=\{4\}</span>；</p>
<p><span class="tex-math">\xrightarrow{0}</span>：<span class="tex-math">I_0=\{0,1,3\}</span>，<span class="tex-math">I_2=\{2\}</span>，<span class="tex-math">I_4=\{4\}</span>；</p>
<p><span class="tex-math">\xrightarrow{1}</span>：<span class="tex-math">I_0=\{0\}</span>，<span class="tex-math">I_1=\{1,3\}</span>，<span class="tex-math">I_2=\{2\}</span>，<span class="tex-math">I_4=\{4\}</span>。</p>
<p>得极小化 DFA M：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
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
<p><strong>【解答】</strong> (1) 先构造 NFA：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>已为 DFA。</p>
<p>极小化：终态集合 <span class="tex-math">I_0=\{1\}</span>，非终态集合 <span class="tex-math">I_1=\{2,3,4\}</span>。</p>
<p><span class="tex-math">2\xrightarrow{0}1\in I_0</span>，<span class="tex-math">3\xrightarrow{0}4\in I_1</span>，<span class="tex-math">4\xrightarrow{0}3\in I_1</span>，</p>
<p><span class="tex-math">\therefore</span> <span class="tex-math">I_1</span> 分为 <span class="tex-math">I_2=\{2\}</span>，<span class="tex-math">I_3=\{3,4\}</span>。</p>
<p>又 <span class="tex-math">\because</span> <span class="tex-math">3\xrightarrow{1}1\in I_0</span>，<span class="tex-math">4\xrightarrow{1}2\in I_2</span>，</p>
<p><span class="tex-math">\therefore</span> <span class="tex-math">I_3</span> 划分为 <span class="tex-math">I_4=\{3\}</span>，<span class="tex-math">I_5=\{4\}</span>。</p>
<p><span class="tex-math">\therefore</span> M 为</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>(2) 添加新的开始和接受状态后，先去掉状态 2，得</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>再去掉状态 3，得</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>再去掉状态 4，得正规式为 <span class="tex-math tex-display">\bigl\{(11\mid 00)^{*}\,[(10\mid 01)(11\mid 00)^{*}(10\mid 01)]^{*}\bigr\}^{*}</span> 即 <span class="tex-math tex-display">[(11\mid 00)\mid(10\mid 01)(11\mid 00)^{*}(10\mid 01)]^{*}</span> （式中 <span class="tex-math">11\mid 00</span> 两侧的括号为批改者红笔所加。）</p>
<p><strong>另一份答卷的解法：</strong></p>
<p>(1) 极小化 DFA：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p>(2) 增加新的开始状态 S 和终止状态 T，它们分别经 <span class="tex-math">\varepsilon</span> 指向 <span class="tex-math">S_0</span> 和经 <span class="tex-math">\varepsilon</span> 离开 <span class="tex-math">S_0</span>。</p>
<p>删去 <span class="tex-math">S_3</span>：<span class="tex-math">S_1</span> 上得自环 11，<span class="tex-math">S_2</span> 上得自环 00，<span class="tex-math">S_1</span> 与 <span class="tex-math">S_2</span> 之间得到标记为 10 和 01 的两条边。</p>
<p>删去 <span class="tex-math">S_2</span>：<span class="tex-math">S_0</span> 上得自环 <span class="tex-math">1(00)^{*}1</span>；<span class="tex-math">S_1</span> 上除自环 11 外又得自环 <span class="tex-math">10(00)^{*}01</span>；<span class="tex-math">S_0</span> 与 <span class="tex-math">S_1</span> 之间除原有的两条 0 边外，又得到标记为 <span class="tex-math">10(00)^{*}1</span> 和 <span class="tex-math">1(00)^{*}01</span> 的两条边。</p>
<p>删去 <span class="tex-math">S_1</span>：<span class="tex-math">S_0</span> 上得自环 <span class="tex-math">1(00)^{*}1</span> 与 <span class="tex-math">(0\mid 1(00)^{*}01)(11\mid 10(00)^{*}01)(0\mid 1(00)^{*}01)</span>，其中最后一个因子里的 <span class="tex-math">1(00)^{*}01</span> 被批改者红笔划去，改为 <span class="tex-math">10(00)^{*}1</span>。</p>
<p>得正规式： <span class="tex-math tex-display">\bigl(\,((0\mid 1(00)^{*}01)(11\mid 10(00)^{*}01)(0\mid 10(00)^{*}1))\mid(1(00)^{*}1)\,\bigr)^{*}</span> （其中 <span class="tex-math">10(00)^{*}1</span> 为红笔更正；中间因子 <span class="tex-math">(11\mid 10(00)^{*}01)</span> 后缺少 <span class="tex-math">{}^{*}</span>，原文如此。）</p>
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
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\begin{aligned}
S&amp;\to 0S\mid 1A\mid\varepsilon\\
A&amp;\to 0B\mid 1C\\
B&amp;\to 1S\mid 0D\\
C&amp;\to 0A\mid 1B\\
D&amp;\to 0C\mid 1D
\end{aligned}</span> （对应 DFA：批改者在 <span class="tex-math">S,A,B,C,D</span> 旁用红笔标注了余数 0、1、2、3、4。）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p>(2) <span class="tex-math">\mathrm{First}(S)=\{0,1,\varepsilon\}</span>，</p>
<p><span class="tex-math">\mathrm{First}(A)=\mathrm{First}(B)=\mathrm{First}(C)=\mathrm{First}(D)=\{0,1\}</span>，</p>
<p><span class="tex-math">\mathrm{Follow}(S)=\mathrm{Follow}(A)=\mathrm{Follow}(B)=\mathrm{Follow}(C)=\mathrm{Follow}(D)=\{\$\}</span>。</p>
<p>LL(1) 分析表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">$</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">S</span></td>
<td style="text-align: center;"><span class="tex-math">S\to 0S</span></td>
<td style="text-align: center;"><span class="tex-math">S\to 1A</span></td>
<td style="text-align: center;"><span class="tex-math">S\to\varepsilon</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">A</span></td>
<td style="text-align: center;"><span class="tex-math">A\to 0B</span></td>
<td style="text-align: center;"><span class="tex-math">A\to 1C</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">B</span></td>
<td style="text-align: center;"><span class="tex-math">B\to 0D</span></td>
<td style="text-align: center;"><span class="tex-math">B\to 1S</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">C</span></td>
<td style="text-align: center;"><span class="tex-math">C\to 0A</span></td>
<td style="text-align: center;"><span class="tex-math">C\to 1B</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">D</span></td>
<td style="text-align: center;"><span class="tex-math">D\to 0C</span></td>
<td style="text-align: center;"><span class="tex-math">D\to 1D</span></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>(3)</p>
<pre><code>void match(terminal t){
    if(lookahead == t) lookahead = nextToken();
    else error();
}
void S(){
    if(lookahead == &#39;0&#39;){ match(&#39;0&#39;); S(); }
    else if(lookahead == &#39;1&#39;){ match(&#39;1&#39;); A(); }
    else if(lookahead == &#39;$&#39;){ succeed(); }
    else error();
}
void A(){
    if(lookahead == &#39;0&#39;){ match(&#39;0&#39;); B(); }
    else if(lookahead == &#39;1&#39;){ match(&#39;1&#39;); C(); }
    else error();
}
void B(){
    if(lookahead == &#39;0&#39;){ match(&#39;0&#39;); D(); }
    else if(lookahead == &#39;1&#39;){ match(&#39;1&#39;); S(); }
    else error();
}
void C(){
    if(lookahead == &#39;0&#39;){ match(&#39;0&#39;); A(); }
    else if(lookahead == &#39;1&#39;){ match(&#39;1&#39;); B(); }
    else error();
}
void D(){
    if(lookahead == &#39;0&#39;){ match(&#39;0&#39;); C(); }
    else if(lookahead == &#39;1&#39;){ match(&#39;1&#39;); D(); }
    else error();
}</code></pre>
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
<p><strong>【解答】</strong> (1) 文法 G2 是二义的，因为它对 aababb 有两个最左推导： <span class="tex-math tex-display">\begin{align*}
S&amp;\underset{lm}{\Rightarrow}aB\underset{lm}{\Rightarrow}aaBB\underset{lm}{\Rightarrow}aabSB\underset{lm}{\Rightarrow}aabB\underset{lm}{\Rightarrow}aabaBB\underset{lm}{\Rightarrow}aababSB\\
&amp;\underset{lm}{\Rightarrow}aababB\underset{lm}{\Rightarrow}aababbS\underset{lm}{\Rightarrow}aababb\\[4pt]
S&amp;\underset{lm}{\Rightarrow}aB\underset{lm}{\Rightarrow}aaBB\underset{lm}{\Rightarrow}aabSB\underset{lm}{\Rightarrow}aabaBB\underset{lm}{\Rightarrow}aababSB\\
&amp;\underset{lm}{\Rightarrow}aababB\underset{lm}{\Rightarrow}aababbS\underset{lm}{\Rightarrow}aababb
\end{align*}</span> 对应的两棵语法树（另一份答卷所画）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
<p>(2)</p>
<p><span class="tex-math">I_0</span>：<span class="tex-math">S\to\cdot aBS</span>，<span class="tex-math">S\to\cdot bAS</span>，<span class="tex-math">S\to\cdot</span></p>
<p><span class="tex-math">I_1</span>：<span class="tex-math">S\to a\cdot BS</span>，<span class="tex-math">B\to\cdot b</span>，<span class="tex-math">B\to\cdot aBB</span></p>
<p><span class="tex-math">I_2</span>：<span class="tex-math">S\to aB\cdot S</span>，<span class="tex-math">S\to\cdot aBS</span>，<span class="tex-math">S\to\cdot bAS</span>，<span class="tex-math">S\to\cdot</span></p>
<p><span class="tex-math">I_3</span>：<span class="tex-math">B\to a\cdot BB</span>，<span class="tex-math">B\to\cdot b</span>，<span class="tex-math">B\to\cdot aBB</span></p>
<p><span class="tex-math">I_4</span>：<span class="tex-math">B\to aB\cdot B</span>，<span class="tex-math">B\to\cdot b</span>，<span class="tex-math">B\to\cdot aBB</span></p>
<p><span class="tex-math">I_5</span>：<span class="tex-math">B\to aBB\cdot</span></p>
<p>其中有转换关系：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-12.svg" alt="图 12" loading="lazy" /></span></div>
</div>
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
<p><strong>【解答】</strong> (1) LR(1) 项目集簇如下（取自一份答卷；<span class="tex-math">S'\to\cdot S,\ \$</span> 为批改者在 <span class="tex-math">I_0</span> 上红笔补加，其 <span class="tex-math">S</span> 转移取自另一份答卷；另一份答卷在与 <span class="tex-math">I_{14}</span> 对应的项目集上方标有 (<span class="tex-math">*</span>)）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2018-spring-midterm-with-answers-fig-13.svg" alt="图 13" loading="lazy" /></span></div>
</div>
<p>(2)(3)(4) <span style="color: red">[原卷字迹不清]</span>（此处有一块被涂抹遮盖）</p>
<p>在 LR(1) 项目集 <span class="tex-math">I_{14}</span> 中，<span class="tex-math">B\to cC\cdot,\ \$/e</span> 和 <span class="tex-math">B\to cC\cdot e,\ \$/e</span> 存在移进—归约冲突，所以文法 G3 不是 LR(1) 文法，因此也绝不是 LALR(1)、SLR(1) 文法。</p>
<p>另一份答卷：这个文法不是 SLR(1) 文法，不是 LALR(1) 文法，不是 LR(1) 文法。对串 bcdbcdae 的分析，有 <span class="tex-math tex-display">\begin{gather*}
S\Rightarrow A\Rightarrow bB\Rightarrow bcC\Rightarrow bcdA\Rightarrow bcdbB\Rightarrow bcdbcCe\Rightarrow bcdbcdAe\Rightarrow bcdbcdae\\
S\Rightarrow A\Rightarrow bB\Rightarrow bcCe\Rightarrow bcdAe\Rightarrow bcdbBe\Rightarrow bcdbcCe\Rightarrow bcdbcdAe\Rightarrow bcdbcdae
\end{gather*}</span> 故这个文法是二义性文法，故不是 LR(1)、LALR(1)、SLR(1) 文法。</p>
<p>同样，对 (<span class="tex-math">*</span>) 式，不论是 LR(1)、LALR(1)、SLR(1) 文法，都不能判断对于输入的 <span class="tex-math">e</span> 是归约还是移进，存在归约—移进冲突，故不是 LR(1)、LALR(1)、SLR(1) 文法。</p>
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
<p><strong>【解答】</strong> </p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(1)</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">30</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">50</td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">90</td>
</tr>
<tr>
<td style="text-align: left;">(2)</td>
<td style="text-align: center;">90</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: left;">(3)</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">30</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">50</td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">90</td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>
