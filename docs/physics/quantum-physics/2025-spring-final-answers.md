---
title: "2025 年春季学期量子物理期末试卷参考解答"
---

# 2025 年春季学期量子物理期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-physics/2025-spring-final) / **答案** / [试题+答案](/physics/quantum-physics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-physics/pdf/2025-spring-final-answers.pdf) · [⬇️ 下载 PDF（105 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-physics/pdf/2025-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-physics/raw/2025-spring-final.pdf)

</div>

## 简答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n</span>（主量子数）反映了轨道能量为 <span class="tex-math">-E_0/n^2=-13.6\ \mathrm{eV}/n^2</span>；<span class="tex-math">l</span>（角量子数）反映了轨道角动量（理解为“公转”，与自旋的“自转”并不相同）的模长为 <span class="tex-math">\sqrt{l(l+1)}\hbar</span>，<span class="tex-math">m</span>（磁量子数）反映了轨道角动量 <span class="tex-math">z</span> 方向的分量为 <span class="tex-math">m\hbar</span>。约束条件为 <span class="tex-math tex-display">\begin{gathered}
n=1,\,2,\,\dots\\
l=0,\,1,\,\dots,\,n-1\\
m=-l,\,-l+1,\,\dots,\,l-1,\,l
\end{gathered}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>银原子经过不均匀分布的磁场会分裂成 2 束，对应自旋向上与自旋向下。预言了电子的自旋。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>p, p 对应 2 个核外电子轨道角动量分别为 <span class="tex-math">l_1=1,\ l_2=1</span>（s, p, d, f 对应 <span class="tex-math">l=0,1,2,3</span>），总轨道角动量为 <span class="tex-math">l=l_1+l_2,\,l_1+l_2-1,\,\dots,\,\left|l_1-l_2\right|=2,1,0</span>。2 个核外电子的自旋都是 <span class="tex-math">s_1=s_2=1/2</span>，总自旋为 <span class="tex-math">s=s_1+s_2,\,s_1+s_2-1,\,\dots,\,\left|s_1-s_2\right|=1,0</span>。总角动量为 <span class="tex-math">j=l+s,\,\dots,\,\left|l-s\right|</span>：</p>
<p>(A) 当 <span class="tex-math">l=2,\ s=1</span>，<span class="tex-math">j=3,2,1</span>，对应 <span class="tex-math">{}^3\mathrm{D}_3,{}^3\mathrm{D}_2,{}^3\mathrm{D}_1</span>。（符号 <span class="tex-math">{}^{2s+1}?_j</span>，<span class="tex-math">?=\mathrm{S,P,D,F}</span> 对应 <span class="tex-math">l=0,1,2,3</span>）</p>
<p>(B) 当 <span class="tex-math">l=2,\ s=0</span>，<span class="tex-math">j=2</span>，对应 <span class="tex-math">{}^1\mathrm{D}_2</span>。</p>
<p>(C) 当 <span class="tex-math">l=1,\ s=1</span>，<span class="tex-math">j=2,1,0</span>，对应 <span class="tex-math">{}^3\mathrm{P}_2,{}^3\mathrm{P}_1,{}^3\mathrm{P}_0</span>。</p>
<p>(D) 当 <span class="tex-math">l=1,\ s=0</span>，<span class="tex-math">j=1</span>，对应 <span class="tex-math">{}^1\mathrm{P}_1</span>。</p>
<p>(E) 当 <span class="tex-math">l=0,\ s=1</span>，<span class="tex-math">j=1</span>，对应 <span class="tex-math">{}^3\mathrm{S}_1</span>。</p>
<p>(F) 当 <span class="tex-math">l=0,\ s=0</span>，<span class="tex-math">j=0</span>，对应 <span class="tex-math">{}^1\mathrm{S}_0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>非耦合表象，只需将 <span class="tex-math">\left|\uparrow\right\rangle_z,\ \left|\downarrow\right\rangle_z</span> 进行克罗内克乘积即可： <span class="tex-math tex-display">\begin{aligned}
\left|\uparrow\right\rangle_z\otimes\left|\uparrow\right\rangle_z&amp;=(1,\,0)^T\otimes(1,\,0)^T=(1,\,0,\,0,\,0)^T\\
\left|\uparrow\right\rangle_z\otimes\left|\downarrow\right\rangle_z&amp;=(1,\,0)^T\otimes(0,\,1)^T=(0,\,1,\,0,\,0)^T\\
\left|\downarrow\right\rangle_z\otimes\left|\uparrow\right\rangle_z&amp;=(0,\,1)^T\otimes(1,\,0)^T=(0,\,0,\,1,\,0)^T\\
\left|\downarrow\right\rangle_z\otimes\left|\downarrow\right\rangle_z&amp;=(0,\,1)^T\otimes(0,\,1)^T=(0,\,0,\,0,\,1)^T
\end{aligned}</span> 「克罗内克乘积将 <span class="tex-math">n\times m</span> 与 <span class="tex-math">q\times p</span> 的矩阵映射至 <span class="tex-math">(nq)\times(mp)</span> 的矩阵： <span class="tex-math tex-display">\begin{pmatrix}A_1^1&amp;\cdots&amp;A_m^1\\ \vdots&amp;\ddots&amp;\vdots\\ A_1^n&amp;\cdots&amp;A_m^n\end{pmatrix}
\otimes
\begin{pmatrix}B_1^1&amp;\cdots&amp;B_p^1\\ \vdots&amp;\ddots&amp;\vdots\\ B_1^q&amp;\cdots&amp;B_p^q\end{pmatrix}
=
\begin{pmatrix}A_1^1B&amp;\cdots&amp;A_m^1B\\ \vdots&amp;\ddots&amp;\vdots\\ A_1^nB&amp;\cdots&amp;A_m^nB\end{pmatrix}</span> 」</p>
<p>耦合表象的选取并不直接，但是它具有较好的物理意义：只需定义 2 个电子耦合的“角动量算子”即可（<span class="tex-math">I=\begin{pmatrix}1&amp;0\\0&amp;1\end{pmatrix}</span> 是单位矩阵）： <span class="tex-math tex-display">\begin{gathered}
J_x=S_x\otimes I+I\otimes S_x\\
J_y=S_y\otimes I+I\otimes S_y\\
J_z=S_z\otimes I+I\otimes S_z\\
J^2=J_x^2+J_y^2+J_z^2
\end{gathered}</span> 可以利用 MATLAB 计算克罗内克乘积 <span class="tex-math">\mathrm{kron}(A,B)</span>，得到 <span class="tex-math tex-display">J_z=\hbar\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;0&amp;0&amp;0\\0&amp;0&amp;0&amp;0\\0&amp;0&amp;0&amp;-1\end{pmatrix}\qquad
J^2=\hbar^2\begin{pmatrix}2&amp;0&amp;0&amp;0\\0&amp;1&amp;1&amp;0\\0&amp;1&amp;1&amp;0\\0&amp;0&amp;0&amp;2\end{pmatrix}</span> 耦合表象选取为矩阵 <span class="tex-math">J_z,\ J^2</span> 共同的特征向量： <span class="tex-math tex-display">\begin{array}{llll}
J_3\chi_{1,1}=\hbar\chi_{1,1}\qquad &amp; J_3\chi_{1,0}=0\qquad &amp; J_3\chi_{1,-1}=-\hbar\chi_{1,-1}\qquad &amp; J_3\chi_{0,0}=0\\[4pt]
J^2\chi_{1,1}=2\hbar^2\chi_{1,1}\qquad &amp; J^2\chi_{1,0}=2\hbar^2\chi_{1,0}\qquad &amp; J^2\chi_{1,-1}=2\hbar^2\chi_{1,-1}\qquad &amp; J^2\chi_{0,0}=0
\end{array}</span> 其中 <span class="tex-math tex-display">\chi_{1,1}=(1,\,0,\,0,\,0)^T\qquad
\chi_{1,0}=\frac{1}{\sqrt{2}}(0,\,1,\,1,\,0)^T\qquad
\chi_{1,-1}=(0,\,0,\,0,\,1)^T\qquad
\chi_{0,0}=\frac{1}{\sqrt{2}}(0,\,1,\,-1,\,0)^T</span> 前三者对应 <span class="tex-math">J^2</span> 的特征值是相同的，称为三重态。对于 <span class="tex-math">\chi_{q,p}</span>，总角动量（<span class="tex-math">J^2</span> 的特征值）的模长为 <span class="tex-math">\sqrt{q(q+1)}\hbar</span>，<span class="tex-math">z</span> 方向（<span class="tex-math">J_3</span> 的特征值）的分量为 <span class="tex-math">p\hbar</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>前一部分详见上题。「这里 <span class="tex-math">S_1^2,S_2^2,S^2,S_z</span> 个人认为是 <span class="tex-math">J_x^2,J_y^2,J^2,J_z</span>，后 2 项详见上题，前 2 项则分别为 <span class="tex-math tex-display">J_x^2=(S_x\otimes I+I\otimes S_x)^2=\frac{\hbar^2}{2}\begin{pmatrix}1&amp;0&amp;0&amp;1\\0&amp;1&amp;1&amp;0\\0&amp;1&amp;1&amp;0\\1&amp;0&amp;0&amp;1\end{pmatrix},\qquad
J_y^2=(S_y\otimes I+I\otimes S_y)^2=\frac{\hbar^2}{2}\begin{pmatrix}1&amp;0&amp;0&amp;-1\\0&amp;1&amp;1&amp;0\\0&amp;1&amp;1&amp;0\\-1&amp;0&amp;0&amp;1\end{pmatrix}</span> 」</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>对于直积态 <span class="tex-math tex-display">\frac{1}{\sqrt{2}}\Big(\left|0\right\rangle+\left|1\right\rangle\Big)\otimes\left|0\right\rangle=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\0\\1\\0\end{pmatrix},</span> 经过 <span class="tex-math">\mathrm{CNOT}=\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}</span>， <span class="tex-math tex-display">\frac{1}{\sqrt{2}}\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}\begin{pmatrix}1\\0\\1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\0\\0\\1\end{pmatrix}=\left|\Phi^+\right\rangle</span> <span class="tex-math">\left|\Phi^+\right\rangle</span> 是纠缠态「无法表示成 2 个列向量 <span class="tex-math">a\otimes b</span> 的形式」。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>纯态可以表示为 <span class="tex-math">\left|\Psi\right\rangle\left\langle \Psi\right|</span>，混合态需要表示为非零线性组合 <span class="tex-math">\displaystyle\sum_i P_i\left|\Psi_i\right\rangle\left\langle \Psi_i\right|</span>。其中 <span class="tex-math">\left\langle \Psi\right|</span> 是 <span class="tex-math">\left|\Psi\right\rangle</span> 的共轭转置，因此密度矩阵是 2 阶矩阵（通过形式 <span class="tex-math">\begin{pmatrix}a\\b\end{pmatrix}\begin{pmatrix}c&amp;d\end{pmatrix}=\begin{pmatrix}ac&amp;ad\\bc&amp;bd\end{pmatrix}</span> 得到）。</p>
<p>纯态对应布洛赫球面 <span class="tex-math">\mathbb{S}^2</span> 上的点，混合态对应球内部的点（与原点的距离小于 1）。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>原子的任意 2 个核外电子状态「第 1 题的 <span class="tex-math">n,l,m</span>，以及自旋向上与向下的状态」都不能完全相同「因此，如果 <span class="tex-math">n,l,m</span> 都相同，那么必然其中一个自旋向上，另一个自旋向下」。一个量子比特的状态无法被“拷贝”至另一个。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math tex-display">\left|\Psi^+\right\rangle=\tfrac{1}{\sqrt{2}}(0,\,1,\,1,\,0)^T,\
\left|\Psi^-\right\rangle=\tfrac{1}{\sqrt{2}}(0,\,1,\,-1,\,0)^T,\
\left|\Phi^+\right\rangle=\tfrac{1}{\sqrt{2}}(1,\,0,\,0,\,1)^T,\
\left|\Phi^-\right\rangle=\tfrac{1}{\sqrt{2}}(1,\,0,\,0,\,-1)^T.</span> 我们可以通过计算 CNOT 的逆矩阵，得到原来的直积态。<span class="tex-math">\mathrm{CNOT}^{-1}=\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}</span>， <span class="tex-math tex-display">\begin{aligned}
\mathrm{CNOT}^{-1}\left|\Psi^+\right\rangle&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}\begin{pmatrix}0\\1\\1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\0\\1\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}\\
\mathrm{CNOT}^{-1}\left|\Psi^-\right\rangle&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}\begin{pmatrix}0\\1\\-1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\0\\-1\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\-1\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}\\
\mathrm{CNOT}^{-1}\left|\Phi^+\right\rangle&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}\begin{pmatrix}1\\0\\0\\1\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\0\\1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\\
\mathrm{CNOT}^{-1}\left|\Phi^-\right\rangle&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;0&amp;1&amp;0\end{pmatrix}\begin{pmatrix}1\\0\\0\\-1\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\0\\-1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\-1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}
\end{aligned}</span> 因此，这些直积态经过 CNOT 就得到了 Bell 基。</p>
<div class="minipage">
<p>Hadamard 门将 <span class="tex-math">\left|0\right\rangle=\begin{pmatrix}1\\0\end{pmatrix}</span> 转化为 <span class="tex-math tex-display">H\left|0\right\rangle=\frac{1}{\sqrt{2}}\begin{pmatrix}1&amp;1\\1&amp;-1\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}</span> 因此，只要将 <span class="tex-math">\left|01\right\rangle=\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}</span> 输入到这一线路，那么输出结果是 <span class="tex-math">\left|\Psi^+\right\rangle</span>。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/quantum-physics/2025-spring-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>多翻阅课件叭「其实我也不会」，超导回路中的电流方向（顺时针、逆时针）；丙氨酸分子核磁共振中的核自旋（向上、向下）；人造原子及天然原子、离子、分子等体系中隔离选出的两个特定能级；光子系统。</p>
</dd>
</dl>
</div>

## 计算题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>绝对值大小为 <span class="tex-math">\sqrt{l(l+1)}\hbar=\sqrt{2}\hbar</span>，<span class="tex-math">z</span> 方向为 <span class="tex-math">m\hbar=l\hbar,(l-1)\hbar,\dots,-l\hbar=\hbar,0,-\hbar</span>。夹角分别为 <span class="tex-math tex-display">\arccos\frac{1}{\sqrt{2}},\ \arccos 0,\ \arccos\left(-\frac{1}{\sqrt{2}}\right)=45^\circ,\,90^\circ,\,135^\circ.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>归一化需要满足 <span class="tex-math">\left|\dfrac{1}{\sqrt{2}}\right|^2+|c|^2=1\ \Rightarrow\ c=\dfrac{1}{\sqrt{2}}e^{i\theta}</span>。因为 <span class="tex-math">Y_{10},Y_{20}</span> 都对应 <span class="tex-math">m=0</span>，我们将以 100% 的概率测量得到 <span class="tex-math">z</span> 方向角动量为 <span class="tex-math">m\hbar=0</span>。测量得到角动量平方为 <span class="tex-math">6\hbar^2=2(2+1)\hbar^2</span> 的概率为 <span class="tex-math">|c|^2=\dfrac{1}{2}</span>，对应 <span class="tex-math">Y_{20}</span> 这一状态。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>与共轭转置一样，伴随算子同样满足 <span class="tex-math">(AB)^*=B^*A^*</span>。厄米算子，即伴随算子等同于自身。<span class="tex-math">A,B</span> 是厄米算子，因此 <span class="tex-math">B^*A^*=BA</span>；<span class="tex-math">AB</span> 是厄米算子，因此 <span class="tex-math">(AB)^*=AB</span>。这表明 <span class="tex-math">AB=BA</span>，<span class="tex-math">A,B</span> 是交换的。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{1}{\sqrt{2}}\Big(\left|0\right\rangle+i\left|1\right\rangle\Big)\otimes\frac{1}{\sqrt{2}}\Big(\left|0\right\rangle-\left|1\right\rangle\Big)=\frac{1}{2}(1,\,i)^T\otimes(1,\,-1)^T=\frac{1}{2}(1,\,-1,\,i,\,-i)^T</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math tex-display">\left|\Psi\right\rangle\left\langle \Psi\right|=\frac{1}{\sqrt{2}}\Big(\left|H\right\rangle+\left|V\right\rangle\Big)\otimes\frac{1}{\sqrt{2}}\Big(\left\langle H\right|+\left\langle V\right|\Big)=\frac{1}{2}\Big(\left|H\right\rangle\left\langle H\right|+\left|H\right\rangle\left\langle V\right|+\left|V\right\rangle\left\langle H\right|+\left|V\right\rangle\left\langle V\right|\Big)</span> <span class="tex-math tex-display">\sum_j P_j\left|\Psi\right\rangle\left\langle \Psi\right|=\frac{1}{2}\left|H\right\rangle\left\langle H\right|+\frac{1}{2}\left|V\right\rangle\left\langle V\right|,</span> 其中 <span class="tex-math">P_1,P_2</span> 对应取到 <span class="tex-math">\left|H\right\rangle,\left|V\right\rangle</span> 的概率。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>自旋矩阵是泡利矩阵的 <span class="tex-math">\dfrac{\hbar}{2}</span> 倍： <span class="tex-math tex-display">S_x=\frac{\hbar}{2}\sigma_x=\frac{\hbar}{2}\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}\qquad
S_y=\frac{\hbar}{2}\sigma_y=\frac{\hbar}{2}\begin{pmatrix}0&amp;-i\\i&amp;0\end{pmatrix}\qquad
S_z=\frac{\hbar}{2}\sigma_z=\frac{\hbar}{2}\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}</span> 因此 <span class="tex-math">S_+=S_x+iS_y=\hbar\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix},\ S_-=S_x-iS_y=\hbar\begin{pmatrix}0&amp;0\\1&amp;0\end{pmatrix}</span>。 <span class="tex-math tex-display">S_-\left|\uparrow\right\rangle=\hbar\begin{pmatrix}0&amp;0\\1&amp;0\end{pmatrix}\begin{pmatrix}1\\0\end{pmatrix}=\hbar\begin{pmatrix}0\\1\end{pmatrix},\qquad
S_+\left|\downarrow\right\rangle=\hbar\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix}=\hbar\begin{pmatrix}1\\0\end{pmatrix}</span> <span class="tex-math">S_+S_-=\hbar^2\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix}\begin{pmatrix}0&amp;0\\1&amp;0\end{pmatrix}=\hbar^2\begin{pmatrix}1&amp;0\\0&amp;0\end{pmatrix}</span>，特征值（判定条件为 <span class="tex-math">\det(A-\lambda I)=0</span>）为 <span class="tex-math">\hbar^2</span> 或 0。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">|3i|^2+|4|^2=9+16=25</span>，归一化系数为 <span class="tex-math">N=\dfrac{1}{\sqrt{25}}=\dfrac{1}{5}</span>。</p>
<p>期望值为「<span class="tex-math">\dfrac{1}{5}\begin{pmatrix}3i\\4\end{pmatrix}^*=\dfrac{1}{5}\begin{pmatrix}-3i&amp;4\end{pmatrix}</span> 是题中状态的共轭转置」 <span class="tex-math tex-display">\begin{aligned}
\langle S_x\rangle&amp;=\frac{1}{25}\times\frac{\hbar}{2}\begin{pmatrix}-3i&amp;4\end{pmatrix}\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}\begin{pmatrix}3i\\4\end{pmatrix}=0\\
\langle S_y\rangle&amp;=\frac{1}{25}\times\frac{\hbar}{2}\begin{pmatrix}-3i&amp;4\end{pmatrix}\begin{pmatrix}0&amp;-i\\i&amp;0\end{pmatrix}\begin{pmatrix}3i\\4\end{pmatrix}=-\frac{12\hbar}{25}\\
\langle S_z\rangle&amp;=\frac{1}{25}\times\frac{\hbar}{2}\begin{pmatrix}-3i&amp;4\end{pmatrix}\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}\begin{pmatrix}3i\\4\end{pmatrix}=-\frac{7\hbar}{50}
\end{aligned}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math tex-display">\left|\varphi_1\right\rangle=\frac{1}{2}\begin{pmatrix}1&amp;0&amp;0&amp;0\\0&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;0\\0&amp;0&amp;0&amp;-1\end{pmatrix}\begin{pmatrix}1\\1\\1\\1\end{pmatrix}=\frac{1}{2}\begin{pmatrix}1\\1\\1\\-1\end{pmatrix}.</span> <span class="tex-math tex-display">\left|\varphi_2\right\rangle=(H\otimes I)\frac{1}{2}\begin{pmatrix}1\\1\\1\\-1\end{pmatrix}=\frac{1}{2\sqrt{2}}\begin{pmatrix}1&amp;0&amp;1&amp;0\\0&amp;1&amp;0&amp;1\\1&amp;0&amp;-1&amp;0\\0&amp;1&amp;0&amp;-1\end{pmatrix}\begin{pmatrix}1\\1\\1\\-1\end{pmatrix}=\frac{1}{\sqrt{2}}\begin{pmatrix}1\\0\\0\\1\end{pmatrix}=\frac{1}{\sqrt{2}}\Big(\left|00\right\rangle+\left|11\right\rangle\Big).</span> <span class="tex-math">\Pr\{11\}=\dfrac{1}{2}</span>.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math tex-display">\left|\Psi_1\right\rangle=\begin{pmatrix}\cos\frac{\theta_1}{2}\\[2pt]\sin\frac{\theta_1}{2}\end{pmatrix}\quad\Rightarrow\quad
\left\langle \Psi_1\right|=\begin{pmatrix}\cos\frac{\theta_1}{2}&amp;\sin\frac{\theta_1}{2}\end{pmatrix}</span> 「注意，是共轭转置！如果矩阵元素是复数，我们必须进行共轭操作！」 <span class="tex-math tex-display">\begin{aligned}
\left|\Psi_2\right\rangle&amp;=\begin{pmatrix}\cos\frac{\theta_2}{2}\\[2pt] i\sin\frac{\theta_2}{2}\end{pmatrix}\\
\langle\Psi_1|\Psi_2\rangle&amp;=\begin{pmatrix}\cos\frac{\theta_1}{2}&amp;\sin\frac{\theta_1}{2}\end{pmatrix}\begin{pmatrix}\cos\frac{\theta_2}{2}\\[2pt] i\sin\frac{\theta_2}{2}\end{pmatrix}=\cos\frac{\theta_1}{2}\cos\frac{\theta_2}{2}+i\sin\frac{\theta_1}{2}\sin\frac{\theta_2}{2}\\
F&amp;=\left|\langle\Psi_1|\Psi_2\rangle\right|^2=\cos^2\frac{\theta_1}{2}\cos^2\frac{\theta_2}{2}+\sin^2\frac{\theta_1}{2}\sin^2\frac{\theta_2}{2}
\end{aligned}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>首先进行直积 <span class="tex-math tex-display">\left|\Psi\right\rangle\otimes\left|\Phi^+\right\rangle=\frac{\alpha}{\sqrt{2}}\left|000\right\rangle+\frac{\alpha}{\sqrt{2}}\left|011\right\rangle+\frac{\beta}{\sqrt{2}}\left|100\right\rangle+\frac{\beta}{\sqrt{2}}\left|111\right\rangle</span> 利用简答题第 9 题， <span class="tex-math tex-display">\begin{aligned}
\left|00\right\rangle&amp;=\frac{1}{\sqrt{2}}\Big(\left|\Phi^+\right\rangle+\left|\Phi^-\right\rangle\Big)\\
\left|01\right\rangle&amp;=\frac{1}{\sqrt{2}}\Big(\left|\Psi^+\right\rangle+\left|\Psi^-\right\rangle\Big)\\
\left|10\right\rangle&amp;=\frac{1}{\sqrt{2}}\Big(\left|\Psi^+\right\rangle-\left|\Psi^-\right\rangle\Big)\\
\left|11\right\rangle&amp;=\frac{1}{\sqrt{2}}\Big(\left|\Phi^+\right\rangle-\left|\Phi^-\right\rangle\Big)
\end{aligned}</span> 因此， <span class="tex-math tex-display">\begin{aligned}
\left|\Psi\right\rangle\otimes\left|\Phi^+\right\rangle&amp;=\frac{\alpha}{2}\Big(\left|\Phi^+\right\rangle+\left|\Phi^-\right\rangle\Big)\otimes\left|0\right\rangle+\frac{\alpha}{2}\Big(\left|\Psi^+\right\rangle+\left|\Psi^-\right\rangle\Big)\otimes\left|1\right\rangle\\
&amp;\quad+\frac{\beta}{2}\Big(\left|\Psi^+\right\rangle-\left|\Psi^-\right\rangle\Big)\otimes\left|0\right\rangle+\frac{\beta}{2}\Big(\left|\Phi^+\right\rangle-\left|\Phi^-\right\rangle\Big)\otimes\left|1\right\rangle\\
&amp;=\frac{1}{2}\left|\Psi^+\right\rangle\otimes\Big(\beta\left|0\right\rangle+\alpha\left|1\right\rangle\Big)+\frac{1}{2}\left|\Psi^-\right\rangle\otimes\Big({-\beta}\left|0\right\rangle+\alpha\left|1\right\rangle\Big)\\
&amp;\quad+\frac{1}{2}\left|\Phi^+\right\rangle\otimes\Big(\alpha\left|0\right\rangle+\beta\left|1\right\rangle\Big)+\frac{1}{2}\left|\Phi^-\right\rangle\otimes\Big(\alpha\left|0\right\rangle-\beta\left|1\right\rangle\Big)
\end{aligned}</span> 对第 1–2 个量子比特进行 Bell 基测量，</p>
<p>(A) 如果测量得到 <span class="tex-math">\left|\Psi^+\right\rangle</span>，那么第 3 个量子比特变为 <span class="tex-math">\beta\left|0\right\rangle+\alpha\left|1\right\rangle=\begin{pmatrix}\beta\\\alpha\end{pmatrix}</span>，经过矩阵 <span class="tex-math">\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}</span> 可还原到 <span class="tex-math">\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}\begin{pmatrix}\beta\\\alpha\end{pmatrix}=\begin{pmatrix}\alpha\\\beta\end{pmatrix}</span>。</p>
<p>(B) 如果测量得到 <span class="tex-math">\left|\Psi^-\right\rangle</span>，那么第 3 个量子比特变为 <span class="tex-math">-\beta\left|0\right\rangle+\alpha\left|1\right\rangle=\begin{pmatrix}-\beta\\\alpha\end{pmatrix}</span>，经过矩阵 <span class="tex-math">\begin{pmatrix}0&amp;1\\-1&amp;0\end{pmatrix}</span> 可还原到 <span class="tex-math">\begin{pmatrix}0&amp;1\\-1&amp;0\end{pmatrix}\begin{pmatrix}-\beta\\\alpha\end{pmatrix}=\begin{pmatrix}\alpha\\\beta\end{pmatrix}</span>。</p>
<p>(C) 如果测量得到 <span class="tex-math">\left|\Phi^+\right\rangle</span>，那么第 3 个量子比特变为 <span class="tex-math">\alpha\left|0\right\rangle+\beta\left|1\right\rangle=\begin{pmatrix}\alpha\\\beta\end{pmatrix}</span>。</p>
<p>(D) 如果测量得到 <span class="tex-math">\left|\Phi^-\right\rangle</span>，那么第 3 个量子比特变为 <span class="tex-math">\alpha\left|0\right\rangle-\beta\left|1\right\rangle=\begin{pmatrix}\alpha\\-\beta\end{pmatrix}</span>，经过矩阵 <span class="tex-math">\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}</span> 可还原到 <span class="tex-math">\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}\begin{pmatrix}\alpha\\-\beta\end{pmatrix}=\begin{pmatrix}\alpha\\\beta\end{pmatrix}</span>。</p>
</dd>
</dl>
</div>
