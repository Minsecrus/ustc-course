---
title: "2026 年秋季学期量子力学（A）期中试卷（石名俊班）及参考解答"
---

# 2026 年秋季学期量子力学（A）期中试卷（石名俊班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2026-fall-midterm) / [答案](/physics/quantum-mechanics/2026-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（126 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2026-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>共六题，任选五题，每题 20 分</p>
</div>
</div>

## 问题 1（20 分）

<div class="exam-body" v-pre>
<p>在有限维复空间 <span class="tex-math">\mathbb{C}^N</span> 中，证明下面两个结论：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果三个矩阵 <span class="tex-math">A,B,C</span> 满足 <span class="tex-math tex-display">[A,C]=0,\qquad [B,C]=0,\qquad [A,B]\neq 0,</span> 那么 <span class="tex-math">C</span> 存在简并.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>任意一个矩阵都可以表示为一个厄密矩阵和一个反厄密矩阵的和. 酉矩阵也是如此，而且酉矩阵的厄密部分和反厄密部分是对易的.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>（1）</strong>反证. 设 <span class="tex-math">C</span> 无简并. 设 <span class="tex-math">\lvert \lambda\rangle</span> 是 <span class="tex-math">C</span> 的任一本征向量，本征值为 <span class="tex-math">\lambda</span>. 由 <span class="tex-math">[A,C]=0</span>， <span class="tex-math tex-display">C\left(A\lvert \lambda\rangle\right)=AC\lvert \lambda\rangle=\lambda\left(A\lvert \lambda\rangle\right),</span> 故 <span class="tex-math">A\lvert \lambda\rangle</span> 仍在 <span class="tex-math">\lambda</span> 的本征子空间内. 无简并意味着该本征子空间是一维的，因此 <span class="tex-math tex-display">A\lvert \lambda\rangle=a_\lambda\lvert \lambda\rangle.</span> 也就是说，<span class="tex-math">C</span> 的每个本征向量都是 <span class="tex-math">A</span> 的本征向量；同理也都是 <span class="tex-math">B</span> 的本征向量. 于是 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 在 <span class="tex-math">C</span> 的本征基下同时对角化，从而 <span class="tex-math">[A,B]=0</span>，与题设 <span class="tex-math">[A,B]\neq 0</span> 矛盾. 所以 <span class="tex-math">C</span> 必有简并. <span class="tex-math">\square</span></p>
<p><strong>（2）</strong>对任意矩阵 <span class="tex-math">A</span>，有分解 <span class="tex-math tex-display">A=\frac{A+A^\dagger}{2}+\frac{A-A^\dagger}{2}.</span> 第一项是厄密矩阵，第二项是反厄密矩阵. 对酉矩阵 <span class="tex-math">U</span>，令 <span class="tex-math tex-display">H=\frac{U+U^\dagger}{2},\qquad K=\frac{U-U^\dagger}{2}.</span> 则 <span class="tex-math">H^\dagger=H</span>，<span class="tex-math">K^\dagger=-K</span>. 并且 <span class="tex-math tex-display">[H,K]=\frac14\left[U+U^\dagger,\,U-U^\dagger\right]=-\frac12\left[U,U^\dagger\right]=0,</span> 因为 <span class="tex-math">UU^\dagger=U^\dagger U=\mathbf{1}</span>. 故酉矩阵的厄密部分与反厄密部分对易. <span class="tex-math">\square</span></p>
<p><strong>评分细则</strong></p>
<p><strong>(1)(2)</strong> 各 10 分，如伪证根据证明步骤酌情给分.</p>
</div>

## 问题 2（20 分）

<div class="exam-body" v-pre>
<p>考虑自旋 1/2 粒子的密度矩阵 <span class="tex-math tex-display">\rho=\begin{pmatrix}\rho_{00} &amp; \rho_{01}\\ \rho_{10} &amp; \rho_{11}\end{pmatrix},</span> 又可以用 Bloch 向量表示： <span class="tex-math tex-display">\rho=\frac12\left(\mathbf{1}+\mathbf{r}\cdot\bm{\sigma}\right).</span> 我们希望建立 <span class="tex-math">\rho</span> 的矩阵元与 Bloch 向量之间的直接联系：找到一个矩阵 <span class="tex-math">V</span>，使得 <span class="tex-math tex-display">\begin{pmatrix}1\\ r_1\\ r_2\\ r_3\end{pmatrix}
=V\begin{pmatrix}\rho_{00}\\ \rho_{01}\\ \rho_{10}\\ \rho_{11}\end{pmatrix}.</span></p>
<p><strong>【解答】</strong> 将 Bloch 表示写成矩阵： <span class="tex-math tex-display">\rho=\frac12\left(\mathbf{1}+\mathbf{r}\cdot\bm{\sigma}\right)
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
<p>考虑 <span class="tex-math">\mathbb{C}^3</span> 中的五个归一化的实向量 <span class="tex-math tex-display">\lvert \varphi_j\rangle=\begin{pmatrix}
\sin\theta\cos\dfrac{4\pi j}{5}\\[2mm]
\sin\theta\sin\dfrac{4\pi j}{5}\\[2mm]
\cos\theta
\end{pmatrix},\qquad j=0,1,2,3,4,</span> 其中 <span class="tex-math">\cos^2\theta=\dfrac{1}{\sqrt5}</span>，<span class="tex-math">0&lt;\theta&lt;\dfrac{\pi}{2}</span>. 相应的投影算子记作 <span class="tex-math">\Pi_j=\lvert \varphi_j\rangle\langle \varphi_j\rvert</span>.</p>
<p>假设一种确定的、非互文的隐变量赋值 <span class="tex-math">v(\Pi_j)\in\{0,1\}</span>，它必须尊重任意一对正交投影算子不能同时取值 1 这一规则.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\langle \varphi_j\vert \varphi_{j+1}\rangle=0</span>，因而 <span class="tex-math">\Pi_j\Pi_{j+1}=0</span> 且 <span class="tex-math">[\Pi_j,\Pi_{j+1}]=0</span>. 这里下标按模 5 理解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明上述非互文赋值必须满足 <span class="tex-math">\sum_{j=0}^{4}v(\Pi_j)\le 2</span>，从而得到相应的统计不等式 <span class="tex-math tex-display">\sum_{j=0}^{4}\langle\Pi_j\rangle_{NC}\le 2.</span> 其中下标 NC 指的是 Non-Contextual.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对于量子态 <span class="tex-math">\lvert \psi\rangle=(0,0,1)^T</span>，计算 <span class="tex-math">\sum_{j=0}^{4}\langle \psi\rvert\Pi_j\lvert \psi\rangle</span>，判断是否违反上述不等式.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>（1）</strong>相邻两个向量的角度差为 <span class="tex-math">\frac{4\pi}{5}</span>，故 <span class="tex-math tex-display">\langle \varphi_j\vert \varphi_{j+1}\rangle=\sin^2\theta\cos\frac{4\pi}{5}+\cos^2\theta.</span> 利用 <span class="tex-math">\cos^2\theta=\frac{1}{\sqrt5}</span>，即 <span class="tex-math">\sin^2\theta=1-\frac{1}{\sqrt5}</span>，并注意 <span class="tex-math">\cos\frac{4\pi}{5}=-\cos\frac{\pi}{5}</span>，得 <span class="tex-math tex-display">\langle \varphi_j\vert \varphi_{j+1}\rangle=\frac{1}{\sqrt5}\left[1-(\sqrt5-1)\cos\frac{\pi}{5}\right].</span> 代入 <span class="tex-math">\cos\frac{\pi}{5}=\frac{1+\sqrt5}{4}</span>： <span class="tex-math tex-display">1-(\sqrt5-1)\cdot\frac{1+\sqrt5}{4}=1-\frac{5-1}{4}=0.</span> 所以 <span class="tex-math">\langle \varphi_j\vert \varphi_{j+1}\rangle=0</span>. 于是 <span class="tex-math tex-display">\Pi_j\Pi_{j+1}=\lvert \varphi_j\rangle\langle \varphi_j\rvert\,\lvert \varphi_{j+1}\rangle\langle \varphi_{j+1}\rvert
=\lvert \varphi_j\rangle\langle \varphi_j\vert \varphi_{j+1}\rangle\langle \varphi_{j+1}\rvert=0.</span> 又 <span class="tex-math">\Pi_j,\Pi_{j+1}</span> 都是厄密算子，且乘积为零，故 <span class="tex-math">[\Pi_j,\Pi_{j+1}]=\Pi_j\Pi_{j+1}-\Pi_{j+1}\Pi_j=0</span>.</p>
<p><strong>评分细则 (1)</strong>：共 8 分，写出内积的结果和 <span class="tex-math">\cos\frac{\pi}{5}</span> 的值各得 3 分，完成证明得 8 分.</p>
<p><strong>（2）</strong>对每一对相邻的正交投影算子，非互文赋值必须满足 <span class="tex-math tex-display">v(\Pi_j)+v(\Pi_{j+1})\le 1.</span> 对 <span class="tex-math">j=0,1,2,3,4</span> 求和（下标模 5）： <span class="tex-math tex-display">2\sum_{j=0}^{4}v(\Pi_j)=\sum_{j=0}^{4}\left[v(\Pi_j)+v(\Pi_{j+1})\right]\le 5.</span> 因此 <span class="tex-math">\sum_{j=0}^{4}v(\Pi_j)\le\frac52</span>. 由于左边是整数，故 <span class="tex-math tex-display">\sum_{j=0}^{4}v(\Pi_j)\le 2.</span> 对隐变量分布求平均，即得非互文不等式 <span class="tex-math tex-display">\sum_{j=0}^{4}\langle\Pi_j\rangle_{NC}\le 2.</span></p>
<p><strong>评分细则 (2)</strong>：共 8 分，合理的证明均得 8 分，伪证同样根据证明情况酌情给分.</p>
<p><strong>（3）</strong>对 <span class="tex-math">\lvert \psi\rangle=(0,0,1)^T</span>， <span class="tex-math tex-display">\langle \psi\rvert\Pi_j\lvert \psi\rangle=\left|\langle \varphi_j\vert \psi\rangle\right|^2=\cos^2\theta=\frac{1}{\sqrt5}.</span> 于是 <span class="tex-math tex-display">\sum_{j=0}^{4}\langle \psi\rvert\Pi_j\lvert \psi\rangle=5\cdot\frac{1}{\sqrt5}=\sqrt5\approx 2.236&gt;2.</span> 违反上述非互文不等式.</p>
<p><strong>评分细则 (3)</strong>：共 4 分，算对即得 4 分.</p>
</div>

## 问题 4（20 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">N</span> 能级量子系统在其自身 Hamilton 量的支配下演化，演化算子用酉矩阵 <span class="tex-math">U(t)</span> 表示，并设为已知. 考虑观测量 <span class="tex-math">A</span> 的跃迁概率. <span class="tex-math">A</span> 的本征值和本征向量分别记作 <span class="tex-math">a_i</span> 和 <span class="tex-math">\lvert \alpha_i\rangle</span>，且没有简并.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出观测量 <span class="tex-math">A</span> 的跃迁概率 <span class="tex-math">p_{i\to j}</span>，即从本征态 <span class="tex-math">\lvert \alpha_i\rangle</span> 跃迁至另一个本征态 <span class="tex-math">\lvert \alpha_j\rangle</span> 的概率. 或者更准确地说，设 <span class="tex-math">t=0</span> 时系统处于 <span class="tex-math">A</span> 的某个本征态 <span class="tex-math">\lvert \alpha_i\rangle</span>，在 <span class="tex-math">t</span> 时刻测量 <span class="tex-math">A</span>，得到结果 <span class="tex-math">a_j</span> 的概率.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把跃迁概率 <span class="tex-math">p_{i\to j}</span> 作为矩阵 <span class="tex-math">P</span> 的矩阵元，证明矩阵 <span class="tex-math">P</span> 是双随机矩阵.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>（1）</strong>系统初态为 <span class="tex-math">\lvert \alpha_i\rangle</span>，演化后为 <span class="tex-math">U(t)\lvert \alpha_i\rangle</span>. 在 <span class="tex-math">t</span> 时刻测量 <span class="tex-math">A</span> 得到 <span class="tex-math">a_j</span> 的概率为 <span class="tex-math tex-display">p_{i\to j}=\left|\langle \alpha_j\rvert U(t)\lvert \alpha_i\rangle\right|^2
=\langle \alpha_i\rvert U^\dagger(t)\lvert \alpha_j\rangle\langle \alpha_j\rvert U(t)\lvert \alpha_i\rangle.</span></p>
<p><strong>评分细则 (1)</strong>：共 5 分，写出来即得 5 分.</p>
<p><strong>（2）</strong>显然 <span class="tex-math">p_{ij}\ge 0</span>. 对行求和： <span class="tex-math tex-display">\sum_j p_{ij}=\sum_j\langle \alpha_i\rvert U^\dagger\lvert \alpha_j\rangle\langle \alpha_j\rvert U\lvert \alpha_i\rangle
=\langle \alpha_i\rvert U^\dagger U\lvert \alpha_i\rangle=\langle \alpha_i\vert \alpha_i\rangle=1,</span> 其中用了完备性关系 <span class="tex-math">\sum_j\lvert \alpha_j\rangle\langle \alpha_j\rvert=\mathbf{1}</span>. 对列求和： <span class="tex-math tex-display">\sum_i p_{ij}=\sum_i\langle \alpha_i\rvert U^\dagger\lvert \alpha_j\rangle\langle \alpha_j\rvert U\lvert \alpha_i\rangle
=\langle \alpha_j\rvert UU^\dagger\lvert \alpha_j\rangle=\langle \alpha_j\vert \alpha_j\rangle=1.</span> 所以 <span class="tex-math">P</span> 的每行、每列之和都为 1，且元素非负，故 <span class="tex-math">P</span> 是双随机矩阵.</p>
<p><strong>评分细则 (2)</strong>：共 15 分，写出双随机矩阵定义 5 分，验证行和列各 5 分.</p>
</div>

## 问题 5（20 分）

<div class="exam-body" v-pre>
<p>两个自旋 1/2 粒子 A 和 B 组成两体量子子系统，该系统的 Hamilton 量为 <span class="tex-math tex-display">H=\frac{\hbar}{2}\left[\Delta\left(\sigma_z^A-\sigma_z^B\right)+J\left(\sigma_x^A\sigma_x^B+\sigma_y^A\sigma_y^B\right)\right],</span> 其中 <span class="tex-math">\Delta&gt;0</span>，<span class="tex-math">J\in\mathbb{R}</span>. 该形式的 Hamilton 量可以理解为两个跃迁频率不完全相同、具有激发交换耦合的量子比特，在适当旋转参考系中的有效 Hamilton 量.</p>
<p>设在 <span class="tex-math">t=0</span> 的初始时刻，两个粒子处于直积态 <span class="tex-math">\lvert \Psi(0)\rangle=\lvert 01\rangle</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明系统在任意时刻的量子态都可以表达为 <span class="tex-math tex-display">\lvert \Psi(t)\rangle=\alpha(t)\lvert 01\rangle+\beta(t)\lvert 10\rangle,</span> 并求出 <span class="tex-math">\alpha(t)</span> 和 <span class="tex-math">\beta(t)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>系统能否演化到最大纠缠态？为了演化到最大纠缠态，参数 <span class="tex-math">\Delta</span> 和 <span class="tex-math">J</span> 应该满足什么条件？</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>（1）</strong>在基 <span class="tex-math">\{\lvert 01\rangle,\lvert 10\rangle\}</span> 下，<span class="tex-math">H</span> 的表示矩阵为 <span class="tex-math tex-display">H\doteq\hbar\begin{pmatrix}\Delta &amp; J\\ J &amp; -\Delta\end{pmatrix}.</span> 另外两个基矢 <span class="tex-math">\lvert 00\rangle,\lvert 11\rangle</span> 被 <span class="tex-math">H</span> 作用后为零，而初态 <span class="tex-math">\lvert 01\rangle</span> 不含这两个分量，故只需考虑上面的 <span class="tex-math">2\times2</span> 块.</p>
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
<p>Jarzynski 等式是非平衡统计物理中一个非常深刻的结果. 它说明：即使一个热力学过程进行得很快，系统严重偏离平衡态，我们仍然可以通过对不同实验中所做功的统计平均，准确地得到两个平衡态之间的自由能差.</p>
<p>在量子情形下，通常我们可以测量能量，但对于一般的时间依赖量子过程，功并不能简单地定义为一个通常意义下的对厄密算子进行单次测量得到的结果，一种标准方法是两次能量测量方案.</p>
<p>考虑一个有限维、在驱动期间与环境隔离的量子系统. 初始时刻 Hamilton 量设为 <span class="tex-math">H_A</span>，满足 <span class="tex-math tex-display">H_A\lvert n^A\rangle=E_n^A\lvert n^A\rangle.</span> 初始态是 Gibbs 态： <span class="tex-math tex-display">\rho_A=\frac{e^{-\beta H_A}}{Z_A},\qquad Z_A=\operatorname{Tr}\left(e^{-\beta H_A}\right),</span> 其中 <span class="tex-math">\beta=\dfrac{1}{k_BT}</span>，<span class="tex-math">k_B</span> 为 Boltzmann 常数，<span class="tex-math">T</span> 为温度. 初始测量得到能量 <span class="tex-math">E_n^A</span> 的概率为 <span class="tex-math tex-display">p_n^A=\frac{e^{-\beta E_n^A}}{Z_A}.</span> 通过改变 Hamilton 量，让系统在一个时间依赖的 Hamilton 量 <span class="tex-math">H(t)</span> 的支配下演化，演化算子为 <span class="tex-math">U(t)</span>. 在 <span class="tex-math">\tau</span> 时刻，系统的 Hamilton 量为 <span class="tex-math">H_B</span>，满足 <span class="tex-math tex-display">H_B\lvert m^B\rangle=E_m^B\lvert m^B\rangle.</span> 如果初始测量结果为 <span class="tex-math">n</span>，最终 <span class="tex-math">\tau</span> 时刻的测量结果为 <span class="tex-math">m</span>，那么定义该次实验的功为 <span class="tex-math tex-display">W_{mn}=E_m^B-E_n^A.</span> 对应的联合概率为 <span class="tex-math tex-display">p(n,m)=\frac{e^{-\beta E_n^A}}{Z_A}\left|\langle m^B\rvert U(t)\lvert n^A\rangle\right|^2.</span> 证明 Jarzynski 等式 <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F},</span> 其中 <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}p(n,m)e^{-\beta W_{mn}},</span> <span class="tex-math">\Delta F=F_B-F_A</span>，<span class="tex-math">F_A</span> 和 <span class="tex-math">F_B</span> 分别是初始时刻和最终时刻系统的自由能， <span class="tex-math tex-display">F_A=-k_BT\ln\left(\operatorname{Tr}\left[e^{-\beta H_A}\right]\right)=-k_BT\ln Z_A,</span> <span class="tex-math">F_B</span> 与此类似.</p>
<p><strong>【解答】</strong> 由联合概率 <span class="tex-math tex-display">p(n,m)=\frac{e^{-\beta E_n^A}}{Z_A}\left|\langle m^B\rvert U(t)\lvert n^A\rangle\right|^2</span> 及 <span class="tex-math">W_{mn}=E_m^B-E_n^A</span>， <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}p(n,m)e^{-\beta W_{mn}}
=\sum_{n,m}\frac{e^{-\beta E_n^A}}{Z_A}\left|\langle m^B\rvert U\lvert n^A\rangle\right|^2e^{-\beta\left(E_m^B-E_n^A\right)}.</span> 把模方写成 <span class="tex-math">\langle m^B\rvert U\lvert n^A\rangle\langle n^A\rvert U^\dagger\lvert m^B\rangle</span>，并合并指数： <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}\frac{e^{-\beta E_m^B}}{Z_A}\langle m^B\rvert U\lvert n^A\rangle\langle n^A\rvert U^\dagger\lvert m^B\rangle.</span> 利用 <span class="tex-math">\sum_n\lvert n^A\rangle\langle n^A\rvert=\mathbf{1}</span>， <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_m\frac{1}{Z_A}\langle m^B\rvert e^{-\beta H_B}\lvert m^B\rangle
=\frac{1}{Z_A}\operatorname{Tr}\left(e^{-\beta H_B}\right)=\frac{Z_B}{Z_A}.</span> 而 <span class="tex-math tex-display">\Delta F=F_B-F_A=-k_BT\ln Z_B+k_BT\ln Z_A=-k_BT\ln\frac{Z_B}{Z_A},</span> 故 <span class="tex-math tex-display">\frac{Z_B}{Z_A}=e^{-\beta\Delta F}.</span> 于是 <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F}.\qquad\square</span></p>
<p><strong>评分细则</strong></p>
<p>正确的证明均得 20 分，伪证或者证明进行到一半的同样视具体过程给分.</p>
</div>
