---
title: "2023 年春季学期数理逻辑期末试卷（回忆版）及参考解答"
---

# 2023 年春季学期数理逻辑期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/cs/mathematical-logic/2023-spring-final) / [答案](/cs/mathematical-logic/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/mathematical-logic/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/raw/2023-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/mathematical-logic/raw/2023-spring-final-2.jpg)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>说明：第一大题题干据原卷照片校订，答案取自该照片文件名所附答案（“134 错，其他对”）；第二至六大题为回忆版，无答案。</p>
</div>
</div>

## 一、判断题（21）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>永真公式不是可满足公式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>命题演算中的任何公式都有唯一的主合取范式或主析取范式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>生活中所有的推理过程都能在命题演算 <span class="tex-math">L</span> 或谓词演算 <span class="tex-math">K</span> 中进行形式化。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>用项 <span class="tex-math">u</span> 去替换项 <span class="tex-math">t</span> 中自由出现的变元 <span class="tex-math">x</span> 后，所得项 <span class="tex-math">t'</span> 中可能存在约束出现的变元。</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>给定解释域 <span class="tex-math">M</span>，存在不同的项解释 <span class="tex-math">\varphi</span> 和 <span class="tex-math">\psi</span>，使得 <span class="tex-math">\varphi(c)=\psi(c)</span>，其中 <span class="tex-math">c</span> 为 <span class="tex-math">K</span> 中的个体常元。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>公式 <span class="tex-math">\forall x_2(\exists x_1R_1^2(x_1,x_2)\to\neg R_1^2(x_1,x_2))</span> 中的 <span class="tex-math">x_1</span> 是自由变元。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>项 <span class="tex-math">f_1^2(x_1,x_3)</span> 对公式 <span class="tex-math">\forall x_2(\exists x_1R_1^2(x_1,x_2)\to\neg R_1^2(x_1,x_2))</span> 中的 <span class="tex-math">x_1</span> 是自由的。</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span></p>
</dd>
</dl>
</div>

## 二、（15）

<div class="exam-body" v-pre>
<p>某高校要从 <span class="tex-math">A, B, C, D, E</span> 中选派几名学生支教，必须满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 去，<span class="tex-math">B</span> 也去。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">D, E</span> 中必去一人。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">B, C</span> 中去且只去一人。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">C, D</span> 同去或同不去。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若 <span class="tex-math">E</span> 去，则 <span class="tex-math">A, B</span> 同去。</p>
</dd>
</dl>
<p>问如何派人。</p>
</div>

## 三、

<div class="exam-body" v-pre>
<p>在命题演算 <span class="tex-math">L</span> 中：分别用直接证明和演绎定理写出下面定理的证明过程： <span class="tex-math tex-display">\vdash (p \to (q \to r)) \to (q \to (p \to r))</span></p>
</div>

## 四、

<div class="exam-body" v-pre>
<p>在谓词演算中证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\{\forall x_1 \forall x_2\, R_1^2(x_1, x_2)\} \vdash \forall x_1\, R_1^2(x_1, x_1)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall x\, (p \to q) \to (\exists x\, p \to \exists x\, q)</span>。</p>
</dd>
</dl>
</div>

## 五、

<div class="exam-body" v-pre>
<p>求出与下列公式等价的前束合取范式，并给出求解过程。 <span class="tex-math tex-display">(\forall x_1 \forall x_2\, R_1^2(x_1, x_2) \to \neg \exists x_2\, R_1^1(x_2)) \to \forall x_1 \forall x_2\, R_2^2(x_1, x_2)</span></p>
</div>

## 六、

<div class="exam-body" v-pre>
<p>证明下列推理。</p>
<blockquote>
<p>每个喜欢运动的人不喜欢喝咖啡。<br />
每个人或喜欢喝咖啡或喜欢喝茶。<br />
有人不喜欢喝茶。<br />
所以：有人不喜欢运动。<br />
（个体域为人类集合）</p>
</blockquote>
</div>
