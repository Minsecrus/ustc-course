---
title: "2022 年春季学期数理逻辑期末试卷及参考解答"
---

# 2022 年春季学期数理逻辑期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/mathematical-logic/2022-spring-final) / [答案](/cs/mathematical-logic/2022-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/pdf/2022-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/mathematical-logic/pdf/2022-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/raw/2022-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>说明：本卷“解答”取自一份经阅卷评分的学生手写答卷（并非官方参考答案），照录其内容，并注明阅卷给分与批改标记。</p>
</div>
<h2 class="unnumbered" id="一24判断题在题号前的括号里打-checkmark-或-times">一（24）判断题（在题号前的括号里打 <span class="tex-math">\checkmark</span> 或 <span class="tex-math">\times</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>谓词演算 K 的五条公理模式是相互独立的。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\checkmark</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">\varGamma</span> 极大相容（即完备无矛盾）且公式 <span class="tex-math">p\notin\varGamma</span>，则 <span class="tex-math">\varGamma\cup\{p\}</span> 不相容。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\times</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>任何命题公式都有唯一的合取范式和析取范式。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\times</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">\varGamma\vDash p</span>，则每一个满足 <span class="tex-math">\varGamma</span> 的一阶解释也满足 <span class="tex-math">p</span>。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\checkmark</span>。（阅卷人在此答案上划了红线，判为错误。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\varGamma\vdash p</span> 是可判断定的。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\times</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>不含否定词的公式都是可满足公式。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\checkmark</span>（先写 <span class="tex-math">\times</span>，后涂改为 <span class="tex-math">\checkmark</span>）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">(\neg r\wedge q\wedge(p\to(q\to r)))\to\neg p</span> 是永真式。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\checkmark</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>项 <span class="tex-math">f(a,x_1)</span> 对公式 <span class="tex-math">\forall x_1(R_1(b,x_1)\to R_2(x_1,x_2))</span> 中的 <span class="tex-math">x_2</span> 自由。</p>
<p><strong>【解答】</strong> 学生答：<span class="tex-math">\times</span>。</p>
<p>本大题阅卷给分：21/24。</p>
</dd>
</dl>
</div>

## 二（8）

<div class="exam-body" v-pre>
<p>简要回答问题（不超过 200 字）：在应用逻辑系统中“假设”（非逻辑公理）有什么作用，请举例说明。</p>
<p><strong>【解答】</strong> 可以利用假设，人为地添加一些条件，使命题更容易证明。比如在证明双重否定律时，利用反证律可得到 <span class="tex-math">\{\neg\neg p,\neg p\}</span> 的假定（多出一个 <span class="tex-math">\neg p</span>），利用多出的 <span class="tex-math">\neg p</span> 即可构造原有条件推不出的东西，快速地证明命题。又如本次考试的第三题，利用演绎定理可以得到 <span class="tex-math">\{p,p\to q\}</span> 的假定，用它来推待证结论，显然比从 <span class="tex-math">\varnothing</span> 推出 <span class="tex-math">p\to((p\to q)\to q)</span> 容易许多。</p>
<p>阅卷给分：6/8。</p>
</div>

## 三（16）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">p,q\in L(X)</span>。分别用直接证明和简化证明的方法，证明下列 L 的内定理： <span class="tex-math tex-display">\vdash p\to((p\to q)\to q)</span></p>
<p><strong>【解答】</strong> <strong>直接证明：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(p\to q)\to(((p\to q)\to(p\to q))\to(p\to q))</span> (L1)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\begin{aligned}[t]&amp;((p\to q)\to(((p\to q)\to(p\to q))\to(p\to q)))\\
&amp;\quad\to(((p\to q)\to((p\to q)\to(p\to q)))\to((p\to q)\to(p\to q)))\end{aligned}</span> (L2)</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">((p\to q)\to((p\to q)\to(p\to q)))\to((p\to q)\to(p\to q))</span> (1), (2), MP</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">(p\to q)\to((p\to q)\to(p\to q))</span> (L1)</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">(p\to q)\to(p\to q)</span> (3), (4), MP</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">((p\to q)\to(p\to q))\to(((p\to q)\to p)\to((p\to q)\to q))</span> (L2)</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">((p\to q)\to p)\to((p\to q)\to q)</span> (5), (6), MP</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">(((p\to q)\to p)\to((p\to q)\to q))\to(p\to(((p\to q)\to p)\to((p\to q)\to q)))</span> (L1)</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">p\to(((p\to q)\to p)\to((p\to q)\to q))</span> (7), (8), MP</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p><span class="tex-math">\begin{aligned}[t]&amp;(p\to(((p\to q)\to p)\to((p\to q)\to q)))\\
&amp;\quad\to((p\to((p\to q)\to p))\to(p\to((p\to q)\to q)))\end{aligned}</span></p>
</dd>
<dt><span>(11)</span></dt>
<dd>
<p><span class="tex-math">(p\to((p\to q)\to p))\to(p\to((p\to q)\to q))</span> (9), (10), MP</p>
</dd>
<dt><span>(12)</span></dt>
<dd>
<p><span class="tex-math">p\to((p\to q)\to p)</span> (L1)</p>
</dd>
<dt><span>(13)</span></dt>
<dd>
<p><span class="tex-math">p\to((p\to q)\to q)</span> (11), (12), MP</p>
</dd>
</dl>
<p><strong>简化证明：</strong>根据演绎定理，只用证 <span class="tex-math">\{p,p\to q\}\vdash q</span>，下面是所需要的一个证明。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">p</span> （假定）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">p\to q</span> （假定）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">q</span> (1), (2), MP</p>
</dd>
</dl>
<p>阅卷给分：16/16。</p>
</div>

## 四（16）

<div class="exam-body" v-pre>
<p>在某次研讨会的休息时间，3 名与会者根据王教授的口音分别作出如下判断：(1) 甲说：王教授不是苏州人，是上海人；(2) 乙说：王教授不是上海人，是苏州人；(3) 丙说：王教授既不是上海人，也不是杭州人。王教授听后说：你们三人中有一个全说对了，有一人全说错了，还有一个人判断对一半。试根据以上情况判断王教授是哪里人？</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">x_1,x_2,x_3</span> 分别表示王教授是苏州人、上海人、杭州人，于是题中的论证可形式化为 <span class="tex-math tex-display">\begin{aligned}
\Bigl\{&amp;(\neg x_1\wedge x_2\wedge\neg\neg x_2\wedge\neg x_1\wedge(\neg\neg x_2\wedge\neg x_3\vee\neg x_2\wedge\neg\neg x_3))\vee\\
&amp;(\neg x_1\wedge x_2\wedge\neg\neg x_2\wedge\neg\neg x_3\wedge(\neg\neg x_2\wedge x_1\vee\neg x_2\wedge\neg x_1))\vee\\
&amp;(\neg x_2\wedge x_1\wedge\neg\neg x_1\wedge\neg x_2\wedge(\neg\neg x_2\wedge\neg x_3\vee\neg x_2\wedge\neg\neg x_3))\vee\\
&amp;(\neg x_2\wedge x_1\wedge\neg\neg x_2\wedge\neg\neg x_3\wedge(\neg\neg x_1\wedge x_2\vee\neg x_1\wedge\neg x_2))\vee\\
&amp;(\neg x_2\wedge\neg x_3\wedge\neg\neg x_1\wedge\neg x_2\wedge(\neg\neg x_2\wedge x_1\vee\neg x_2\wedge\neg x_1))\vee\\
&amp;(\neg x_2\wedge\neg x_3\wedge\neg\neg x_2\wedge\neg x_1\wedge(\neg\neg x_1\wedge x_2\vee\neg x_1\wedge\neg x_2))\Bigr\}=\{P\}.
\end{aligned}</span> 解方程使 <span class="tex-math">P=1</span>。</p>
<p><span class="tex-math">P</span> 可化简为 <span class="tex-math">(\neg x_1\wedge x_2\wedge\neg x_3)\vee0\vee(\neg x_2\wedge x_1\wedge x_3)\vee0\vee0\vee0=(\neg x_1\wedge x_2\wedge\neg x_3)\vee(\neg x_2\wedge x_1\wedge x_3)</span>。</p>
<p>解 <span class="tex-math">\neg x_1\wedge x_2\wedge\neg x_3=1</span>，得 <span class="tex-math">x_1=0</span>，<span class="tex-math">x_2=1</span>，<span class="tex-math">x_3=0</span>。</p>
<p>解 <span class="tex-math">\neg x_2\wedge x_1\wedge x_3=1</span>，得 <span class="tex-math">x_1=1</span>，<span class="tex-math">x_2=0</span>，<span class="tex-math">x_3=1</span>。</p>
<p>又由实际情况知 <span class="tex-math">x_1</span>、<span class="tex-math">x_2</span>、<span class="tex-math">x_3</span> 至多 1 个为 1，所以 <span class="tex-math">(x_1,x_2,x_3)=(0,1,0)</span>。将它代入原方程验证知符合要求。所以王教授是上海人。</p>
<p>阅卷给分：16/16。</p>
</div>

## 五（12）

<div class="exam-body" v-pre>
<p>下列谓词公式是否为有效式？为什么？ <span class="tex-math tex-display">\exists x_2\forall x_1R_1^2(x_1,x_2)\to\forall x_1\exists x_2R_1^2(x_1,x_2)</span></p>
<p><strong>【解答】</strong> 是有效式。先证明： <span class="tex-math tex-display">\{\forall x_1R_1^2(x_1,x_2)\}\vdash\forall x_1\exists x_2R_1^2(x_1,x_2).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall x_1R_1^2(x_1,x_2)</span> （假定）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall x_1R_1^2(x_1,x_2)\to R_1^2(x_1,x_2)</span> (K4)</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">R_1^2(x_1,x_2)</span> (1), (2), MP</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">R_1^2(x_1,x_2)\to\exists x_2R_1^2(x_1,x_2)</span> （<span class="tex-math">\exists_1</span> 规则）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\exists x_2R_1^2(x_1,x_2)</span> (3), (4), MP</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\forall x_1\exists x_2R_1^2(x_1,x_2)</span> (5), Gen</p>
</dd>
</dl>
<p>由于 Gen 变元 <span class="tex-math">x_1</span> 不在 <span class="tex-math">\forall x_1R_1^2(x_1,x_2)</span> 自由出现，也不在 <span class="tex-math">\forall x_1\exists x_2R_1^2(x_1,x_2)</span> 自由出现，由 <span class="tex-math">\exists_2</span> 规则，有 <span class="tex-math tex-display">\{\exists x_2\forall x_1R_1^2(x_1,x_2)\}\vdash\forall x_1\exists x_2R_1^2(x_1,x_2),</span> 且除了 <span class="tex-math">x_2</span> 不增加其他 Gen 变元。</p>
<p>由于 <span class="tex-math">x_1,x_2</span> 均不在 <span class="tex-math">\exists x_2\forall x_1R_1^2(x_1,x_2)</span> 自由出现，由演绎定理，有： <span class="tex-math tex-display">\vdash\exists x_2\forall x_1R_1^2(x_1,x_2)\to\forall x_1\exists x_2R_1^2(x_1,x_2).</span></p>
<p>阅卷给分：12/12。</p>
</div>

## 六（12）

<div class="exam-body" v-pre>
<p>在谓词演算 K 中证明 <span class="tex-math">\{\forall x(F(x)\vee G(x))\}\vdash\forall xF(x)\vee\exists xG(x)</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">(p\vee q)\leftrightarrow(\neg p\to q)</span>，可将原命题等价转化成 <span class="tex-math tex-display">\{\forall x(\neg F(x)\to G(x))\}\vdash(\neg\forall xF(x)\to\exists xG(x)).</span> 又 <span class="tex-math">\exists xG(x)\Leftrightarrow\neg\forall x\neg G(x)</span>，可继续化成 <span class="tex-math tex-display">\{\forall x(\neg F(x)\to G(x))\}\vdash(\neg\forall xF(x)\to\neg\forall x\neg G(x)).</span> 由演绎定理，只要证 <span class="tex-math">\{\forall x(\neg F(x)\to G(x)),\ \neg\forall xF(x)\}\vdash\neg\forall x\neg G(x)</span>。我们保证证明过程中只用到 <span class="tex-math">x</span> 作为 Gen 变元，而它在 <span class="tex-math">\neg\forall xF(x)</span> 中不自由出现。</p>
<p>由归谬律，只要证 <span class="tex-math tex-display">\begin{gathered}
\{\forall x(\neg F(x)\to G(x)),\ \neg\forall xF(x),\ \forall x\neg G(x)\}\vdash\forall xF(x),\\
\{\forall x(\neg F(x)\to G(x)),\ \neg\forall xF(x),\ \forall x\neg G(x)\}\vdash\neg\forall xF(x),
\end{gathered}</span> 从而完成证明。接下来的证明将包含上面两式的证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span style="color: red">[原卷字迹不清]</span>（扫描件中未见第 (1) 步）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall x\neg G(x)</span> （新假定）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\forall x\neg G(x)\to\neg G(x)</span> (K4)</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\neg G(x)</span> (2), (3), MP</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\forall x(\neg F(x)\to G(x))</span> （假定）</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\forall x(\neg F(x)\to G(x))\to(\neg F(x)\to G(x))</span> (K4)</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">\neg F(x)\to G(x)</span> (5), (6), MP</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">(\neg F(x)\to G(x))\to(\neg G(x)\to\neg\neg F(x))</span> （换位律）</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">\neg G(x)\to\neg\neg F(x)</span> (7), (8), MP</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p><span class="tex-math">\neg\neg F(x)\to F(x)</span> （双重否定律）</p>
</dd>
<dt><span>(11)</span></dt>
<dd>
<p><span class="tex-math">\neg G(x)\to F(x)</span> (9), (10), HS</p>
</dd>
<dt><span>(12)</span></dt>
<dd>
<p><span class="tex-math">F(x)</span> (4), (11), MP</p>
</dd>
<dt><span>(13)</span></dt>
<dd>
<p><span class="tex-math">\forall xF(x)</span> (12), Gen</p>
</dd>
</dl>
<p>至此完成证明。</p>
<p>（阅卷人在本题第一段、第 (4) 步右侧、第 (6) 步的“(K4)”下方及第 (8)–(10) 步处有红笔勾画；原卷未见本题给分。）</p>
</div>

## 七（12）

<div class="exam-body" v-pre>
<p>求与下述公式逻辑等值的前束合取范式： <span class="tex-math tex-display">(\forall x_1)(\mathrm{P}(x_1,x_2)\vee(\forall x_2)\mathrm{R}(x_2,x_3))\to(\forall x_3)\mathrm{Q}(x_1,x_3)</span></p>
<p><strong>【解答】</strong> 适当改变原公式中的约束变元（并利用 <span class="tex-math">p\vee q\leftrightarrow(\neg p\to q)</span>）得到等价的 <span class="tex-math">q_1</span>： <span class="tex-math tex-display">q_1:\ \forall x_6(\neg P(x_6,x_2)\to\forall x_4R(x_4,x_3))\to\forall x_5Q(x_1,x_5).</span> 由 <span class="tex-math">q_1</span> 出发，反复利用课本 77 页命题 2-2<span class="tex-math">^\circ</span> 与 2-3<span class="tex-math">^\circ</span>，得到以下的等价公式： <span class="tex-math tex-display">\begin{aligned}
q_2&amp;:\ \forall x_5(\forall x_6(\neg P(x_6,x_2)\to\forall x_4R(x_4,x_3))\to Q(x_1,x_5)),\\
q_3&amp;:\ \forall x_5\exists x_6((\neg P(x_6,x_2)\to\forall x_4R(x_4,x_3))\to Q(x_1,x_5)),\\
q_4&amp;:\ \forall x_5\exists x_6(\forall x_4(\neg P(x_6,x_2)\to R(x_4,x_3))\to Q(x_1,x_5)),\\
q_5&amp;:\ \forall x_5\exists x_6\exists x_4((\neg P(x_6,x_2)\to R(x_4,x_3))\to Q(x_1,x_5)).
\end{aligned}</span> <span class="tex-math">q_5</span> 即为所求。</p>
<p>阅卷给分：9/12。</p>
</div>
