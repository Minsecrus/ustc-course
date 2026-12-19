---
title: "2020 年春季学期数理逻辑期中试卷及参考解答"
---

# 2020 年春季学期数理逻辑期中试卷及参考解答

<div class="exam-links">

[试题](/cs/mathematical-logic/2020-spring-midterm) / [答案](/cs/mathematical-logic/2020-spring-midterm-answers) / **试题+答案** · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/mathematical-logic/pdf/2020-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/latex/2020-spring-midterm/2020-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一3times-721-分判断题在题号前的括号里打-checkmark-或-times">一（<span class="tex-math">3\times 7=21</span> 分）判断题（在题号前的括号里打 <span class="tex-math">\checkmark</span> 或 <span class="tex-math">\times</span>）</h2>
<dl class="exam-list">
<dt><span>（）1.</span></dt>
<dd>
<p><span class="tex-math">L</span> 公式 <span class="tex-math">(p\to q)\to((r\to p)\to(r\to q))</span> 是永真式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span> 由以下真值表可知公式为永真式 <span class="tex-math tex-display">\begin{array}{ccccc|c|ccccccccccc}
( &amp; p &amp; \to &amp; q &amp; ) &amp; \to &amp; (( &amp; r &amp; \to &amp; p &amp; ) &amp; \to &amp; ( &amp; r &amp; \to &amp; q &amp; ))\\ \hline
 &amp; 0 &amp; 1 &amp; 0 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 0 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 0 &amp; \\
 &amp; 0 &amp; 1 &amp; 0 &amp; &amp; 1 &amp; &amp; 1 &amp; 0 &amp; 0 &amp; &amp; 1 &amp; &amp; 1 &amp; 0 &amp; 0 &amp; \\
 &amp; 0 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 0 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 1 &amp; \\
 &amp; 0 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 1 &amp; 0 &amp; 0 &amp; &amp; 1 &amp; &amp; 1 &amp; 1 &amp; 1 &amp; \\
 &amp; 1 &amp; 0 &amp; 0 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 0 &amp; \\
 &amp; 1 &amp; 0 &amp; 0 &amp; &amp; 1 &amp; &amp; 1 &amp; 1 &amp; 1 &amp; &amp; 0 &amp; &amp; 1 &amp; 0 &amp; 0 &amp; \\
 &amp; 1 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 0 &amp; 1 &amp; 1 &amp; \\
 &amp; 1 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 1 &amp; 1 &amp; 1 &amp; &amp; 1 &amp; &amp; 1 &amp; 1 &amp; 1 &amp;
\end{array}</span></p>
</dd>
<dt><span>（）2.</span></dt>
<dd>
<p>后件是永真式的蕴含式是永真式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span>（P41 命题 4）由蕴涵词的真值表可知 <span class="tex-math tex-display">\begin{array}{c|c|c}
p &amp; \to &amp; q\\ \hline
0 &amp; 1 &amp; 0\\
0 &amp; 1 &amp; 1\\
1 &amp; 0 &amp; 0\\
1 &amp; 1 &amp; 1
\end{array}</span> 对于 <span class="tex-math">L(X)</span> 的任一赋值 <span class="tex-math">v</span>， <span class="tex-math tex-display">v(q)=1\Rightarrow v(p\to q)=1</span></p>
</dd>
<dt><span>（）3.</span></dt>
<dd>
<p>在命题演算中，有效（正确）的推理都可以转化为永真式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span> 命题演算 <span class="tex-math">L</span> 的语法推论和语义推论是一致的，有 <span class="tex-math tex-display">\vdash p\Leftrightarrow\vDash p</span></p>
</dd>
<dt><span>（）4.</span></dt>
<dd>
<p>项 <span class="tex-math">f(a,x_1)</span> 对公式 <span class="tex-math">\forall x_1\,(R_1(b,x_1)\to R_2(x_1,x_2))</span> 中的 <span class="tex-math">x_2</span> 自由。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span> 用 <span class="tex-math">f(a,x_1)</span> 代换公式中自由出现的 <span class="tex-math">x_2</span> 后，新公式中 <span class="tex-math">f(a,x_1)</span> 中的 <span class="tex-math">x_1</span> 受 <span class="tex-math">\forall x_1</span> 约束，因此项对公式中的 <span class="tex-math">x_2</span> 不是自由的。</p>
</dd>
<dt><span>（）5.</span></dt>
<dd>
<p>任何命题公式都有唯一的合取范式和析取范式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span> 显然错误，公式的合取范式或析取范式通常都不是唯一的。</p>
</dd>
<dt><span>（）6.</span></dt>
<dd>
<p>命题“所有自然数是整数”不能在 <span class="tex-math">L</span> 中适当表达，但可以在 <span class="tex-math">K</span> 中适当表达。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span> 命题演算 <span class="tex-math">L</span> 以简单命题为最小的考察对象，无法对其进行进一步分解，谓词演算 <span class="tex-math">K</span> 深入分析“原子命题”的内部结构并引入量词运算，可以适当表达命题。设 <span class="tex-math">K</span> 中的 <span class="tex-math">R=R_1^1</span>，自然数集 <span class="tex-math">\mathbb{N}</span> 是 <span class="tex-math">K</span> 的一个解释域，<span class="tex-math">\overline{R_1^1}</span>：属于整数集，现考察 <span class="tex-math">K</span> 中原子公式 <span class="tex-math">p</span>： <span class="tex-math tex-display">\forall x\,R_1^1(x)</span> 在解释域 <span class="tex-math">\mathbb{N}</span> 中解释为“所有自然数是整数”。</p>
</dd>
<dt><span>（）7.</span></dt>
<dd>
<p>若 <span class="tex-math">\varGamma\vDash p</span>，则每一个 <span class="tex-math">\varGamma</span> 的模型都满足 <span class="tex-math">p</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span> 由（P92）谓词演算 <span class="tex-math">K</span> 中语义推论的定义立刻可知。</p>
<p>（本大题答案汇总：<span class="tex-math">\checkmark\ \checkmark\ \checkmark\ \times\ \times\ \checkmark\ \checkmark</span>）</p>
</dd>
</dl>
</div>

## 二（20 分）

<div class="exam-body" v-pre>
<p>在命题演算 <span class="tex-math">L</span> 中，试分别用直接证明（根据定义直接证明）和简化证明的方法证明：<span class="tex-math">\vdash\neg\neg p\to p</span>。</p>
<p><strong>【解答】</strong> <strong>直接证明</strong></p>
<p>证明. <span class="tex-math tex-display">\begin{alignat*}
{3}
&amp;(1)\quad &amp;&amp; \neg\neg p\to((\neg\neg p\to\neg\neg p)\to\neg\neg p) &amp; \qquad &amp; \text{(L1)}\\
&amp;(2)\quad &amp;&amp; (\neg\neg p\to((\neg\neg p\to\neg\neg p)\to\neg\neg p)) &amp; &amp;\\
&amp; &amp;&amp; \quad\to((\neg\neg p\to(\neg\neg p\to\neg\neg p))\to(\neg\neg p\to\neg\neg p)) &amp; &amp; \text{(L2)}\\
&amp;(3)\quad &amp;&amp; (\neg\neg p\to(\neg\neg p\to\neg\neg p))\to(\neg\neg p\to\neg\neg p) &amp; &amp; \text{(1), (2), MP}\\
&amp;(4)\quad &amp;&amp; \neg\neg p\to(\neg\neg p\to\neg\neg p) &amp; &amp; \text{(L1)}\\
&amp;(5)\quad &amp;&amp; \neg\neg p\to\neg\neg p &amp; &amp; \text{(3), (4), MP}\\
&amp;(6)\quad &amp;&amp; \neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p) &amp; &amp; \text{(L1)}\\
&amp;(7)\quad &amp;&amp; (\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p) &amp; &amp; \text{(L3)}\\
&amp;(8)\quad &amp;&amp; ((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p)) &amp; &amp;\\
&amp; &amp;&amp; \quad\to(\neg\neg p\to((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p))) &amp; &amp; \text{(L1)}\\
&amp;(9)\quad &amp;&amp; \neg\neg p\to((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p)) &amp; &amp; \text{(7), (8), MP}\\
&amp;(10)\quad &amp;&amp; (\neg\neg p\to((\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p))) &amp; &amp;\\
&amp; &amp;&amp; \quad\to\bigl((\neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p)) &amp; &amp;\\
&amp; &amp;&amp; \quad\to(\neg\neg p\to(\neg p\to\neg\neg\neg p))\bigr) &amp; &amp; \text{(L2)}\\
&amp;(11)\quad &amp;&amp; (\neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p)) &amp; &amp;\\
&amp; &amp;&amp; \quad\to(\neg\neg p\to(\neg p\to\neg\neg\neg p)) &amp; &amp; \text{(9), (10), MP}\\
&amp;(12)\quad &amp;&amp; \neg\neg p\to(\neg p\to\neg\neg\neg p) &amp; &amp; \text{(6), (11), MP}\\
&amp;(13)\quad &amp;&amp; (\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p) &amp; &amp; \text{(L3)}\\
&amp;(14)\quad &amp;&amp; ((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p)) &amp; &amp;\\
&amp; &amp;&amp; \quad\to(\neg\neg p\to((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p))) &amp; &amp; \text{(L1)}\\
&amp;(15)\quad &amp;&amp; \neg\neg p\to((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p)) &amp; &amp; \text{(13), (14), MP}\\
&amp;(16)\quad &amp;&amp; (\neg\neg p\to((\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p))) &amp; &amp;\\
&amp; &amp;&amp; \quad\to((\neg\neg p\to(\neg p\to\neg\neg\neg p))\to(\neg\neg p\to(\neg\neg p\to p))) &amp; &amp; \text{(L2)}\\
&amp;(17)\quad &amp;&amp; (\neg\neg p\to(\neg p\to\neg\neg\neg p))\to(\neg\neg p\to(\neg\neg p\to p)) &amp; &amp; \text{(15), (16), MP}\\
&amp;(18)\quad &amp;&amp; \neg\neg p\to(\neg\neg p\to p) &amp; &amp; \text{(12), (17), MP}\\
&amp;(19)\quad &amp;&amp; (\neg\neg p\to(\neg\neg p\to p))\to((\neg\neg p\to\neg\neg p)\to(\neg\neg p\to p)) &amp; &amp; \text{(L2)}\\
&amp;(20)\quad &amp;&amp; (\neg\neg p\to\neg\neg p)\to(\neg\neg p\to p) &amp; &amp; \text{(18), (19), MP}\\
&amp;(21)\quad &amp;&amp; \neg\neg p\to p &amp; &amp; \text{(5), (20), MP}
\end{alignat*}</span> <span class="tex-math">\square</span></p>
<p><span>直接证明共 12 分，公理、MP 规则使用错误每处减 1 分，由错误的中间公式完成证明的最多减 10 分，格式错误（公式没有依据、没有标号、MP 规则没有指出相关公式）减 3 分，使用了 HS 规则（演绎定理的推论）或命题等公理与 MP 规则之外的证明手段、证明没有结束或没有得到待证公式本部分不得分</span></p>
<p><strong>简化证明</strong></p>
<p>证明. 由演绎定理，只用证 <span class="tex-math">\{\neg\neg p\}\vdash p</span>。<br />
下面是 <span class="tex-math">p</span> 从 <span class="tex-math">\{\neg\neg p\}</span> 的一个证明： <span class="tex-math tex-display">\begin{alignat*}
{3}
&amp;(1)\quad &amp;&amp; \neg\neg p &amp; \qquad &amp; \text{假定}\\
&amp;(2)\quad &amp;&amp; \neg\neg p\to(\neg\neg\neg\neg p\to\neg\neg p) &amp; &amp; \text{(L1)}\\
&amp;(3)\quad &amp;&amp; \neg\neg\neg\neg p\to\neg\neg p &amp; &amp; \text{(1), (2), MP}\\
&amp;(4)\quad &amp;&amp; (\neg\neg\neg\neg p\to\neg\neg p)\to(\neg p\to\neg\neg\neg p) &amp; &amp; \text{(L3)}\\
&amp;(5)\quad &amp;&amp; \neg p\to\neg\neg\neg p &amp; &amp; \text{(3), (4), MP}\\
&amp;(6)\quad &amp;&amp; (\neg p\to\neg\neg\neg p)\to(\neg\neg p\to p) &amp; &amp; \text{(L3)}\\
&amp;(7)\quad &amp;&amp; \neg\neg p\to p &amp; &amp; \text{(5), (6), MP}\\
&amp;(8)\quad &amp;&amp; p &amp; &amp; \text{(1), (7), MP}
\end{alignat*}</span> <span class="tex-math">\square</span></p>
<p><span>简化证明共 8 分，演绎定理等语法定理使用错误减 2 分，公理、MP 规则、命题等使用错误每处减 1 分，格式错误（公式没有依据、没有标号、HS 与 MP 规则没有指出相关公式等）减 3 分，证明没有结束或没有得到待证公式本部分不得分</span></p>
</div>

## 三（15 分）

<div class="exam-body" v-pre>
<p>在谓词演算中证明 <span class="tex-math">\vDash\forall x\,(p\to q)\to(\forall x\,p\to\forall x\,q)</span>。</p>
<p><strong>【解答】</strong> （练习 20 1-3<span class="tex-math">^\circ</span>）</p>
<p>证明. 反证，假设 <span class="tex-math">\nvDash\forall x\,(p\to q)\to(\forall x\,p\to\forall x\,q)</span>，则存在 <span class="tex-math">K</span> 的解释域 <span class="tex-math">M</span> 和 <span class="tex-math">\varphi\in\varPhi_M</span>，使得 <span class="tex-math tex-display">|\forall x\,(p\to q)\to(\forall x\,p\to\forall x\,q)|\,(\varphi)=0</span> 即有 <span class="tex-math">|\forall x\,(p\to q)|\,(\varphi)=1</span> 且 <span class="tex-math">|\forall x\,p\to\forall x\,q|\,(\varphi)=0</span>，进而有 <span class="tex-math">|\forall x\,p|\,(\varphi)=1</span> 且 <span class="tex-math">|\forall x\,q|\,(\varphi)=0</span>。</p>
<p>由 <span class="tex-math">|\forall x\,q|\,(\varphi)=0</span> 可知，存在 <span class="tex-math">\varphi</span> 的 <span class="tex-math">x</span> 变通 <span class="tex-math">\varphi'</span> 使得 <span class="tex-math">|q|\,(\varphi')=0</span>，同时由 <span class="tex-math">|\forall x\,p|\,(\varphi)=1</span> 可知，有 <span class="tex-math">|p|\,(\varphi')=1</span>。由 <span class="tex-math">|\forall x\,(p\to q)|\,(\varphi)=1</span> 可知，<span class="tex-math">|p\to q|\,(\varphi')=1</span>，这与 <span class="tex-math">|p|\,(\varphi')=1</span> 且 <span class="tex-math">|q|\,(\varphi')=0</span> 矛盾！因此假设不成立，原语义推论得证。 <span class="tex-math">\square</span></p>
<p>本题还可通过谓词演算 <span class="tex-math">K</span> 的可靠性做出证明</p>
<p>证明. 先证明 <span class="tex-math">\vdash\forall x\,(p\to q)\to(\forall x\,p\to\forall x\,q)</span>，由演绎定理，只用证 <span class="tex-math">\{\forall x\,(p\to q),\ \forall x\,p\}\vdash\forall x\,q</span>，其中除了 <span class="tex-math">x</span> 外不使用其他 Gen 变元，且 <span class="tex-math">x</span> 是不在 <span class="tex-math">\forall x\,(p\to q)</span> 或 <span class="tex-math">\forall x\,p</span> 中自由出现的。下面是 <span class="tex-math">\forall x\,q</span> 从 <span class="tex-math">\{\forall x\,(p\to q),\ \forall x\,p\}</span> 的一个证明： <span class="tex-math tex-display">\begin{alignat*}
{3}
&amp;(1)\quad &amp;&amp; \forall x\,p &amp; \qquad &amp; \text{假定}\\
&amp;(2)\quad &amp;&amp; \forall x\,p\to p &amp; &amp; \text{(K4)}\\
&amp;(3)\quad &amp;&amp; p &amp; &amp; \text{(1), (2), MP}\\
&amp;(4)\quad &amp;&amp; \forall x\,(p\to q) &amp; &amp; \text{假定}\\
&amp;(5)\quad &amp;&amp; \forall x\,(p\to q)\to(p\to q) &amp; &amp; \text{K4}\\
&amp;(6)\quad &amp;&amp; p\to q &amp; &amp; \text{(4), (5), MP}\\
&amp;(7)\quad &amp;&amp; q &amp; &amp; \text{(3), (6), MP}\\
&amp;(8)\quad &amp;&amp; \forall x\,q &amp; &amp; \text{(7), Gen}
\end{alignat*}</span> 因此 <span class="tex-math tex-display">\vdash\forall x\,(p\to q)\to(\forall x\,p\to\forall x\,q)</span> 得证，由 <span class="tex-math">K</span> 的可靠性可知 <span class="tex-math tex-display">\vDash\forall x\,(p\to q)\to(\forall x\,p\to\forall x\,q)</span> <span class="tex-math">\square</span></p>
<p><span><strong>使用语义方式进行证明：</strong>证明不正确本题不得分，证明整体正确但局部描述错误（对解释域、解释等的存在、任意描述不准确、变通概念有误）每处 3 分；<strong>通过可靠性进行证明：</strong>没有对可靠性的具体表述而直接进行形式证明的减 8 分，证明中演绎定理等语法定理使用错误减 4 分，公理、MP 规则、命题等使用错误每处减 2 分，没有关于 Gen 变元的相关表述减 5 分，格式错误（公式没有依据、没有标号、HS 与 MP 规则没有指出相关公式等）减 4 分，证明没有结束或没有得到待证公式本部分不得分</span></p>
</div>

## 四（13 分）

<div class="exam-body" v-pre>
<p>求与下列公式等价的前束合取范式，并给出求解过程： <span class="tex-math tex-display">\forall x_1\,R_1^2(x_1,x_2)\to\forall x_1\forall x_2\,R_2^2(x_1,x_2)</span></p>
<p><strong>【解答】</strong> 适当改变公式中的约束变元得到以下等价的公式 <span class="tex-math">p_1</span>： <span class="tex-math tex-display">p_1=\forall x_1\,R_1^2(x_1,x_2)\to\forall x_3\forall x_4\,R_2^2(x_3,x_4)</span> 从 <span class="tex-math">p_1</span> 出发，反复利用 P77 命题 2-2<span class="tex-math">^\circ</span> 和 2-3<span class="tex-math">^\circ</span>，得到以下的等价公式： <span class="tex-math tex-display">\begin{align*}
p_2&amp;=\forall x_3\,\bigl(\forall x_1\,R_1^2(x_1,x_2)\to\forall x_4\,R_2^2(x_3,x_4)\bigr)\\
p_3&amp;=\forall x_3\forall x_4\,\bigl(\forall x_1\,R_1^2(x_1,x_2)\to R_2^2(x_3,x_4)\bigr)\\
p_4&amp;=\forall x_3\forall x_4\exists x_1\,\bigl(R_1^2(x_1,x_2)\to R_2^2(x_3,x_4)\bigr)\\
p_5&amp;=\forall x_3\forall x_4\exists x_1\,\bigl(\neg R_1^2(x_1,x_2)\vee R_2^2(x_3,x_4)\bigr)
\end{align*}</span> <span class="tex-math">p_5</span> 即所求（注意到量词后的部分是只有一个析取支的合取范式）。<br />
以下公式也是与原公式等价的前束合取范式： <span class="tex-math tex-display">\begin{align*}
p_6&amp;=\forall x_4\forall x_3\exists x_1\,\bigl(\neg R_1^2(x_1,x_2)\vee R_2^2(x_3,x_4)\bigr)\\
p_7&amp;=\exists x_1\forall x_3\forall x_4\,\bigl(\neg R_1^2(x_1,x_2)\vee R_2^2(x_3,x_4)\bigr)\\
p_8&amp;=\exists x_1\forall x_4\forall x_3\,\bigl(\neg R_1^2(x_1,x_2)\vee R_2^2(x_3,x_4)\bigr)
\end{align*}</span> 同时从 <span class="tex-math">p_4</span> 出发，以 <span class="tex-math">R_1^2(x_1,x_2)</span> 和 <span class="tex-math">R_2^2(x_3,x_4)</span> 为原子命题变元，由命题演算公式中 <span class="tex-math">x_1\to x_2</span> 的等值主合取范式及代换定理可得原公式还等价于 <span class="tex-math tex-display">\begin{align*}
p_9={}&amp;\forall x_3\forall x_4\exists x_1\,\Bigl(\bigl(\neg R_1^2(x_1,x_2)\vee\neg R_2^2(x_3,x_4)\bigr)\\
&amp;\quad\wedge\bigl(R_1^2(x_1,x_2)\vee\neg R_2^2(x_3,x_4)\bigr)\wedge\bigl(R_1^2(x_1,x_2)\vee R_2^2(x_3,x_4)\bigr)\Bigr)
\end{align*}</span></p>
<p><span>没有得到最终结果或得到与原公式不等价的公式本题不得分（若求解步骤部分正确可酌情给分），缺少必要的求解过程减 10 分，前束合取范式格式不正确（包括：量词不是前束的、前束量词前存在否定词、范式不是合取的等）减 8 分，求解过程中命题使用不正确每处减 1 分</span></p>
</div>

## 五（16 分）

<div class="exam-body" v-pre>
<p>甲、乙、丙、丁四人参加离散数学考试后，A、B、C 三人猜测考试结果。A 说：“丙第一，乙第二”，B 说：“丙第二，丁第三”，C 说：“甲第二，丁第四”。结果每人都猜对了一半，假设无并列名次，问甲、乙、丙、丁的实际名次如何？</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">x_i</span>，<span class="tex-math">i=1,2,\cdots,6</span> 分别表示“甲第二”、“乙第二”、“丙第一”、“丙第二”、“丁第三”、“丁第四”，题设条件可形式化为 <span class="tex-math tex-display">\bigl\{x_3\nleftrightarrow x_2,\ x_4\nleftrightarrow x_5,\ x_1\nleftrightarrow x_6,\ \neg(x_1\wedge x_2\wedge x_4),\ \neg(x_3\wedge x_4),\ \neg(x_5\wedge x_6)\bigr\}</span> 解如下的真值方程组 (1)<span class="tex-math">\sim</span>(8) <span class="tex-math tex-display">\begin{alignat*}
{2}
&amp;(1)\qquad &amp; v_3\nleftrightarrow v_2&amp;=1\\
&amp;(2) &amp; v_4\nleftrightarrow v_5&amp;=1\\
&amp;(3) &amp; v_1\nleftrightarrow v_6&amp;=1\\
&amp;(4) &amp; \neg(v_1\wedge v_2)&amp;=1\\
&amp;(5) &amp; \neg(v_1\wedge v_4)&amp;=1\\
&amp;(6) &amp; \neg(v_2\wedge v_4)&amp;=1\\
&amp;(7) &amp; \neg(v_3\wedge v_4)&amp;=1\\
&amp;(8) &amp; \neg(v_5\wedge v_6)&amp;=1
\end{alignat*}</span> 试取 <span class="tex-math">v_2=1</span>，由 (1)、(4) 及 (6) 可知，<span class="tex-math">v_3=0</span>, <span class="tex-math">v_1=0</span>, <span class="tex-math">v_4=0</span>，分别代入 (2) 及 (3) 可知，<span class="tex-math">v_5=1</span>, <span class="tex-math">v_6=1</span>，代入 (8) 得 <span class="tex-math tex-display">\begin{alignat*}
{2}
&amp;(9)\qquad &amp; \neg(v_5\wedge v_6)&amp;=0
\end{alignat*}</span> (8) 与 (9) 矛盾。改取 <span class="tex-math">v_2=0</span>，由 (1) 可知，<span class="tex-math">v_3=1</span>，代入 (7) 可知 <span class="tex-math">v_4=0</span>，代入 (2) 可知 <span class="tex-math">v_5=1</span>，代入 (8) 可知 <span class="tex-math">v_6=0</span>，代入 (3) 可知 <span class="tex-math">v_1=1</span>，分别代入 (4)、(5)、(6) 均成立。得到方程组 (1)<span class="tex-math">\sim</span>(8) 的一个解 <span class="tex-math">(1,0,1,0,1,0)</span>，这说明“甲是第二”、“乙不是第二”、“丙是第一”、“丙不是第二”、“丁是第三”、“丁不是第四”，即甲、乙、丙、丁的实际名次为丙第一、甲第二、丁第三、乙第四。</p>
<p><span>没有对题设做详细的形式化描述而直接得到形式化结果减 4 分，形式化原问题不完整或不正确减 6 分，形式化语义上求解有误减 2 分，没有得到正确结果减 10 分。</span></p>
</div>

## 六（15 分）

<div class="exam-body" v-pre>
<p>下述推理是否有效？为什么？</p>
<blockquote>
<p>所有羊都吃草；<br />
所有死羊都不吃草；<br />
所以，所有死羊都不是羊。</p>
</blockquote>
<p><strong>【解答】</strong> 推理有效。在解释域</p>
<blockquote>
<p><span class="tex-math">M</span>：所有生物个体<span class="tex-math">\overline{R_1^1}</span>：羊（的集合）<br />
<span class="tex-math">\overline{R_2^1}</span>：死羊（的集合）<br />
<span class="tex-math">\overline{R_3^1}</span>：吃草（生物的集合）</p>
</blockquote>
<p>上，题述推理可以形式化为 <span class="tex-math tex-display">\bigl\{\forall x\,\bigl(R_1^1(x)\to R_3^1(x)\bigr),\ \forall x\,\bigl(R_2^1(x)\to\neg R_3^1(x)\bigr)\bigr\}\vdash\forall x\,\bigl(R_2^1(x)\to\neg R_1^1(x)\bigr)</span> 以下公式从 <span class="tex-math">\{\forall x\,(R_1^1(x)\to R_3^1(x)),\ \forall x\,(R_2^1(x)\to\neg R_3^1(x))\}</span> 可证 <span class="tex-math tex-display">\begin{alignat*}
{3}
&amp;(1)\quad &amp;&amp; \forall x\,\bigl(R_1^1(x)\to R_3^1(x)\bigr) &amp; \qquad &amp; \text{假定}\\
&amp;(2)\quad &amp;&amp; \forall x\,\bigl(R_1^1(x)\to R_3^1(x)\bigr)\to\bigl(R_1^1(x)\to R_3^1(x)\bigr) &amp; &amp; \text{(K4)}\\
&amp;(3)\quad &amp;&amp; R_1^1(x)\to R_3^1(x) &amp; &amp; \text{(1), (2), MP}\\
&amp;(4)\quad &amp;&amp; \bigl(R_1^1(x)\to R_3^1(x)\bigr)\to\bigl(\neg R_3^1(x)\to\neg R_1^1(x)\bigr) &amp; &amp; \text{换位律}\\
&amp;(5)\quad &amp;&amp; \neg R_3^1(x)\to\neg R_1^1(x) &amp; &amp; \text{(3), (4), MP}\\
&amp;(6)\quad &amp;&amp; \forall x\,\bigl(R_2^1(x)\to\neg R_3^1(x)\bigr) &amp; &amp; \text{假定}\\
&amp;(7)\quad &amp;&amp; \forall x\,\bigl(R_2^1(x)\to\neg R_3^1(x)\bigr)\to\bigl(R_1^1(x)\to\neg R_3^1(x)\bigr) &amp; &amp; \text{(K4)}\\
&amp;(8)\quad &amp;&amp; R_2^1(x)\to\neg R_3^1(x) &amp; &amp; \text{(6), (7), MP}\\
&amp;(9)\quad &amp;&amp; R_2^1(x)\to\neg R_1^1(x) &amp; &amp; \text{(5), (8), HS}\\
&amp;(10)\quad &amp;&amp; \forall x\,\bigl(R_2^1(x)\to\neg R_1^1(x)\bigr) &amp; &amp; \text{(9), Gen}
\end{alignat*}</span> <span class="exam-errata">（勘误：第 (7) 行后件中的 <span class="tex-math">R_1^1(x)</span> 疑为 <span class="tex-math">R_2^1(x)</span>，即应为 <span class="tex-math">\forall x\,(R_2^1(x)\to\neg R_3^1(x))\to(R_2^1(x)\to\neg R_3^1(x))</span>）</span></p>
<p>证明中除了 <span class="tex-math">x</span> 没有使用其他 Gen 变元。由 <span class="tex-math">K</span> 的可靠性，有 <span class="tex-math tex-display">\bigl\{\forall x\,\bigl(R_1^1(x)\to R_3^1(x)\bigr),\ \forall x\,\bigl(R_2^1(x)\to\neg R_3^1(x)\bigr)\bigr\}\vDash\forall x\,\bigl(R_2^1(x)\to\neg R_1^1(x)\bigr)</span> 因此推理是有效的。</p>
<p><span>没有对题设做详细的形式化描述而直接得到形式化结果减 4 分，形式化原问题不完整或不正确减 6 分，证明中演绎定理等语法定理使用错误减 4 分，公理、MP 规则、命题等使用错误每处减 2 分，没有关于 Gen 变元的相关表述减 3 分，格式错误（公式没有依据、没有标号、HS 与 MP 规则没有指出相关公式等）减 4 分，证明没有结束或没有得到待证公式减 6 分，判断错误减 10 分（对错误结果言之有理可酌情减 5 到 10 分）。</span></p>
</div>
