---
title: "2024 年秋季学期量子力学（A）期末试卷（杨焕雄班）"
---

# 2024 年秋季学期量子力学（A）期末试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2024-fall-final-yhx-answers) / [试题+答案](/physics/quantum-mechanics/2024-fall-final-yhx-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-final-yhx.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-final-yhx.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-final-yhx/2024-fall-final-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-final-yhx.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑一维量子力学体系，设其哈密顿算符 <span class="tex-math tex-display">\begin{equation*}
\hat{H}=\frac{\hat{p}^2}{2\mu}+V(\hat{x})
\tag{1}
\end{equation*}</span> 仅存在离散的本征值谱(对应束缚态)，能量本征值方程表为 <span class="tex-math">\hat{H}\,|n\rangle=E_n\,|n\rangle</span>.</p>
<p>(1). 计算矩阵元 <span class="tex-math">\langle n|\Big[\hat{x},\ \Big[\hat{x},\ \hat{H}\Big]\Big]\,|n\rangle</span>；</p>
<p>(2). 利用(1)的结果验证海森堡量子化条件： <span class="tex-math tex-display">\begin{equation*}
\sum_m(E_n-E_m)\Big|\langle n|\hat{x}\,|m\rangle\Big|^2=-\frac{\hbar^2}{2\mu}
\tag{2}
\end{equation*}</span></p>
<p>(3). 设 <span class="tex-math">V(x)=\frac{1}{2}\mu\omega^2x^2</span>，计算矩阵元 <span class="tex-math">\langle n|\hat{x}\,|m\rangle</span> 并通过计算(2)式左端的和式检验(2)的结果.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一个质量为 <span class="tex-math">\mu</span>、电荷量为 <span class="tex-math">q</span> 的零自旋粒子在球对称静电场中运动，其量子态在某规范中由波函数 <span class="tex-math">\psi(\bm{r},t)</span> 描写， <span class="tex-math tex-display">\begin{equation*}
i\hbar\frac{\partial}{\partial t}\psi(\bm{r},t)=-\frac{\hbar^2}{2\mu}\left(\bm{\nabla}-\frac{i}{\hbar}\alpha^2t\bm{r}\right)^2\psi(\bm{r},t)
\tag{13}
\end{equation*}</span> 式中 <span class="tex-math">\bm{r}=r\bm{e}_r</span> 为场点的位置矢径，<span class="tex-math">\alpha</span> 为某携带量纲的常参数.</p>
<p>(1). 能否找到一个新规范，使得球对称静电场的矢量势 <span class="tex-math">\bm{A}'=0</span>？</p>
<p>(2). 设新规范中粒子的波函数为 <span class="tex-math">\psi'(\bm{r},t)</span>. 请写出 <span class="tex-math">\psi'(\bm{r},t)</span> 服从的含时薛定谔方程.</p>
<p>(3). 此带电粒子是否存在束缚定态？若存在，请给出基态下粒子的能量本征值.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑由全同粒子构成的二粒子体系. 倘若两个质量为 <span class="tex-math">\mu</span>、动能为 <span class="tex-math">E=\hbar^2k^2/2\mu</span> 的零自旋标量粒子沿 <span class="tex-math">z</span> 轴发生了对心弹性碰撞，则碰撞后体系空间波函数满足的边界条件在质心系中应该是： <span class="tex-math tex-display">\begin{equation*}
\psi(r)\Big|_{r\to\infty}\sim e^{ikz}+e^{-ikz}+\big[f(\theta)+f(\pi-\theta)\big]\frac{e^{ikr}}{r}
\tag{19}
\end{equation*}</span> 式中 <span class="tex-math">f(\theta)e^{ikr}/r</span> 和 <span class="tex-math">f(\pi-\theta)e^{ikr}/r</span> 分别描写碰撞后一个粒子从散射角 <span class="tex-math">\theta</span> 方向出射、另一个粒子从散射角 <span class="tex-math">(\pi-\theta)</span> 方向出射，此处已经计及了体系的动量守恒. 体系的微分散射截面是： <span class="tex-math tex-display">\begin{equation*}
\sigma(\theta)=\Big|f(\theta)+f(\pi-\theta)\Big|^2
\tag{20}
\end{equation*}</span> 现在考虑两个质量为 <span class="tex-math">\mu</span>、动能为 <span class="tex-math">E=\hbar^2k^2/2\mu</span>、自旋为 <span class="tex-math">s=\frac{1}{2}</span> 的旋量粒子沿 <span class="tex-math">z</span> 轴发生了对心弹性碰撞，</p>
<p>(1). 倘若体系处在自旋三重态，请写出质心系中体系空间波函数的边界条件和微分散射截面.</p>
<p>(2). 倘若体系处在自旋单态，请写出质心系中体系空间波函数的边界条件和微分散射截面.</p>
<p>(3). 设 <span class="tex-math">f(\theta)=\sum_{l=0}^{\infty}a_l(2l+1)P_l(\cos\theta)</span>，请问当体系处在何种自旋态情形下，碰撞后粒子绝不会从 <span class="tex-math">\theta=90^\circ</span> 方向出射？</p>
<p><strong>Hint:</strong></p>
<p>勒让德多项式 <span class="tex-math">P_l(x)</span> 的表达式是： <span class="tex-math tex-display">\begin{equation*}
P_l(x)=\frac{1}{2^l\,l!}\frac{\partial^l}{\partial x^l}(x^2-1)^l
\tag{21}
\end{equation*}</span> 它具有性质：<span class="tex-math">P_l(x)=(-1)^lP_l(-x)</span>. 几个低阶勒让德多项式的显示表达式是：<span class="tex-math">P_0(x)=1</span>，<span class="tex-math">P_1(x)=x</span>，<span class="tex-math">P_2(x)=\frac{1}{2}(3x^2-1)</span>，<span class="tex-math">P_3=\frac{1}{2}(4x^3-3x)</span>（原文如此）.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑由位置表象哈密顿算符 <span class="tex-math tex-display">\begin{equation*}
\hat{H}_0=-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac{1}{2}\mu\omega^2x^2
\tag{29}
\end{equation*}</span> 描写的一维量子力学粒子，约定其在初始时刻(即 <span class="tex-math">t\to-\infty</span>)所处的量子态是 <span class="tex-math">\hat{H}_0</span> 的基态. 假设从 <span class="tex-math">t=0</span> 时刻起给振子施加微扰使得其哈密顿算符变为： <span class="tex-math tex-display">\begin{equation*}
\hat{H}=\hat{H}_0+g\sqrt{\frac{\mu^3\omega^3}{\hbar^3}}\,x^3e^{-t/\tau}\theta(t)
\tag{30}
\end{equation*}</span> 式中 <span class="tex-math">\tau</span> 为已知的特征时间(<span class="tex-math">\tau&gt;0</span>)，<span class="tex-math">g</span> 为无量纲耦合常数(<span class="tex-math">0&lt;g\ll1</span>)，<span class="tex-math">\theta(t)</span> 是 Heaviside 阶梯函数. 请问当微扰持续足够长的时间后(<span class="tex-math">t\to+\infty</span>)，粒子跃迁到 <span class="tex-math">\hat{H}_0</span> 的各个本征态的概率是多少？请使用含时微扰论进行计算并精确到一级近似.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑由哈密顿算符 <span class="tex-math tex-display">\begin{equation*}
\hat{H}=-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac{1+\sigma_z}{4}\mu\omega^2x^2
\tag{37}
\end{equation*}</span> 描写的质量为 <span class="tex-math">\mu</span>、自旋为 <span class="tex-math">1/2</span> 的一维量子力学简谐振子，约定其在初始时刻(即 <span class="tex-math">t=0</span>)所处的量子态是 <span class="tex-math tex-display">\begin{equation*}
\psi(x,0)=\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\bigl(-\mu\omega x^2/2\hbar\bigr)\otimes\frac{1}{\sqrt{2}}\Big[\,|+\rangle-|-\rangle\Big]
\tag{38}
\end{equation*}</span> 式中 <span class="tex-math">|\pm\rangle</span> 是泡利算符 <span class="tex-math">\sigma_z</span> 的本征矢量，<span class="tex-math">\sigma_z\,|\pm\rangle=\pm\,|\pm\rangle</span>.</p>
<p>(1). 请问 <span class="tex-math">\psi(x,0)</span> 是不是该简谐振子的一个能量本征态？</p>
<p>(2). 请计算 <span class="tex-math">\psi(x,0)</span> 态下体系的能量平均值.</p>
<p>(3). 假设在无观测者介入的情况下体系自然地演化到时刻 <span class="tex-math">t\,(t&gt;0)</span>. 此时观测者使用斯特恩-盖拉赫实验测量此简谐振子的自旋角动量. 请问获得测量值 <span class="tex-math">s_z=-\hbar/2</span> 的概率为多少？</p>
<p><strong>Hint:</strong> <span class="tex-math tex-display">\begin{equation*}
\int_{-\infty}^{\infty}e^{ax^2+bx}\,\mathrm{d}x=\sqrt{\frac{\pi}{-a}}\,e^{-b^2/4a},\qquad\mathrm{Re}(a)\le0\ \ \text{but}\ \ a\neq0
\tag{39}
\end{equation*}</span></p>
</dd>
</dl>
</div>
