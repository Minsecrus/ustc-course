---
title: "2019 年春季学期编译原理与技术期末试卷（A 卷）及参考解答"
---

# 2019 年春季学期编译原理与技术期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/compilers/2019-spring-final) / [答案](/cs/compilers/2019-spring-final-answers) / **试题+答案** · [下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2019-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2019-spring-final/2019-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>在字母表 <span class="tex-math">\Sigma=\{a,b\}</span> 上，为语言：不含连续 3 个 a 的串（包括空串），</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>构造描述该语言的正规式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>构造识别该语言的最简 DFA。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>构造描述该语言的 LL 文法。（15 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math">(b^*(a|aa)b)^*(a|aa|\varepsilon)</span>（5 分）<span class="exam-errata">（勘误：此式无法生成 <span class="tex-math">b</span>、<span class="tex-math">bb</span> 等不含 <span class="tex-math">a</span> 的非空串，疑为 <span class="tex-math">(b|ab|aab)^*(a|aa|\varepsilon)</span>）</span></p>
<p>2.（5 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2019-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>3.（5 分） <span class="tex-math tex-display">\begin{align*}
S&amp;\to bS\mid aA\mid\varepsilon\\
A&amp;\to bS\mid aB\mid\varepsilon\\
B&amp;\to bS\mid\varepsilon
\end{align*}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>为文法 <span class="tex-math">S\to aSbS\mid\varepsilon</span>，</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>构造递归下降的预测分析函数。其中辅助函数</p>
<pre><code>void match (terminal t) {
    if (lookahead == t) lookahead = nextToken( );
    else error( );
}</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算 first(S) 和 follow(S)，构造 LL(1) 分析表。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>构造 LR(1) 项目集及分析表。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>它是 SLR 文法吗？为什么？（20 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1.（5 分）</p>
<pre><code>void S(){
    if (lookahead==&#39;a&#39;) {
        match(&#39;a&#39;); S(); match(&#39;b&#39;); S();
    }
}</code></pre>
<p>2.（5 分）<span class="tex-math">\mathrm{first}(S)=\{a,\varepsilon\}</span>，<span class="tex-math">\mathrm{follow}(S)=\{b,\$\}</span></p>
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
<td style="text-align: center;"><span class="tex-math">S\to aSbS</span></td>
<td style="text-align: center;"><span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;"><span class="tex-math">S\to\varepsilon</span></td>
</tr>
</tbody>
</table>
</div>
<p>3.（8 分）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">I_0</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_3</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_6</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S'\to\cdot S,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aS\cdot bS,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aS\cdot bS,\ b</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">I_4</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_7</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to a\cdot SbS,\ b</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aSbS\cdot,\ \$</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">I_1</span>:</td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS,\ b</span></td>
<td style="text-align: left;"><span class="tex-math">I_8</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S'\to S\cdot,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot,\ b</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aSb\cdot S,\ b</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">I_2</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_5</span>:</td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS,\ b</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to a\cdot SbS,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aSb\cdot S,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot,\ b</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS,\ b</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">I_9</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot,\ b</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot,\ \$</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aSbS\cdot,\ b</span></td>
</tr>
</tbody>
</table>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;"><span class="tex-math">a</span></th>
<th style="text-align: center;"><span class="tex-math">b</span></th>
<th style="text-align: center;"><span class="tex-math">\$</span></th>
<th style="text-align: center;"><span class="tex-math">S</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">s2</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">r, <span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">acc</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;">s4</td>
<td style="text-align: center;">r, <span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">3</td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">s5</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: center;">s4</td>
<td style="text-align: center;">r, <span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">6</td>
</tr>
<tr>
<td style="text-align: center;">5</td>
<td style="text-align: center;">s2</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">r, <span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;">7</td>
</tr>
<tr>
<td style="text-align: center;">6</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">s8</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">7</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">r, <span class="tex-math">S\to aSbS</span></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">8</td>
<td style="text-align: center;">s4</td>
<td style="text-align: center;">r, <span class="tex-math">S\to\varepsilon</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">9</td>
</tr>
<tr>
<td style="text-align: center;">9</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">r, <span class="tex-math">S\to aSbS</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>4.（2 分）是 SLR 文法。</p>
<p>因为：遇到 a 就移进；遇到 b 就先做 S 的规约，再将 b 移进；遇到 $ 就做 S 的规约。所有动作无须参考搜索符。</p>
<p>也可以列出 SLR 的项目集，表示其中无冲突：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">I_0</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_2</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_5</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S'\to\cdot S</span></td>
<td style="text-align: left;"><span class="tex-math">S\to a\cdot SbS</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aSb\cdot S</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot aSbS</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S\to\cdot</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot</span></td>
<td style="text-align: left;"><span class="tex-math">S\to\cdot</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">I_1</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_3</span>:</td>
<td style="text-align: left;"><span class="tex-math">I_7</span>:</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">S'\to S\cdot</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aS\cdot bS</span></td>
<td style="text-align: left;"><span class="tex-math">S\to aSbS\cdot</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>为 <span class="tex-math">\{0,1\}</span> 构成的非空二进制串构造一个 SLR 文法。为该文法写出一个语法制导定义，输出该二进制串的科学技术法表示。例如输入 00011000，输出 1.1000E4；输入 001，输出 1.E0；输入 000，输出 0.E0。要求只使用综合属性。（15 分）</p>
<p><strong>【解答】</strong> 文法：（5 分） <span class="tex-math tex-display">\begin{align*}
S&amp;\to BL\\
L&amp;\to BL\mid\varepsilon\\
B&amp;\to 0\mid 1
\end{align*}</span> 语法制导定义：（输出 01，2 分，输出指数 3 分，正确处理前导 0，2 分，正确处理小数点 1 分，指数值正确 2 分）</p>
<pre><code>B-&gt;0  {B.value=0;}
B-&gt;1  {B.value=1;}
S-&gt;BS  {
L-&gt;LB {if L.count==0 &amp;&amp; B.value==1
          {  L.count=1; print(B.value); print(&#39;.&#39;); }
       else if L.count&gt;0
          {  L.count+=1; print(B.value); }
      }
L-&gt;B  {if B.value==1
          {  L.count=1; print(B.value); print(&#39;.&#39;); }
       else L.count=0;
      }
S-&gt;L  {if L.count==0
          print(&#39;0.E0&#39;);
       else
          {  print(&#39;E&#39;); print(L.value-1);}</code></pre>
<p><span class="exam-errata">（勘误：原文“S<span class="tex-math">\to</span>BS {”一行不完整；语法制导定义所用产生式 <span class="tex-math">L\to LB\mid B</span>、<span class="tex-math">S\to L</span> 与上面给出的文法不一致；末行 <code>L.value-1</code> 疑为 <code>L.count-1</code>）</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>下列两个类型表达式是否存在合一代换？如存在，写出最一般的合一代换。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{pointer}(\beta_1)\to(\mathrm{pointer}(\beta_1)\to\beta_2)</span> 和 <span class="tex-math">\alpha_1\to\alpha_2</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{pointer}(\beta_1)\to(\mathrm{pointer}(\beta_1)\to\beta_2)</span> 和 <span class="tex-math">\alpha_1\to(\alpha_2\to\alpha_3)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{pointer}(\beta_1)\to(\mathrm{pointer}(\beta_1)\to\beta_2)</span> 和 <span class="tex-math">\alpha_1\to(\alpha_2\to\alpha_2)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{pointer}(\beta_1)\to(\mathrm{pointer}(\beta_1)\to\beta_2)</span> 和 <span class="tex-math">\alpha_1\to(\alpha_1\to\alpha_1)</span>（10 分）</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">S(\alpha_1)=\mathrm{pointer}(\beta_1)</span>，<span class="tex-math">S(\alpha_2)=\mathrm{pointer}(\beta_1)\to\beta_2</span>（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">S(\alpha_1)=\mathrm{pointer}(\beta_1)</span>，<span class="tex-math">S(\alpha_2)=\mathrm{pointer}(\beta_1)</span>，<span class="tex-math">S(\alpha_3)\to\beta_2</span>（3 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">S(\alpha_1)=\mathrm{pointer}(\beta_1)</span>，<span class="tex-math">S(\alpha_2)=\mathrm{pointer}(\beta_1)</span>，<span class="tex-math">S(\beta_2)\to\mathrm{pointer}(\beta_1)</span>（3 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">S(\alpha_1)=\mathrm{pointer}(\beta_1)</span>，<span class="tex-math">S(\beta_2)\to\mathrm{pointer}(\beta_1)</span>（2 分）</p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：第 2–4 小题中 <span class="tex-math">S(\alpha_3)\to\beta_2</span>、<span class="tex-math">S(\beta_2)\to\mathrm{pointer}(\beta_1)</span> 的“<span class="tex-math">\to</span>”疑为“<span class="tex-math">=</span>”）</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>画出 C 语言活动记录的结构。说明程序（省略头文件包含部分）</p>
<pre><code>void main(){
    int i=10,j=20;
    printf(&quot;%d,%d\n&quot;);
}</code></pre>
<p>的输出是什么，为什么？（假定 printf 函数从右到左计算参数并入栈）（10 分）</p>
<p><strong>【解答】</strong> 从高地址到低地址依次为：形参、返回值、控制链、机器状态、局部数据（5 分）</p>
<p>输出 20，10（2 分）</p>
<p>printf 依次向栈中寻找参数，缺少时找到的是主调函数的局部变量。（3 分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>为问题：计算流图中每个结点的支配结点集合</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设计数据流方程，写出数据流分析的方向、迁移函数、汇合函数、边界条件、初始值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>直接写出以下流图中各程序块出口的支配结点集合（无须计算过程）。（15 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2019-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1.（10 分）</p>
<p>分析方向：正向</p>
<p>迁移函数：<span class="tex-math">\mathrm{OUT}[B]=\{B\}\cup\mathrm{IN}[B]</span></p>
<p>汇合函数：<span class="tex-math">\mathrm{IN}[B]=\bigcap_{P\text{ 是 }B\text{ 的前驱}}\mathrm{OUT}[P]</span></p>
<p>边界条件：<span class="tex-math">\mathrm{IN}[\mathrm{ENTRY}]=\Phi</span></p>
<p>初始值：<span class="tex-math">\mathrm{OUT}[B]=\Phi</span> <span class="exam-errata">（勘误：求支配结点（汇合取交集）时，初始值应为全集 <span class="tex-math">U</span>）</span></p>
<p>2.（5 分） <span class="tex-math tex-display">\begin{gather*}
\mathrm{OUT}[B1]=\{B1\},\quad \mathrm{OUT}[B2]=\{B1,B2\},\quad \mathrm{OUT}[B3]=\{B1,B2,B3\}\\
\mathrm{OUT}[B4]=\{B1,B2,B4\},\quad \mathrm{OUT}[B5]=\{B1,B2,B4,B5\}
\end{gather*}</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>结构化高级语言不建议使用 goto 语句。对编译而言，请分别从生成代码的角度和从优化的角度考虑，goto 语句的存在是否有影响？（10 分）</p>
<p><strong>【解答】</strong> 从生成代码角度考虑，没有影响。汇编本身就包含转向语句。（5 分）</p>
<p>从优化角度考虑，有影响。Goto 语句的存在不利于分析循环，流图可能不可规约。（5 分）</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>用不超过 50 个字描述，本课程的实验难度、工作量如何？（5 分）</p>
<p><strong>【解答】</strong> 略。</p>
</dd>
</dl>
</div>
