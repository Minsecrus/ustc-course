---
title: "2020 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答"
---

# 2020 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2020-fall-final) / [答案](/physics/quantum-mechanics/2020-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2020-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（158 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2020-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2020-fall-final.pdf)

</div>

## 一、必做题（共 3 题，总分 52）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某微观粒子的量子态由球坐标系中的波函数 <span class="tex-math tex-display">\psi(\vec r)=\frac{1}{\sqrt{4\pi}}F(r)\left[\sin\theta\exp(i\phi)+\cos\theta\right]</span> 描写，式中 <span class="tex-math">\theta</span> 与 <span class="tex-math">\phi</span> 分别是位置矢量 <span class="tex-math">\vec r</span> 的极角和方位角，<span class="tex-math">r=|\vec r|</span>. 假设径向波函数 <span class="tex-math">F(r)</span> 已满足归一化条件： <span class="tex-math tex-display">\int_0^\infty\left[F(r)\right]^2r^2dr=1</span></p>
<p>① （5 分）倘若在 <span class="tex-math">\psi(\vec r)</span> 态下测量粒子的轨道角动量第三分量 <span class="tex-math">L_z</span>，请问有哪些可能的测量值？（5 分）各个测量值出现的概率是多少？</p>
<p>② （5 分）请计算 <span class="tex-math">\psi(\vec r)</span> 态下 <span class="tex-math">L_z</span> 的系综平均值。</p>
<p><strong>【解答】</strong> 在球坐标系中，轨道角动量第三分量算符表达为 <span class="tex-math">\hat L_3=-i\hbar\partial_\phi</span>，其本征值和属于本征值的归一化本征函数分别为 <span class="tex-math">m\hbar</span> 与 <span class="tex-math tex-display">\Phi_m(\phi)=\frac{1}{\sqrt{2\pi}}\exp(im\phi),\qquad m=0,\ \pm1,\ \pm2,\ \cdots</span> 题设的波函数可表为： <span class="tex-math tex-display">\psi(\vec r)=\frac{1}{\sqrt2}F(r)\left[\sin\theta\,\Phi_1(\phi)+\cos\theta\,\Phi_0(\phi)\right]</span> 所以，</p>
<p>① 在 <span class="tex-math">\psi(\vec r)</span> 态下 <span class="tex-math">L_3</span> 有两个可能的测量值，<span class="tex-math">\hbar</span> 和 <span class="tex-math">0</span>。<span class="tex-math">\hbar</span> 出现的概率是： <span class="tex-math tex-display">P_1=\int_0^\infty dr\,r^2\int_0^\pi\sin\theta d\theta\left[\frac{1}{\sqrt2}F(r)\sin\theta\right]^2=\frac12\int_0^\pi\sin^3\theta d\theta=\frac23\approx0.67</span> 而 <span class="tex-math">0</span> 出现的概率为： <span class="tex-math tex-display">P_0=\int_0^\infty dr\,r^2\int_0^\pi\sin\theta d\theta\left[\frac{1}{\sqrt2}F(r)\cos\theta\right]^2=\frac12\int_0^\pi\cos^2\theta\sin\theta d\theta=\frac13\approx0.33</span></p>
<p>② <span class="tex-math">\psi(\vec r)</span> 态下 <span class="tex-math">L_3</span> 的系综平均值为： <span class="tex-math tex-display">\langle L_3\rangle=P_1\hbar+P_0 0=\frac23\hbar</span> 此结果也可以通过标准步骤得到： <span class="tex-math tex-display">\begin{align*}
\langle L_3\rangle&amp;=\int d^3x\,\psi(\vec r)\left[-i\hbar\frac{\partial\psi(\vec r)}{\partial\phi}\right]\\
&amp;=\frac{\hbar}{4\pi}\int_0^{2\pi}d\phi\int_0^\pi d\theta\ \sin^2\theta\left[\sin\theta+\cos\theta\exp(i\phi)\right]\\
&amp;=\frac{\hbar}{2}\int_0^\pi\sin^3\theta\,d\theta=\frac23\hbar
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一个电荷为 <span class="tex-math">q</span> 的带电粒子在 <span class="tex-math">x,y</span> 平面运动。沿 <span class="tex-math">z</span> 方向外加匀强磁场。该系统的哈密顿量为， <span class="tex-math tex-display">H=\frac{1}{2m}(p_x+qyB/2)^2+\frac{1}{2m}(p_y-qxB/2)^2</span> 其中 <span class="tex-math">B</span> 为磁感应强度。</p>
<p>①（10 分）证明哈密顿量与角动量算符第三分量对易，<span class="tex-math">[H,\ L_3]=0</span>，其中 <span class="tex-math tex-display">L_3=xp_y-yp_x</span></p>
<p>②（10 分）量子态 <span class="tex-math">|\psi\rangle</span> 满足， <span class="tex-math tex-display">H|\psi\rangle=\frac12\frac{qB\hbar}{m}|\psi\rangle,\quad L_3|\psi\rangle=\hbar|\psi\rangle</span> 求解 <span class="tex-math">|\psi\rangle</span> 的波函数 <span class="tex-math">\psi(x,y)</span>（不必归一化）。</p>
<p><strong>【解答】</strong> ① 按照量子力学基本对易关系 <span class="tex-math">[x_i,\ p_j]=i\hbar\delta_{ij}</span>，我们有： <span class="tex-math tex-display">\begin{align*}
[L_3,\ (p_x+qBy/2)^2]&amp;=(p_x+qBy/2)\,[xp_y,\ p_x+qBy/2]\\
&amp;\qquad+[xp_y,\ p_x+qBy/2]\,(p_x+qBy/2)\\
&amp;=i\hbar\left[\begin{aligned}&amp;(p_x+qBy/2)\,(p_y-qBx/2)\\&amp;\qquad+(p_y-qBx/2)\,(p_x+qBy/2)\end{aligned}\right]\\
[L_3,\ (p_y-qBx/2)^2]&amp;=-(p_y-qBx/2)\,[yp_x,\ p_y-qBx/2]\\
&amp;\qquad-[yp_x,\ p_y-qBx/2]\,(p_y-qBx/2)\\
&amp;=-i\hbar\left[\begin{aligned}&amp;(p_y-qBx/2)\,(p_x+qBy/2)\\&amp;\qquad+(p_x+qBy/2)\,(p_y-qBx/2)\end{aligned}\right]
\end{align*}</span> 把以上二式相加并注意到 <span class="tex-math tex-display">H=\frac{1}{2m}\left[(p_x+qBy/2)^2+(p_y-qBx/2)^2\right]</span> 即得： <span class="tex-math tex-display">[L_3,\ H]=0\tag{1}</span></p>
<p>② 此问题解法不唯一，命题者张扬老师提供了两种解法（见后面的英文页面）。这里列出第三种。引入复坐标 <span class="tex-math">z=x+iy</span> 和 <span class="tex-math">\bar z=x-iy</span>，我们有： <span class="tex-math tex-display">\frac{\partial}{\partial x}=\frac{\partial}{\partial z}+\frac{\partial}{\partial\bar z},\qquad\frac{\partial}{\partial y}=i\left(\frac{\partial}{\partial z}-\frac{\partial}{\partial\bar z}\right)</span> 注意到 <span class="tex-math">z</span> 和 <span class="tex-math">\bar z</span> 是彼此独立的复坐标，如下对易关系成立： <span class="tex-math tex-display">\left[\frac{\partial}{\partial z},\ z\right]=\left[\frac{\partial}{\partial\bar z},\ \bar z\right]=1,\qquad\left[\frac{\partial}{\partial z},\ \bar z\right]=\left[\frac{\partial}{\partial\bar z},\ z\right]=0\tag{2}</span> 如此，哈密顿算符在位置表象中可表为： <span class="tex-math tex-display">\begin{align*}
H&amp;=\frac{1}{2m}\left(-i\hbar\frac{\partial}{\partial x}+\frac{qB}{2}y\right)^2+\frac{1}{2m}\left(-i\hbar\frac{\partial}{\partial y}-\frac{qB}{2}x\right)^2\\
&amp;=-\frac{\hbar^2}{2m}\left[\left(\frac{\partial}{\partial z}-\frac{qB}{4\hbar}\bar z\right)+\left(\frac{\partial}{\partial\bar z}+\frac{qB}{4\hbar}z\right)\right]^2\\
&amp;\qquad+\frac{\hbar^2}{2m}\left[\left(\frac{\partial}{\partial z}-\frac{qB}{4\hbar}\bar z\right)-\left(\frac{\partial}{\partial\bar z}+\frac{qB}{4\hbar}z\right)\right]^2
\end{align*}</span> 引入辅助算符 <span class="tex-math tex-display">a^\dagger=\sqrt2\left(\sqrt{\frac{\hbar}{qB}}\frac{\partial}{\partial z}-\frac14\sqrt{\frac{qB}{\hbar}}\,\bar z\right)\tag{3}</span> 我们看到： <span class="tex-math tex-display">a=\sqrt2\left(-\sqrt{\frac{\hbar}{qB}}\frac{\partial}{\partial\bar z}-\frac14\sqrt{\frac{qB}{\hbar}}\,z\right),\qquad[a,\ a^\dagger]=1\tag{4}</span> 哈密顿算符可重新表为： <span class="tex-math tex-display">\begin{aligned}
H&amp;=-\frac{\hbar^2}{2m}\left[\sqrt{\frac{qB}{2\hbar}}(a^\dagger-a)\right]^2+\frac{\hbar^2}{2m}\left[\sqrt{\frac{qB}{2\hbar}}(a^\dagger+a)\right]^2\\
&amp;=\frac{\hbar qB}{2m}(a^\dagger a+aa^\dagger)\\
&amp;=\frac{\hbar qB}{m}\left(a^\dagger a+\frac12\right)
\end{aligned}\tag{5}</span> 这是一个标准的简谐振子的哈密顿算符。题目中所说的量子态 <span class="tex-math">|\psi\rangle</span> 实际上是 <span class="tex-math">H</span> 的最低本征态 <span class="tex-math">\psi_0</span>：<span class="tex-math">a\psi_0(z,\ \bar z)=0</span>. 换言之， <span class="tex-math tex-display">\frac{\partial\psi_0(z,\ \bar z)}{\partial\bar z}+\frac{qB}{4\hbar}z\,\psi_0(z,\ \bar z)=0\tag{6}</span> 显然，(6) 式在复平面上各处收敛的解有无穷多： <span class="tex-math tex-display">{\psi_0}^{(m)}(z,\ \bar z)=c_mz^m\exp\left(-\frac{qB}{4\hbar}z\bar z\right);\qquad m=0,\ 1,\ 2,\ \cdots\tag{7}</span> 或等价地表为： <span class="tex-math tex-display">{\psi_0}^{(m)}(x,\ y)=c_m(x+iy)^m\exp\left[-\frac{qB}{4\hbar}(x^2+y^2)\right];\qquad m=0,\ 1,\ 2,\ \cdots\tag{8}</span> 我们猜测 <span class="tex-math">{\psi_0}^{(m)}(x,\ y)</span> 实际上是 <span class="tex-math">H</span> 与 <span class="tex-math">L_3</span> 的一个共同本征态。事实上， <span class="tex-math tex-display">\begin{align*}
L_3{\psi_0}^{(m)}&amp;=-i\hbar\left(x\frac{\partial}{\partial y}-y\frac{\partial}{\partial x}\right)c_m(x+iy)^m\exp\left[-\frac{qB}{4\hbar}(x^2+y^2)\right]\\
&amp;=m\hbar\,c_m(x+iy)^m\exp\left[-\frac{qB}{4\hbar}(x^2+y^2)\right]\\
&amp;=m\hbar{\psi_0}^{(m)}
\end{align*}</span> 所以，题目中指定的量子态 <span class="tex-math">|\psi\rangle</span> 在位置表象中的波函数是： <span class="tex-math tex-display">\psi(x,\ y)={\psi_0}^{(1)}(x,\ y)\propto(x+iy)\exp\left[-\frac{qB}{4\hbar}(x^2+y^2)\right]\tag{9}</span></p>
<p><strong>另解（命题者张扬老师提供的解答，原文为英文，附于原卷末）</strong></p>
<div class="center">
<p><strong>Solution</strong></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>By an explicit computation, <span class="tex-math tex-display">\begin{aligned}
H&amp;=\frac{1}{2m}(p_x^2+p_y^2)+\frac{1}{8m}q^2B^2(x^2+y^2)+\frac{qB}{2m}(yp_x-xp_y)\\
&amp;=\frac{1}{2m}(p_x^2+p_y^2)+\frac{1}{8m}q^2B^2(x^2+y^2)-\frac{qB}{2m}L_3
\end{aligned}\tag{1}</span> It is clear that <span class="tex-math">p_x^2+p_y^2</span>, <span class="tex-math">x^2+y^2</span> are rotationally invariant under the <span class="tex-math">z</span>-axis rotation. Therefore, <span class="tex-math tex-display">[H,L_3]=0\tag{2}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>(Method 1) In polar coordinates, <span class="tex-math tex-display">H=-\frac{\hbar^2}{2m}\left(\frac{\partial^2}{\partial r^2}+\frac1r\frac{\partial}{\partial r}+\frac{1}{r^2}\frac{\partial^2}{\partial\phi^2}\right)+\frac{q^2B^2}{8m}r^2-\frac{qB}{2m}\Bigl(-i\hbar\frac{\partial}{\partial\phi}\Bigr)\tag{3}</span> Let <span class="tex-math">\psi(x,y)=f(r)g(\phi)</span>. From <span class="tex-math">L_3|\psi\rangle=\hbar|\psi\rangle</span>, <span class="tex-math">g(\phi)=e^{i\phi}</span>. The equation <span class="tex-math">H|\psi\rangle=\frac{qB\hbar}{2m}|\psi\rangle</span> reads, <span class="tex-math tex-display">-\frac{\hbar^2}{2m}\left(\frac{\partial^2f}{\partial r^2}+\frac1r\frac{\partial f}{\partial r}-\frac{1}{r^2}f\right)+\frac{q^2B^2}{8m}r^2f-\frac{qB\hbar}{m}f=0\,.\tag{4}</span> From the characteristic length of Landau levels, we make an Ansatz <span class="tex-math tex-display">f(r)=F(r)e^{-\frac{qBr^2}{4\hbar}},\tag{5}</span> and get the differential equation for <span class="tex-math">F</span>, <span class="tex-math tex-display">\hbar r^2F''(r)+(\hbar-Bqr^2)\Bigl(rF'(r)-F(r)\Bigr)=0\tag{6}</span> Then from the series analysis, we can get one solution, <span class="tex-math tex-display">F(r)\propto r\tag{7}</span> The unnormalized wave function is then, <span class="tex-math tex-display">\psi(x,y)\propto re^{-\frac{qBr^2}{4\hbar}}e^{i\phi}\tag{8}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>(Method 2) It is known that the ground state of Landau level with zero <span class="tex-math">L_3</span> eigenvalue is, <span class="tex-math tex-display">\psi_{0,0}(x,y)\propto e^{-\frac{qBr^2}{4\hbar}}\tag{9}</span> The <span class="tex-math">L_3</span> raising operator is <span class="tex-math tex-display">Q_+=\frac{1}{2\sqrt2l_B}\left(x-i\frac{2}{m\omega}p_x+iy+\frac{2}{m\omega}p_y\right)</span> with the characteristic length <span class="tex-math">l_B=\sqrt{\hbar/(qB)}</span> and the classical frequency <span class="tex-math">\omega=qB/m</span>. Act <span class="tex-math">Q_+</span> on <span class="tex-math">\psi_{0,0}</span> and we get, <span class="tex-math tex-display">\psi(x,y)\propto(x+iy)e^{-\frac{qBr^2}{4\hbar}}\tag{10}</span></p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑一维简谐振子，其哈密顿算符是： <span class="tex-math tex-display">\hat H=\frac{\hat p^2}{2m}+\frac12m\omega^2\hat x^2</span> 式中 <span class="tex-math">m</span> 与 <span class="tex-math">\omega</span> 分别是振子的质量和角频率。假设 <span class="tex-math">t=0</span> 时刻振子的状态可以表达为波函数 <span class="tex-math tex-display">\psi(x,0)=\cos\alpha\,\psi_0(x)+i\sin\alpha\,\psi_1(x)</span> 此处 <span class="tex-math">\alpha</span> 为一实参数，<span class="tex-math">\psi_0(x)</span> 和 <span class="tex-math">\psi_1(x)</span> 分别是简谐振子基态和第一激发态的归一化能量本征函数。</p>
<p>③（5 分）求 <span class="tex-math">t&gt;0</span> 时刻的状态波函数 <span class="tex-math">\psi(x,\ t)</span>.</p>
<p>④（10 分）给出 <span class="tex-math">t&gt;0</span> 时刻振子位置坐标与动量的期望值。这两个期望值各自在什么条件下达到它们的最大值？</p>
<p>⑤（2 分）描写该量子体系随时间演化过程中的表现行为。</p>
<p>（本题小问编号 ③④⑤ 原文如此）</p>
<p><strong>【解答】</strong> （以下解答中的 ①②③ 依次对应题中小问 ③④⑤。）</p>
<p>① 波函数的时间演化算符是 <span class="tex-math">U=\exp(-iHt/\hbar)</span>， <span class="tex-math tex-display">\begin{aligned}
\psi(x,\ t)&amp;=U\psi(x,0)\\
&amp;=\exp\left(-\frac{it}{\hbar}H\right)\left[\cos\alpha\ \psi_0(x)+i\sin\alpha\ \psi_1(x)\right]\\
&amp;=\cos\alpha\ \psi_0(x)\exp\left(-\frac{it}{\hbar}E_0\right)+i\sin\alpha\ \psi_1(x)\exp\left(-\frac{it}{\hbar}E_1\right)
\end{aligned}\tag{10}</span> 因为： <span class="tex-math tex-display">\begin{gather*}
E_0=\frac12\hbar\omega,\qquad E_1=\frac32\hbar\omega,\qquad\psi_0(x)=\left(\frac{m\omega}{\pi\hbar}\right)^{\frac14}\exp\left(-\frac{m\omega}{2\hbar}x^2\right),\\
\psi_1(x)=\left(\frac{m\omega}{\pi\hbar}\right)^{\frac14}\sqrt{\frac{2m\omega}{\hbar}}\ x\ \exp\left(-\frac{m\omega}{2\hbar}x^2\right).
\end{gather*}</span> 把这些资料代入到 (10) 式，知： <span class="tex-math tex-display">\begin{gathered}
\psi(x,\ t)=\left(\frac{m\omega}{\pi\hbar}\right)^{\frac14}\exp\left(-\frac{m\omega}{2\hbar}x^2\right)\exp(-i\omega t/2)\\
\times\left[\cos\alpha+i\sin\alpha\sqrt{\frac{2m\omega}{\hbar}}\ x\ \exp(-i\omega t)\right]\tag{11}
\end{gathered}</span></p>
<p>② 振子位置坐标在 <span class="tex-math">\psi(x,\ t)</span> 态下的平均值为： <span class="tex-math tex-display">\begin{align*}
\langle x(t)\rangle&amp;=\int_{-\infty}^\infty dx\ \psi^*(x,\ t)x\psi(x,t)\\
&amp;=\sqrt{\frac{m\omega}{\pi\hbar}}\int_{-\infty}^\infty dx\ \exp\left(-\frac{m\omega}{\hbar}x^2\right)x\left[\cos\alpha-i\sin\alpha\sqrt{\frac{2m\omega}{\hbar}}\ x\ \exp(i\omega t)\right]\\
&amp;\qquad\qquad\left[\cos\alpha+i\sin\alpha\sqrt{\frac{2m\omega}{\hbar}}\ x\ \exp(-i\omega t)\right]
\end{align*}</span> 而动量的平均值为： <span class="tex-math tex-display">\begin{align*}
\langle p(t)\rangle&amp;=-i\hbar\int_{-\infty}^\infty dx\ \psi^*(x,\ t)\psi'(x,t)\\
&amp;=-i\hbar\sqrt{\frac{m\omega}{\pi\hbar}}\int_{-\infty}^\infty dx\ \exp\left(-\frac{m\omega}{\hbar}x^2\right)\left[\cos\alpha-i\sin\alpha\sqrt{\frac{2m\omega}{\hbar}}\ x\ \exp(i\omega t)\right]\\
&amp;\qquad\left[-\frac{m\omega}{\hbar}x\cos\alpha+i\sin\alpha\sqrt{\frac{2m\omega}{\hbar}}\left(1-\frac{m\omega}{\hbar}x^2\right)\exp(-i\omega t)\right]
\end{align*}</span> 完成上述积分<span style="color: red">（这个过程特别繁琐，建议阅卷时考生能写出上面二式的正确表达式就可以得本小题的满分）</span>，结果为： <span class="tex-math tex-display">\langle x(t)\rangle=\sqrt{\frac{\hbar}{2m\omega}}\sin(2\alpha)\sin(\omega t),\quad\langle p(t)\rangle=\sqrt{\frac{m\hbar\omega}{2}}\sin(2\alpha)\cos(\omega t)\tag{12}</span> 从 (12) 式知，倘若 <span class="tex-math">\alpha=\pi/4</span>，则随着时间的演化，振子位置坐标和动量交替达到各自的最大值 <span class="tex-math">x_{max}=\sqrt{\dfrac{\hbar}{2m\omega}}</span> 和 <span class="tex-math">p_{max}=\sqrt{\dfrac{m\hbar\omega}{2}}</span>.</p>
<p>③ 简谐振子的位置坐标和动量无确定的测量值。但它们的系综平均值随时间做周期性的振荡。</p>
</dd>
</dl>
</div>

## 二、选做题（请在如下 4 题中任选 3 题进行解答，每题 16 分，共 48 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>两个质量为 <span class="tex-math">m</span>、自旋为 <span class="tex-math">\dfrac12</span> 的全同费米子被限制在一维无限深势阱中运动， <span class="tex-math tex-display">V(x,\ \vec s_1,\ \vec s_2)=\begin{cases}+\infty, &amp; x\le0\ \&amp;\ x\ge a\\[4pt] -\alpha\dfrac{4\pi^2}{ma^2}\ \vec s_1\cdot\vec s_2, &amp; 0&lt;x&lt;a\end{cases}</span> 其中 <span class="tex-math">\vec s_1</span> 和 <span class="tex-math">\vec s_2</span> 分别是二费米子的自旋角动量算符，<span class="tex-math">\alpha</span> 为一无量纲的耦合常数且 <span class="tex-math">\alpha&gt;0</span>. 假设对此体系的总自旋角动量的 <span class="tex-math">z</span> 分量进行了一次测量并得到了测量值 <span class="tex-math">S_z=\hbar</span>. 请求出本次测量结束瞬间（约定为 <span class="tex-math">t=0</span> 时刻）体系完整的基态波函数（10 分）与基态能量（6 分）。</p>
<p><strong>【解答】</strong> 鉴于势场的势能不含轨道、自旋耦合项，体系的哈密顿算符及其本征函数可分别表为： <span class="tex-math tex-display">H=H_{\text{space}}\otimes\mathbb{I}_{\text{spin}}+\mathbb{I}_{\text{space}}\otimes H_{\text{spin}}</span> 和 <span class="tex-math">\psi(x_1,\ x_2,\ s_{1z},\ s_{2z})=\psi(x_1,\ x_2)\otimes\chi(s_{1z},\ s_{2z})</span>. 按题设，二粒子之间仅存在自旋角动量的耦合且在势阱内部， <span class="tex-math tex-display">H_{\text{space}}=\frac{p_1^2}{2m}+\frac{p_2^2}{2m},\qquad H_{\text{spin}}=-\alpha\frac{4\pi^2}{ma^2}\vec s_1\cdot\vec s_2</span> 倘若引入体系的总自旋角动量算符，<span class="tex-math">\vec S=\vec s_1+\vec s_2</span>，我们可以把 <span class="tex-math">H_{\text{spin}}</span> 等价地表为： <span class="tex-math tex-display">H_{\text{spin}}=-\alpha\frac{2\pi^2}{ma^2}\left(\vec S^2-\vec s_1^{\,2}-\vec s_2^{\,2}\right)=-\alpha\frac{\pi^2}{ma^2}\left(2\vec S^2-3\hbar^2\right)</span> 显然，<span class="tex-math">[H_{\text{spin}},\ S_z]=0</span>. 按题设，<span class="tex-math">t=0</span> 时刻体系处在 <span class="tex-math">S_z</span> 属于本征值为 <span class="tex-math">\hbar</span> 的本征态，即 <span class="tex-math tex-display">\chi(s_{1z},\ s_{2z})=\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}=\begin{pmatrix}1\\0\\0\\0\end{pmatrix}</span> 它实际上也是 <span class="tex-math">H_{\text{spin}}</span> 的本征态： <span class="tex-math tex-display">H_{\text{spin}}\chi(s_{1z},\ s_{2z})=-\alpha\frac{\pi^2\hbar^2}{ma^2}\chi(s_{1z},\ s_{2z})</span> 请注意 <span class="tex-math">\chi(s_{1z},\ s_{2z})</span> 关于二粒子自由度的交换是对称的。</p>
<p>计及全同性原理的限制，空间波函数 <span class="tex-math">\psi(x_1,x_2)</span> 必须具有关于二粒子自由度交换的反对称性： <span class="tex-math tex-display">\psi(x_1,x_2)=\frac{1}{\sqrt2}\left[\varphi_1(x_1)\varphi_2(x_2)-\varphi_2(x_1)\varphi_1(x_2)\right]</span> 式中的两个因子波函数均满足定解条件： <span class="tex-math tex-display">-\frac{\hbar^2}{2m}\frac{d^2\varphi_i(x)}{dx^2}=E_i\varphi_i(x),\ 0&lt;x&lt;a;\quad\varphi_i(x)|_{x\le0}=\varphi_i(x)|_{x\ge a}=0.</span> 其解为： <span class="tex-math tex-display">\begin{align*}
&amp;\varphi_i(x)=\varphi_{n_i}(x)=\sqrt{\frac2a}\sin\left(\frac{n_i\pi}{a}x\right);\quad n_i=1,\ 2,\ 3,\ \cdots;\quad0&lt;x&lt;a\\
&amp;E_i=E_{n_i}=\frac{n_i^2\pi^2\hbar^2}{2ma^2}
\end{align*}</span> 综合起来，<span class="tex-math">t=0</span> 时刻体系完整的基态波函数是： <span class="tex-math tex-display">\Psi_G(t=0)=\frac{\sqrt2}{a}\left[\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{2\pi x_2}{a}\right)-\sin\left(\frac{2\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right)\right]\otimes\begin{pmatrix}1\\0\\0\\0\end{pmatrix}</span> 基态能量是： <span class="tex-math tex-display">E_G=\frac{\pi^2\hbar^2}{ma^2}\left(\frac52-\alpha\right)</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>质量为 <span class="tex-math">\mu</span> 的微观粒子被势能为 <span class="tex-math tex-display">V(x)=\frac12\mu\omega^2x^2+\alpha\sqrt{\frac{8\mu^3\omega^5}{\hbar}}\ x^3</span> 的势场限制在 <span class="tex-math">x</span> 轴上运动并处于束缚态，式中 <span class="tex-math">\alpha</span> 为一无量纲常数且 <span class="tex-math">0&lt;\alpha\ll1</span>.</p>
<p>① （8 分）已知辅助哈密顿算符 <span class="tex-math tex-display">\hat H_0=\frac{\hat p^2}{2\mu}+\frac12\mu\omega^2x^2</span> 的本征值方程是 <span class="tex-math">\hat H_0|n\rangle=\left(n+\dfrac12\right)\hbar\omega|n\rangle</span>，<span class="tex-math">n=0,\ 1,\ 2,\ \cdots</span>. 请计算力学量算符 <span class="tex-math">x^3</span> 在 <span class="tex-math">\hat H_0</span> 的任意两个本征态 <span class="tex-math">|m\rangle</span> 与 <span class="tex-math">|n\rangle</span> 之间的矩阵元 <span class="tex-math">\langle m|x^3|n\rangle</span>.</p>
<p>② （8 分）精确到非简并微扰论的二级近似，求出哈密顿算符 <span class="tex-math tex-display">\hat H=\frac{\hat p^2}{2\mu}+\frac12\mu\omega^2x^2+\alpha\sqrt{\frac{8\mu^3\omega^5}{\hbar}}\ x^3</span> 的本征值。</p>
<p><strong>【解答】</strong> ① 把辅助哈密顿算符写作 <span class="tex-math">\hat H_0=\hbar\omega\left(\hat a^\dagger\hat a+\dfrac12\right)</span>，不难看出可取： <span class="tex-math tex-display">\hat a=\frac{\hat p}{\sqrt{2\mu\hbar\omega}}-i\sqrt{\frac{\mu\omega}{2\hbar}}\,\hat x,\quad\hat a^\dagger=\frac{\hat p}{\sqrt{2\mu\hbar\omega}}+i\sqrt{\frac{\mu\omega}{2\hbar}}\,\hat x,\quad[\hat a,\ \hat a^\dagger]=1\tag{13}</span> 从而， <span class="tex-math tex-display">\hat x=i\sqrt{\frac{\hbar}{2\mu\omega}}\,(\hat a-\hat a^\dagger)\tag{14}</span> 注意到升降算符对 <span class="tex-math">\hat H_0</span> 本征态 <span class="tex-math">|n\rangle</span> 的作用法则是 <span class="tex-math tex-display">\hat a|n\rangle=\sqrt n\,|n-1\rangle,\quad\hat a^\dagger|n\rangle=\sqrt{n+1}\,|n+1\rangle,\quad\hat a^\dagger\hat a|n\rangle=n|n\rangle\tag{15}</span> 我们有： <span class="tex-math tex-display">\begin{align*}
\langle m|\hat x^3|n\rangle&amp;=-i\left(\frac{\hbar}{2\mu\omega}\right)^{\frac32}\langle m|(\hat a-\hat a^\dagger)^3|n\rangle\\
&amp;=-i\left(\frac{\hbar}{2\mu\omega}\right)^{\frac32}\langle m|(\hat a-\hat a^\dagger)^2\left[\sqrt n\,|n-1\rangle-\sqrt{n+1}\,|n+1\rangle\right]\\
&amp;=-i\left(\frac{\hbar}{2\mu\omega}\right)^{\frac32}\langle m|(\hat a-\hat a^\dagger)\left[\begin{gathered}\sqrt{n(n-1)}\,|n-2\rangle-(2n+1)|n\rangle\\+\sqrt{(n+1)(n+2)}\,|n+2\rangle\end{gathered}\right]\\
&amp;=-i\left(\frac{\hbar}{2\mu\omega}\right)^{\frac32}\left[\begin{gathered}\sqrt{n(n-1)(n-2)}\,\delta_{m,n-3}-3n\sqrt n\,\delta_{m,n-1}\\+3(n+1)\sqrt{n+1}\,\delta_{m,n+1}-\sqrt{(n+1)(n+2)(n+3)}\,\delta_{m,n+3}\end{gathered}\right]
\end{align*}</span> 需要说明的是，矩阵元 <span class="tex-math">\langle m|\hat x^3|n\rangle</span> 的具体表达式强烈地依赖着升降算符的选择。<span style="color: red">如果选择了别的升降算符，该矩阵元的表达式可以与上式不同。只要上式右端各项均出现且各项的绝对值一致，则可以认为计算结果正确。</span>显然， <span class="tex-math tex-display">\langle n|\hat x^3|n\rangle=0\tag{16}</span></p>
<p>② 设 <span class="tex-math">\hat H=\hat H_0+\alpha\hat W</span>， <span class="tex-math tex-display">\hat W=\sqrt{\frac{8\mu^3\omega^5}{\hbar}}\ \hat x^3</span> 从而 <span class="tex-math">\langle n|\hat W|n\rangle=0</span> 且： <span class="tex-math tex-display">\langle m|\hat W|n\rangle=-i\,\hbar\omega\left[\begin{gathered}\sqrt{n(n-1)(n-2)}\,\delta_{m,n-3}-3n\sqrt n\,\delta_{m,n-1}\\+3(n+1)\sqrt{n+1}\,\delta_{m,n+1}-\sqrt{(n+1)(n+2)(n+3)}\,\delta_{m,n+3}\end{gathered}\right]\tag{17}</span> 几个特例是： <span class="tex-math tex-display">\begin{align*}
\langle m|\hat W|0\rangle&amp;=-i\hbar\omega\left(3\delta_{m,1}-\sqrt6\,\delta_{m,3}\right)\\
\langle m|\hat W|1\rangle&amp;=-i\hbar\omega\left(-3\delta_{m,0}+6\sqrt2\,\delta_{m,2}-2\sqrt6\,\delta_{m,4}\right)\\
\langle m|\hat W|2\rangle&amp;=-i\hbar\omega\left(-6\sqrt2\,\delta_{m,1}+9\sqrt3\,\delta_{m,3}-2\sqrt{15}\,\delta_{m,5}\right)
\end{align*}</span> 按照非简并微扰论，<span class="tex-math">\hat H</span> 的第 <span class="tex-math">n</span> 个本征值近似表为： <span class="tex-math tex-display">E_n\approx\left(n+\frac12\right)\hbar\omega-\frac{\alpha^2}{\hbar\omega}\sum'\frac{\left|\langle m|\hat W|n\rangle\right|^2}{(m-n)}</span> 具体地， <span class="tex-math tex-display">\begin{aligned}
&amp;E_0\approx\left(\frac12-11\alpha^2\right)\hbar\omega,\quad E_1\approx\left(\frac32-71\alpha^2\right)\hbar\omega,\\
&amp;E_2\approx\left(\frac52-191\alpha^2\right)\hbar\omega
\end{aligned}\tag{18}</span> 对于 <span class="tex-math">n\ge3</span>， <span class="tex-math tex-display">\begin{aligned}
E_n&amp;\approx\left(n+\frac12\right)\hbar\omega-\alpha^2\hbar\omega\left[\begin{gathered}-\frac13n(n-1)(n-2)-9n^3+9(n+1)^3\\+\frac13(n+1)(n+2)(n+3)\end{gathered}\right]\\
&amp;=\left(n+\frac12\right)\hbar\omega-\alpha^2\hbar\omega(30n^2+30n+11)
\end{aligned}\tag{19}</span> 实际上，(18) 式可以纳入到 (19) 式不必单独讨论。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>质量为 <span class="tex-math">\mu</span>、动量为 <span class="tex-math">\hbar\vec k</span> 的非相对论微观粒子在中心力场 <span class="tex-math tex-display">V(r)=\frac{V_0}{\alpha r}\exp(-\alpha r),\qquad V_0&gt;0,\quad\alpha&gt;0</span> 中与靶粒子发生了弹性碰撞。请使用波恩一级近似计算散射振幅（10 分）与微分散射截面（6 分）。</p>
<p><strong>【解答】</strong> 在波恩一级近似中，散射振幅的计算公式是： <span class="tex-math tex-display">f(q)=-\frac{2m}{\hbar^2q}\int_0^\infty dr\ r\ \sin(qr)V(r)\tag{20}</span> 这里 <span class="tex-math">q=2k\sin(\theta/2)</span>，<span class="tex-math">k=\sqrt{2mE}/\hbar</span>，<span class="tex-math">\theta</span> 为散射角。把题设的势场代入到 (20) 式，我们有： <span class="tex-math tex-display">\begin{aligned}
f(q)&amp;=-\frac{2mV_0}{\hbar^2q\alpha}\int_0^\infty dr\ \sin(qr)\exp(-\alpha r)\\
&amp;=-\frac{2mV_0}{\hbar^2q\alpha}\Im\left[\int_0^\infty dr\ \exp[-(\alpha-iq)r]\right]\\
&amp;=-\frac{2mV_0}{\hbar^2q\alpha}\Im\left[\frac{1}{\alpha-iq}\right]\\
&amp;=-\frac{2mV_0}{\hbar^2\alpha}\frac{1}{\alpha^2+q^2}
\end{aligned}\tag{21}</span> 微分散射截面为： <span class="tex-math tex-display">\sigma(\theta)=|f(q)|^2=\left(\frac{2mV_0}{\hbar^2\alpha}\right)^2\frac{1}{(\alpha^2+q^2)^2}\tag{22}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设在自旋为 <span class="tex-math">\dfrac12</span> 的微观粒子的自旋态上相继进行了两次测量。</p>
<p>① 第一次测量中我们企图测量粒子自旋角动量的笛卡尔直角分量代数和 <span class="tex-math">S_x+S_z</span>，请问有哪些可能的测量值（6 分）？</p>
<p>② 倘若第一次测量结束后粒子处在自旋态 <span class="tex-math tex-display">\psi_1=\frac12\begin{pmatrix}\sqrt{2+\sqrt2}\\\sqrt{2-\sqrt2}\end{pmatrix}</span> 请问 <span class="tex-math">S_x+S_z</span> 的测量值是什么（5 分）？</p>
<p>③ 对于处在 <span class="tex-math">\psi_1</span> 态的粒子我们进行第二次测量，但这次测量的力学量是粒子的自旋角动量直角分量 <span class="tex-math">S_z</span>. 请问测量结果为 <span class="tex-math">\pm\hbar/2</span> 的概率分别是多少（5 分）？</p>
<p><strong>【解答】</strong> 本题的关键是要把 <span class="tex-math">S_x+S_z</span> 在测量过程中从整体上看作是一个物理量。设 <span class="tex-math">O=S_x+S_z</span>，则在泡利表象中： <span class="tex-math tex-display">O=\frac{\hbar}{2}\begin{bmatrix}1&amp;1\\1&amp;-1\end{bmatrix}\tag{23}</span> ① <span class="tex-math">O</span> 的本征值方程 <span class="tex-math tex-display">O\chi=\lambda\hbar\chi,\qquad\chi=\begin{bmatrix}a\\b\end{bmatrix}\tag{24}</span> 在泡利表象中可表为： <span class="tex-math tex-display">\begin{bmatrix}1-2\lambda&amp;1\\1&amp;-1-2\lambda\end{bmatrix}\begin{bmatrix}a\\b\end{bmatrix}=0</span> 因此，无量纲本征值 <span class="tex-math">\lambda</span> 的定解方程及其解分别是： <span class="tex-math tex-display">\begin{vmatrix}1-2\lambda&amp;1\\1&amp;-1-2\lambda\end{vmatrix}=0,\qquad\lambda=\pm\frac{1}{\sqrt2}\tag{25}</span> (25) 式表明 <span class="tex-math">S_x+S_z</span> 可能的测量值有两个，即 <span class="tex-math">\pm\hbar/\sqrt2</span>.</p>
<p>② 因为， <span class="tex-math tex-display">\begin{aligned}
O\psi_1&amp;=\frac{\hbar}{4}\begin{bmatrix}1&amp;1\\1&amp;-1\end{bmatrix}\begin{pmatrix}\sqrt{2+\sqrt2}\\\sqrt{2-\sqrt2}\end{pmatrix}\\
&amp;=\frac{\hbar}{4}\begin{pmatrix}\sqrt{2+\sqrt2}+\sqrt{2-\sqrt2}\\\sqrt{2+\sqrt2}-\sqrt{2-\sqrt2}\end{pmatrix}\\
&amp;=\frac{\hbar}{4}\begin{pmatrix}\sqrt{4+2\sqrt2}\\\sqrt{4-2\sqrt2}\end{pmatrix}\\
&amp;=\frac{\hbar}{2\sqrt2}\begin{pmatrix}\sqrt{2+\sqrt2}\\\sqrt{2-\sqrt2}\end{pmatrix}=\frac{\hbar}{\sqrt2}\psi_1
\end{aligned}\tag{26}</span> <span class="tex-math">\psi_1</span> 是 <span class="tex-math">S_x+S_z</span> 属于本征值 <span class="tex-math">\hbar/\sqrt2</span> 的本征态。所以，当体系处在 <span class="tex-math">\psi_1</span> 态上后，<span class="tex-math">S_x+S_z</span> 的测量值是 <span class="tex-math">\dfrac{\hbar}{\sqrt2}</span>.</p>
<p>③ <span class="tex-math">S_z</span> 属于本征值 <span class="tex-math">\pm\hbar/2</span> 的本征态分别是 <span class="tex-math">\chi_\uparrow=\begin{pmatrix}1\\0\end{pmatrix}</span> 和 <span class="tex-math">\chi_\downarrow=\begin{pmatrix}0\\1\end{pmatrix}</span>. 注意到 <span class="tex-math tex-display">\psi_1=\frac12\begin{pmatrix}\sqrt{2+\sqrt2}\\\sqrt{2-\sqrt2}\end{pmatrix}=\frac{\sqrt{2+\sqrt2}}{2}\chi_\uparrow+\frac{\sqrt{2-\sqrt2}}{2}\chi_\downarrow\tag{27}</span> 倘若在 <span class="tex-math">\psi_1</span> 态上测量 <span class="tex-math">S_z</span>，将以概率 <span class="tex-math tex-display">P(\uparrow)=\left(\frac{\sqrt{2+\sqrt2}}{2}\right)^2=\frac{2+\sqrt2}{4}=0.853553\tag{28}</span> 得到测量值 <span class="tex-math">\dfrac{\hbar}{2}</span>，以概率 <span class="tex-math tex-display">P(\downarrow)=\left(\frac{\sqrt{2-\sqrt2}}{2}\right)^2=\frac{2-\sqrt2}{4}=0.146447\tag{29}</span> 得到测量值 <span class="tex-math">-\dfrac{\hbar}{2}</span>.</p>
</dd>
</dl>
</div>
