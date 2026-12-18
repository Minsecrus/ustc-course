---
title: "2023 年秋季学期量子力学（A）期末试卷（杨焕雄班）"
---

# 2023 年秋季学期量子力学（A）期末试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2023-fall-final-yhx-answers) / [试题+答案](/physics/quantum-mechanics/2023-fall-final-yhx-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-yhx.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-yhx.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-final-yhx/2023-fall-final-yhx.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-yhx-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-yhx-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为 <span class="tex-math tex-display">H=\begin{pmatrix} E_1+\epsilon &amp; \epsilon\\ \epsilon &amp; E_2+\epsilon\end{pmatrix}\tag{1}</span> 式中约定 <span class="tex-math">E_1</span>，<span class="tex-math">E_2</span> 与 <span class="tex-math">\epsilon</span> 皆为实常数，它们的取值满足不等式 <span class="tex-math">E_2&gt;E_1\gg\epsilon&gt;0</span>. (a) 请精确求解体系的能量本征值谱和能量本征矢量系(10分). (b) 请使用微扰论计算能量本征态和本征值的近似表达式，要求能量本征态与能量本征值的精度分别保持在参数 <span class="tex-math">\epsilon</span> 的线性和二次幂(10分).</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑一个在中心力场 <span class="tex-math">V(r)</span> 中运动的零自旋粒子，设其处在由如下波函数描写的量子态： <span class="tex-math tex-display">\psi(r,\theta,\phi)=\frac{1}{\sqrt3}R(r)\Theta(\theta)\cos(3\phi)\tag{18}</span> 式中因子波函数 <span class="tex-math">R(r)</span> 与 <span class="tex-math">\Theta(\theta)</span> 的函数形式均未知. (a) 倘若在此态下对体系的轨道角动量 <span class="tex-math">z</span>-分量 <span class="tex-math">L_3</span> 做一次测量，请问可能的测量值有哪些(10分)? (b) 倘若接下来测量体系的轨道角动量平方 <span class="tex-math">\bm{L}^2</span>，请问有哪些可能的测量值(10分)?</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑由全同粒子构成的二粒子体系. 设粒子质量为 <span class="tex-math">\mu</span>，自旋为 <span class="tex-math">s=1/2</span>. 不计二粒子之间可能存在的相互作用，体系的哈密顿算符可表为 <span class="tex-math">\hat{H}=\hat{H}_1+\hat{H}_2</span>，式中 <span class="tex-math tex-display">\hat{H}_j=-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x_j^2}+\frac12\mu\omega^2x_j^2,\qquad\qquad (j=1,\ 2)\tag{22}</span> 计及粒子自旋，请分别确定出体系前2个最低能级的：(a)能量本征值(5分)；(b)归一化能量本征函数(10分)；(c)各个能级的简并度(5分).</p>
<p><strong>Hint:</strong></p>
<p><span class="tex-math">\hat{H}_j</span> 本征值方程 <span class="tex-math">\hat{H}_j\psi_{n_j}(x_j)=\varepsilon_{n_j}\psi_{n_j}(x_j)</span> 的解是： <span class="tex-math tex-display">\varepsilon_{n_j}=\left(n_j+\frac12\right)\hbar\omega,\qquad \psi_{n_j}(x_j)=\sqrt{\frac{\alpha}{\sqrt{\pi}\,2^{n_j}n_j!}}\,H_{n_j}(\alpha x_j)e^{-\alpha^2x_j^2/2},\qquad n_j=0,\ 1,\ 2,\ \cdots\tag{23}</span> 式中 <span class="tex-math">\alpha=\sqrt{\mu\omega/\hbar}</span>，<span class="tex-math">H_{n_j}(\alpha x_j)</span> 是 <span class="tex-math">n_j</span> 阶的厄米多项式. 几个低阶厄米多项式的显示表达式是：<span class="tex-math">H_0(\alpha x_j)=1</span>，<span class="tex-math">H_1(\alpha x_j)=2\alpha x_j</span>，<span class="tex-math">H_2(\alpha x_j)=4\alpha^2x_j^2-2</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>氢原子起初(<span class="tex-math">t\leq0</span>)处在基态 <span class="tex-math">\psi_{100}(\bm{r})</span>. 从 <span class="tex-math">t=0</span> 时刻起将其置于时变的均匀外电场 <span class="tex-math">\bm{E}(t)=\mathscr{E}_0e^{-t/\tau}\bm{e}_3</span> 中，式中 <span class="tex-math">\tau</span> 为一正的实参数，<span class="tex-math">\bm{e}_3</span> 是笛卡尔坐标系第3轴方向的单位基矢. 使用含时微扰论至一级近似，计算：在足够长的时间之后(即 <span class="tex-math">t\to\infty</span>)，氢原子被发现处在第一激发态[即氢原子主量子数 <span class="tex-math">n=2</span> 的能量本征态 <span class="tex-math">\psi_{21m}(\bm{r})</span>]的概率(20分). 计算过程中请忽略电子的自旋.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一个质量为 <span class="tex-math">\mu</span>、能量为 <span class="tex-math">E=\hbar^2k^2/2\mu</span> 的自由粒子进入到中心力场 <span class="tex-math">V(r)=V_0e^{-r^2/a^2}</span> 并发生了弹性散射，约定常参数 <span class="tex-math">V_0</span> 与 <span class="tex-math">a</span> 均大于零，它们分别描写相互作用有效势能的峰值和力程. (a) 使用一级波恩近似计算粒子的微分散射截面(10分)；(b) 求出总散射截面(7分)；(c)倘若 <span class="tex-math">E\approx V_0=\gamma\hbar^2/2\mu a^2</span> 且无量纲参数 <span class="tex-math">\gamma\gg5</span>，请写出总散射截面的近似表达式(3分).</p>
<p><strong>Hint:</strong> <span class="tex-math tex-display">\int_0^\infty e^{-\alpha x^2}\sin(\beta x)x\,\mathrm{d}x=\frac{\sqrt{\pi}\,\beta}{4\alpha^{3/2}}\,e^{-\frac{\beta^2}{4\alpha}}\,;\qquad\forall\ \alpha&gt;0,\ \ \beta&gt;0\tag{38}</span></p>
</dd>
</dl>
</div>
