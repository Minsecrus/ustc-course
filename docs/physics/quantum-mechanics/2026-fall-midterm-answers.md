---
title: "2026 年秋季学期量子力学（A）期中试卷（石名俊班）参考解答"
---

# 2026 年秋季学期量子力学（A）期中试卷（石名俊班）参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2026-fall-midterm) / **答案** / [试题+答案](/physics/quantum-mechanics/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2026-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>共六题，任选五题，每题 20 分</p>
</div>
</div>

## 问题 1（20 分）

<div class="exam-body" v-pre>
<p><strong>（1）</strong>反证. 设 <span class="tex-math">C</span> 无简并. 设 <span class="tex-math">\lvert \lambda\rangle</span> 是 <span class="tex-math">C</span> 的任一本征向量，本征值为 <span class="tex-math">\lambda</span>. 由 <span class="tex-math">[A,C]=0</span>， <span class="tex-math tex-display">C\left(A\lvert \lambda\rangle\right)=AC\lvert \lambda\rangle=\lambda\left(A\lvert \lambda\rangle\right),</span> 故 <span class="tex-math">A\lvert \lambda\rangle</span> 仍在 <span class="tex-math">\lambda</span> 的本征子空间内. 无简并意味着该本征子空间是一维的，因此 <span class="tex-math tex-display">A\lvert \lambda\rangle=a_\lambda\lvert \lambda\rangle.</span> 也就是说，<span class="tex-math">C</span> 的每个本征向量都是 <span class="tex-math">A</span> 的本征向量；同理也都是 <span class="tex-math">B</span> 的本征向量. 于是 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 在 <span class="tex-math">C</span> 的本征基下同时对角化，从而 <span class="tex-math">[A,B]=0</span>，与题设 <span class="tex-math">[A,B]\neq 0</span> 矛盾. 所以 <span class="tex-math">C</span> 必有简并. <span class="tex-math">\square</span></p>
<p><strong>（2）</strong>对任意矩阵 <span class="tex-math">A</span>，有分解 <span class="tex-math tex-display">A=\frac{A+A^\dagger}{2}+\frac{A-A^\dagger}{2}.</span> 第一项是厄密矩阵，第二项是反厄密矩阵. 对酉矩阵 <span class="tex-math">U</span>，令 <span class="tex-math tex-display">H=\frac{U+U^\dagger}{2},\qquad K=\frac{U-U^\dagger}{2}.</span> 则 <span class="tex-math">H^\dagger=H</span>，<span class="tex-math">K^\dagger=-K</span>. 并且 <span class="tex-math tex-display">[H,K]=\frac14\left[U+U^\dagger,\,U-U^\dagger\right]=-\frac12\left[U,U^\dagger\right]=0,</span> 因为 <span class="tex-math">UU^\dagger=U^\dagger U=\mathbf{1}</span>. 故酉矩阵的厄密部分与反厄密部分对易. <span class="tex-math">\square</span></p>
<p><strong>评分细则</strong></p>
<p><strong>(1)(2)</strong> 各 10 分，如伪证根据证明步骤酌情给分.</p>
</div>

## 问题 2（20 分）

<div class="exam-body" v-pre>
<p>将 Bloch 表示写成矩阵： <span class="tex-math tex-display">\rho=\frac12\left(\mathbf{1}+\mathbf{r}\cdot\bm{\sigma}\right)
=\frac12\begin{pmatrix}1+r_3 &amp; r_1-\mathrm{i}r_2\\ r_1+\mathrm{i}r_2 &amp; 1-r_3\end{pmatrix}.</span> 与 <span class="tex-math">\rho</span> 的矩阵元比较，得 <span class="tex-math tex-display">\rho_{00}=\frac{1+r_3}{2},\qquad \rho_{11}=\frac{1-r_3}{2},\qquad
\rho_{01}=\frac{r_1-\mathrm{i}r_2}{2},\qquad \rho_{10}=\frac{r_1+\mathrm{i}r_2}{2}.</span> 反解出 <span class="tex-math tex-display">1=\rho_{00}+\rho_{11},\qquad r_1=\rho_{01}+\rho_{10},\qquad
r_2=\mathrm{i}\left(\rho_{01}-\rho_{10}\right),\qquad r_3=\rho_{00}-\rho_{11}.</span> 因此 <span class="tex-math tex-display">V=\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 1\\
0 &amp; 1 &amp; 1 &amp; 0\\
0 &amp; \mathrm{i}&amp; -\mathrm{i}&amp; 0\\
1 &amp; 0 &amp; 0 &amp; -1
\end{pmatrix}.</span> 也可以直接读出其逆矩阵为 <span class="tex-math tex-display">V^{-1}=\frac12\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 1\\
0 &amp; 1 &amp; -\mathrm{i}&amp; 0\\
0 &amp; 1 &amp; \mathrm{i}&amp; 0\\
1 &amp; 0 &amp; 0 &amp; -1
\end{pmatrix},</span> 求逆得到 <span class="tex-math">V</span>.</p>
<p><strong>评分细则</strong></p>
<p>正确写出 4 个矩阵元即得 10 分，写对 V 得 20 分，没写对视中间过程给分.</p>
</div>

## 问题 3（20 分）

<div class="exam-body" v-pre>
<p><strong>（1）</strong>相邻两个向量的角度差为 <span class="tex-math">\frac{4\pi}{5}</span>，故 <span class="tex-math tex-display">\langle \varphi_j\vert \varphi_{j+1}\rangle=\sin^2\theta\cos\frac{4\pi}{5}+\cos^2\theta.</span> 利用 <span class="tex-math">\cos^2\theta=\frac{1}{\sqrt5}</span>，即 <span class="tex-math">\sin^2\theta=1-\frac{1}{\sqrt5}</span>，并注意 <span class="tex-math">\cos\frac{4\pi}{5}=-\cos\frac{\pi}{5}</span>，得 <span class="tex-math tex-display">\langle \varphi_j\vert \varphi_{j+1}\rangle=\frac{1}{\sqrt5}\left[1-(\sqrt5-1)\cos\frac{\pi}{5}\right].</span> 代入 <span class="tex-math">\cos\frac{\pi}{5}=\frac{1+\sqrt5}{4}</span>： <span class="tex-math tex-display">1-(\sqrt5-1)\cdot\frac{1+\sqrt5}{4}=1-\frac{5-1}{4}=0.</span> 所以 <span class="tex-math">\langle \varphi_j\vert \varphi_{j+1}\rangle=0</span>. 于是 <span class="tex-math tex-display">\Pi_j\Pi_{j+1}=\lvert \varphi_j\rangle\langle \varphi_j\rvert\,\lvert \varphi_{j+1}\rangle\langle \varphi_{j+1}\rvert
=\lvert \varphi_j\rangle\langle \varphi_j\vert \varphi_{j+1}\rangle\langle \varphi_{j+1}\rvert=0.</span> 又 <span class="tex-math">\Pi_j,\Pi_{j+1}</span> 都是厄密算子，且乘积为零，故 <span class="tex-math">[\Pi_j,\Pi_{j+1}]=\Pi_j\Pi_{j+1}-\Pi_{j+1}\Pi_j=0</span>.</p>
<p><strong>评分细则 (1)</strong>：共 8 分，写出内积的结果和 <span class="tex-math">\cos\frac{\pi}{5}</span> 的值各得 3 分，完成证明得 8 分.</p>
<p><strong>（2）</strong>对每一对相邻的正交投影算子，非互文赋值必须满足 <span class="tex-math tex-display">v(\Pi_j)+v(\Pi_{j+1})\le 1.</span> 对 <span class="tex-math">j=0,1,2,3,4</span> 求和（下标模 5）： <span class="tex-math tex-display">2\sum_{j=0}^{4}v(\Pi_j)=\sum_{j=0}^{4}\left[v(\Pi_j)+v(\Pi_{j+1})\right]\le 5.</span> 因此 <span class="tex-math">\sum_{j=0}^{4}v(\Pi_j)\le\frac52</span>. 由于左边是整数，故 <span class="tex-math tex-display">\sum_{j=0}^{4}v(\Pi_j)\le 2.</span> 对隐变量分布求平均，即得非互文不等式 <span class="tex-math tex-display">\sum_{j=0}^{4}\langle\Pi_j\rangle_{NC}\le 2.</span></p>
<p><strong>评分细则 (2)</strong>：共 8 分，合理的证明均得 8 分，伪证同样根据证明情况酌情给分.</p>
<p><strong>（3）</strong>对 <span class="tex-math">\lvert \psi\rangle=(0,0,1)^T</span>， <span class="tex-math tex-display">\langle \psi\rvert\Pi_j\lvert \psi\rangle=\left|\langle \varphi_j\vert \psi\rangle\right|^2=\cos^2\theta=\frac{1}{\sqrt5}.</span> 于是 <span class="tex-math tex-display">\sum_{j=0}^{4}\langle \psi\rvert\Pi_j\lvert \psi\rangle=5\cdot\frac{1}{\sqrt5}=\sqrt5\approx 2.236&gt;2.</span> 违反上述非互文不等式.</p>
<p><strong>评分细则 (3)</strong>：共 4 分，算对即得 4 分.</p>
</div>

## 问题 4（20 分）

<div class="exam-body" v-pre>
<p><strong>（1）</strong>系统初态为 <span class="tex-math">\lvert \alpha_i\rangle</span>，演化后为 <span class="tex-math">U(t)\lvert \alpha_i\rangle</span>. 在 <span class="tex-math">t</span> 时刻测量 <span class="tex-math">A</span> 得到 <span class="tex-math">a_j</span> 的概率为 <span class="tex-math tex-display">p_{i\to j}=\left|\langle \alpha_j\rvert U(t)\lvert \alpha_i\rangle\right|^2
=\langle \alpha_i\rvert U^\dagger(t)\lvert \alpha_j\rangle\langle \alpha_j\rvert U(t)\lvert \alpha_i\rangle.</span></p>
<p><strong>评分细则 (1)</strong>：共 5 分，写出来即得 5 分.</p>
<p><strong>（2）</strong>显然 <span class="tex-math">p_{ij}\ge 0</span>. 对行求和： <span class="tex-math tex-display">\sum_j p_{ij}=\sum_j\langle \alpha_i\rvert U^\dagger\lvert \alpha_j\rangle\langle \alpha_j\rvert U\lvert \alpha_i\rangle
=\langle \alpha_i\rvert U^\dagger U\lvert \alpha_i\rangle=\langle \alpha_i\vert \alpha_i\rangle=1,</span> 其中用了完备性关系 <span class="tex-math">\sum_j\lvert \alpha_j\rangle\langle \alpha_j\rvert=\mathbf{1}</span>. 对列求和： <span class="tex-math tex-display">\sum_i p_{ij}=\sum_i\langle \alpha_i\rvert U^\dagger\lvert \alpha_j\rangle\langle \alpha_j\rvert U\lvert \alpha_i\rangle
=\langle \alpha_j\rvert UU^\dagger\lvert \alpha_j\rangle=\langle \alpha_j\vert \alpha_j\rangle=1.</span> 所以 <span class="tex-math">P</span> 的每行、每列之和都为 1，且元素非负，故 <span class="tex-math">P</span> 是双随机矩阵.</p>
<p><strong>评分细则 (2)</strong>：共 15 分，写出双随机矩阵定义 5 分，验证行和列各 5 分.</p>
</div>

## 问题 5（20 分）

<div class="exam-body" v-pre>
<p><strong>（1）</strong>在基 <span class="tex-math">\{\lvert 01\rangle,\lvert 10\rangle\}</span> 下，<span class="tex-math">H</span> 的表示矩阵为 <span class="tex-math tex-display">H\doteq\hbar\begin{pmatrix}\Delta &amp; J\\ J &amp; -\Delta\end{pmatrix}.</span> 另外两个基矢 <span class="tex-math">\lvert 00\rangle,\lvert 11\rangle</span> 被 <span class="tex-math">H</span> 作用后为零，而初态 <span class="tex-math">\lvert 01\rangle</span> 不含这两个分量，故只需考虑上面的 <span class="tex-math">2\times2</span> 块.</p>
<p>令 <span class="tex-math tex-display">\Omega=\sqrt{\Delta^2+J^2}.</span> 本征值为 <span class="tex-math tex-display">E_\pm=\pm\hbar\Omega.</span> 对应的归一化本征向量为 <span class="tex-math tex-display">\lvert E_+\rangle\doteq\frac{1}{\sqrt{2\Omega(\Omega+\Delta)}}\begin{pmatrix}\Omega+\Delta\\ J\end{pmatrix},\qquad
\lvert E_-\rangle\doteq\frac{1}{\sqrt{2\Omega(\Omega-\Delta)}}\begin{pmatrix}\Delta-\Omega\\ J\end{pmatrix}.</span> 初态 <span class="tex-math tex-display">\lvert 01\rangle\doteq\begin{pmatrix}1\\0\end{pmatrix}
=\sqrt{\frac{\Omega+\Delta}{2\Omega}}\lvert E_+\rangle-\sqrt{\frac{\Omega-\Delta}{2\Omega}}\lvert E_-\rangle.</span> 因此 <span class="tex-math tex-display">\lvert \Psi(t)\rangle=e^{-\mathrm{i}\Omega t}\sqrt{\frac{\Omega+\Delta}{2\Omega}}\lvert E_+\rangle-e^{\mathrm{i}\Omega t}\sqrt{\frac{\Omega-\Delta}{2\Omega}}\lvert E_-\rangle.</span> 把它写回 <span class="tex-math">\{\lvert 01\rangle,\lvert 10\rangle\}</span> 基，得到 <span class="tex-math tex-display">\alpha(t)=\cos\Omega t-\mathrm{i}\frac{\Delta}{\Omega}\sin\Omega t,\qquad
\beta(t)=-\mathrm{i}\frac{J}{\Omega}\sin\Omega t.</span> 于是 <span class="tex-math tex-display">\lvert \Psi(t)\rangle=\alpha(t)\lvert 01\rangle+\beta(t)\lvert 10\rangle.</span></p>
<p><strong>评分细则 (1)</strong>：共 15 分，<span class="tex-math">H</span> 表示矩阵（无论是直接使用 <span class="tex-math">4\times4</span> 还是其他）4 分，求出 H 本征值本征态 4 分，写出正确的演化方程 3 分，求出 <span class="tex-math">\lvert \Psi(t)\rangle</span> 具体形式 4 分.（结果对的，不管过程直接 15 分；其他解法视具体过程给分）</p>
<p><strong>（2）</strong>由上式， <span class="tex-math tex-display">|\beta(t)|^2=\frac{J^2}{\Omega^2}\sin^2\Omega t.</span> 最大纠缠要求 <span class="tex-math">|\alpha|=|\beta|=\frac{1}{\sqrt2}</span>，即 <span class="tex-math tex-display">|\beta(t)|^2=\frac12.</span> 这等价于 <span class="tex-math tex-display">\sin^2\Omega t=\frac{\Omega^2}{2J^2}.</span> 有解的条件是 <span class="tex-math tex-display">\frac{\Omega^2}{2J^2}\le 1\iff\Omega^2\le 2J^2\iff\Delta^2+J^2\le 2J^2\iff\Delta^2\le J^2\iff|J|\ge\Delta.</span> 当 <span class="tex-math">|J|=\Delta</span> 时，<span class="tex-math">\Omega=\sqrt2\Delta</span>，在 <span class="tex-math">t=\frac{\pi}{2\Omega}</span> 时 <span class="tex-math">\sin^2(\Omega t)=1</span>，达到最大纠缠；当 <span class="tex-math">|J|&gt;\Delta</span> 时，在更早的时刻即可达到 <span class="tex-math">|\beta|=1/\sqrt2</span>. 此时态为 <span class="tex-math tex-display">\frac{1}{\sqrt2}\left(\lvert 01\rangle+e^{\mathrm{i}\varphi}\lvert 10\rangle\right)</span> （相差一个整体相位），是最大纠缠态.</p>
<p>若 <span class="tex-math">|J|&lt;\Delta</span>，则 <span class="tex-math">|\beta|^2</span> 的最大值 <span class="tex-math">J^2/\Omega^2&lt;1/2</span>，不能演化到最大纠缠态.</p>
<p><strong>评分细则 (2)</strong>：共 5 分，讨论清楚即得 5 分.</p>
</div>

## 问题 6（20 分）

<div class="exam-body" v-pre>
<p>由联合概率 <span class="tex-math tex-display">p(n,m)=\frac{e^{-\beta E_n^A}}{Z_A}\left|\langle m^B\rvert U(t)\lvert n^A\rangle\right|^2</span> 及 <span class="tex-math">W_{mn}=E_m^B-E_n^A</span>， <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}p(n,m)e^{-\beta W_{mn}}
=\sum_{n,m}\frac{e^{-\beta E_n^A}}{Z_A}\left|\langle m^B\rvert U\lvert n^A\rangle\right|^2e^{-\beta\left(E_m^B-E_n^A\right)}.</span> 把模方写成 <span class="tex-math">\langle m^B\rvert U\lvert n^A\rangle\langle n^A\rvert U^\dagger\lvert m^B\rangle</span>，并合并指数： <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}\frac{e^{-\beta E_m^B}}{Z_A}\langle m^B\rvert U\lvert n^A\rangle\langle n^A\rvert U^\dagger\lvert m^B\rangle.</span> 利用 <span class="tex-math">\sum_n\lvert n^A\rangle\langle n^A\rvert=\mathbf{1}</span>， <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_m\frac{1}{Z_A}\langle m^B\rvert e^{-\beta H_B}\lvert m^B\rangle
=\frac{1}{Z_A}\operatorname{Tr}\left(e^{-\beta H_B}\right)=\frac{Z_B}{Z_A}.</span> 而 <span class="tex-math tex-display">\Delta F=F_B-F_A=-k_BT\ln Z_B+k_BT\ln Z_A=-k_BT\ln\frac{Z_B}{Z_A},</span> 故 <span class="tex-math tex-display">\frac{Z_B}{Z_A}=e^{-\beta\Delta F}.</span> 于是 <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F}.\qquad\square</span></p>
<p><strong>评分细则</strong></p>
<p>正确的证明均得 20 分，伪证或者证明进行到一半的同样视具体过程给分.</p>
</div>
