---
title: "2018 年春季学期数理逻辑期末试卷（回忆版）"
---

# 2018 年春季学期数理逻辑期末试卷（回忆版）

<div class="exam-links">

**试题** / [答案](/cs/mathematical-logic/2018-spring-final-answers) / [试题+答案](/cs/mathematical-logic/2018-spring-final-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/mathematical-logic/pdf/2018-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/latex/2018-spring-final/2018-spring-final.tex)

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
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>“所有的自然数是整数”不能在 <span class="tex-math">L</span> 中表达，但能在 <span class="tex-math">K</span> 中较好地表达。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\varGamma</span> 的一个正规模型不一定把 <span class="tex-math">\approx</span> 解释为相等。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">f(a,x_2)</span> 对 <span class="tex-math">R_1^2(b,x_1)\to\forall x_1R_2^2(x_1,x_2)</span> 中的 <span class="tex-math">x_2</span> 是自由的。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>递归函数是 <span class="tex-math">K_N</span> 可表示的。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\vdash p</span> 的判定可以使用真值表方法。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">\varGamma\vDash p</span>，则 <span class="tex-math">p</span> 的每个模型也是 <span class="tex-math">\varGamma</span> 的模型。</p>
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
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>直观地解释“模型”的含义。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Gödel 不完全性定理证明的主要步骤？</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\vdash p\to\neg\neg p</span> 的直接证明和简化证明。</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\vdash\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2\forall x_1R_1^2(x_1,x_2)</span> 是否正确？证明你的结论。</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>将公式 <span class="tex-math">(\forall x_1R_1^2(x_1,x_2)\to\neg\exists x_2R_1^1(x_2))\to\forall x_1\forall x_2R_2^2(x_1,x_2)</span> 化为前束合取范式。</p>
</div>

## 六、（14 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\varGamma</span> 是公式集，其中的公式都形如 <span class="tex-math">p(a_1,a_2)</span>，直观解释为 <span class="tex-math">a_1</span> 是 <span class="tex-math">a_2</span> 的父母，谓词 <span class="tex-math">A(a_1,a_2)</span> 的直观解释为 <span class="tex-math">a_1</span> 是 <span class="tex-math">a_2</span> 的祖先，且有 <span class="tex-math tex-display">\varGamma\cup\{A(x_1,x_2)\leftrightarrow p(x_1,x_2)\}\vdash A(a_1,a_2)</span> 试写出 <span class="tex-math">p(x_1,x_2)</span> 在一阶逻辑中的形式。</p>
</div>
