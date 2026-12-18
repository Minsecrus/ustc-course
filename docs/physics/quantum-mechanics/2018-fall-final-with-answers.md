---
title: "2018 年秋季学期量子力学（A）期末试卷及参考解答"
---

# 2018 年秋季学期量子力学（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2018-fall-final) / [答案](/physics/quantum-mechanics/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（144 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2018-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>从测量的角度看，力学量算符本征值的物理意义是什么？</p>
<p><strong>【解答】</strong> 对该力学量进行测量时某次具体测量可能得到的测量值.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>氢原子中电子与原子核之间的相互作用势能表为 <span class="tex-math">V(\vec r)=-\dfrac{e^2}{r}</span>，其中 <span class="tex-math">e</span> 为电子的电荷量，<span class="tex-math">r</span> 为经典力学意义下电子与原子核的距离. 若以 <span class="tex-math">\mu</span> 表示电子的折合质量，请问此量子力学体系的薛定谔方程是否可以在动量表象中写成： <span class="tex-math tex-display">\mathrm{i}\hbar\frac{\partial}{\partial t}\psi(\vec p,t)=\frac{\vec p^{\,2}}{2\mu}\psi(\vec p,t)+e^2\hbar\nabla_{\vec p}\psi(\vec p,t)</span></p>
<p><strong>【解答】</strong> 否.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\hat A</span> 与 <span class="tex-math">\hat B</span> 是某量子力学体系的两个力学量算符，满足对易关系 <span class="tex-math">\bigl[\hat A,\ \hat B\bigr]=\mathrm{i}</span>. 请问对于任意指定的正整数 <span class="tex-math">n</span>，<span class="tex-math">\bigl[\hat A,\ \hat B^n\bigr]=?</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\bigl[\hat A,\ \hat B^n\bigr]=n\mathrm{i}\hat B^{n-1}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑质量为 <span class="tex-math">m</span> 的两个全同玻色子构成的体系. 若二粒子之间的相互作用有效势能仅仅依赖于粒子之间的距离 <span class="tex-math">r=|\vec x_1-\vec x_2|</span>，即 <span class="tex-math">V(\vec x_1,\ \vec x_2)=V(r)</span>，则通过引入约化质量 <span class="tex-math">\mu</span>、相对位矢 <span class="tex-math">\vec r</span>、质心位矢 <span class="tex-math">\vec R</span>、相对动量 <span class="tex-math">\vec p</span> 和体系的总动量 <span class="tex-math">\vec P</span> 等概念， <span class="tex-math tex-display">\mu=\frac12 m,\quad \vec r=\vec x_1-\vec x_2,\quad \vec R=\frac12(\vec x_1+\vec x_2),\quad \vec p=\frac12(\vec p_1-\vec p_2),\quad \vec P=\vec p_1+\vec p_2</span> 可以把体系的波函数写为： <span class="tex-math tex-display">\psi(\vec x_1,\ \vec x_2)=\psi(\vec r)\exp\bigl(\mathrm{i}\vec P\cdot\vec R/\hbar\bigr)</span> 其中 <span class="tex-math">\psi(\vec r)</span> 服从定态薛定谔方程， <span class="tex-math tex-display">-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}\psi(\vec r)+V(r)\psi(\vec r)=\mathscr{E}\,\psi(\vec r)</span> 它描写体系内部二粒子之间的相对运动，<span class="tex-math">\mathscr{E}</span> 称为体系的内能. 若利用球坐标把 <span class="tex-math">\vec r</span> 表为， <span class="tex-math tex-display">\vec r=r\cos\theta\,\hat k+r\sin\theta\cos\phi\,\hat\imath+r\sin\theta\sin\phi\,\hat\jmath</span> 则 <span class="tex-math">\psi(\vec r)\sim\mathscr{Y}_{lm}(\theta,\ \phi)</span>. 球谐函数 <span class="tex-math">\mathscr{Y}_{lm}(\theta,\ \phi)</span> 的奇偶性反映的正是 <span class="tex-math">\psi(\vec r)</span> 关于两个粒子位置矢量的交换对称性. 请问对于满足全同性原理的 <span class="tex-math">\psi(\vec x_1,\ \vec x_2)</span> 而言，角量子数 <span class="tex-math">l</span> 如何取值？</p>
<p><strong>【解答】</strong> <span class="tex-math">l</span> 只能取偶数值，形如 <span class="tex-math">l=0,\ 2,\ 4,\ \cdots</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>某量子力学体系的哈密顿算符的本征值方程是： <span class="tex-math tex-display">\hat H|n\rangle=-\frac1n E_0|n\rangle,\qquad n=1,\ 2,\ 3,\ \cdots</span> 式中 <span class="tex-math">E_0</span> 为一具有能量量纲的正常数. 现设 <span class="tex-math">t=0</span> 时刻体系处在叠加态： <span class="tex-math tex-display">|\psi(0)\rangle=\frac{1}{2\sqrt3}|1\rangle+\frac{\mathrm{i}}{2}|2\rangle-\sqrt{\frac23}\,|3\rangle</span> 若在此态下测量体系的能量，请问其期望值是多少？</p>
<p><strong>【解答】</strong> <span class="tex-math">\langle E\rangle=-\dfrac{31}{72}E_0</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>假设二电子构成的全同费米子体系处于自旋单态： <span class="tex-math tex-display">|\Psi\rangle=\frac{1}{\sqrt2}\bigl(|\uparrow,\downarrow\rangle-|\downarrow,\uparrow\rangle\bigr)</span> 在此态下若测得一电子自旋角动量 <span class="tex-math">s_{1z}</span> 的取值为 <span class="tex-math">\hbar/2</span>，请问另一电子自旋角动量 <span class="tex-math">s_{2z}</span> 可能的测量值有哪些？</p>
<p><strong>【解答】</strong> <span class="tex-math">s_{2z}</span> 的测量值只能是 <span class="tex-math">s_{2z}=-\dfrac{\hbar}{2}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设一维量子力学体系的 Hamilton 算符 <span class="tex-math">\hat H=-\dfrac{\hbar^2}{2\mu}\dfrac{d^2}{dx^2}+k\,x^4</span> 属于本征值 <span class="tex-math">E</span> 的归一化本征态为 <span class="tex-math">|\psi\rangle</span>，请写出 <span class="tex-math">|\psi\rangle</span> 态下体系动能的平均值 <span class="tex-math">\langle T\rangle</span> 与 <span class="tex-math">E</span> 之间的关系.</p>
<p><strong>【解答】</strong> 按照 Virial 定理，<span class="tex-math">\langle T\rangle=\dfrac23 E</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">\vec\sigma</span> 是由泡利自旋算符构造的矢量算符，<span class="tex-math">\vec\sigma=\sigma_1\hat\imath+\sigma_2\hat\jmath+\sigma_3\hat k</span>，请问 <span class="tex-math">\vec\sigma^{\,2}=?</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\vec\sigma^{\,2}=3</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>一个带电的旋量粒子形成一个磁偶极子，它的磁偶极矩 <span class="tex-math">\vec\mu</span> 正比于其自旋角动量 <span class="tex-math">\vec s</span>， <span class="tex-math tex-display">\vec\mu=\frac{q}{mc}\vec s</span> 倘若这样一个荷电粒子进入到沿 <span class="tex-math">(\theta,\ \phi)</span> 方向极化的静磁场 <span class="tex-math tex-display">\vec B=B\bigl(\hat\imath\sin\theta\cos\phi+\hat\jmath\sin\theta\sin\phi+\hat k\cos\theta\bigr)</span> 中运动，式中 <span class="tex-math">B</span> 为静磁场磁感应强度的大小，<span class="tex-math">\hat\imath,\ \hat\jmath</span> 与 <span class="tex-math">\hat k</span> 分别是笛卡尔直角坐标系三个坐标轴方向的单位矢量. 请问描写粒子与外磁场之间相互作用的哈密顿算符在泡利表象中用哪一个厄米矩阵表示？</p>
<p><strong>【解答】</strong> <span class="tex-math">H'=-\vec\mu\cdot\vec B=-\dfrac{qB}{2mc}\begin{pmatrix} c_\theta &amp; s_\theta e^{-\mathrm{i}\phi}\\ s_\theta e^{\mathrm{i}\phi} &amp; -c_\theta\end{pmatrix}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>考虑一维方势垒问题. 若势垒的势场为， <span class="tex-math tex-display">V(x)=\begin{cases}0, &amp; x&lt;0\ \text{与}\ x&gt;a\\ V_0, &amp; 0&lt;x&lt;a\end{cases}</span> 且粒子从势垒的左侧（<span class="tex-math">x&lt;0</span>）入射，则势垒外部空间的波函数分布常写为： <span class="tex-math tex-display">\psi(x)=\begin{cases}\exp(\mathrm{i}kx)+R\exp(-\mathrm{i}kx), &amp; x&lt;0\\ T\exp(\mathrm{i}kx), &amp; x&gt;a\end{cases}</span> 式中 <span class="tex-math">k=\sqrt{2\mu E}/\hbar&gt;0</span>，<span class="tex-math">\mu</span> 与 <span class="tex-math">E</span> 分别为入射粒子的质量与能量. 请问此方势垒问题中概率流守恒定律的成立意味着什么？</p>
<p><strong>【解答】</strong> <span class="tex-math">|R|^2+|T|^2=1</span></p>
</dd>
</dl>
</div>

## 二、单项选择题（20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在中心力场 <span class="tex-math">V(r)</span> 中运动的零自旋粒子的能量本征函数可表为： <span class="tex-math tex-display">\psi_{lm}(r,\theta,\phi)=\frac{u_l(r)}{r}\mathscr{Y}_{lm}(\theta,\ \phi)</span> 其中 <span class="tex-math">\mathscr{Y}_{lm}(\theta,\ \phi)</span> 是球谐函数，<span class="tex-math">u_l(r)</span> 是粒子的径向波函数，满足方程： <span class="tex-math tex-display">-\frac{\hbar^2}{2\mu}\frac{d^2u_l}{dr^2}+\left[V(r)+\frac{\hbar^2}{2\mu}\frac{l(l+1)}{r^2}\right]u_l=Eu_l</span> 这里的 <span class="tex-math">\mu</span> 表示粒子的质量，<span class="tex-math">E</span> 是粒子的能量本征值. 倘若中心势场具有性质 <span class="tex-math">V(r)\big|_{r\to\infty}\to0</span>，请问当 <span class="tex-math">u_l(r)</span> 描写束缚态时粒子的能量本征值 <span class="tex-math">E</span> 如何取值？</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">E&lt;0</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">E=0</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><span class="tex-math">E&gt;0</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><span class="tex-math">E</span> 不能取实数值</p>
</dd>
</dl>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>质量为 <span class="tex-math">\mu</span>、电荷量为 <span class="tex-math">q</span> 且自旋为 <span class="tex-math">1/2</span> 的带电粒子若处在磁感应强度为 <span class="tex-math">\vec B</span> 的外磁场中，其 Hamilton 算符可表为： <span class="tex-math tex-display">\hat H=\frac{1}{2\mu}\left[\vec\sigma\cdot\left(\hat{\vec p}-\frac qc\vec A\right)\right]^2</span> 式中 <span class="tex-math">\hat{\vec p}=-\mathrm{i}\hbar\nabla</span>，<span class="tex-math">\vec\sigma</span> 是泡利矢量算符，<span class="tex-math">\vec\sigma=\hat\imath\sigma_1+\hat\jmath\sigma_2+\hat k\sigma_3=\sigma_i\vec e_i</span>，<span class="tex-math">\vec A</span> 是外磁场的矢势，<span class="tex-math">\vec B=\nabla\times\vec A</span>. 请问 Hamilton 算符又可等价地写为如下候选表达式中的哪一个？</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">\hat H=\dfrac{1}{2\mu}\left(\hat{\vec p}-\dfrac qc\vec A\right)^2</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">\hat H=\dfrac{\hat{\vec p}^{\,2}}{2\mu}-\dfrac{q}{2\mu c}\left(\hat{\vec L}+\hbar\vec\sigma\right)\cdot\vec B</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><span class="tex-math">\hat H=\dfrac{\hat{\vec p}^{\,2}}{2\mu}-\dfrac{q}{2\mu c}\left(\hat{\vec L}+2\hbar\vec\sigma\right)\cdot\vec B</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><span class="tex-math">\hat H=\dfrac{1}{2\mu}\left(\hat{\vec p}-\dfrac qc\vec A\right)^2-\dfrac{q\hbar}{2\mu c}\vec\sigma\cdot\vec B</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设一维简谐振子受到了一个含时微扰的作用，其 Hamilton 算符可表为， <span class="tex-math tex-display">\hat H=\hat H_0-x\,\Theta(t)F_0\left(1+\frac{t^2}{\tau^2}\right),\qquad \hat H_0=-\frac{\hbar^2}{2\mu}\frac{d^2}{dx^2}+\frac12\mu\omega^2x^2</span> 式中 <span class="tex-math">F_0,\ \tau,\ \mu</span> 与 <span class="tex-math">\omega</span> 均为正的常参数，<span class="tex-math">\Theta(t)</span> 为 Heaviside 阶梯函数， <span class="tex-math tex-display">\Theta(t)=\begin{cases}1, &amp; t&gt;0\\ 0, &amp; t&lt;0\end{cases}</span> 若初始时刻（<span class="tex-math">t=0</span>）谐振子处在 <span class="tex-math">\hat H_0</span> 的基态 <span class="tex-math">|0\rangle</span>，请问它在极限 <span class="tex-math">t\to+\infty</span> 下跃迁到 <span class="tex-math">\hat H_0</span> 的第 <span class="tex-math">n</span> 个本征态 <span class="tex-math">|n\rangle</span> 上的概率是多少？</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\pi F_0^2\tau^2}{2\mu\hbar\omega}\exp(-\omega^2\tau^2/2)</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\pi^2F_0^2\tau^2}{2\mu\hbar\omega}\exp(-2\omega\tau)</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\pi F_0^2\tau^2}{2\mu\hbar\omega}\exp(-\omega^2\tau^2)</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\pi^2F_0^2\tau^2}{2\mu\hbar\omega}\exp(-\omega\tau)</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>力学量算符在自身表象中用什么矩阵表示？</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>对角矩阵</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>实对角矩阵</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>有限维的实对角矩阵</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>行列式非零的实对角矩阵</p>
</dd>
</dl>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑由二电子构成的全同费米子体系，二电子的自旋角动量分别为 <span class="tex-math">\vec s_1=\dfrac\hbar2\vec\sigma_1</span> 和 <span class="tex-math">\vec s_2=\dfrac\hbar2\vec\sigma_2</span>. 若体系处在自旋单态， <span class="tex-math tex-display">\chi(1,2)=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]</span> 则力学量算符 <span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 具有确定的测量值 <span class="tex-math">-3</span>. 若体系处在自旋三重态，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 也有确定的测量值. 请问这个测量值是多少？</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">3</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">0</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><span class="tex-math">1</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><span class="tex-math">2</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> C</p>
</dd>
</dl>
</div>

## 三、计算题（60 分，每题 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设自由空间中有两个质量为 <span class="tex-math">m</span>、自旋为 <span class="tex-math">1/2</span> 的全同粒子，粒子之间的相互作用可由如下有效的 Hamilton 算符描述 <span class="tex-math tex-display">\hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}+\frac gr\vec\sigma_1\cdot\vec\sigma_2</span> 其中 <span class="tex-math">\mu=m/2</span> 为折合质量，<span class="tex-math">\vec r=\vec r_1-\vec r_2</span> 为二粒子的相对位置矢径，<span class="tex-math">r=|\vec r|</span> 为两粒子之间的距离，<span class="tex-math">g</span> 为耦合常量 <span class="tex-math">(g&gt;0)</span>，而 <span class="tex-math">\vec\sigma_i\ (i=1,\ 2)</span> 为第 <span class="tex-math">i</span> 个粒子自旋的 Pauli 算符.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请写出该两粒子体系的一组对易力学量算符完备集(CSCO)；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>请给出该体系各束缚定态的能级和相应的简并度；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>请写出该体系基态，并请注明相应的量子数；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>倘若耦合常量 <span class="tex-math">g&lt;0</span>，重新求解上面(2)与(3).</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 体系的 CSCO 可以选择为 <span class="tex-math">\bigl\{\hat H,\ \hat L^2,\ \hat L_3,\ \hat S^2,\ \hat S_3\bigr\}</span>，其中 <span class="tex-math tex-display">\hat S=\frac\hbar2(\vec\sigma_1+\vec\sigma_2)\tag{1}</span> 是体系的总自旋角动量算符.</p>
<p>(2) 注意到： <span class="tex-math tex-display">\hat S^2=\frac{\hbar^2}{2}(3+\vec\sigma_1\cdot\vec\sigma_2)\tag{2}</span> <span class="tex-math">\bigl\{\hat S^2,\hat S_3\bigr\}</span> 的共同本征态也是算符 <span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 的本征态. 在自旋单态 <span class="tex-math">|00\rangle</span> 与三重态 <span class="tex-math">|1m\rangle</span> 下，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 的本征值分别为 <span class="tex-math">-3</span> 与 <span class="tex-math">1</span>，体系的 Hamilton 算符分别表示为： <span class="tex-math tex-display">\hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}-\frac{3g}{r},\qquad|00\rangle\tag{3}</span> 和 <span class="tex-math tex-display">\hat H=-\frac{\hbar^2}{2\mu}\nabla_{\vec r}^{\,2}+\frac{g}{r},\qquad|1m\rangle\tag{4}</span> 显然，在 <span class="tex-math">g&gt;0</span> 情形下只有自旋单态才能形成束缚态. 把(3)式与氢原子的哈密顿算符比较，知体系的能级为： <span class="tex-math tex-display">E_n=-\frac{\mu(3g)^2}{2\hbar^2}\frac1{n^2}=-\frac{9mg^2}{4\hbar^2}\frac1{n^2},\qquad n=1,\ 2,\ 3,\ \cdots\tag{5}</span> 由于束缚态自旋只能是单态，能级 <span class="tex-math">E_n</span> 的简并度完全取决于轨道角动量角量子数 <span class="tex-math">l</span> 及轨道角动量磁量子数的可能取值. 按照全同性原理，体系的空间波函数必须具有交换对称性，即 <span class="tex-math">l</span> 必须取偶数. 如此，<span class="tex-math">E_n</span> 的简并度计算如下. 注意到 <span class="tex-math">l_{max}\le n-1</span>，若 <span class="tex-math">n=2N</span>， <span class="tex-math tex-display">f_n=\sum_{l=0,\,2,\,\cdots}^{2N-2}(2l+1)=N(2N-1)=\frac12n(n-1)\tag{6}</span> 若 <span class="tex-math">n=2N+1</span>， <span class="tex-math tex-display">f_n=\sum_{l=0,\,2,\,\cdots}^{2N}(2l+1)=(N+1)(2N+1)=\frac12n(n+1)\tag{7}</span></p>
<p>(3) <span class="tex-math">g&gt;0</span> 情形下体系的基态能量为： <span class="tex-math tex-display">E_1=-\frac{9mg^2}{4\hbar^2}\tag{8}</span> 按照(7)式，<span class="tex-math">f_1=1</span>，即基态是不简并的. 位置表象中体系归一化的基态波函数可表为： <span class="tex-math tex-display">\psi_1=\frac{1}{\sqrt\pi\,a^{3/2}}\exp(-r/a)\,\chi_{00}\tag{9}</span> 式中，<span class="tex-math">a</span> 为“玻尔”半径， <span class="tex-math tex-display">a=\frac{\hbar^2}{\mu(3g)^2}=\frac{2\hbar^2}{9mg^2}\tag{10}</span> 而 <span class="tex-math">\chi_{00}</span> 为体系的自旋态波函数， <span class="tex-math tex-display">\chi_{00}=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]\tag{11}</span></p>
<p>(4) 若 <span class="tex-math">g&lt;0</span> 则只有自旋三重态才能形成束缚态. 把(4)式与氢原子的哈密顿算符比较，知体系的能级为： <span class="tex-math tex-display">E_n=-\frac{\mu(-g)^2}{2\hbar^2}\frac1{n^2}=-\frac{mg^2}{4\hbar^2}\frac1{n^2},\qquad n=1,\ 2,\ 3,\ \cdots\tag{12}</span> <span class="tex-math">E_n</span> 的简并度仍取决于轨道角量子数 <span class="tex-math">l</span> 与轨道磁量子数的可能取值. 因为自旋处于具有交换对称的三重态，全同性原理要求空间波函数必须具有交换反对称性，即 <span class="tex-math">l</span> 必须取奇数. 如此，<span class="tex-math">E_n</span> 的简并度计算如下. 若 <span class="tex-math">n=2N</span>， <span class="tex-math tex-display">f_n=3\sum_{l=1,\,3,\,\cdots}^{2N-1}(2l+1)=3N(1+2N)=\frac32n(n+1)\tag{13}</span> 若 <span class="tex-math">n=2N+1</span>， <span class="tex-math tex-display">f_n=3\sum_{l=1,\,3,\,\cdots}^{2N-1}(2l+1)=3N(1+2N)=\frac32n(n-1)\tag{14}</span> 基态对应于 <span class="tex-math">l=1</span>，从而 <span class="tex-math">n=2</span>. 所以，<span class="tex-math">g&lt;0</span> 情形下的基态能量为： <span class="tex-math tex-display">E_2=-\frac{mg^2}{64\hbar^2}\tag{15}</span> 按照(13)式知，<span class="tex-math">f_2=9</span>，归一化的基态波函数可表为： <span class="tex-math tex-display">\psi_2=\frac{1}{2\sqrt6\,a^{3/2}}\frac ra\exp(-r/2a)\,\mathscr{Y}_{1m}(\theta,\ \phi)\,\chi_{1m}\tag{16}</span> 式中 <span class="tex-math">m=0,\ \pm1</span>， <span class="tex-math tex-display">a=\frac{\hbar^2}{\mu(-g)^2}=\frac{2\hbar^2}{mg^2}\tag{17}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在热核聚变等实验中，带电粒子被强磁场束缚于空间的一定区域内. 让我们考虑一个简单情况：一个质量为 <span class="tex-math">\mu</span>、电荷量为 <span class="tex-math">q</span> 的无自旋微观粒子被沿 <span class="tex-math">z</span> 轴方向分布的均匀恒定强磁场 <span class="tex-math">B</span> 束缚于 <span class="tex-math">xy</span> 平面内(不需考虑 <span class="tex-math">z</span> 方向的运动).</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出该粒子的哈密顿算符. 论证 <span class="tex-math">z</span> 方向的运动与 <span class="tex-math">xy</span> 平面上的运动是分离的，从而可以不考虑粒子在 <span class="tex-math">z</span> 轴方向的运动.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>假设该粒子处在 <span class="tex-math">\hat L_z</span> 属于零本征值的某些本征态. 在这些量子态中，请找出正电子能量最低的本征态并求出正电子的最低能量.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果再引入一个静电场 <span class="tex-math">\mathscr{E}_0</span>，其静电标势在 <span class="tex-math">xy</span> 平面内极坐标中的表示式为 <span class="tex-math">\varphi=\mathscr{E}_0\rho\cos^2\phi</span>，试利用微扰论求出该电场对于粒子最低能量的一阶修正.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 粒子的 Hamilton 算符可写为： <span class="tex-math tex-display">\hat H=\frac{1}{2\mu}\left(-\mathrm{i}\hbar\nabla-\frac qc\vec A\right)^2\tag{18}</span> 外磁场 <span class="tex-math">\vec B=B\hat k</span> 的矢势可取作 <span class="tex-math">\vec A=-\dfrac12\vec r\times\vec B=-\dfrac12yB\hat\imath+\dfrac12xB\hat\jmath</span>. 因此，(18)式又可等价地表为： <span class="tex-math tex-display">\hat H=\frac{1}{2\mu}\hat{\vec p}^{\,2}-\frac{qB}{2\mu c}\hat L_z+\frac{q^2B^2}{8\mu c^2}(x^2+y^2)\tag{19}</span> 式中 <span class="tex-math">\hat p=-\mathrm{i}\hbar\nabla</span>，<span class="tex-math">\hat L=-\mathrm{i}\hbar\vec r\times\nabla</span>. 注意到在求坐标系里，<span class="tex-math">\hat L_z=-\mathrm{i}\hbar\dfrac{\partial}{\partial\phi}</span>，<span class="tex-math">\hat p^2</span> 是标量算符，<span class="tex-math">x^2+y^2=r^2(1-\cos^2\theta)</span>，我们有： <span class="tex-math tex-display">\bigl[\hat L_z,\ \hat p^2\bigr]=0,\quad\bigl[\hat L_z,\ x^2+y^2\bigr]=0\qquad\rightsquigarrow\ \bigl[\hat H,\ \hat L_z\bigr]=0</span> 另外，我们还有 <span class="tex-math">\bigl[\hat L_z,\ \hat p_z\bigr]=0</span> 和 <span class="tex-math">\bigl[\hat p_z,\ x^2+y^2\bigr]=0</span>，所以，<span class="tex-math">\bigl[\hat H,\ \hat p_z\bigr]=0</span>. 综合起来，对易力学量算符的完全集合可取为 <span class="tex-math">\bigl\{\hat H,\ \hat L_z,\ \hat p_z\bigr\}</span>.</p>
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
<p>考虑半无限长直线上的一维类氢原子体系，设电子在势场 <span class="tex-math tex-display">V(x)=\begin{cases}+\infty, &amp; x&lt;0\\[2pt] -\dfrac{e^2}{x}, &amp; x&gt;0\end{cases}</span> 中运动并形成束缚态(电子的电量与质量分别记作 <span class="tex-math">e</span> 和 <span class="tex-math">\mu</span>). 倘若体系基态的试探波函数可以取为 <span class="tex-math">\psi(\alpha,\ x)=A\,\Theta(x)\,x\exp(-\alpha x)</span>，这里 <span class="tex-math">\alpha</span> 是变分参数， <span class="tex-math tex-display">\Theta(x)=\begin{cases}1, &amp; x&gt;0\\ 0, &amp; x&lt;0\end{cases}</span> 是 Heaviside 阶梯函数，请使用变分法估算体系的基态能量.</p>
<p><strong>【解答】</strong> 体系的基态是束缚态，试探波函数 <span class="tex-math">\psi(\alpha,x)</span> 中的变分参数必须满足条件 <span class="tex-math">\alpha&gt;0</span>. 如此，由归一化条件 <span class="tex-math tex-display">1=\int_{-\infty}^{+\infty}|\psi(\alpha,x)|^2dx=A^2\int_0^\infty x^2e^{-2\alpha x}dx=\frac{A^2}{(2\alpha)^3}\Gamma(3)=\frac{A^2}{4\alpha^3}\tag{27}</span> 可把归一化常数 <span class="tex-math">A</span> 取为： <span class="tex-math tex-display">A=2\alpha^{3/2}\tag{28}</span> 从而， <span class="tex-math tex-display">\psi(\alpha,\ x)=2\alpha^{3/2}\Theta(x)\,x\exp(-\alpha x)\tag{29}</span> 按照(29)式， <span class="tex-math tex-display">\begin{aligned}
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
