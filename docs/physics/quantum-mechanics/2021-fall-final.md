---
title: "2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）"
---

# 2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2021-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>若干提示：</strong></p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>全卷共 5 题，每题 20 分.</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>利用极角 <span class="tex-math">\theta</span> 和方位角 <span class="tex-math">\phi</span>，可以把 <span class="tex-math">(\theta,\phi)</span> 方向的单位矢量 <span class="tex-math">\bm{n}</span> 在笛卡尔直角坐标系中表为： <span class="tex-math tex-display">\bm{n}=\bm{e}_3\cos\theta+\bm{e}_1\sin\theta\cos\phi+\bm{e}_2\sin\theta\sin\phi</span> 所以在泡利表象中， <span class="tex-math tex-display">\bm{\sigma}\cdot\bm{n}=\begin{pmatrix}\cos\theta &amp; \sin\theta\,e^{-i\phi}\\ \sin\theta\,e^{i\phi} &amp; -\cos\theta\end{pmatrix}</span></p>
</dd>
<dt><span>③</span></dt>
<dd>
<p>球贝塞尔函数具有近似表达式： <span class="tex-math tex-display">j_l(x)\Big|_{x\ll1}\approx\frac{x^l}{(2l+1)!!}</span></p>
</dd>
<dt><span>④</span></dt>
<dd>
<p>几个可能有用的积分公式： <span class="tex-math tex-display">\begin{align*}
\int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{\pi y}{a}\right)}{a^2}
&amp;=V_0\left(\frac{b}{a}-\frac{\pi^2b^3}{6a^3}+O\left(b^4\right)\right)\\
\int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{\pi x}{a}\right)\sin^2\left(\frac{\pi y}{a}\right)}{a^2}
&amp;=V_0\left(\frac{3b}{4a}-\frac{\pi^2b^3}{6a^3}+O\left(b^4\right)\right)\\
\int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{2\pi x}{a}\right)\sin\left(\frac{2\pi y}{a}\right)}{a^2}
&amp;=V_0\left(\frac{b}{a}-\frac{2\pi^2b^3}{3a^3}+O\left(b^4\right)\right)\\
\int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{2\pi x}{a}\right)\sin^2\left(\frac{\pi y}{a}\right)}{a^2}
&amp;=V_0\left(\frac{b}{2a}+O\left(b^4\right)\right)\\
\int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{2\pi x}{a}\right)\sin\left(\frac{\pi y}{a}\right)\sin\left(\frac{2\pi y}{a}\right)}{a^2}
&amp;=V_0\left(\frac{b}{2a}-\frac{5\pi^2b^3}{12a^3}+O\left(b^4\right)\right)\\
\int_0^a\!\!\int_0^a dxdy\;V(x,y)\frac{\sin^2\left(\frac{2\pi x}{a}\right)\sin^2\left(\frac{2\pi y}{a}\right)}{a^2}
&amp;=V_0\left(\frac{3b}{4a}-\frac{2\pi^2b^3}{3a^3}+O\left(b^4\right)\right)
\end{align*}</span></p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个质量为 <span class="tex-math">\mu</span>、能量为 <span class="tex-math">E=\dfrac{k^2\hbar^2}{2\mu}</span> 的自由粒子进入到球对称势场 <span class="tex-math tex-display">V(r)=\frac{\beta\hbar^2}{2\mu a}\,\delta(r-a),\quad \beta&gt;0</span> 无量纲参数 <span class="tex-math">\beta</span> 的取值范围是 <span class="tex-math">0&lt;\beta\ll1</span> 以致于 <span class="tex-math">V(r)</span> 可以视为微扰. 假设 <span class="tex-math">ka\ll1</span>，请使用分波法计算散射振幅、微分散射截面和总截面.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>忽略电子自旋，设 <span class="tex-math">t=0</span> 时刻氢原子处在由波函数 <span class="tex-math tex-display">\Psi(\bm{r},0)=\frac{1}{\sqrt5}\Big[\sqrt3\,\psi_{100}(\bm{r})+\psi_{211}(\bm{r})-i\,\psi_{21,-1}(\bm{r})\Big]</span> 描写的量子态下，这里 <span class="tex-math">\psi_{nlm}(\bm{r})</span> 是氢原子正交归一的能量本征函数。倘若氢原子在无观测者干扰的情形下自发地演化到 <span class="tex-math">t</span> 时刻 <span class="tex-math">(t&gt;0)</span>，</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>求出氢原子在 <span class="tex-math">t</span> 时刻的波函数 <span class="tex-math">\Psi(\bm{r},t)</span>.</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>体系能量的平均值是多少？它是否随时间变化？</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">t</span> 时刻电子轨道角动量量子数取值为 <span class="tex-math">l=m=1</span> 的概率是多少？</p>
</dd>
<dt><span>④</span></dt>
<dd>
<p>倘若观测者在 <span class="tex-math">t</span> 时刻对电子的轨道角动量进行了一次测量，测量值为 <span class="tex-math">\bm{L}^2=2\hbar^2,\ L_3=-\hbar</span>，请问测量完成后体系的量子态由哪个波函数描写？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>某量子力学体系存在着可观测力学量 <span class="tex-math">\hat A</span> 与 <span class="tex-math">\hat B</span>，它们均与体系的哈密顿算符 <span class="tex-math">\hat H</span> 对易，即有 <span class="tex-math">\big[\hat A,\hat H\big]=\big[\hat B,\hat H\big]=0</span>. 但 <span class="tex-math">\hat A</span> 与 <span class="tex-math">\hat B</span> 之间是反对易的， <span class="tex-math tex-display">\hat A\hat B+\hat B\hat A=0</span> 且 <span class="tex-math">\hat A</span> 和 <span class="tex-math">\hat B</span> 均没有零本征值. 进一步假设体系的量子态空间是一个有限维的 Hilbert 空间. 试证明：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>系统的能量本征态必定都是简并的.</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>力学量算符 <span class="tex-math">\hat A</span> 和 <span class="tex-math">\hat B</span> 对应矩阵的迹为零，即有 <span class="tex-math">\mathrm{tr}(\hat A)=\mathrm{tr}(\hat B)=0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>自旋 <span class="tex-math">\frac{1}{2}</span> 的量子力学体系可以处在两种不同的量子态上， <span class="tex-math tex-display">\lvert \psi_1\rangle=\frac{\sqrt3}{2}\left\lvert \frac 12\right\rangle-\frac12\left\lvert -\frac 12\right\rangle,\quad \lvert \psi_2\rangle=\frac12\left\lvert \frac 12\right\rangle-\frac{\sqrt3}{2}\left\lvert -\frac 12\right\rangle</span> 式中 <span class="tex-math">\left\lvert \pm\frac 12\right\rangle</span> 是泡利矩阵 <span class="tex-math">\sigma_3</span> 的本征右矢， <span class="tex-math tex-display">\sigma_3\left\lvert \pm\frac 12\right\rangle=\pm\left\lvert \pm\frac 12\right\rangle.</span></p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>假设对这两种自旋态进行同一方向 <span class="tex-math">\bm{n}</span> 上的投影测量，测量算符为 <span class="tex-math">\bm{\sigma}\cdot\bm{n}</span>. 请问力学量算符 <span class="tex-math">\bm{\sigma}\cdot\bm{n}</span> 的本征值和本征态分别是多少？当 <span class="tex-math">\bm{n}</span> 为何种方向取值时，两输入态对应的测量值和塌缩几率完全相同？</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>现对该系统外加一沿方向 <span class="tex-math">\bm{n}</span> 的匀强磁场，对应的哈密顿算符为 <span class="tex-math tex-display">\hat H=\hbar\omega\,\bm{\sigma}\cdot\bm{n}</span> 式中 <span class="tex-math">\omega</span> 是一具有频率量纲的实参数. 请问是否存在某个方向 <span class="tex-math">\bm{n}</span>，使得动力学演化下 <span class="tex-math">\lvert \psi_1\rangle</span> 和 <span class="tex-math">\lvert \psi_2\rangle</span> 都可以演化到各自的正交态上，即系统幺正演化满足条件 <span class="tex-math tex-display">\langle\psi_1|\hat U(t)|\psi_1\rangle=\langle\psi_2|\hat U(t)|\psi_2\rangle=0</span> 如果存在这样的 <span class="tex-math">\bm{n}</span>，试给出具体的演化时长 <span class="tex-math">t</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>两全同粒子被置于一宽度为 <span class="tex-math">a</span> 的无限深势阱中，<span class="tex-math">0\leq x_1,\,x_2\leq a</span>. 粒子质量为 <span class="tex-math">\mu</span>. 两粒子间存在一个很弱的等效短程排斥相互作用， <span class="tex-math tex-display">V(x_1,\,x_2)=\begin{cases}V_0, &amp; |x_1-x_2|\leq b\\ 0, &amp; |x_1-x_2|&gt;b\end{cases}</span> 此处 <span class="tex-math">0&lt;b\ll a,\ V_0&gt;0</span>.</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>如果两粒子为自旋为零的玻色子，忽略粒子间的相互作用，求出此体系基态和第一激发态的归一化波函数与相应的能量本征值.</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>计及粒子间的相互作用，精确到微扰论的一级修正，计算上一问中体系基态与第一激发态的能量本征值. 结果保留到参数 <span class="tex-math">b</span> 的非零领头阶.</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p>如果两粒子是一对自旋 <span class="tex-math">1/2</span> 费米子，且体系的自旋态处于三重态之一的 <span class="tex-math tex-display">\lvert 11\rangle=\left\lvert \frac 12,\,\frac 12\right\rangle</span> 忽略粒子间的相互作用，求出此体系基态归一化波函数与相应的能量本征值.</p>
</dd>
<dt><span>④</span></dt>
<dd>
<p>计及粒子间的相互作用，精确到微扰论的一级修正，计算上一问中二费米子体系基态能量本征值. 结果保留到参数 <span class="tex-math">b</span> 的非零领头阶.</p>
</dd>
<dt><span>⑤</span></dt>
<dd>
<p>比较以上计算中，费米子与玻色子基态能量一级修正的大小. 然后，请从基本原理角度论证结果为何如此.</p>
</dd>
</dl>
</dd>
</dl>
</div>
