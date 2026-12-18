---
title: "2024 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答"
---

# 2024 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2024-fall-final-yhx) / [答案](/physics/quantum-mechanics/2024-fall-final-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-final-yhx-with-answers.pdf) · [⬇️ 下载 PDF（143 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-final-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-final-yhx/2024-fall-final-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-final-yhx.pdf)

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
<p><strong>【解答】</strong> (1). 注意到： <span class="tex-math tex-display">\begin{equation*}
\Big[\hat{x},\hat{H}\Big]=\frac{1}{2\mu}\big[\hat{x},\hat{p}^2\big]=\frac{i\hbar}{\mu}\hat{p},\qquad
\Big[\hat{x},\Big[\hat{x},\hat{H}\Big]\Big]=-\frac{\hbar^2}{\mu}
\tag{3}
\end{equation*}</span> 离散的能量本征值谱对应着束缚态，因此 <span class="tex-math">|n\rangle</span> 可以正常归一化，<span class="tex-math">\langle m|n\rangle=\delta_{mn}</span>. 所以， <span class="tex-math tex-display">\begin{equation*}
\langle n|\Big[\hat{x},\ \Big[\hat{x},\ \hat{H}\Big]\Big]\,|n\rangle=-\frac{\hbar^2}{\mu}\langle n|n\rangle=-\frac{\hbar^2}{\mu}
\tag{4}
\end{equation*}</span> <span style="color: red">本小题满分为5分，其中(3)式的两个对易关系分别得分2分和1分，直接写出(4)式仅得2分.</span></p>
<p>(2). 仅存在离散的能量本征值谱意味着束缚态是完备的，<span class="tex-math">\sum_m|m\rangle\langle m|=\mathbb{I}</span>. 所以， <span class="tex-math tex-display">\begin{align*}
-\hbar^2/\mu
&amp;=\langle n|\Big[\hat{x},\ \Big[\hat{x},\ \hat{H}\Big]\Big]\,|n\rangle
=\langle n|\hat{x}\Big[\hat{x},\ \hat{H}\Big]\,|n\rangle-\langle n|\Big[\hat{x},\ \hat{H}\Big]\hat{x}\,|n\rangle\\
&amp;=\sum_m\langle n|\hat{x}\,|m\rangle\langle m|\Big[\hat{x},\ \hat{H}\Big]\,|n\rangle
-\sum_m\langle n|\Big[\hat{x},\ \hat{H}\Big]\,|m\rangle\langle m|\hat{x}\,|n\rangle\\
&amp;=\sum_m\langle n|\hat{x}\,|m\rangle(E_n-E_m)\langle m|\hat{x}\,|n\rangle
-\sum_m(E_m-E_n)\langle n|\hat{x}\,|m\rangle\langle m|\hat{x}\,|n\rangle\\
&amp;=2\sum_m(E_n-E_m)\big|\langle n|\hat{x}\,|m\rangle\big|^2
\tag{5}
\end{align*}</span> 亦即： <span class="tex-math tex-display">\begin{equation*}
\sum_m(E_n-E_m)\big|\langle n|\hat{x}\,|m\rangle\big|^2=-\frac{\hbar^2}{2\mu}
\tag{6}
\end{equation*}</span> <span style="color: red">本小题满分为8分，其中单位算符使用错误(例如少了求和号)或者出现了别的数学表达错误(例如括号写在了错误的位置)，扣3分. 伪证不得分.</span></p>
<p>(3). <span class="tex-math">V(x)=\frac{1}{2}\mu\omega^2x^2</span> 对应简谐振子势场， <span class="tex-math tex-display">\begin{equation*}
\hat{H}\,|n\rangle=(n+1/2)\hbar\omega\,|n\rangle\qquad\rightsquigarrow\ E_n=(n+1/2)\hbar\omega
\tag{7}
\end{equation*}</span> 此情形下可以引入占有数算符的升降算符： <span class="tex-math tex-display">\begin{equation*}
\hat{a}=\frac{\hat{p}}{\sqrt{2\mu\omega\hbar}}-i\sqrt{\frac{\mu\omega}{2\hbar}}\,\hat{x},\qquad
\hat{a}^\dagger=\frac{\hat{p}}{\sqrt{2\mu\omega\hbar}}+i\sqrt{\frac{\mu\omega}{2\hbar}}\,\hat{x}
\tag{8}
\end{equation*}</span> 使得 <span class="tex-math">\hat{a}\,|n\rangle=\sqrt{n}\,|n-1\rangle</span>，<span class="tex-math">\hat{a}^\dagger\,|n\rangle=\sqrt{n+1}\,|n+1\rangle</span>. 从(8)式可知： <span class="tex-math tex-display">\begin{equation*}
\hat{x}=i\sqrt{\frac{\hbar}{2\mu\omega}}\,(\hat{a}-\hat{a}^\dagger)
\tag{9}
\end{equation*}</span> 所以， <span class="tex-math tex-display">\begin{equation*}
\langle n|\hat{x}\,|m\rangle=i\sqrt{\frac{\hbar}{2\mu\omega}}\bigl(\sqrt{m}\,\delta_{m,n+1}-\sqrt{m+1}\,\delta_{m,n-1}\bigr)
\tag{10}
\end{equation*}</span> 换言之： <span class="tex-math tex-display">\begin{equation*}
\big|\langle n|\hat{x}\,|m\rangle\big|^2\Big|_{m\to n+1}=\frac{\hbar}{2\mu\omega}(n+1),\qquad
\big|\langle n|\hat{x}\,|m\rangle\big|^2\Big|_{m\to n-1}=\frac{\hbar}{2\mu\omega}n
\tag{11}
\end{equation*}</span> 所以， <span class="tex-math tex-display">\begin{equation*}
\sum_m(E_n-E_m)\big|\langle n|\hat{x}\,|m\rangle\big|^2=-\hbar\omega\cdot\frac{\hbar}{2\mu\omega}(n+1)+\hbar\omega\cdot\frac{\hbar}{2\mu\omega}n=-\frac{\hbar^2}{2\mu}
\tag{12}
\end{equation*}</span> 正如预期.</p>
<p><span style="color: red">本小题满分为7分，其中(7)(8)(9)(10)这四式相关的内容各自得1分(相关内容缺失则不得此分数，不交叠扣分). (11)式的两个表达式各得1分，直接写出(12)式仅得1分.</span></p>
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
<p><strong>【解答】</strong> (1). 若在某规范中电磁场的电磁势为 <span class="tex-math">(\bm{A},\ \phi)</span>，则描写质量为 <span class="tex-math">\mu</span>、电荷为 <span class="tex-math">q</span> 的零自旋带电粒子在此电磁场中运动的薛定谔方程在此规范中应表为 <span class="tex-math tex-display">\begin{equation*}
i\hbar\frac{\partial\psi}{\partial t}=-\frac{\hbar^2}{2\mu}\left(\bm{\nabla}-\frac{iq}{\hbar c}\bm{A}\right)^2\psi+q\phi\psi
\tag{14}
\end{equation*}</span> 把(14)与题目所给的薛定谔方程比较，知在此规范中 <span class="tex-math">\bm{A}=\frac{c}{q}\alpha^2t\bm{r},\ \phi=0</span>. (14)式具有规范变换 <span class="tex-math tex-display">\begin{equation*}
\psi\ \to\ \psi'=\psi e^{\frac{iq}{\hbar c}\chi(\bm{r},t)},\quad
\bm{A}\ \to\ \bm{A}'=\bm{A}+\bm{\nabla}\chi(\bm{r},t),\quad
\phi\ \to\ \phi'=\phi-\frac{1}{c}\frac{\partial\chi(\bm{r},t)}{\partial t}
\tag{15}
\end{equation*}</span> 下的不变性. 倘若改取新规范使得 <span class="tex-math">\bm{A}'=0</span>， <span class="tex-math tex-display">\begin{equation*}
0=\bm{A}+\bm{\nabla}\chi=\frac{c}{q}\alpha^2t\bm{r}+\bm{\nabla}\chi\qquad\rightsquigarrow\ \chi(\bm{r},t)=-\frac{c}{2q}\alpha^2r^2t
\tag{16}
\end{equation*}</span> 新规范中电磁场的标量势是 <span class="tex-math">\phi'=\frac{1}{2q}\alpha^2r^2</span>.</p>
<p><span style="color: red">本小题满分为7分，其中写出(14)和(15)两式的相关内容各得2分，仅仅写出(16)式的内容只能得2分，写出新规范中的电磁标势得1分.</span></p>
<p>(2). 新规范中的粒子波函数 <span class="tex-math">\psi'(\bm{r},t)</span> 服从的含时薛定谔方程是： <span class="tex-math tex-display">\begin{equation*}
i\hbar\frac{\partial\psi'}{\partial t}=-\frac{\hbar^2}{2\mu}\bm{\nabla}^2\psi'+\frac{1}{2}\alpha^2r^2\psi'
\tag{17}
\end{equation*}</span> <span style="color: red">本小题满分为7分，要求写出(17)式. 若出小错会酌情扣1分-3分.</span></p>
<p>(3). 很显然，(17)式是一个三维各向同性简谐振子的薛定谔方程，自然存在束缚态. 约定 <span class="tex-math">\omega=|\alpha|/\sqrt{\mu}</span>，此带电粒子基态的能量本征值是： <span class="tex-math tex-display">\begin{equation*}
E_0=\frac{3}{2}\hbar\omega=\frac{3\hbar\,|\alpha|}{2\sqrt{\mu}}
\tag{18}
\end{equation*}</span> <span style="color: red">本小题满分为6分，若出错至少扣3分.</span></p>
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
<p><strong>【解答】</strong> (1). 全同费米子体系的完整波函数关于任意两个粒子自由度的交换具有反对称性. 所以，倘若二旋量粒子体系处在自旋3重态，其空间波函数必然关于二粒子的交换具有反对称性. 质心系中体系空间波函数的边界条件应为： <span class="tex-math tex-display">\begin{equation*}
\psi_{\text{triple}}(r)\Big|_{r\to\infty}\sim e^{ikz}-e^{-ikz}+\big[f(\theta)-f(\pi-\theta)\big]\frac{e^{ikr}}{r}
\tag{22}
\end{equation*}</span> 微分散射截面： <span class="tex-math tex-display">\begin{equation*}
\sigma(\theta)=\big|f(\theta)-f(\pi-\theta)\big|^2
\tag{23}
\end{equation*}</span> <span style="color: red">本小题满分为7分，其中提到全同费米子体系波函数关于粒子交换反对称性得1分，(22)和(23)式各得3分.</span></p>
<p>(2). 倘若二旋量粒子体系处在自旋单态，质心系中体系空间波函数的边界条件应为： <span class="tex-math tex-display">\begin{equation*}
\psi_{\text{single}}(r)\Big|_{r\to\infty}\sim e^{ikz}+e^{-ikz}+\big[f(\theta)+f(\pi-\theta)\big]\frac{e^{ikr}}{r}
\tag{24}
\end{equation*}</span> 微分散射截面是： <span class="tex-math tex-display">\begin{equation*}
\sigma(\theta)=\big|f(\theta)+f(\pi-\theta)\big|^2
\tag{25}
\end{equation*}</span> <span style="color: red">本小题满分为7分，其中提到全同费米子体系波函数关于粒子交换反对称性得1分，(24)和(25)式各得3分.</span></p>
<p>(3). 注意到 <span class="tex-math">\cos(\pi-\theta)=-\cos\theta</span>，我们有： <span class="tex-math tex-display">\begin{align*}
f(\theta)\pm f(\pi-\theta)
&amp;=\sum_{l=0}^{\infty}a_l(2l+1)\Big[P_l(\cos\theta)\pm P_l(-\cos\theta)\Big]\\
&amp;=\sum_{l=0}^{\infty}a_l(2l+1)\Big[1\pm(-1)^l\Big]P_l(\cos\theta)
\tag{26}
\end{align*}</span> 换言之， <span class="tex-math tex-display">\begin{align*}
f(\theta)+f(\pi-\theta)&amp;=2\sum_{n=0}^{\infty}a_{2n}(4n+1)P_{2n}(\cos\theta)\\
f(\theta)-f(\pi-\theta)&amp;=2\sum_{n=0}^{\infty}a_{2n+1}(4n+3)P_{2n+1}(\cos\theta)
\tag{27}
\end{align*}</span> 因为 <span class="tex-math">P_{2n+1}(0)=0</span>，我们看到： <span class="tex-math tex-display">\begin{equation*}
\big[f(\theta)-f(\pi-\theta)\big]\Big|_{\theta\to\pi/2}\to0
\tag{28}
\end{equation*}</span> 所以当二旋量粒子体系处在自旋3重态时，碰撞后粒子绝不会沿 <span class="tex-math">\theta=90^\circ</span> 方向飞出.</p>
<p><span style="color: red">本小题满分为6分，若分析出小错酌情扣1分到2分，若结论出错则不得分.</span></p>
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
<p><strong>【解答】</strong> 精确到含时微扰论的一级近似，粒子从 <span class="tex-math">\hat{H}_0</span> 的基态 <span class="tex-math">|0\rangle</span> 跃迁到它的激发态 <span class="tex-math">|n\rangle</span> 的概率是： <span class="tex-math tex-display">\begin{align*}
P_{0\to n}
&amp;=\frac{1}{\hbar^2}\left|\int_0^{\infty}\mathrm{d}t\ \langle n|\hat{H}'(t)\,|0\rangle\exp\big[i(E_n-E_0)t/\hbar\big]\right|^2\\
&amp;=\frac{g^2\mu^3\omega^3}{\hbar^5}\big|\langle n|\hat{x}^3\,|0\rangle\big|^2\left|\int_0^{\infty}\mathrm{d}t\ \exp\left[-\left(\frac{1}{\tau}-in\omega\right)t\right]\right|^2\\
&amp;=\frac{g^2\mu^3\omega^3}{\hbar^5}\big|\langle n|\hat{x}^3\,|0\rangle\big|^2\frac{\tau^2}{1+n^2(\omega\tau)^2}
\end{align*}</span> 注意到 <span class="tex-math">\hat{H}_0</span> 可以改写为： <span class="tex-math tex-display">\begin{align*}
\hat{H}_0
&amp;=-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac{1}{2}\mu\omega^2x^2\\
&amp;=\frac{1}{2}\hbar\omega\left[-\frac{\hbar}{\mu\omega}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac{\mu\omega}{\hbar}x^2\right]\\
&amp;=\frac{1}{2}\hbar\omega\left[\left(\sqrt{\frac{\hbar}{\mu\omega}}\frac{\mathrm{d}}{\mathrm{d}x}-\sqrt{\frac{\mu\omega}{\hbar}}x\right)\left(-\sqrt{\frac{\hbar}{\mu\omega}}\frac{\mathrm{d}}{\mathrm{d}x}-\sqrt{\frac{\mu\omega}{\hbar}}x\right)+1\right]\\
&amp;=\hbar\omega\left(\hat{a}^\dagger\hat{a}+\frac{1}{2}\right)
\end{align*}</span> 式中， <span class="tex-math tex-display">\begin{equation*}
\hat{a}=\frac{1}{\sqrt{2}}\left(-\sqrt{\frac{\hbar}{\mu\omega}}\frac{\mathrm{d}}{\mathrm{d}x}-\sqrt{\frac{\mu\omega}{\hbar}}x\right),\qquad
\hat{a}^\dagger=\frac{1}{\sqrt{2}}\left(\sqrt{\frac{\hbar}{\mu\omega}}\frac{\mathrm{d}}{\mathrm{d}x}-\sqrt{\frac{\mu\omega}{\hbar}}x\right)
\tag{31}
\end{equation*}</span> 不难证明 <span class="tex-math">\big[\hat{a},\hat{a}^\dagger\big]=1</span>，<span class="tex-math">\hat{a}\,|n\rangle=\sqrt{n}\,|n-1\rangle</span>，<span class="tex-math">\hat{a}^\dagger\,|n\rangle=\sqrt{n+1}\,|n+1\rangle</span>，且： <span class="tex-math tex-display">\begin{equation*}
\hat{x}=\sqrt{\frac{\hbar}{2\mu\omega}}\,\bigl(\hat{a}+\hat{a}^\dagger\bigr)
\tag{32}
\end{equation*}</span> 所以， <span class="tex-math tex-display">\begin{align*}
\langle n|\hat{x}^3\,|0\rangle
&amp;=\left(\frac{\hbar}{2\mu\omega}\right)^{\frac{3}{2}}\langle n|\bigl(\hat{a}+\hat{a}^\dagger\bigr)^3\,|0\rangle\\
&amp;=\left(\frac{\hbar}{2\mu\omega}\right)^{\frac{3}{2}}\langle n|\bigl(\hat{a}+\hat{a}^\dagger\bigr)^2\,|1\rangle\\
&amp;=\left(\frac{\hbar}{2\mu\omega}\right)^{\frac{3}{2}}\Big[\langle n|\bigl(\hat{a}+\hat{a}^\dagger\bigr)\,|0\rangle+\sqrt{2}\,\langle n|\bigl(\hat{a}+\hat{a}^\dagger\bigr)\,|2\rangle\Big]\\
&amp;=\left(\frac{\hbar}{2\mu\omega}\right)^{\frac{3}{2}}\bigl(3\delta_{n,1}+\sqrt{6}\,\delta_{n,3}\bigr)
\tag{33}
\end{align*}</span> 从而， <span class="tex-math tex-display">\begin{equation*}
\big|\langle n|\hat{x}^3\,|0\rangle\big|^2=\left(\frac{\hbar}{2\mu\omega}\right)^3\bigl(9\delta_{n,1}+6\delta_{n,3}\bigr)
\tag{34}
\end{equation*}</span> 此式表明(在题设微扰作用下)谐振子只可能跃迁到 <span class="tex-math">\hat{H}_0</span> 的本征态 <span class="tex-math">|1\rangle</span> 或者 <span class="tex-math">|3\rangle</span> 上. 相应的跃迁概率分别是： <span class="tex-math tex-display">\begin{align*}
P_{0\to1}&amp;=\frac{9g^2}{8\hbar^2}\frac{\tau^2}{1+(\omega\tau)^2}\qquad\text{(35)}\\
P_{0\to3}&amp;=\frac{3g^2}{4\hbar^2}\frac{\tau^2}{1+9(\omega\tau)^2}\qquad\text{(36)}
\end{align*}</span> <span style="color: red">本题满分为20分，其中 <span class="tex-math">P_{0\to n}</span> 和 <span class="tex-math">\big|\langle n|\hat{x}^3\,|0\rangle\big|^2</span> 表达式的计算各得5分，计算过程出错酌情扣分. (35)和(36)两式的结果各得5分，因子出错扣1-5分.</span></p>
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
<p><strong>【解答】</strong> 采取 Pauli 表象， <span class="tex-math tex-display">\begin{equation*}
\sigma_z=\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}
\tag{40}
\end{equation*}</span> 则 <span class="tex-math">\sigma_z</span> 属于本征值 <span class="tex-math">\pm1</span> 的本征矢量是： <span class="tex-math tex-display">\begin{equation*}
|+\rangle=\begin{pmatrix}1\\0\end{pmatrix},\qquad|-\rangle=\begin{pmatrix}0\\1\end{pmatrix}
\tag{41}
\end{equation*}</span> 体系的哈密顿算符可以表达为厄米矩阵： <span class="tex-math tex-display">\begin{equation*}
\hat{H}=\begin{pmatrix}-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac{1}{2}\mu\omega^2x^2&amp;0\\[4pt]0&amp;-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}\end{pmatrix}
\tag{42}
\end{equation*}</span></p>
<p>(1). <span class="tex-math">\hat{H}</span> 本征值方程的解或者是： <span class="tex-math tex-display">\begin{align*}
&amp;\Psi_{1n}(x)=\psi_n(x)\otimes|+\rangle=\begin{pmatrix}\psi_n(x)\\0\end{pmatrix},\\
&amp;\left(-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac{1}{2}\mu\omega^2x^2\right)\psi_n(x)=\left(n+\frac{1}{2}\right)\hbar\omega\,\psi_n(x),\qquad n=0,\ 1,\ 2,\ \cdots
\tag{43}
\end{align*}</span> 或者是： <span class="tex-math tex-display">\begin{align*}
&amp;\Psi_{2p}(x)=\frac{1}{\sqrt{2\pi\hbar}}e^{ipx/\hbar}\otimes|-\rangle=\frac{1}{\sqrt{2\pi\hbar}}\begin{pmatrix}0\\e^{ipx/\hbar}\end{pmatrix}\\
&amp;-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}\frac{1}{\sqrt{2\pi\hbar}}e^{ipx/\hbar}=\frac{p^2}{2\mu}\frac{1}{\sqrt{2\pi\hbar}}e^{ipx/\hbar},\qquad-\infty&lt;p&lt;+\infty
\tag{44}
\end{align*}</span> 在方程(43)中，<span class="tex-math">\psi_n(x)</span> 在 <span class="tex-math">n=0</span> 情形下的显示表达式为： <span class="tex-math tex-display">\begin{equation*}
\psi_0(x)=\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\bigl(-\mu\omega x^2/2\hbar\bigr)
\tag{45}
\end{equation*}</span> 所以，题目给出的粒子初始波函数 <span class="tex-math tex-display">\begin{equation*}
\psi(x,0)=\frac{1}{\sqrt{2}}\psi_0(x)\begin{pmatrix}1\\1\end{pmatrix}=\frac{1}{\sqrt{2}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\bigl(-\mu\omega x^2/2\hbar\bigr)\begin{pmatrix}1\\1\end{pmatrix}
\tag{46}
\end{equation*}</span> 不是粒子的能量本征态.</p>
<p><span style="color: red">本小题满分为3分. 结论正确但无分析过程或者分析错误，扣1分-2分. 结论错误不得分.</span></p>
<p>(2). 简单计算可知： <span class="tex-math tex-display">\begin{equation*}
\hat{H}\psi(x,0)=\frac{1}{2}\hbar\omega\cdot\frac{1}{\sqrt{2}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\bigl(-\mu\omega x^2/2\hbar\bigr)\begin{pmatrix}1\\1-\frac{\mu\omega x^2}{\hbar}\end{pmatrix}
\tag{47}
\end{equation*}</span> 进而， <span class="tex-math tex-display">\begin{equation*}
\psi^\dagger(x,0)\hat{H}\psi(x,0)=\frac{1}{4}\hbar\omega\sqrt{\frac{\mu\omega}{\pi\hbar}}\exp\bigl(-\mu\omega x^2/\hbar\bigr)\bigl(2-\mu\omega x^2/\hbar\bigr)
\tag{48}
\end{equation*}</span> 注意到 <span class="tex-math">\psi(x,0)</span> 是归一化的波函数，此态下体系的能量平均值是： <span class="tex-math tex-display">\begin{equation*}
\langle E\rangle=\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \psi^\dagger(x,0)\hat{H}\psi(x,0)=\frac{3}{8}\hbar\omega
\tag{49}
\end{equation*}</span> <span style="color: red">本小题满分为7分，计算过程出错酌情扣分1分-3分. 结论错误不得分.</span></p>
<p>(3). 为了计算 <span class="tex-math">\psi(x,t)</span>，需要先把 <span class="tex-math">\psi(x,0)</span> 按 <span class="tex-math">\hat{H}</span> 的本征函数系展开。设 <span class="tex-math tex-display">\begin{equation*}
\psi_0(x)=\frac{1}{\sqrt{2\pi\hbar}}\int\limits_{-\infty}^{+\infty}\mathrm{d}p\ C(p)e^{ipx/\hbar}
\tag{50}
\end{equation*}</span> 由此知： <span class="tex-math tex-display">\begin{align*}
C(p)
&amp;=\frac{1}{\sqrt{2\pi\hbar}}\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \psi_0(x)e^{-ipx/\hbar}\\
&amp;=\frac{1}{\sqrt{2\pi\hbar}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \exp\bigl(-\mu\omega x^2/2\hbar\bigr)e^{-ipx/\hbar}\\
&amp;=\frac{1}{(\pi\hbar\mu\omega)^{1/4}}\exp\left(-\frac{p^2}{2\hbar\mu\omega}\right)
\tag{51}
\end{align*}</span> 亦即： <span class="tex-math tex-display">\begin{equation*}
\psi_0(x)=\frac{1}{(\pi\hbar\mu\omega)^{1/4}\sqrt{2\pi\hbar}}\int\limits_{-\infty}^{+\infty}\mathrm{d}p\ \exp\left(-\frac{p^2}{2\hbar\mu\omega}\right)e^{ipx/\hbar}
\tag{52}
\end{equation*}</span> 粒子的初始波函数(46)式可以重新表达为： <span class="tex-math tex-display">\begin{equation*}
\psi(x,0)=\frac{1}{\sqrt{2}}\begin{pmatrix}\psi_0(x)\\[2pt]
\frac{1}{(\pi\hbar\mu\omega)^{1/4}\sqrt{2\pi\hbar}}\displaystyle\int\limits_{-\infty}^{+\infty}\mathrm{d}p\ \exp\Bigl(-\tfrac{p^2}{2\hbar\mu\omega}\Bigr)e^{ipx/\hbar}\end{pmatrix}
\tag{53}
\end{equation*}</span> 由此知对于任意的非负整数 <span class="tex-math">n</span>，我们有： <span class="tex-math tex-display">\begin{equation*}
\hat{H}^n\psi(x,0)=\frac{1}{\sqrt{2}}\begin{pmatrix}(\hbar\omega/2)^n\ \psi_0(x)\\[2pt]
\frac{1}{(\pi\hbar\mu\omega)^{1/4}\sqrt{2\pi\hbar}}\displaystyle\int\limits_{-\infty}^{+\infty}\mathrm{d}p\ (p^2/2\mu)^n\ \exp\Bigl(-\tfrac{p^2}{2\hbar\mu\omega}\Bigr)e^{ipx/\hbar}\end{pmatrix}
\tag{54}
\end{equation*}</span> 因此，<span class="tex-math">t\,(&gt;0)</span> 时刻粒子的波函数应该是： <span class="tex-math tex-display">\begin{align*}
\psi(x,t)
&amp;=e^{-i\hat{H}t/\hbar}\psi(x,0)\\
&amp;=\sum_{n=0}^{+\infty}\frac{(-it/\hbar)^n}{n!}\hat{H}^n\psi(x,0)\\
&amp;=\frac{1}{\sqrt{2}}\sum_{n=0}^{+\infty}\frac{(-it/\hbar)^n}{n!}\begin{pmatrix}(\hbar\omega/2)^n\ \psi_0(x)\\[2pt]
\frac{1}{(\pi\hbar\mu\omega)^{1/4}\sqrt{2\pi\hbar}}\displaystyle\int\limits_{-\infty}^{+\infty}\mathrm{d}p\ (p^2/2\mu)^n\ \exp\Bigl(-\tfrac{p^2}{2\hbar\mu\omega}\Bigr)e^{ipx/\hbar}\end{pmatrix}\\
&amp;=\frac{1}{\sqrt{2}}\begin{pmatrix}e^{-i\omega t/2}\ \psi_0(x)\\[2pt]
\frac{1}{(\pi\hbar\mu\omega)^{1/4}\sqrt{2\pi\hbar}}\displaystyle\int\limits_{-\infty}^{+\infty}\mathrm{d}p\ \exp\Bigl(-i\tfrac{p^2t}{2\mu\hbar}\Bigr)\exp\Bigl(-\tfrac{p^2}{2\hbar\mu\omega}\Bigr)e^{ipx/\hbar}\end{pmatrix}\\
&amp;=\frac{1}{\sqrt{2}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\bigl(-\mu\omega x^2/2\hbar\bigr)e^{-i\omega t/2}\otimes\begin{pmatrix}1\\0\end{pmatrix}\\
&amp;\quad+\frac{1}{\sqrt{2(1+i\omega t)}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\left[-\frac{\mu\omega x^2}{2\hbar(1+i\omega t)}\right]\otimes\begin{pmatrix}0\\1\end{pmatrix}
\tag{55}
\end{align*}</span> 在 <span class="tex-math">\psi(x,t)</span> 态下测量粒子自旋角动量获得测量值 <span class="tex-math">s_z=-\hbar/2</span> 的概率是： <span class="tex-math tex-display">\begin{align*}
P_\downarrow
&amp;=\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \left|\frac{1}{\sqrt{2(1+i\omega t)}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\left[-\frac{\mu\omega x^2}{2\hbar(1+i\omega t)}\right]\right|^2\\
&amp;=\frac{1}{2\sqrt{1+(\omega t)^2}}\sqrt{\frac{\mu\omega}{\pi\hbar}}\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \exp\left[-\frac{\mu\omega x^2}{2\hbar(1+i\omega t)}-\frac{\mu\omega x^2}{2\hbar(1-i\omega t)}\right]\\
&amp;=\frac{1}{2\sqrt{1+\omega^2t^2}}\sqrt{\frac{\mu\omega}{\pi\hbar}}\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \exp\left[-\frac{\mu\omega x^2}{\hbar(1+\omega^2t^2)}\right]\\
&amp;=\frac{1}{2\sqrt{1+\omega^2t^2}}\sqrt{\frac{\mu\omega}{\pi\hbar}}\sqrt{\frac{\pi\hbar}{\mu\omega}(1+\omega^2t^2)}\\
&amp;=\frac{1}{2}
\tag{56}
\end{align*}</span></p>
<p><strong>附加说明：</strong></p>
<p>也可以通过另一种方法计算 <span class="tex-math">P_\downarrow</span>. 按照(55)式，在 <span class="tex-math">\psi(x,t)</span> 态下测量粒子自旋角动量获得测量值 <span class="tex-math">s_z=\hbar/2</span> 的概率是： <span class="tex-math tex-display">\begin{align*}
P_\uparrow
&amp;=\int\limits_{-\infty}^{+\infty}\mathrm{d}x\ \left|\frac{1}{\sqrt{2}}\left(\frac{\mu\omega}{\pi\hbar}\right)^{1/4}\exp\bigl(-\mu\omega x^2/2\hbar\bigr)e^{-i\omega t/2}\right|^2\\
&amp;=\frac{1}{2}\sqrt{\frac{\mu\omega}{\pi\hbar}}\int\limits_{-\infty}^{+\infty}\mathrm{d}x\,\exp\bigl(-\mu\omega x^2/\hbar\bigr)\\
&amp;=\frac{1}{2\sqrt{\pi}}\int\limits_{-\infty}^{+\infty}\mathrm{d}\xi\,e^{-\xi^2}\\
&amp;=\frac{1}{2}
\tag{57}
\end{align*}</span> 所以，在 <span class="tex-math">\psi(x,t)</span> 态下测量粒子自旋角动量获得测量值 <span class="tex-math">s_z=-\hbar/2</span> 的概率是： <span class="tex-math tex-display">\begin{equation*}
P_\downarrow=1-P_\uparrow=1-\frac{1}{2}=\frac{1}{2}
\tag{58}
\end{equation*}</span> <span style="color: red">本小题满分为10分，其中求出 <span class="tex-math">\psi(x,t)</span> 的表达式(55)得5分，直接写出 <span class="tex-math">P_\downarrow=\frac{1}{2}</span> 而没有可靠的计算步骤只能得2分.</span></p>
</dd>
</dl>
</div>
