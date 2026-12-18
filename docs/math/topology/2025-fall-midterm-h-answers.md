---
title: "2025 年秋季学期拓扑学（H）期中试卷参考解答"
---

# 2025 年秋季学期拓扑学（H）期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2025-fall-midterm-h) / **答案** / [试题+答案](/math/topology/2025-fall-midterm-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2025-fall-midterm-h-answers.pdf) · [⬇️ 下载 PDF（37 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2025-fall-midterm-h-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2025-fall-midterm-h/2025-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2025-fall-midterm-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>True</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>False</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>True</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>False</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>True</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>False</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>False</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>True</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>First we prove that <span class="tex-math">X</span> is path-connected. (10 points)</p>
<p>(Proof 1) By a theorem on the textbook, any connected open subset of <span class="tex-math">\mathbb{R}^n</span> is path-connected.</p>
<p>(Proof 2) Fix <span class="tex-math">x\in X</span> and define <span class="tex-math">A=\{y\in X,\ y \text{ can be path-connected to } x\}</span>. Then <span class="tex-math">A</span> and <span class="tex-math">X\setminus A</span> are open. So <span class="tex-math">X=A</span>.</p>
<p>(Proof 3) <span class="tex-math">X</span> is locally path-connected. So connected implies path-connected.</p>
<p>Then we prove that <span class="tex-math">X\times Y</span> is path-connected. (10 points)</p>
<p>(Proof 1) For any <span class="tex-math">(x_1,y_1),(x_2,y_2)\in X\times Y</span>, if <span class="tex-math">\gamma_1</span> is a path from <span class="tex-math">x_1</span> to <span class="tex-math">x_2</span>, <span class="tex-math">\gamma_2</span> is a path from <span class="tex-math">y_1</span> to <span class="tex-math">y_2</span>. Then <span class="tex-math">\gamma(t)=(\gamma_1(t),\gamma_2(t))</span> is a path from <span class="tex-math">(x_1,y_1)</span> to <span class="tex-math">(x_2,y_2)</span>.</p>
<p>(Proof 2) For any <span class="tex-math">(x_1,y_1),(x_2,y_2)\in X\times Y</span>, if <span class="tex-math">\gamma_1</span> is a path from <span class="tex-math">x_1</span> to <span class="tex-math">x_2</span>, <span class="tex-math">\gamma_2</span> is a path from <span class="tex-math">y_1</span> to <span class="tex-math">y_2</span>. Then <span class="tex-math">\gamma(t)=(\gamma_1(2t),y_1)</span>, <span class="tex-math">t\in[0,\frac12]</span>, <span class="tex-math">\gamma(t)=(x_2,\gamma_2(2t-1))</span>, <span class="tex-math">t\in[\frac12,1]</span> is a path from <span class="tex-math">(x_1,y_1)</span> to <span class="tex-math">(x_2,y_2)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">x\sim x</span> because <span class="tex-math">x=1\cdot x</span>. (1 point) If <span class="tex-math">x\sim y</span>, then <span class="tex-math">x=\lambda\cdot y</span>, so <span class="tex-math">y=\frac{1}{\lambda}x</span>, so <span class="tex-math">y\sim x</span>. (2 points) If <span class="tex-math">x\sim y</span>, <span class="tex-math">y\sim z</span>, then <span class="tex-math">x=\lambda y</span>, <span class="tex-math">y=\mu z</span>, so <span class="tex-math">x=\lambda\mu z</span>. (2 points)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>(Proof 1) Suppose <span class="tex-math">[x]\neq[y]</span> are two points in <span class="tex-math">X</span>. Then <span class="tex-math">x,y\in\mathbb{C}^2\setminus\{0\}</span>. Define <span class="tex-math">U_x=\{z\in\mathbb{C}^2\setminus\{0\},\ |(z,x)|&gt;(1-\epsilon)|z||x|\}</span>, and <span class="tex-math">U_y=\{z\in\mathbb{C}^2\setminus\{0\},\ |(z,y)|&gt;(1-\epsilon)|z||y|\}</span>. Then for sufficiently small <span class="tex-math">\epsilon</span>, <span class="tex-math">U_x\cap U_y=\emptyset</span>. Let <span class="tex-math">\pi</span> be the map from <span class="tex-math">\mathbb{C}^2\setminus\{0\}</span> to <span class="tex-math">X</span>. Then <span class="tex-math">U_x=\pi^{-1}(\pi(U_x))</span> is open. So <span class="tex-math">\pi(U_x)</span> is open. Similarly, <span class="tex-math">\pi(U_y)</span> is open. We also know that <span class="tex-math">[x]\in\pi(U_x)</span>, <span class="tex-math">[y]\in\pi(U_y)</span>, and <span class="tex-math">\pi(U_x)\cap\pi(U_y)=\emptyset</span>. So <span class="tex-math">X</span> is Hausdorff.</p>
<p>(Proof 2) Suppose <span class="tex-math">[x]\neq[y]</span> are two points in <span class="tex-math">X</span>. If <span class="tex-math">x,y\neq[(1,0)]</span>, then there exists <span class="tex-math">a\neq b\in\mathbb{C}</span> such that <span class="tex-math">[x]=[(a,1)]</span>, and <span class="tex-math">[y]=[(b,1)]</span>. Then we pick <span class="tex-math">r&gt;0</span> small such that <span class="tex-math">B(a,r)\cap B(b,r)=\emptyset</span>. Then <span class="tex-math">U=\{(z_1,z_2)\in\mathbb{C}^2\setminus\{0\},\ z_1/z_2\in B(a,r)\}</span>, and <span class="tex-math">V=\{(z_1,z_2)\in\mathbb{C}^2\setminus\{0\},\ z_1/z_2\in B(b,r)\}</span> are open, <span class="tex-math">U=\pi^{-1}(\pi(U))</span>, and <span class="tex-math">V=\pi^{-1}(\pi(V))</span>. So <span class="tex-math">\pi(U)</span> and <span class="tex-math">\pi(V)</span> are the required open sets. If <span class="tex-math">x=[(1,0)]</span>, and <span class="tex-math">y=[(b,1)]</span>, then we pick <span class="tex-math">r&gt;0</span> small such that <span class="tex-math">\{z\in\mathbb{C},\ |z|&gt;\frac1r\}\cap B(b,r)=\emptyset</span>. Then we choose <span class="tex-math">U=\{(z_1,z_2)\in\mathbb{C}^2\setminus\{0\},\ |z_2/z_1|&lt;r\}</span> instead.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\emptyset\in\mathcal{O}(Y)</span> because <span class="tex-math">\emptyset\in\mathcal{O}(\mathbb{C})</span>. (1 point)</p>
<p><span class="tex-math">Y\in\mathcal{O}(Y)</span> because <span class="tex-math">Y=(\mathbb{C}\setminus\emptyset)\cup\{\infty\}</span>, and <span class="tex-math">\emptyset</span> is compact. (1 point)</p>
<p>For any <span class="tex-math">O_i\in\mathcal{O}(Y)</span>, <span class="tex-math">i\in I</span>, if <span class="tex-math">O_i</span> are all in <span class="tex-math">\mathcal{O}(\mathbb{C})</span>, then <span class="tex-math">\cup_iO_i\in\mathcal{O}(\mathbb{C})</span>. If all of <span class="tex-math">O_i=(\mathbb{C}\setminus K_i)\cup\{\infty\}</span>, then <span class="tex-math">\cup_iO_i=(\mathbb{C}\setminus\cap_iK_i)\cup\{\infty\}</span>. <span class="tex-math">K_i</span> are closed and bounded, so their intersection is also closed and bounded, so compact. In the rest cases, we take the union of <span class="tex-math">O_i\mathcal{O}(\mathbb{C})</span> to get <span class="tex-math">O\in\mathcal{O}(\mathbb{C})</span>, we take the union of <span class="tex-math">O_i=(\mathbb{C}\setminus K_i)\cup\{\infty\}</span> to get <span class="tex-math">(\mathbb{C}\setminus K)\cup\{\infty\}</span>. Then <span class="tex-math">\cup_iO_i=O\cup(\mathbb{C}\setminus K)\cup\{\infty\}=(\mathbb{C}\setminus(K\setminus O))\cup\{\infty\}</span>. Since <span class="tex-math">O</span> is open, <span class="tex-math">\mathbb{C}\setminus O</span> is closed, so <span class="tex-math">K\setminus O=K\cap(\mathbb{C}\setminus O)</span> is closed and bounded. (2 points)</p>
<p>For all <span class="tex-math">U,V\in\mathcal{O}(Y)</span>, if they are all in <span class="tex-math">\mathcal{O}(\mathbb{C})</span>, then their intersection is in <span class="tex-math">\mathcal{O}(\mathbb{C})</span>. If <span class="tex-math">U\in\mathcal{O}(\mathbb{C})</span>, <span class="tex-math">V=(\mathbb{C}\setminus K)\cup\{\infty\}</span>, then <span class="tex-math">U\cap V=U\cap(\mathbb{C}\setminus K)\in\mathcal{O}(\mathbb{C})</span>. If <span class="tex-math">U=(\mathbb{C}\setminus K_1)\cup\{\infty\}</span>, <span class="tex-math">V=(\mathbb{C}\setminus K_2)\cup\{\infty\}</span>, then <span class="tex-math">U\cap V=(\mathbb{C}\setminus(K_1\cup K_2))\cup\{\infty\}</span>. <span class="tex-math">K_1\cup K_2</span> is also bounded and closed, so compact. (1 point)</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Suppose that <span class="tex-math">Y=\cup_{i\in I}O_i</span>, then there exists <span class="tex-math">i_0</span> such that <span class="tex-math">\infty\in U_{i_0}</span>. Then <span class="tex-math">U_{i_0}=(\mathbb{C}\setminus K)\cup\{\infty\}</span> for <span class="tex-math">K</span> compact. Then <span class="tex-math">K</span> is covered by <span class="tex-math">O_i\cap\mathbb{C}</span>. Since <span class="tex-math">O_i\cap\mathbb{C}\in\mathcal{O}(\mathbb{C})</span>, we see that there is a finite subcover <span class="tex-math">K\subset\cup_{j=1}^n(O_{i_j}\cap\mathbb{C})</span>. Then <span class="tex-math">Y=\cup_{j=1}^nO_{i_j}\cup O_{i_0}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>First, <span class="tex-math">f</span> is injective. (1 point)</p>
<p>Then <span class="tex-math">f</span> is surjective. (1 point)</p>
<p>Since <span class="tex-math">Y</span> is compact, and <span class="tex-math">X</span> is Hausdorff, it suffices to prove that <span class="tex-math">f</span> is continuous. (2 points)</p>
<p><span class="tex-math">Y=\mathbb{C}\cup U</span>, where <span class="tex-math">U=(\mathbb{C}\setminus\{0\})\cup\{\infty\}</span>. The map <span class="tex-math">f_1:\mathbb{C}\to\mathbb{C}^2\setminus\{0\}</span> defined by <span class="tex-math">f(z)=(z,1)</span> is continuous, so <span class="tex-math">\pi\circ f_1</span> is continous. The map <span class="tex-math">f_2:U\to\mathbb{C}^2\setminus\{0\}</span> defined by <span class="tex-math">f(z)=(1,\frac1z)</span>, <span class="tex-math">z\neq\infty</span>, and <span class="tex-math">f(\infty)=(1,0)</span> is also continous, so <span class="tex-math">\pi\circ f_2</span> is also continous. Since <span class="tex-math">\mathbb{C}</span> and <span class="tex-math">U</span> are all open in <span class="tex-math">Y</span>. By the glueing lemma, the glue of <span class="tex-math">\pi\circ f_1</span> with <span class="tex-math">\pi\circ f_2</span>, which is <span class="tex-math">f</span>, is continous. (6 points)</p>
<p>There are many different proves of the continuity of <span class="tex-math">f</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
