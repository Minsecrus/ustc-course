---
title: "2018 年春季学期数理逻辑期末试卷（回忆版）及参考解答"
---

# 2018 年春季学期数理逻辑期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/cs/mathematical-logic/2018-spring-final) / [答案](/cs/mathematical-logic/2018-spring-final-answers) / **试题+答案** · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/mathematical-logic/pdf/2018-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/latex/2018-spring-final/2018-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>说明：题目据两份学生回忆稿整理；“解答”取自其中一份整理稿的笔记（并非官方参考答案），照录其内容，部分题目无解答。</p>
</div>
</div>

## 一、判断题（每题 3 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(p\to q)\to((r\to\neg p)\to(r\to\neg q))</span> 是重言式。 <span class="exam-recall-note">（回忆版注：另一份回忆稿此处写作 <span class="tex-math">p\to q\to((r\to\neg p)\to(r\to\neg q))</span>，缺少前件外层括号。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>“所有的自然数是整数”不能在 <span class="tex-math">L</span> 中表达，但能在 <span class="tex-math">K</span> 中较好地表达。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\varGamma</span> 的一个正规模型不一定把 <span class="tex-math">\approx</span> 解释为相等。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">f(a,x_2)</span> 对 <span class="tex-math">R_1^2(b,x_1)\to\forall x_1R_2^2(x_1,x_2)</span> 中的 <span class="tex-math">x_2</span> 是自由的。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>递归函数是 <span class="tex-math">K_N</span> 可表示的。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\vdash p</span> 的判定可以使用真值表方法。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">\varGamma\vDash p</span>，则 <span class="tex-math">p</span> 的每个模型也是 <span class="tex-math">\varGamma</span> 的模型。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="exam-recall-note">（回忆版注：两份回忆稿此小题均为空白，未回忆出题目。）</span></p>
</dd>
</dl>
</div>

## 二、简答题（每题 5 分，共 15 分，不超过 200 字）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>本学期你学习数理逻辑的最大收获是什么？</p>
<p><strong>【解答】</strong> 最大的收获是让自己一定程度上克服了对直觉的依赖，转而借助逻辑来考虑事情。这种品质是十分重要的。在数学发展的历史上，就有很多克服直觉而获得的新创造，甚至是推翻了原有不合理的理论。比如哥德尔就能够在大家都在依照自己的直觉、想要尝试去证明完备的大势之下，毅然证明出了哥德尔不完备性定理。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>直观地解释“模型”的含义。</p>
<p><strong>【解答】</strong> 模型相当于一个给定的问题的讨论域，在这个讨论域下，前提集的内容都是成立的，那么也就能够以此为基础去进行推导，进而得到其他命题的真伪。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Gödel 不完全性定理证明的主要步骤？</p>
<p><strong>【解答】</strong> <span class="tex-math">1^\circ</span> 先构造一个公式 <span class="tex-math">p(\overline{m})</span>，其直观理解是“它从 <span class="tex-math">K_N</span> 不可证”；</p>
<p><span class="tex-math">2^\circ</span> 证明 <span class="tex-math">\vdash p(\overline{m})</span> 和 <span class="tex-math">\vdash\neg p(\overline{m})</span> 都不成立；</p>
<p><span class="tex-math">3^\circ</span> 从而得到不完备。</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\vdash p\to\neg\neg p</span> 的直接证明和简化证明。</p>
<p><strong>【解答】</strong> <strong>直接证明：</strong>整理稿此处贴了一张截图，标题为“双否律的直接证明<span style="color: red">[据上下文补]</span>”（截图顶部被裁去一半），内容如下： <span class="exam-note">（注：截图证明的是 <span class="tex-math">\vdash\neg\neg p\to p</span>，与本题所求 <span class="tex-math">\vdash p\to\neg\neg p</span> 方向相反，照录。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to((\neg\neg p\to\neg\neg p)\to\neg\neg p)</span> (<span class="tex-math">L1</span>)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to((\neg\neg p\to\neg\neg p)\to\neg\neg p))\to((\neg\neg p\to(\neg\neg p\to\neg\neg p))\to(\neg\neg p\to\neg\neg p))</span> (<span class="tex-math">L2</span>)</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to(\neg\neg p\to\neg\neg p))\to(\neg\neg p\to\neg\neg p)</span> <span class="tex-math">MP(1)(2)</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to(\neg\neg p\to\neg\neg p)</span> (<span class="tex-math">L1</span>)</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to\neg\neg p</span> <span class="tex-math">MP(3)(4)</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p)</span> (<span class="tex-math">L1</span>)</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p)</span> (<span class="tex-math">L3</span>)</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p))\to(\neg\neg p\to((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p)))</span> (<span class="tex-math">L1</span>)</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p))</span> <span class="tex-math">MP(7)(8)</span></p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p)))\to((\neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p))\to(\neg\neg p\to(\neg p\to\neg\neg\neg p)))</span> (<span class="tex-math">L2</span>)</p>
</dd>
<dt><span>(11)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p))\to(\neg\neg p\to(\neg p\to\neg\neg\neg p))</span> <span class="tex-math">MP(9)(10)</span></p>
</dd>
<dt><span>(12)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p)</span> (<span class="tex-math">L1</span>)</p>
</dd>
<dt><span>(13)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to(\neg p\to\neg\neg\neg p)</span> <span class="tex-math">MP(11)(12)</span></p>
</dd>
<dt><span>(14)</span></dt>
<dd>
<p><span class="tex-math">(\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p)</span> (<span class="tex-math">L3</span>)</p>
</dd>
<dt><span>(15)</span></dt>
<dd>
<p><span class="tex-math">((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p))\to(\neg\neg p\to((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p)))</span> (<span class="tex-math">L1</span>)</p>
</dd>
<dt><span>(16)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p))</span> <span class="tex-math">MP(14)(15)</span></p>
</dd>
<dt><span>(17)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p)))\to((\neg\neg p\to(\neg p\to\neg\neg\neg p))\to(\neg\neg p\to(\neg\neg p\to p)))</span> (<span class="tex-math">L2</span>)</p>
</dd>
<dt><span>(18)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to(\neg p\to\neg\neg\neg p))\to(\neg\neg p\to(\neg\neg p\to p))</span> <span class="tex-math">MP(16)(17)</span></p>
</dd>
<dt><span>(19)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to(\neg\neg p\to p)</span> <span class="tex-math">MP(13)(18)</span></p>
</dd>
<dt><span>(20)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to(\neg\neg p\to p))\to((\neg\neg p\to\neg\neg p)\to(\neg\neg p\to p))</span> (<span class="tex-math">L2</span>)</p>
</dd>
<dt><span>(21)</span></dt>
<dd>
<p><span class="tex-math">(\neg\neg p\to\neg\neg p)\to(\neg\neg p\to p)</span> <span class="tex-math">MP(19)(20)</span></p>
</dd>
<dt><span>(22)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg p\to p</span> <span class="tex-math">MP(5)(21)</span></p>
</dd>
</dl>
<p><strong>简化证明：</strong>整理稿原文仅为“课本 <span class="tex-math">P_{26}</span>”。</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\vdash\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2\forall x_1R_1^2(x_1,x_2)</span> 是否正确？证明你的结论。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">M=\{N,\varnothing,\{\ge\}\}</span>，<span class="tex-math">I</span> 把 <span class="tex-math">x_2</span> 指派成 <span class="tex-math">0</span>，那么 <span class="tex-math">I(\forall x_1R_1^2(x_1,x_2))=t</span>，但 <span class="tex-math">I(\neg\exists x_2\forall x_1R_1^2(x_1,x_2))=f</span>，从而 <span class="tex-math tex-display">\nvDash\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2\forall x_1R_1^2(x_1,x_2),</span> 也就是 <span class="tex-math tex-display">\nvdash\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2\forall x_1R_1^2(x_1,x_2).</span></p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>将公式 <span class="tex-math">(\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2R_1^1(x_2))\to\forall x_1\forall x_2R_2^2(x_1,x_2)</span> 化为前束合取范式。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2R_1^1(x_2))\to\forall x_3\forall x_4R_2^2(x_3,x_4)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4((\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2R_1^1(x_2))\to R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4((\forall x_1R_1^2(x_1,x_2)\to\forall x_2\neg R_1^1(x_2))\to R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4((\exists x_1(R_1^2(x_1,x_2)\to\forall x_2\neg R_1^1(x_2)))\to R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4\forall x_1((\forall x_5(R_1^2(x_1,x_2)\to\neg R_1^1(x_5)))\to R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4\forall x_1\exists x_5((R_1^2(x_1,x_2)\to\neg R_1^1(x_5))\to R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4\forall x_1\exists x_5(\neg(\neg R_1^2(x_1,x_2)\vee\neg R_1^1(x_5))\vee R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4\forall x_1\exists x_5((R_1^2(x_1,x_2)\wedge R_1^1(x_5))\vee R_2^2(x_3,x_4))</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">\forall x_3\forall x_4\forall x_1\exists x_5((R_1^2(x_1,x_2)\vee R_2^2(x_3,x_4))\wedge(R_1^1(x_5)\vee R_2^2(x_3,x_4)))</span></p>
</dd>
</dl>
</div>

## 六、（14 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\varGamma</span> 是公式集，其中的公式都形如 <span class="tex-math">p(a_1,a_2)</span>，直观解释为 <span class="tex-math">a_1</span> 是 <span class="tex-math">a_2</span> 的父母，谓词 <span class="tex-math">A(a_1,a_2)</span> 的直观解释为 <span class="tex-math">a_1</span> 是 <span class="tex-math">a_2</span> 的祖先，且有 <span class="tex-math tex-display">\varGamma\cup\{A(x_1,x_2)\leftrightarrow p(x_1,x_2)\}\vdash A(a_1,a_2)</span> 试写出 <span class="tex-math">p(x_1,x_2)</span> 在一阶逻辑中的形式。</p>
</div>
