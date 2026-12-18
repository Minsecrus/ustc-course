---
title: "第 5 届全国大学生数学竞赛决赛（非数学类）试卷参考解答"
---

# 第 5 届全国大学生数学竞赛决赛（非数学类）试卷参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-final-nonmath) / **答案** / [试题+答案](/math/cmc/cmc-05-final-nonmath-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-nonmath-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-nonmath-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-nonmath/cmc-05-final-nonmath.tex) · [🗂️ 原合集（第 72-73 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 384-388 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、解答下列各题（本题共 28 分，每小题 7 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>【解法一】原式 <span class="tex-math">\displaystyle=\int_0^{2\pi}\frac{\sin^2t}{t^2}\,\mathrm{d}t\int_0^t x\,\mathrm{d}x=\frac12\int_0^{2\pi}\sin^2t\,\mathrm{d}t=2\int_0^{\frac{\pi}{2}}\sin^2t\,\mathrm{d}t=\frac{\pi}{2}</span>.</p>
<p>【解法二】令 <span class="tex-math">f(x)=\displaystyle\int_x^{2\pi}\frac{\sin^2t}{t^2}\,\mathrm{d}t</span>，则 <span class="tex-math">f'(x)=-\dfrac{\sin^2x}{x^2}</span> 且 <span class="tex-math">f(2\pi)=0</span>. <span class="tex-math tex-display">\begin{align*}
  \text{原式}&amp;=\int_0^{2\pi}xf(x)\,\mathrm{d}x=\left[\frac12x^2f(x)\right]_0^{2\pi}-\frac12\int_0^{2\pi}x^2f'(x)\,\mathrm{d}x\\
  &amp;=\frac12\int_0^{2\pi}x^2\frac{\sin^2x}{x^2}\,\mathrm{d}x=\frac12\int_0^{2\pi}\sin^2x\,\mathrm{d}x=\frac{\pi}{2}.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle I=\int_0^1 f(x)\,\mathrm{d}x=\int_0^1 f(x)\frac{\sqrt{1+x^2}}{\sqrt{1+x^2}}\,\mathrm{d}x</span> <span class="tex-math tex-display">\begin{align*}
  &amp;\le\left(\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d}x\right)^{1/2}\left(\int_0^1\frac{1}{1+x^2}\,\mathrm{d}x\right)^{1/2}
  =\left(\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d}x\right)^{1/2}\left(\frac{\pi}{4}\right)^{1/2}
\end{align*}</span> <span class="tex-math">\displaystyle\int_0^1\bigl(1+x^2\bigr)f^2(x)\,\mathrm{d}x\ge\frac{4}{\pi}</span>，取 <span class="tex-math">f(x)=\dfrac{4}{\pi\bigl(1+x^2\bigr)}</span> 即可.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由两方程定义的曲面在 <span class="tex-math">P_0(x_0,y_0,z_0)</span> 的切面分别为 <span class="tex-math tex-display">\begin{gather*}
  F_x(P_0)(x-x_0)+F_y(P_0)(y-y_0)+F_z(P_0)(z-z_0)=0,\\
  G_x(P_0)(x-x_0)+G_y(P_0)(y-y_0)+G_z(P_0)(z-z_0)=0.
\end{gather*}</span> 上述两切面的交线就是 <span class="tex-math">\Gamma</span> 在 <span class="tex-math">P_0</span> 点的切线，该切线在 <span class="tex-math">xOy</span> 面上的投影就是 <span class="tex-math">S</span> 过 <span class="tex-math">(x_0,y_0)</span> 的切线. 消去 <span class="tex-math">z-z_0</span>，有 <span class="tex-math tex-display">\bigl(F_xG_z-G_xF_z\bigr)_{P_0}(x-x_0)+\bigl(F_yG_z-G_yF_z\bigr)_{P_0}(y-y_0)=0.</span> 这里 <span class="tex-math">x-x_0</span> 的系数 <span class="tex-math">\dfrac{\partial(F,G)}{\partial(x,z)}\neq 0</span>，故上式是一条直线的方程，就是所求的切线.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>由关系式 <span class="tex-math tex-display">\begin{gather*}
  AB=A-B+E\ \Rightarrow\ (A+E)(B-E)=0.\\
  \Rightarrow\ \mathit{rank}(A+B)\le\mathit{rank}(A+E)+\mathit{rank}(B-E)\le 3
\end{gather*}</span> 因为 <span class="tex-math">\mathit{rank}(A+B)=3</span>，所以 <span class="tex-math tex-display">\mathit{rank}(A+E)+\mathit{rank}(B-E)=3.</span> 又 <span class="tex-math">\mathit{rank}(A+E)\ge 2</span>，考虑到 <span class="tex-math">B</span> 非单位，所以 <span class="tex-math">\mathit{rank}(B-E)\ge 1</span>，只有 <span class="tex-math">\mathit{rank}(A+E)=2</span>. <span class="tex-math tex-display">A+E=\begin{pmatrix}2 &amp; 2 &amp; 1\\ 3 &amp; 5 &amp; a\\ 1 &amp; 2 &amp; 3\end{pmatrix}\to
  \begin{pmatrix}0 &amp; -2 &amp; -5\\ 0 &amp; -1 &amp; a-9\\ 1 &amp; 2 &amp; 3\end{pmatrix}\to
  \begin{pmatrix}0 &amp; 0 &amp; 13-2a\\ 0 &amp; -1 &amp; a-9\\ 1 &amp; 2 &amp; 3\end{pmatrix}</span> 从而 <span class="tex-math">a=\dfrac{13}{2}</span>.</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>由泰勒公式 <span class="tex-math tex-display">\begin{gather*}
  f(x+h)=f(x)+f'(x)h+\frac{f''(x)}{2}h^2+\frac{f'''(x)}{6}h^3+\frac{f^{(4)}(\xi)}{24}h^4 \qquad\text{(1)}\\
  f''(x+\theta h)=f''(x)+f'''(x)\theta h+\frac{f^{(4)}(\eta)}{2}\theta^2h^2 \qquad\text{(2)}
\end{gather*}</span> 其中 <span class="tex-math">\xi</span> 介于 <span class="tex-math">x</span> 与 <span class="tex-math">x+h</span> 之间，<span class="tex-math">\eta</span> 介于 <span class="tex-math">x</span> 与 <span class="tex-math">x+\theta h</span> 之间，由 (1)(2) 式和已知条件 <span class="tex-math tex-display">f(x+h)=f(x)+f'(x)h+\frac{f''(x+\theta h)}{2}h^2</span> 可得 <span class="tex-math">4(1-3\theta)f'''(x)=\bigl[6f^{(4)}(\eta)\theta^2-f^{(4)}(\xi)\bigr]h</span>.</p>
<p>当 <span class="tex-math">\theta\neq\dfrac13</span> 时，令 <span class="tex-math">h\to 0</span> 得 <span class="tex-math">f'''(x)=0</span>，此时 <span class="tex-math">f</span> 是不超过二次的多项式；</p>
<p>当 <span class="tex-math">\theta=\dfrac13</span> 时，有 <span class="tex-math">\dfrac23f^{(4)}(\eta)=f^{(4)}(\xi)</span>. 令 <span class="tex-math">h\to 0</span>，注意到 <span class="tex-math">\xi\to x,\ \eta\to x</span>，有 <span class="tex-math">f^{(4)}(x)=0</span>，此时 <span class="tex-math">f</span> 是不超过三次的多项式.</p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>由题设可知 <span class="tex-math">f'(0)=-1</span>，则所给方程可变形为 <span class="tex-math">(1+x)f'(x)+(1+x)f(x)-\displaystyle\int_0^x f(t)\,\mathrm{d}t=0</span>，两端关于 <span class="tex-math">x</span> 求导并整理得 <span class="tex-math tex-display">(1+x)f''(x)+(2+x)f'(x)=0</span> 这是一个可降阶的二阶微分方程，可用分离变量法求得 <span class="tex-math">f'(x)=\dfrac{C\mathrm{e}^{-x}}{1+x}</span>.</p>
<p>由 <span class="tex-math">f'(0)=-1</span> 得 <span class="tex-math">C=-1</span>，即 <span class="tex-math">f'(x)=-\dfrac{\mathrm{e}^{-x}}{1+x}&lt;0</span>. 函数 <span class="tex-math">f(x)</span> 单调递减. 而 <span class="tex-math">f(0)=1</span>，所以当 <span class="tex-math">x\ge 0</span>，<span class="tex-math">f(x)\le 1</span>.</p>
<p>对 <span class="tex-math">f'(t)=-\dfrac{\mathrm{e}^{-t}}{1+t}&lt;0</span> 在 <span class="tex-math">[0,x]</span> 上进行积分，得 <span class="tex-math tex-display">f(x)=f(0)-\int_0^x\frac{\mathrm{e}^{-t}}{1+t}\,\mathrm{d}t\ge 1-\int_0^x\mathrm{e}^{-t}\,\mathrm{d}t=\mathrm{e}^{-x}.</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\displaystyle I=\int_0^1\,\mathrm{d}y\int_0^1 f(x,y)\,\mathrm{d}x=-\int_0^1\,\mathrm{d}y\int_0^1 f(x,y)\,\mathrm{d}(1-x)</span></p>
<p>对固定 <span class="tex-math">y</span>，<span class="tex-math">(1-x)f(x,y)\Big|_{x=0}^{x=1}=0</span>，由分部积分法可得 <span class="tex-math tex-display">\int_0^1 f(x,y)\,\mathrm{d}(1-x)=-\int_0^1(1-x)\frac{\partial f(x,y)}{\partial x}\,\mathrm{d}x</span> 交换积分次序后可得 <span class="tex-math">I=\displaystyle\int_0^1(1-x)\,\mathrm{d}x\int_0^1\frac{\partial f(x,y)}{\partial x}\,\mathrm{d}y</span>. 因为 <span class="tex-math">f(x,0)=0</span>，所以 <span class="tex-math">\dfrac{\partial f(x,y)}{\partial x}=0</span>；从而 <span class="tex-math">(1-y)\dfrac{\partial f(x,y)}{\partial x}\bigg|_{y=0}^{y=1}=0</span>. 再由分部积分法得 <span class="tex-math tex-display">\begin{gather*}
  \int_0^1\frac{\partial f(x,y)}{\partial x}\,\mathrm{d}y=-\int_0^1\frac{\partial f(x,y)}{\partial y}\,\mathrm{d}(1-y)=\int_0^1(1-y)\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d}y.\\
  I=\int_0^1(1-x)\,\mathrm{d}x\int_0^1(1-y)\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d}y=\iint\limits_D(1-x)(1-y)\frac{\partial^2f}{\partial x\partial y}\,\mathrm{d}x\,\mathrm{d}y
\end{gather*}</span> 因为 <span class="tex-math">\dfrac{\partial^2f}{\partial x\partial y}\le A</span>，且 <span class="tex-math">(1-x)(1-y)</span> 在 <span class="tex-math">D</span> 上非负，故 <span class="tex-math tex-display">I\le A\iint\limits_D(1-x)(1-y)\,\mathrm{d}x\,\mathrm{d}y=\frac{A}{4}.</span></p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>由高斯公式，有 <span class="tex-math tex-display">I_t=\iiint\limits_V\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\,\mathrm{d}V=\iiint\limits_V\bigl(2xz+2yz+x^2+y^2\bigr)f'\bigl((x^2+y^2)z\bigr)\,\mathrm{d}V</span> 由对称性，有 <span class="tex-math">\displaystyle\iiint\limits_V(2xz+2yz)f'\bigl((x^2+y^2)z\bigr)\,\mathrm{d}V=0</span>. 从而 <span class="tex-math tex-display">\begin{align*}
  I_t&amp;=\iiint\limits_V\bigl(x^2+y^2\bigr)f'\bigl((x^2+y^2)z\bigr)\,\mathrm{d}V=\int_0^1\left[\int_0^{2\pi}\,\mathrm{d}\theta\int_0^t f'(r^2z)r^3\,\mathrm{d}r\right]\,\mathrm{d}z\\
  &amp;=2\pi\int_0^1\left[\int_0^t f'(r^2z)r^3\,\mathrm{d}r\right]\,\mathrm{d}z
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
  \lim_{t\to 0+}\frac{I_t}{t^4}&amp;=\lim_{t\to 0+}\frac{2\pi\displaystyle\int_0^1\left[\int_0^t f'(r^2z)r^3\,\mathrm{d}r\right]\,\mathrm{d}z}{t^4}=\lim_{t\to 0+}\frac{2\pi\displaystyle\int_0^1 f'(t^2z)t^3\,\mathrm{d}z}{4t^3}\\
  &amp;=\lim_{t\to 0+}\frac{\pi}{2}\int_0^1 f'(t^2z)\,\mathrm{d}z=\frac{\pi}{2}f'(0).
\end{align*}</span></p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>（必要性）设 <span class="tex-math">A,B</span> 是两个 <span class="tex-math">n</span> 阶正定矩阵，从而为对称矩阵，即 <span class="tex-math tex-display">(AB)^T=AB.</span> 又 <span class="tex-math">A^T=A,\ B^T=B</span>，所以 <span class="tex-math">(AB)^T=B^TA^T=BA</span>，所以 <span class="tex-math">AB=BA</span>.</p>
<p>（充分性）因为 <span class="tex-math">AB=BA</span>. 则 <span class="tex-math">(AB)^T=B^TA^T=BA=AB</span>，所以 <span class="tex-math">AB</span> 为实对称矩阵. 因为 <span class="tex-math">A,B</span> 是正定矩阵，存在可逆矩阵 <span class="tex-math">P,Q</span>，使得 <span class="tex-math tex-display">A=P^TP,\ B=Q^TQ\ \Rightarrow\ AB=P^TPQ^TQ.</span> 所以 <span class="tex-math">\bigl(P^T\bigr)^{-1}ABP^T=PQ^TQP^T=\bigl(QP^T\bigr)^T\bigl(QP^T\bigr)</span>，即 <span class="tex-math">\bigl(P^T\bigr)^{-1}ABP^T</span> 是正定矩阵. 所以矩阵 <span class="tex-math">\bigl(P^T\bigr)^{-1}ABP^T</span> 的特征值全为正实数，而 <span class="tex-math">AB</span> 相似于 <span class="tex-math">\bigl(P^T\bigr)^{-1}ABP^T</span>，所以 <span class="tex-math">AB</span> 的特征值全为正实数，所以 <span class="tex-math">AB</span> 为正定矩阵.</p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>由 <span class="tex-math">\lim\limits_{n\to\infty}na_n=0</span>，知 <span class="tex-math">\lim\limits_{n\to\infty}\dfrac{\sum_{k=0}^{n}k|a_k|}{n}=0</span>，故对任意的 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">N_1</span>，使得当 <span class="tex-math">n&gt;N_1</span> 时，有 <span class="tex-math tex-display">0\le\frac{\sum_{k=0}^{n}k|a_k|}{n}&lt;\frac{\varepsilon}{3},\quad n|a_n|&lt;\frac{\varepsilon}{3}.</span> 又因为 <span class="tex-math">\lim\limits_{x\to 1^-}\displaystyle\sum_{n=0}^{\infty}a_nx^n=A</span>. 所以存在 <span class="tex-math">\delta&gt;0</span>，当 <span class="tex-math">1-\delta&lt;x&lt;1</span> 时， <span class="tex-math tex-display">\left|\sum_{n=0}^{\infty}a_nx^n-A\right|&lt;\frac{\varepsilon}{3}.</span> 取 <span class="tex-math">N_2</span>，使得当 <span class="tex-math">n&gt;N_2</span> 时，<span class="tex-math">\dfrac1n&lt;\delta</span>，从而 <span class="tex-math">1-\delta&lt;1-\dfrac1n</span>，取 <span class="tex-math">x=1-\dfrac1n</span>，则 <span class="tex-math tex-display">\left|\sum_{n=0}^{\infty}a_n\left(1-\frac1n\right)^n-A\right|&lt;\frac{\varepsilon}{3}.</span> 取 <span class="tex-math">N=\max\{N_1,N_2\}</span>，当 <span class="tex-math">n&gt;N</span> 时 <span class="tex-math tex-display">\begin{align*}
  \left|\sum_{k=0}^{n}a_k-A\right|&amp;=\left|\sum_{k=0}^{n}a_k-\sum_{k=0}^{n}a_kx^k-\sum_{k=n+1}^{\infty}a_kx^k+\sum_{k=0}^{\infty}a_kx^k-A\right|\\
  &amp;\le\left|\sum_{k=0}^{n}a_k\bigl(1-x^k\bigr)\right|+\left|\sum_{k=n+1}^{\infty}a_kx^k\right|+\left|\sum_{k=0}^{\infty}a_kx^k-A\right|
\end{align*}</span> 取 <span class="tex-math">x=1-\dfrac1n</span>，则有 <span class="tex-math tex-display">\begin{align*}
  \left|\sum_{k=0}^{n}a_k\bigl(1-x^k\bigr)\right|&amp;=\left|\sum_{k=0}^{n}a_k(1-x)\bigl(1+x+x^2+\cdots+x^{k-1}\bigr)\right|\\
  &amp;\le\sum_{k=0}^{n}|a_k|(1-x)k=\frac{\sum_{k=0}^{n}k|a_k|}{n}&lt;\frac{\varepsilon}{3}
\end{align*}</span> <span class="tex-math tex-display">\left|\sum_{k=n+1}^{\infty}a_kx^k\right|\le\frac1n\sum_{k=n+1}^{\infty}k|a_k|x^k&lt;\frac{\varepsilon}{3n}\sum_{k=n+1}^{\infty}x^k\le\frac{\varepsilon}{3n}\frac{1}{1-x}=\frac{\varepsilon}{3n\cdot\frac1n}=\frac{\varepsilon}{3}</span> 又因为 <span class="tex-math">\left|\displaystyle\sum_{k=0}^{\infty}a_kx^k-A\right|&lt;\dfrac{\varepsilon}{3}</span>，则 <span class="tex-math">\left|\displaystyle\sum_{k=0}^{n}a_k-A\right|&lt;3\dfrac{\varepsilon}{3}=\varepsilon</span>.</p>
</div>
