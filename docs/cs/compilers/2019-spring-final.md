---
title: "2019 年春季学期编译原理与技术期末试卷（A 卷）"
---

# 2019 年春季学期编译原理与技术期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/cs/compilers/2019-spring-final-answers) / [试题+答案](/cs/compilers/2019-spring-final-with-answers) · [下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/compilers/pdf/2019-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/compilers/latex/2019-spring-final/2019-spring-final.tex)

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
</dd>
<dt><span>三、</span></dt>
<dd>
<p>为 <span class="tex-math">\{0,1\}</span> 构成的非空二进制串构造一个 SLR 文法。为该文法写出一个语法制导定义，输出该二进制串的科学技术法表示。例如输入 00011000，输出 1.1000E4；输入 001，输出 1.E0；输入 000，输出 0.E0。要求只使用综合属性。（15 分）</p>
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
</dd>
<dt><span>五、</span></dt>
<dd>
<p>画出 C 语言活动记录的结构。说明程序（省略头文件包含部分）</p>
<pre><code>void main(){
    int i=10,j=20;
    printf(&quot;%d,%d\n&quot;);
}</code></pre>
<p>的输出是什么，为什么？（假定 printf 函数从右到左计算参数并入栈）（10 分）</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/compilers/2019-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>结构化高级语言不建议使用 goto 语句。对编译而言，请分别从生成代码的角度和从优化的角度考虑，goto 语句的存在是否有影响？（10 分）</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>用不超过 50 个字描述，本课程的实验难度、工作量如何？（5 分）</p>
</dd>
</dl>
</div>
