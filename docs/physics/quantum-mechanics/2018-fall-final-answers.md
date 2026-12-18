---
title: "2018 年秋季学期量子力学（A）期末试卷参考解答"
---

# 2018 年秋季学期量子力学（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2018-fall-final) / **答案** / [试题+答案](/physics/quantum-mechanics/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2018-fall-final-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2018-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2018-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对该力学量进行测量时某次具体测量可能得到的测量值.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>否.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\bigl[\hat A,\ \hat B^n\bigr]=n\mathrm{i}\hat B^{n-1}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">l</span> 只能取偶数值，形如 <span class="tex-math">l=0,\ 2,\ 4,\ \cdots</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\langle E\rangle=-\dfrac{31}{72}E_0</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">s_{2z}</span> 的测量值只能是 <span class="tex-math">s_{2z}=-\dfrac{\hbar}{2}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>按照 Virial 定理，<span class="tex-math">\langle T\rangle=\dfrac23 E</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\vec\sigma^{\,2}=3</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">H'=-\vec\mu\cdot\vec B=-\dfrac{qB}{2mc}\begin{pmatrix} c_\theta &amp; s_\theta e^{-\mathrm{i}\phi}\\ s_\theta e^{\mathrm{i}\phi} &amp; -c_\theta\end{pmatrix}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">|R|^2+|T|^2=1</span></p>
</dd>
</dl>
</div>

## 二、单项选择题（20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 三、计算题（60 分，每题 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 体系的 CSCO 可以选择为 <span class="tex-math">\bigl\{\hat H,\ \hat L^2,\ \hat L_3,\ \hat S^2,\ \hat S_3\bigr\}</span>，其中 <span class="tex-math tex-display">\hat S=\frac\hbar2(\vec\sigma_1+\vec\sigma_2)\tag{1}</span> 是体系的总自旋角动量算符.</p>
<p>(2) 注意到： <span class="tex-math tex-display">\hat S^2=\frac{\hbar^2}{2}(3+\vec\sigma_1\cdot\vec\sigma_2)\tag{2}</span> <span class="tex-math">\bigl\{\hat S^2,\hat S_3\bigr\}</span> 的共同本征态也是算符 <span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 的本征态. 在自旋单态 <span class="tex-math">|00\rangle</span> 与三重态 <span class="tex-math">|1m\rangle</span> 下，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 的本征值分别为 <span class="tex-math">-3</span> 与 <span class="tex-math">1</span>，体系的 Hamilton 算符分别表示为： <span class="tex-math tex-display">\hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}-\frac{3g}{r},\qquad|00\rangle\tag{3}</span> 和 <span class="tex-math tex-display">\hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}+\frac{g}{r},\qquad|1m\rangle\tag{4}</span> 显然，在 <span class="tex-math">g&gt;0</span> 情形下只有自旋单态才能形成束缚态. 把(3)式与氢原子的哈密顿算符比较，知体系的能级为： <span class="tex-math tex-display">E_n=-\frac{\mu(3g)^2}{2\hbar^2}\frac1{n^2}=-\frac{9mg^2}{4\hbar^2}\frac1{n^2},\qquad n=1,\ 2,\ 3,\ \cdots\tag{5}</span> 由于束缚态自旋只能是单态，能级 <span class="tex-math">E_n</span> 的简并度完全取决于轨道角动量角量子数 <span class="tex-math">l</span> 及轨道角动量磁量子数的可能取值. 按照全同性原理，体系的空间波函数必须具有交换对称性，即 <span class="tex-math">l</span> 必须取偶数. 如此，<span class="tex-math">E_n</span> 的简并度计算如下. 注意到 <span class="tex-math">l_{max}\le n-1</span>，若 <span class="tex-math">n=2N</span>， <span class="tex-math tex-display">f_n=\sum_{l=0,\,2,\,\cdots}^{2N-2}(2l+1)=N(2N-1)=\frac12n(n-1)\tag{6}</span> 若 <span class="tex-math">n=2N+1</span>， <span class="tex-math tex-display">f_n=\sum_{l=0,\,2,\,\cdots}^{2N}(2l+1)=(N+1)(2N+1)=\frac12n(n+1)\tag{7}</span></p>
<p>(3) <span class="tex-math">g&gt;0</span> 情形下体系的基态能量为： <span class="tex-math tex-display">E_1=-\frac{9mg^2}{4\hbar^2}\tag{8}</span> 按照(7)式，<span class="tex-math">f_1=1</span>，即基态是不简并的. 位置表象中体系归一化的基态波函数可表为： <span class="tex-math tex-display">\psi_1=\frac{1}{\sqrt\pi\,a^{3/2}}\exp(-r/a)\,\chi_{00}\tag{9}</span> 式中，<span class="tex-math">a</span> 为“玻尔”半径， <span class="tex-math tex-display">a=\frac{\hbar^2}{\mu(3g)^2}=\frac{2\hbar^2}{9mg^2}\tag{10}</span> 而 <span class="tex-math">\chi_{00}</span> 为体系的自旋态波函数， <span class="tex-math tex-display">\chi_{00}=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]\tag{11}</span></p>
<p>(4) 若 <span class="tex-math">g&lt;0</span> 则只有自旋三重态才能形成束缚态. 把(4)式与氢原子的哈密顿算符比较，知体系的能级为： <span class="tex-math tex-display">E_n=-\frac{\mu(-g)^2}{2\hbar^2}\frac1{n^2}=-\frac{mg^2}{4\hbar^2}\frac1{n^2},\qquad n=1,\ 2,\ 3,\ \cdots\tag{12}</span> <span class="tex-math">E_n</span> 的简并度仍取决于轨道角量子数 <span class="tex-math">l</span> 与轨道磁量子数的可能取值. 因为自旋处于具有交换对称的三重态，全同性原理要求空间波函数必须具有交换反对称性，即 <span class="tex-math">l</span> 必须取奇数. 如此，<span class="tex-math">E_n</span> 的简并度计算如下. 若 <span class="tex-math">n=2N</span>， <span class="tex-math tex-display">f_n=3\sum_{l=1,\,3,\,\cdots}^{2N-1}(2l+1)=3N(1+2N)=\frac32n(n+1)\tag{13}</span> 若 <span class="tex-math">n=2N+1</span>， <span class="tex-math tex-display">f_n=3\sum_{l=1,\,3,\,\cdots}^{2N-1}(2l+1)=3N(1+2N)=\frac32n(n-1)\tag{14}</span> 基态对应于 <span class="tex-math">l=1</span>，从而 <span class="tex-math">n=2</span>. 所以，<span class="tex-math">g&lt;0</span> 情形下的基态能量为： <span class="tex-math tex-display">E_2=-\frac{mg^2}{64\hbar^2}\tag{15}</span> 按照(13)式知，<span class="tex-math">f_2=9</span>，归一化的基态波函数可表为： <span class="tex-math tex-display">\psi_2=\frac{1}{2\sqrt6\,a^{3/2}}\frac ra\exp(-r/2a)\,\mathscr{Y}_{1m}(\theta,\ \phi)\,\chi_{1m}\tag{16}</span> 式中 <span class="tex-math">m=0,\ \pm1</span>， <span class="tex-math tex-display">a=\frac{\hbar^2}{\mu(-g)^2}=\frac{2\hbar^2}{mg^2}\tag{17}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 粒子的 Hamilton 算符可写为： <span class="tex-math tex-display">\hat H=\frac{1}{2\mu}\left(-\mathrm{i}\hbar\nabla-\frac qc\vec A\right)^2\tag{18}</span> 外磁场 <span class="tex-math">\vec B=B\hat k</span> 的矢势可取作 <span class="tex-math">\vec A=-\dfrac12\vec r\times\vec B=-\dfrac12yB\hat\imath+\dfrac12xB\hat\jmath</span>. 因此，(18)式又可等价地表为： <span class="tex-math tex-display">\hat H=\frac{1}{2\mu}\hat{\vec p}^{\,2}-\frac{qB}{2\mu c}\hat L_z+\frac{q^2B^2}{8\mu c^2}(x^2+y^2)\tag{19}</span> 式中 <span class="tex-math">\hat p=-\mathrm{i}\hbar\nabla</span>，<span class="tex-math">\hat L=-\mathrm{i}\hbar\vec r\times\nabla</span>. 注意到在求坐标系里，<span class="tex-math">\hat L_z=-\mathrm{i}\hbar\dfrac{\partial}{\partial\phi}</span>，<span class="tex-math">\hat p^2</span> 是标量算符，<span class="tex-math">x^2+y^2=r^2(1-\cos^2\theta)</span>，我们有： <span class="tex-math tex-display">\bigl[\hat L_z,\ \hat p^2\bigr]=0,\quad\bigl[\hat L_z,\ x^2+y^2\bigr]=0\qquad\rightsquigarrow\ \bigl[\hat H,\ \hat L_z\bigr]=0</span> 另外，我们还有 <span class="tex-math">\bigl[\hat L_z,\ \hat p_z\bigr]=0</span> 和 <span class="tex-math">\bigl[\hat p_z,\ x^2+y^2\bigr]=0</span>，所以，<span class="tex-math">\bigl[\hat H,\ \hat p_z\bigr]=0</span>. 综合起来，对易力学量算符的完全集合可取为 <span class="tex-math">\bigl\{\hat H,\ \hat L_z,\ \hat p_z\bigr\}</span>.</p>
<p>(2) 设 <span class="tex-math">\psi</span> 是对易力学量算符完全集合 <span class="tex-math">\bigl\{\hat H,\ \hat L_z,\ \hat p_z\bigr\}</span> 的共同本征态，且属于 <span class="tex-math">\hat L_z</span> 的零本征值，<span class="tex-math">\hat L_z\psi=0</span>，则能量本征值方程可表为： <span class="tex-math tex-display">\frac{1}{2\mu}\hat{\vec p}^{\,2}\psi+\frac{q^2B^2}{8\mu c^2}(x^2+y^2)\psi=E\psi\tag{20}</span> 通过分离变量，<span class="tex-math">\psi=\psi_1(x)\psi_2(y)\psi_3(z)</span>，可以把(20)变为三个常微分方程： <span class="tex-math tex-display">\begin{gathered}
\frac{1}{2\mu}\hat{\vec p}_1^{\,2}\psi_1+\frac{q^2B^2}{8\mu c^2}x^2\psi_1=E_1\psi_1,\quad
\frac{1}{2\mu}\hat{\vec p}_2^{\,2}\psi_2+\frac{q^2B^2}{8\mu c^2}y^2\psi_2=E_2\psi_2,\\
\frac{1}{2\mu}\hat{\vec p}_3^{\,2}\psi_3=E_3\psi_3
\end{gathered}\tag{21}</span> 而 <span class="tex-math">E=E_1+E_2+E_3</span>. 根据(21)式中的第三个方程知，粒子在 <span class="tex-math">z</span> 轴方向是自由运动，<span class="tex-math">E_3\ge0</span>. 所以，能量最低的量子态必有 <span class="tex-math">E_3=0</span>. 另外，(21)式表明粒子在 <span class="tex-math">x</span> 轴与 <span class="tex-math">y</span> 轴方向的运动相当于角频率为 <span class="tex-math">\omega=\dfrac{qB}{2\mu c}</span> 的两个相互独立的简谐振子，所以， <span class="tex-math tex-display">E_1=\left(n_1+\frac12\right)\hbar\omega,\quad E_2=\left(n_2+\frac12\right)\hbar\omega,\quad(n_1,n_2=0,\ 1,\ 2,\ 3,\ \cdots)\tag{22}</span> 所以，在 <span class="tex-math">\hat L_z</span> 属于零本征值的所有本征态中，最低的能量本征值为： <span class="tex-math tex-display">E_{min}=\hbar\omega=\frac{\hbar qB}{2\mu c}\tag{23}</span> 它对应于 <span class="tex-math">n_1=n_2=E_3=0</span>，相应的归一化波函数是两个高斯波包的乘积： <span class="tex-math tex-display">\psi_0(x,\ y)=\sqrt{\frac{\mu\omega}{\pi\hbar}}\exp\left[-\frac{\mu\omega}{2\hbar}(x^2+y^2)\right]=\sqrt{\frac{qB}{2\pi\hbar c}}\exp\left[-\frac{qB}{4\hbar c}(x^2+y^2)\right]\tag{24}</span></p>
<p>(3) 因为 <span class="tex-math">\psi_0(x,\ y)</span> 无简并，可按非简并态微扰论处理. 带电粒子与外电场之间的静电势能是： <span class="tex-math tex-display">\hat H'=q\mathscr{E}_0\rho\cos^2\phi\tag{25}</span> 现求其在 <span class="tex-math">\psi_0(x,\ y)</span> 态中的平均值. 首先把(24)式在极坐标系中写为： <span class="tex-math tex-display">\psi_0(\rho)=\sqrt{\frac{qB}{2\pi\hbar c}}\exp\left[-\frac{qB}{4\hbar c}\rho^2\right]</span> 因此， <span class="tex-math tex-display">\begin{aligned}
\langle H'\rangle&amp;=\int_0^{2\pi}d\phi\int_0^\infty d\rho\ \rho\,[\psi_0(\rho)]^*\hat H'\psi_0(\rho)\\
&amp;=\frac{q^2\mathscr{E}_0B}{2\pi\hbar c}\int_0^{2\pi}\cos^2\phi\ d\phi\int_0^\infty d\rho\ \rho^2\exp\left[-\frac{qB}{2\hbar c}\rho^2\right]\\
&amp;=\frac{q^2\mathscr{E}_0B}{4\hbar c}\left(\frac{2\hbar c}{qB}\right)^{3/2}\int_0^\infty t^{1/2}\exp(-t)\,dt\\
&amp;=\frac12q\mathscr{E}_0\sqrt{\frac{2\hbar c}{qB}}\,\Gamma\left(\frac32\right)\\
&amp;=\frac14q\mathscr{E}_0\sqrt{\frac{2\pi\hbar c}{qB}}
\end{aligned}</span> 即最低能级的一级近似为： <span class="tex-math tex-display">E_{min}\approx\frac{\hbar qB}{2\mu c}+\frac14q\mathscr{E}_0\sqrt{\frac{2\pi\hbar c}{qB}}\tag{26}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>体系的基态是束缚态，试探波函数 <span class="tex-math">\psi(\alpha,x)</span> 中的变分参数必须满足条件 <span class="tex-math">\alpha&gt;0</span>. 如此，由归一化条件 <span class="tex-math tex-display">1=\int_{-\infty}^{+\infty}|\psi(\alpha,x)|^2dx=A^2\int_0^\infty x^2e^{-2\alpha x}dx=\frac{A^2}{(2\alpha)^3}\Gamma(3)=\frac{A^2}{4\alpha^3}\tag{27}</span> 可把归一化常数 <span class="tex-math">A</span> 取为： <span class="tex-math tex-display">A=2\alpha^{3/2}\tag{28}</span> 从而， <span class="tex-math tex-display">\psi(\alpha,\ x)=2\alpha^{3/2}\Theta(x)\,x\exp(-\alpha x)\tag{29}</span> 按照(29)式， <span class="tex-math tex-display">\begin{aligned}
\frac{d\psi(\alpha,\ x)}{dx}&amp;=2\alpha^{3/2}\Theta(x)(1-\alpha x)\exp(-\alpha x)\\
\frac{d^2\psi(\alpha,\ x)}{dx^2}&amp;=2\alpha^{3/2}\delta(x)-2\alpha^{5/2}\Theta(x)(2-\alpha x)\exp(-\alpha x)
\end{aligned}</span> 这里使用了数学恒等式 <span class="tex-math">\dfrac{d\Theta(x)}{dx}=\delta(x)</span> 与 <span class="tex-math">x\delta(x)=0</span>. 因此，体系哈密顿算符在 <span class="tex-math">\psi(\alpha,x)</span> 态下的平均值为： <span class="tex-math tex-display">\begin{aligned}
\langle H(\alpha)\rangle&amp;=-\frac{\hbar^2}{2\mu}\int_{-\infty}^{+\infty}\psi^*(\alpha,\ x)\frac{d^2\psi(\alpha,\ x)}{dx^2}dx-e^2\int_0^\infty\frac{|\psi(\alpha,\ x)|^2}{x}dx\\
&amp;=\frac{2\hbar^2}{\mu}\alpha^4\int_0^\infty x(2-\alpha x)\exp(-2\alpha x)\,dx-4\alpha^3e^2\int_0^\infty x\exp(-2\alpha x)\,dx\\
&amp;=\frac{\hbar^2}{2\mu}\alpha^2\left[2\Gamma(2)-\frac12\Gamma(3)\right]-\alpha e^2\Gamma(2)\\
&amp;=\frac{\hbar^2\alpha^2}{2\mu}-\alpha e^2
\end{aligned}\tag{30}</span> 极值条件为： <span class="tex-math tex-display">0=\frac{d\langle H(\alpha)\rangle}{d\alpha}=\frac{\hbar^2\alpha}{\mu}-e^2,\qquad\rightsquigarrow\ \alpha=\frac{\mu e^2}{\hbar^2}\tag{31}</span> 把(31)式确定的 <span class="tex-math">\alpha</span> 值代回到(30)，就得到了变分法意义下一维氢原子体系的基态能量的近似值： <span class="tex-math tex-display">E_G\approx\langle H(\alpha)\rangle\big|_{\alpha=\frac{\mu e^2}{\hbar^2}}=-\frac{\mu e^4}{2\hbar^2}\tag{32}</span> 这个结果实际上与精确值完全相同.</p>
</dd>
</dl>
</div>
