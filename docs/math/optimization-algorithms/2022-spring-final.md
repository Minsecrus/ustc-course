---
title: "2022 年春季学期最优化算法期末试卷"
---

# 2022 年春季学期最优化算法期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/optimization-algorithms/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/optimization-algorithms/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/optimization-algorithms/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/optimization-algorithms/raw/2022-spring-final.pdf)

</div>

## （凸优化部分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 QCQP 都是 SOCP</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明对于 <span class="tex-math">c</span>-强凸函数 <span class="tex-math">f\colon\mathbb{R}^d\to\mathbb{R}</span>，<span class="tex-math">\forall\, w\in\mathbb{R}^d</span>， <span class="tex-math tex-display">f(w)-\inf f\le\frac{1}{2c}\|\nabla f(w)\|^2</span></p>
</dd>
</dl>
</div>

## （稀疏优化部分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\min_x\Bigl(\|x\|_p+\frac{1}{2\tau}\|z-x\|_2^2\Bigr)</span> 的解</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>默写 ADMM 算法</p>
</dd>
</dl>
</div>

## （机器学习中的优化部分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>证明</p>
<div class="slidethm">
<p><span>Strongly Convex Objective, Diminishing Stepsizes</span> <em>Under the assumptions of Lipschitz-continuous objective gradients, first and second moment limits and strong convexity, suppose that SG method is run with a step size sequence such that, for all <span class="tex-math">k\in\mathbb{N}</span>, <span class="tex-math tex-display">\begin{equation}
\alpha_k=\frac{\beta}{\gamma+k}\ \text{for some } \beta&gt;\frac{1}{c\mu}\ \text{and } \gamma&gt;0 \ \text{such that } \alpha_0\leqslant\frac{\mu}{LM_G}. \tag{123}
\end{equation}</span> Then, for all <span class="tex-math">k\in\mathbb{N}</span>, the expected optimality gap satisfies <span class="tex-math tex-display">\begin{equation}
E\left[F(w_k)-F_*\right]\leqslant\frac{\nu}{\gamma+k}, \tag{124}
\end{equation}</span> where <span class="tex-math tex-display">\begin{equation}
\nu:=\max\left\{\frac{\beta^2LM}{2(\beta c\mu-1)},(\gamma+1)\bigl(F(w_1)-F_*\bigr)\right\}. \tag{125}
\end{equation}</span></em></p>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>证明</p>
<div class="slidethm">
<p><span>Strongly Convex Objective, Noise Reduction</span> <em>Under the assumptions of Lipschitz-continuous objective gradients and first and second moment limits and strong convexity, but with <span class="upright">(116)</span> refined to the existence of constants <span class="tex-math">M\geqslant 0</span> and <span class="tex-math">\zeta\in(0,1)</span> such that <span class="tex-math tex-display">\begin{equation}
\mathit{Var}_{\xi_k}\bigl[g(w_k,\xi_k)\bigr]\leqslant M\zeta^{k-1},\quad\forall k\in\mathbb{N}. \tag{131}
\end{equation}</span> In addition, suppose that the SG method is run with a fixed stepsize, <span class="tex-math">\alpha_k=\overline{\alpha}</span> satisfying <span class="tex-math tex-display">\begin{equation}
0&lt;\overline{\alpha}\leqslant\min\left\{\frac{\mu}{L\mu_G^2},\frac{1}{c\mu}\right\}. \tag{132}
\end{equation}</span></em></p>
</div>
</dd>
</dl>
</div>
