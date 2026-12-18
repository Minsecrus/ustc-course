---
title: "2014 年秋季学期量子力学（A）期中试卷（石名俊班）"
---

# 2014 年秋季学期量子力学（A）期中试卷（石名俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2014-fall-midterm.pdf) · [⬇️ 下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2014-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2014-fall-midterm/2014-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2014-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：本试卷共六题，任选其中五题，每题均为 20 分。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑 <span class="tex-math">n</span> 维复 Hilbert 空间 <span class="tex-math">\mathcal{H}=\mathbb{C}^n</span> 上的算子，它们具有 <span class="tex-math">n\times n</span> 的矩阵形式，证明，<span class="tex-math">\mathcal{H}</span> 上的任意的算子 <span class="tex-math">X</span> 可以表示为厄密算子和反厄密算子相加的形式， <span class="tex-math tex-display">X=H+A,</span> 其中 <span class="tex-math">H=H^\dagger</span>，<span class="tex-math">A=-A^\dagger</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A</span> 和 <span class="tex-math">B</span> 表示两个自旋 <span class="tex-math">1/2</span> 粒子。二者之间的相互作用是 <span class="tex-math">H^{\mathrm{int}}=-g\hbar\,\sigma_z^A\otimes\sigma_y^B</span>，<span class="tex-math">g</span> 是耦合常数。忽略两个粒子自身的哈密顿量，整个两体系统的哈密顿量就是 <span class="tex-math">H=H^{\mathrm{int}}</span>，时间演化算子是， <span class="tex-math tex-display">U(t)=e^{-iH^{\mathrm{int}}t/\hbar}=
\begin{pmatrix}
\cos gt &amp; \sin gt &amp; 0 &amp; 0\\
-\sin gt &amp; \cos gt &amp; 0 &amp; 0\\
0 &amp; 0 &amp; \cos gt &amp; -\sin gt\\
0 &amp; 0 &amp; \sin gt &amp; \cos gt
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>在 Heisenberg 图像中，写出 <span class="tex-math">A</span> 粒子的力学量 <span class="tex-math">\sigma_z^A</span> 随时间变化的形式。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>在 Heisenberg 图像中，写出 <span class="tex-math">B</span> 粒子的力学量 <span class="tex-math">\sigma_x^B,\ \sigma_y^B,\ \sigma_z^B</span> 随时间变化的形式。</p>
</dd>
</dl>
<p><strong>注</strong><span class="tex-math">A</span> 粒子的力学量 <span class="tex-math">\sigma_z^A</span> 应该表示为 <span class="tex-math">\sigma_z^A\otimes\mathds{1}^B</span>，而 <span class="tex-math">B</span> 粒子的力学量 <span class="tex-math">\sigma_x^B</span> 应该表示为 <span class="tex-math">\mathds{1}^A\otimes\sigma_x^B</span>，这里的 <span class="tex-math">\mathds{1}^A</span> 和 <span class="tex-math">\mathds{1}^B</span> 分别是关于粒子 <span class="tex-math">A</span> 和粒子 <span class="tex-math">B</span> 的单位矩阵。另外，如果利用 Baker-Hausdorff 公式 <span class="tex-math">e^ABe^{-A}=B+[A,B]+\frac{1}{2!}[A,[A,B]]+\frac{1}{3!}[A,[A,[A,B]]]+\cdots</span>，那么未必需要用到 <span class="tex-math">U(t)</span> 的矩阵表示。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>两体量子系统由子系统 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 构成。两个子系统都是自旋 <span class="tex-math">1/2</span> 粒子。子系统 <span class="tex-math">A</span> 有两个彼此互补的观测量，记作 <span class="tex-math">A_1</span> 和 <span class="tex-math">A_2</span>；子系统 <span class="tex-math">B</span> 的两个彼此互补的观测量为 <span class="tex-math">B_1</span> 和 <span class="tex-math">B_2</span>。也就是说，设 <span class="tex-math">A_1</span> 的两个本征向量为 <span class="tex-math">\lvert \alpha_0^{(1)}\rangle</span> 和 <span class="tex-math">\lvert \alpha_1^{(1)}\rangle</span>，<span class="tex-math">A_2</span> 的两个本征向量为 <span class="tex-math">\lvert \alpha_0^{(2)}\rangle</span> 和 <span class="tex-math">\lvert \alpha_1^{(2)}\rangle</span>，那么对于 <span class="tex-math">i,j\in\{0,1\}</span>，有 <span class="tex-math">\bigl|\langle\alpha_i^{(1)}\,|\,\alpha_j^{(2)}\rangle\bigr|=\frac{1}{\sqrt2}</span>。观测量 <span class="tex-math">B_1</span> 和 <span class="tex-math">B_2</span> 之间的互补性有与此相同的描述。考虑如下形式的两体系统的观测量， <span class="tex-math tex-display">C=A_1\otimes B_1+A_1\otimes B_2+A_2\otimes B_1-A_2\otimes B_2.</span> 对于所有的 <span class="tex-math">\mathbb{C}^2\otimes\mathbb{C}^2</span> 空间中量子态 <span class="tex-math">\lvert \Psi\rangle</span>，证明观测量 <span class="tex-math">C</span> 的期望值 <span class="tex-math">\langle C\rangle=\langle\Psi|C|\Psi\rangle</span> 的最大值等于 <span class="tex-math">2\sqrt2</span>。</p>
<p><strong>注</strong>为了简化计算，可以将观测量 <span class="tex-math">A_i</span> 和 <span class="tex-math">B_j</span> 选择为特殊形式，比如 Pauli 矩阵。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对某个量子系统进行测量。制备过程提供了两个量子态，<span class="tex-math">\lvert \psi_1\rangle</span> 和 <span class="tex-math">\lvert \psi_2\rangle</span>。测量方式有两种，记作 <span class="tex-math">\mathcal{M}_1</span> 和 <span class="tex-math">\mathcal{M}_2</span>。它们都是投影测量，即测量算子都是投影算子。每一种测量方式都有两个观测结果，我们可以用 1 和 2 标记这两个测量结果。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>以 <span class="tex-math">\mathcal{M}_1</span> 方式进行测量，与测量结果 1 对应的投影算子是 <span class="tex-math">\Pi_1^{(1)}</span>，与测量结果 2 对应的投影算子是 <span class="tex-math">\Pi_2^{(1)}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>以 <span class="tex-math">\mathcal{M}_2</span> 方式进行测量，与测量结果 1 对应的投影算子是 <span class="tex-math">\Pi_1^{(2)}</span>，与测量结果 2 对应的投影算子是 <span class="tex-math">\Pi_2^{(2)}</span>。</p>
</dd>
</dl>
<p>而且，我们还可以设定，测量是完全的，即 <span class="tex-math">\Pi_1^{(i)}+\Pi_2^{(i)}=\mathds{1}</span>，<span class="tex-math">i=1,2</span>，这里 <span class="tex-math">\mathds{1}</span> 是描述该量子系统的 Hilbert 空间上的单位阵。</p>
<p>现在考虑测量结果的几率分布。用 <span class="tex-math">\mathcal{M}_m</span> 方式测量量子态 <span class="tex-math">\lvert \psi_s\rangle</span>，得到结果 <span class="tex-math">r</span> 的几率记作 <span class="tex-math">p_{r,s}^{(m)}</span>，这里，<span class="tex-math">m,s,r\in\{1,2\}</span>。考察下面的几率表。</p>
<div class="center">
<table>
<thead>
<tr>
<th colspan="3" style="text-align: center;"><span class="tex-math">\mathcal{M}_1</span> 测量</th>
<th colspan="3" style="text-align: center;"><span class="tex-math">\mathcal{M}_2</span> 测量</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">\lvert \psi_1\rangle</span></td>
<td style="text-align: center;"><span class="tex-math">\lvert \psi_2\rangle</span></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">\lvert \psi_1\rangle</span></td>
<td style="text-align: center;"><span class="tex-math">\lvert \psi_2\rangle</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\Pi_1^{(1)}</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\Pi_1^{(2)}</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\frac12</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\Pi_2^{(1)}</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\Pi_2^{(2)}</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\frac12</span></td>
</tr>
</tbody>
</table>
</div>
<p>上表的左侧一栏描述的是用 <span class="tex-math">\mathcal{M}_1</span> 方式测量两个不同的量子态 <span class="tex-math">\lvert \psi_1\rangle</span> 和 <span class="tex-math">\lvert \psi_2\rangle</span> 得到的结果的几率分布。例如，用该种测量方式测量 <span class="tex-math">\lvert \psi_1\rangle</span>，得到结果 1（对应于投影算子 <span class="tex-math">\Pi_1^{(1)}</span>）的几率等于 1，得到结果 2（对应于投影算子 <span class="tex-math">\Pi_2^{(1)}</span>）的几率等于 0，即 <span class="tex-math">p_{1,1}^{(1)}=1</span>，<span class="tex-math">p_{2,1}^{(1)}=0</span>。而用同样的测量方式观测量子态 <span class="tex-math">\lvert \psi_2\rangle</span>，则得到结果 1 的几率是 0，得到结果 2 的几率为 1，即 <span class="tex-math">p_{1,2}^{(1)}=0</span>，<span class="tex-math">p_{2,2}^{(1)}=1</span>。对上表右侧一栏有类似的解读。</p>
<p><strong>第一个问题是：</strong>如果这个量子系统是一个双值系统，描述它的量子态的 Hilbert 空间是一个两维的复空间，即 <span class="tex-math">\mathcal{H}=\mathbb{C}^2</span>，那么我们能否得到上述几率表？</p>
<p>接着考虑三维复空间，即 <span class="tex-math">\mathcal{H}=\mathbb{C}^3</span>。基向量设为 <span class="tex-math">\lvert 0\rangle,\lvert 1\rangle,\lvert 2\rangle</span>。再设 <span class="tex-math">\lvert \psi_1\rangle=\lvert 0\rangle</span>，<span class="tex-math">\lvert \psi_2\rangle=\lvert 1\rangle</span>。为了得到几率表左侧一栏的几率分布，我们令 <span class="tex-math">\mathcal{M}_1</span> 测量方式的两个投影算子分别是 <span class="tex-math tex-display">\Pi_1^{(1)}=\lvert 0\rangle\langle 0\rvert+\lvert 2\rangle\langle 2\rvert,\qquad \Pi_2^{(1)}=\lvert 1\rangle\langle 1\rvert.</span> 这里 <span class="tex-math">\Pi_1^{(1)}</span> 是投影到两维子空间上的投影算子。而且，上面的两个投影算子满足 <span class="tex-math">\Pi_1^{(1)}+\Pi_2^{(1)}=\mathds{1}_3</span>，这里 <span class="tex-math">\mathds{1}_3</span> 是 <span class="tex-math">3\times3</span> 的单位阵。</p>
<p><strong>第二个问题是：</strong>构造 <span class="tex-math">\mathcal{M}_2</span> 测量方式中的两个投影算子 <span class="tex-math">\Pi_1^{(2)}</span> 和 <span class="tex-math">\Pi_2^{(2)}</span>，实现几率表右侧一栏中几率分布。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>自旋为 1 的粒子的自旋角动量 <span class="tex-math">\bm{S}</span> 在 <span class="tex-math">x,y,z</span> 三个方向上的分量分别记作 <span class="tex-math">S_x,S_y,S_z</span>。它们满足对易关系 <span class="tex-math tex-display">\begin{equation}
[S_x,S_y]=i\hbar S_z,\tag{1}
\end{equation}</span> 以及循环置换的形式。它们的矩阵形式是 <span class="tex-math tex-display">S_x=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&amp;1&amp;0\\1&amp;0&amp;1\\0&amp;1&amp;0\end{pmatrix},\quad
S_y=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&amp;-i&amp;0\\i&amp;0&amp;-i\\0&amp;i&amp;0\end{pmatrix},\quad
S_z=\hbar\begin{pmatrix}1&amp;0&amp;0\\0&amp;0&amp;0\\0&amp;0&amp;-1\end{pmatrix}.</span> 注意到 <span class="tex-math">S_z</span> 具有对角形式，可以说这是在 <span class="tex-math">S_z</span> 表象中的表示。</p>
<p>另一方面，我们还可以把它们表示为 <span class="tex-math tex-display">\begin{equation}
J_x=i\hbar\begin{pmatrix}0&amp;0&amp;0\\0&amp;0&amp;-1\\0&amp;1&amp;0\end{pmatrix},\quad
J_y=i\hbar\begin{pmatrix}0&amp;0&amp;1\\0&amp;0&amp;0\\-1&amp;0&amp;0\end{pmatrix},\quad
J_z=i\hbar\begin{pmatrix}0&amp;-1&amp;0\\1&amp;0&amp;0\\0&amp;0&amp;0\end{pmatrix}.\tag{2}
\end{equation}</span> 可以验证，(2) 中的表示也满足 (1) 式中的对易关系。以下令 <span class="tex-math">\hbar=1</span>。</p>
<p>我们的目的是，找到一个酉变换 <span class="tex-math">U</span>，使得 <span class="tex-math">US_kU^\dagger=J_k</span>，其中 <span class="tex-math">k=x,y,z</span>。为此，我们可以先考虑 <span class="tex-math">S_z</span> 和 <span class="tex-math">J_z</span> 的本征向量，分别记作 <span class="tex-math">\lvert \zeta_i\rangle</span> 和 <span class="tex-math">\lvert \eta_j\rangle</span>，这里的下标 <span class="tex-math">i,j\in\{-1,0,+1\}</span>，对应于 <span class="tex-math">S_z</span> 和 <span class="tex-math">J_z</span> 的本征值。 <span class="tex-math tex-display">\lvert \zeta_{+1}\rangle=\begin{pmatrix}1\\0\\0\end{pmatrix},\quad
\lvert \zeta_0\rangle=\begin{pmatrix}0\\1\\0\end{pmatrix},\quad
\lvert \zeta_{-1}\rangle=\begin{pmatrix}0\\0\\1\end{pmatrix},</span> <span class="tex-math tex-display">\lvert \eta_{+1}\rangle=\begin{pmatrix}\frac{1}{\sqrt2}\\[2pt] \frac{i}{\sqrt2}\\[2pt] 0\end{pmatrix},\quad
\lvert \eta_0\rangle=\begin{pmatrix}0\\0\\1\end{pmatrix},\quad
\lvert \eta_{-1}\rangle=\begin{pmatrix}\frac{1}{\sqrt2}\\[2pt] -\frac{i}{\sqrt2}\\[2pt] 0\end{pmatrix}</span> 然后构造一个酉变换 <span class="tex-math">V</span>， <span class="tex-math tex-display">V=\lvert \eta_{+1}\rangle\langle \zeta_{+1}\rvert+\lvert \eta_0\rangle\langle \zeta_0\rvert+\lvert \eta_{-1}\rangle\langle \zeta_{-1}\rvert</span> 容易验证，<span class="tex-math">VS_zV^\dagger=J_z</span>。但是，让 <span class="tex-math">V</span> 作用于 <span class="tex-math">S_x</span> 和 <span class="tex-math">S_y</span> 之后，发现 <span class="tex-math tex-display">VS_xV^\dagger=\begin{pmatrix}0&amp;0&amp;1\\0&amp;0&amp;0\\1&amp;0&amp;0\end{pmatrix},\quad
VS_yV^\dagger=\begin{pmatrix}0&amp;0&amp;0\\0&amp;0&amp;1\\0&amp;1&amp;0\end{pmatrix}.</span> 这个结果与 <span class="tex-math">J_x</span> 和 <span class="tex-math">J_y</span> 还有很大差距。于是考虑对 <span class="tex-math">V</span> 作一个修正，令 <span class="tex-math tex-display">W=\begin{pmatrix}0&amp;-1&amp;0\\1&amp;0&amp;0\\0&amp;0&amp;1\end{pmatrix}V.</span> 计算后发现 <span class="tex-math tex-display">\begin{gathered}
WS_zW^\dagger=J_z,\\
WS_xW^\dagger=\begin{pmatrix}0&amp;0&amp;0\\0&amp;0&amp;1\\0&amp;1&amp;0\end{pmatrix},\quad
WS_yW^\dagger=\begin{pmatrix}0&amp;0&amp;-1\\0&amp;0&amp;0\\-1&amp;0&amp;0\end{pmatrix}.
\end{gathered}</span> 至此，变换后的非零矩阵元的位置与 <span class="tex-math">J_x</span> 和 <span class="tex-math">J_y</span> 是相同的了。但是还需要进一步对 <span class="tex-math">W</span> 作修正才能达到我们的目的。</p>
<p><strong>问题是：</strong>基于上述分析，写出酉变换 <span class="tex-math">U</span> 的形式。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>我们知道，对于两个量子态 <span class="tex-math">\lvert \psi\rangle</span> 和 <span class="tex-math">\lvert \varphi\rangle</span>，可以用 <span class="tex-math">|\langle\psi\,|\,\varphi\rangle|</span> 衡量它们之间的重叠程度，或者说相似程度。推广到对量子态的变换，例如酉变换，我们有类似的说法。设 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 是两个 <span class="tex-math">\mathbb{C}^2</span> 空间上的酉变换。这两个酉变换之间的相似程度可以用 <span class="tex-math">F(U,V)</span> 衡量。 <span class="tex-math tex-display">F(U,V)=\frac14\bigl|\operatorname{Tr}(U^\dagger V)\bigr|^2=\frac14\bigl|\operatorname{Tr}(V^\dagger U)\bigr|^2.</span> <span class="tex-math">|\langle\psi\,|\,\varphi\rangle|</span> 与 <span class="tex-math">F(U,V)</span> 之间的类似性体现在：它们都用到内积形式，前者涉及态矢量之间的内积，而后者则涉及算子之间的内积。容易看出，当 <span class="tex-math">U=V</span> 时，<span class="tex-math">F(U,U)=1</span>，表明 <span class="tex-math">U</span> 与其自身的相似程度最大，理应如此。</p>
<p>现在假设 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 有如下随时间变化的形式， <span class="tex-math tex-display">U(t)=\exp\left\{-i\frac{\omega_ut}{2}\sigma_u\right\},\quad
V(t)=\exp\left\{-i\frac{\omega_vt}{2}\sigma_v\right\},</span> 其中 <span class="tex-math">\omega_u</span> 和 <span class="tex-math">\omega_v</span> 为常数，<span class="tex-math">\sigma_u=\bm{u}\cdot\bm{\sigma}</span>，<span class="tex-math">\sigma_v=\bm{v}\cdot\bm{\sigma}</span>，而 <span class="tex-math">\bm{u}</span> 和 <span class="tex-math">\bm{v}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中的单位向量。这时，衡量两个酉变换的相似程度的 <span class="tex-math">F(U,V)</span> 是时间的函数，记作 <span class="tex-math">F(t)</span>。</p>
<p><strong>第一个问题是：</strong>写出 <span class="tex-math">F(t)</span> 的具体形式，分析说明这样一个事实：当 <span class="tex-math">\omega_u\neq\omega_v</span> 时，一定存在某个时刻 <span class="tex-math">\tau</span>，使得 <span class="tex-math">F(\tau)=0</span>，即，在 <span class="tex-math">\tau</span> 时刻两个酉变换 <span class="tex-math">U(\tau)</span> 和 <span class="tex-math">V(\tau)</span> 是完全不相似的，换句话说，它们是可以区分的。</p>
<p>另一方面，我们可以考虑量子态随时间的演化。设系统的初态是 <span class="tex-math">\lvert \eta\rangle\in\mathbb{C}^2</span>，分别在时间演化算子 <span class="tex-math">U(t)</span> 和 <span class="tex-math">V(t)</span> 的作用下， <span class="tex-math tex-display">\lvert \eta\rangle\longrightarrow\lvert \psi(t)\rangle=U(t)\lvert \eta\rangle,\quad
\lvert \eta\rangle\longrightarrow\lvert \varphi(t)\rangle=V(t)\lvert \eta\rangle.</span> 在 <span class="tex-math">t</span> 时刻，<span class="tex-math">\lvert \psi(t)\rangle</span> 和 <span class="tex-math">\lvert \varphi(t)\rangle</span> 之间的重叠程度是 <span class="tex-math tex-display">f(t)=|\langle\varphi(t)\,|\,\psi(t)\rangle|=|\langle\eta|V(t)^\dagger U(t)|\eta\rangle|=\operatorname{Tr}\bigl[V^\dagger(t)U(t)\,\eta\bigr],</span> 其中 <span class="tex-math">\eta=\lvert \eta\rangle\langle \eta\rvert</span>。</p>
<p><strong>第二个问题是：</strong>怎样的 <span class="tex-math">\lvert \eta\rangle</span> 可以使 <span class="tex-math">f(t)</span> 达到最小值？也就是说，这样的 <span class="tex-math">\lvert \eta\rangle</span> 可以体现出在 <span class="tex-math">t</span> 时刻两个酉变换 <span class="tex-math">U(t)</span> 和 <span class="tex-math">V(t)</span> 的可区分性。</p>
<p><strong>注</strong>在 <span class="tex-math">f(t)</span> 的表达式中出现了 <span class="tex-math">V^\dagger(t)U(t)</span>，令 <span class="tex-math">W(t)=V(t)^\dagger U(t)</span>，显然，<span class="tex-math">W(t)</span> 也是酉矩阵。于是可以暂时不考虑 <span class="tex-math">U(t)</span> 和 <span class="tex-math">V(t)</span> 的具体形式而仅仅关注 <span class="tex-math">W(t)</span>。设 <span class="tex-math">W(t)</span> 的本征方程是 <span class="tex-math">W(t)=w_0(t)\lvert \omega_0\rangle\langle \omega_0\rvert+w_1(t)\lvert \omega_1\rangle\langle \omega_1\rvert</span>，即，<span class="tex-math">W(t)</span> 的本征值是 <span class="tex-math">w_0(t)</span> 和 <span class="tex-math">w_1(t)</span>，相应的本征向量是 <span class="tex-math">\lvert \omega_0\rangle</span> 和 <span class="tex-math">\lvert \omega_1\rangle</span>。然后以 <span class="tex-math">\lvert \omega_0\rangle</span> 和 <span class="tex-math">\lvert \omega_1\rangle</span> 作为 <span class="tex-math">\mathbb{C}^2</span> 空间的基向量考虑 <span class="tex-math">\lvert \eta\rangle</span> 的形式。</p>
</dd>
</dl>
</div>
