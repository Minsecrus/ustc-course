---
title: "2017 年春季学期数理逻辑期末试卷（回忆版）及参考解答"
---

# 2017 年春季学期数理逻辑期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/cs/mathematical-logic/2017-spring-final) / [答案](/cs/mathematical-logic/2017-spring-final-answers) / **试题+答案** · [下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/mathematical-logic/pdf/2017-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/latex/2017-spring-final/2017-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>说明：本卷为学生回忆整理稿，题目不完整；“解答”取自整理者的笔记（并非官方参考答案），照录其内容。</p>
</div>
<h2 class="unnumbered" id="一判断题3times-10-分">一、判断题（<span class="tex-math">3\times 10</span> 分）</h2>
<p><span class="exam-recall-note">（回忆版注：整理稿只记下了题型与分值，未回忆出本大题的题目。）</span></p>
</div>

## 二、简答题（14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">K_5</span> 限制条件的意义。举例说明。</p>
<p><strong>【解答】</strong> 整理稿原文仅为：“抄思考题”。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>哥德尔不完备性定理怎么构造不可证明命题 <span class="tex-math">p(\overline{m})</span> 的？</p>
<p><strong>【解答】</strong> 整理稿原文仅为：“抄书”。</p>
</dd>
</dl>
</div>

## 三、直接证明与简化证明

<div class="exam-body" v-pre>
<p>给出下式的直接证明与简化证明： <span class="tex-math tex-display">\{p\to(q\to r)\}\vdash(((q\to p)\to q)\to(q\to p))\to(((q\to p)\to q)\to r)</span></p>
<p><strong>【解答】</strong> <span class="exam-note">（注：整理者注：此题即小测题。）</span></p>
<p><strong>直接证明</strong></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">p\to(q\to r)</span>（已知）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">(((q\to p)\to q)\to((q\to p)\to r))\to(((q\to p)\to q)\to(q\to p))\to(((q\to p)\to q)\to r)</span>（L2）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">((q\to p)\to(q\to r))\to(((q\to p)\to q)\to((q\to p)\to r))</span>（L2）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">(q\to(p\to r))\to((q\to p)\to(q\to r))</span>（L2）</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p><span class="tex-math">q\to(p\to q)</span>（L1）</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p><span class="tex-math">(p\to(q\to r))\to((p\to q)\to(p\to r))</span>（L2）</p>
</dd>
<dt><span>7)</span></dt>
<dd>
<p><span class="tex-math">(p\to q)\to(p\to r)</span>（MP 1, 6）</p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p><span class="tex-math">((p\to q)\to(p\to r))\to(q\to((p\to q)\to(p\to r)))</span>（L1）</p>
</dd>
<dt><span>9)</span></dt>
<dd>
<p><span class="tex-math">q\to((p\to q)\to(p\to r))</span>（MP 7, 8）</p>
</dd>
<dt><span>10)</span></dt>
<dd>
<p><span class="tex-math">(q\to((p\to q)\to(p\to r)))\to((q\to(p\to q))\to(q\to(p\to r)))</span>（L2）</p>
</dd>
<dt><span>11)</span></dt>
<dd>
<p><span class="tex-math">(q\to(p\to q))\to(q\to(p\to r))</span>（MP 9, 10）</p>
</dd>
<dt><span>12)</span></dt>
<dd>
<p><span class="tex-math">q\to(p\to r)</span>（MP 5, 11）</p>
</dd>
<dt><span>13)</span></dt>
<dd>
<p><span class="tex-math">(q\to p)\to(q\to r)</span>（MP 12, 4）</p>
</dd>
<dt><span>14)</span></dt>
<dd>
<p><span class="tex-math">((q\to p)\to q)\to((q\to p)\to r)</span>（MP 13, 3）</p>
</dd>
<dt><span>15)</span></dt>
<dd>
<p><span class="tex-math">(((q\to p)\to q)\to(q\to p))\to(((q\to p)\to q)\to r)</span>（MP 14, 2）</p>
</dd>
</dl>
<p><strong>简化证明</strong></p>
<p>以下公式由 <span class="tex-math">\{p\to(q\to r),\ ((q\to p)\to q)\to(q\to p),\ (q\to p)\to q\}</span> 可证：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">(q\to p)\to q</span>（已知）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">((q\to p)\to q)\to(q\to p)</span>（已知）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">q\to p</span>（MP 1, 2）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">q</span>（MP 3, 1）</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p><span class="tex-math">p</span>（MP 4, 3）</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p><span class="tex-math">p\to(q\to r)</span>（已知）</p>
</dd>
<dt><span>7)</span></dt>
<dd>
<p><span class="tex-math">q\to r</span>（MP 5, 6）</p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p><span class="tex-math">r</span>（MP 4, 7）</p>
</dd>
</dl>
<p>故由演绎定理，知 <span class="tex-math">\{p\to(q\to r)\}\vdash(((q\to p)\to q)\to(q\to p))\to(((q\to p)\to q)\to r)</span>。</p>
</div>

## 四、证明

<div class="exam-body" v-pre>
<p>证明 <span class="tex-math tex-display">\vdash\exists x_1\forall x_2R(x_1,x_2)\to\forall x_2\exists x_1R(x_1,x_2)</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">R(x_1,x_2)\to\exists x_1R(x_1,x_2)</span>（<span class="tex-math">\exists_1</span> 规则）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">\forall x_2(R(x_1,x_2)\to\exists x_1R(x_1,x_2))</span>（1, Gen）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">\forall x_2(R(x_1,x_2)\to\exists x_1R(x_1,x_2))\to(\forall x_2R(x_1,x_2)\to\forall x_2\exists x_1R(x_1,x_2))</span>（练习 15.2）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\forall x_2R(x_1,x_2)\to\forall x_2\exists x_1R(x_1,x_2)</span>（MP 2, 3）</p>
</dd>
</dl>
<p>由演绎定理： <span class="tex-math tex-display">\{\forall x_2R(x_1,x_2)\}\vdash\forall x_2\exists x_1R(x_1,x_2)</span> 由 <span class="tex-math">\exists_2</span> 规则（Gen 变元 <span class="tex-math">x_2</span> 不在 <span class="tex-math">\forall x_2R(x_1,x_2)</span> 中自由出现，且 <span class="tex-math">x_1</span> 不在 <span class="tex-math">\forall x_2\exists x_1R(x_1,x_2)</span> 中自由出现）： <span class="tex-math tex-display">\{\exists x_1\forall x_2R(x_1,x_2)\}\vdash\forall x_2\exists x_1R(x_1,x_2)</span> 由演绎定理（Gen 变元 <span class="tex-math">x_2</span> 不在 <span class="tex-math">\exists x_1\forall x_2R(x_1,x_2)</span> 中自由出现）： <span class="tex-math tex-display">\exists x_1\forall x_2R(x_1,x_2)\to\forall x_2\exists x_1R(x_1,x_2)</span></p>
</div>

## 五、前束范式

<div class="exam-body" v-pre>
<p>求下式的前束范式： <span class="tex-math tex-display">\exists x_1R(x_1,x_2)\vee(R'(x_2)\to\neg\forall x_1\exists x_2(x_2\approx x_1))</span></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">(\neg\exists x_1R(x_1,x_2))\to(R'(x_2)\to\exists x_4\forall x_3\neg(x_3\approx x_4))</span>（<span class="tex-math">\vee</span>, <span class="tex-math">\forall</span> 和 <span class="tex-math">\exists</span> 的定义，两个双否律）</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">\forall x_1\neg R(x_1,x_2)\to\exists x_4\forall x_3(R'(x_2)\to\neg(x_3\approx x_4))</span>（78 页命题 2 的 <span class="tex-math">2^\circ</span>，<span class="tex-math">\exists</span> 的定义，两个双否律）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">\exists x_4\forall x_3(\forall x_1\neg R(x_1,x_2)\to(R'(x_2)\to\neg(x_3\approx x_4)))</span>（78 页命题 2 的 <span class="tex-math">2^\circ</span>）</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\exists x_4\forall x_3\exists x_1(\neg R(x_1,x_2)\to(R'(x_2)\to\neg(x_3\approx x_4)))</span>（78 页命题 2 的 <span class="tex-math">3^\circ</span>）</p>
</dd>
</dl>
</div>

## 六、

<div class="exam-body" v-pre>
<p>构造一个 <span class="tex-math">K_p</span> 偏序运算<span class="exam-illegible">[原卷字迹不清：整理稿此后为一串问号，题干残缺]</span></p>
</div>
