---
title: "2026 年秋季学期量子力学（A）期中试卷（石名俊班）"
---

# 2026 年秋季学期量子力学（A）期中试卷（石名俊班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2026-fall-midterm-answers) / [试题+答案](/physics/quantum-mechanics/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2026-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2026-fall-midterm.pdf)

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
</div>

## 问题 2（20 分）

<div class="exam-body" v-pre>
<p>考虑自旋 1/2 粒子的密度矩阵 <span class="tex-math tex-display">\rho=\begin{pmatrix}\rho_{00} &amp; \rho_{01}\\ \rho_{10} &amp; \rho_{11}\end{pmatrix},</span> 又可以用 Bloch 向量表示： <span class="tex-math tex-display">\rho=\frac12\left(\mathbf{1}+\mathbf{r}\cdot\bm{\sigma}\right).</span> 我们希望建立 <span class="tex-math">\rho</span> 的矩阵元与 Bloch 向量之间的直接联系：找到一个矩阵 <span class="tex-math">V</span>，使得 <span class="tex-math tex-display">\begin{pmatrix}1\\ r_1\\ r_2\\ r_3\end{pmatrix}
=V\begin{pmatrix}\rho_{00}\\ \rho_{01}\\ \rho_{10}\\ \rho_{11}\end{pmatrix}.</span></p>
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
</div>

## 问题 6（20 分）

<div class="exam-body" v-pre>
<p>Jarzynski 等式是非平衡统计物理中一个非常深刻的结果. 它说明：即使一个热力学过程进行得很快，系统严重偏离平衡态，我们仍然可以通过对不同实验中所做功的统计平均，准确地得到两个平衡态之间的自由能差.</p>
<p>在量子情形下，通常我们可以测量能量，但对于一般的时间依赖量子过程，功并不能简单地定义为一个通常意义下的对厄密算子进行单次测量得到的结果，一种标准方法是两次能量测量方案.</p>
<p>考虑一个有限维、在驱动期间与环境隔离的量子系统. 初始时刻 Hamilton 量设为 <span class="tex-math">H_A</span>，满足 <span class="tex-math tex-display">H_A\lvert n^A\rangle=E_n^A\lvert n^A\rangle.</span> 初始态是 Gibbs 态： <span class="tex-math tex-display">\rho_A=\frac{e^{-\beta H_A}}{Z_A},\qquad Z_A=\operatorname{Tr}\left(e^{-\beta H_A}\right),</span> 其中 <span class="tex-math">\beta=\dfrac{1}{k_BT}</span>，<span class="tex-math">k_B</span> 为 Boltzmann 常数，<span class="tex-math">T</span> 为温度. 初始测量得到能量 <span class="tex-math">E_n^A</span> 的概率为 <span class="tex-math tex-display">p_n^A=\frac{e^{-\beta E_n^A}}{Z_A}.</span> 通过改变 Hamilton 量，让系统在一个时间依赖的 Hamilton 量 <span class="tex-math">H(t)</span> 的支配下演化，演化算子为 <span class="tex-math">U(t)</span>. 在 <span class="tex-math">\tau</span> 时刻，系统的 Hamilton 量为 <span class="tex-math">H_B</span>，满足 <span class="tex-math tex-display">H_B\lvert m^B\rangle=E_m^B\lvert m^B\rangle.</span> 如果初始测量结果为 <span class="tex-math">n</span>，最终 <span class="tex-math">\tau</span> 时刻的测量结果为 <span class="tex-math">m</span>，那么定义该次实验的功为 <span class="tex-math tex-display">W_{mn}=E_m^B-E_n^A.</span> 对应的联合概率为 <span class="tex-math tex-display">p(n,m)=\frac{e^{-\beta E_n^A}}{Z_A}\left|\langle m^B\rvert U(t)\lvert n^A\rangle\right|^2.</span> 证明 Jarzynski 等式 <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F},</span> 其中 <span class="tex-math tex-display">\left\langle e^{-\beta W}\right\rangle=\sum_{n,m}p(n,m)e^{-\beta W_{mn}},</span> <span class="tex-math">\Delta F=F_B-F_A</span>，<span class="tex-math">F_A</span> 和 <span class="tex-math">F_B</span> 分别是初始时刻和最终时刻系统的自由能， <span class="tex-math tex-display">F_A=-k_BT\ln\left(\operatorname{Tr}\left[e^{-\beta H_A}\right]\right)=-k_BT\ln Z_A,</span> <span class="tex-math">F_B</span> 与此类似.</p>
</div>
