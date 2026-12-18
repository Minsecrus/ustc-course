---
title: "2019 年秋季学期量子力学（A）期末试卷"
---

# 2019 年秋季学期量子力学（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2019-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2019-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2019-fall-final.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2019-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2019-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某一维量子力学体系遵从的薛定谔方程在位置表象中可写为： <span class="tex-math tex-display">i\hbar\frac{\partial}{\partial t}\psi(x,t)=\left[-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x^2}+Kx\right]\psi(x,t)</span> 式中 <span class="tex-math">K</span> 为一非零常数，<span class="tex-math">-\infty&lt;x&lt;+\infty</span>. 倘若改取动量表象，请写出相应的薛定谔方程.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设线性算符 <span class="tex-math">\hat a</span> 与其厄米共轭 <span class="tex-math">\hat a^\dagger</span> 满足代数关系 <span class="tex-math">\hat a\hat a^\dagger+\hat a^\dagger\hat a=1</span>，<span class="tex-math">(\hat a)^2=(\hat a^\dagger)^2=0</span>. 请问 <span class="tex-math">\hat a</span> 是否有资格作为某量子力学体系的力学量算符？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑在中心力场 <span class="tex-math">V(r)</span> 中运动的、自旋为 <span class="tex-math">\dfrac12</span> 的微观粒子，<span class="tex-math">V(r)\neq\alpha/r</span>. 倘若在其 Hamilton 算符中计及自旋、轨道耦合项，请写出所有可能的守恒量算符？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>某量子力学体系的哈密顿算符的本征值方程是： <span class="tex-math tex-display">\hat H|n\rangle=-\frac1n E_0|n\rangle,\qquad n=1,\ 2,\ 3,\ \cdots</span> 式中 <span class="tex-math">E_0</span> 为一具有能量量纲的正常数. 现设 <span class="tex-math">t=0</span> 时刻体系处在叠加态： <span class="tex-math tex-display">|\psi(0)\rangle=\frac{1}{2\sqrt2}|1\rangle+\frac12|2\rangle-\frac{5}{2\sqrt{10}}|3\rangle</span> 若在此态下测量体系的能量，请问其期望值是多少？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>假设二电子构成的全同费米子体系处于自旋单态： <span class="tex-math tex-display">|\Psi\rangle=\frac{1}{\sqrt2}\bigl(|\uparrow,\downarrow\rangle-|\downarrow,\uparrow\rangle\bigr)</span> 在此态下若测得一电子自旋角动量 <span class="tex-math">s_{1z}</span> 的取值为 <span class="tex-math">\hbar/2</span>，请问另一电子自旋角动量 <span class="tex-math">s_{2z}</span> 可能的测量值有哪些？</p>
</dd>
</dl>
</div>

## 二、单项选择题（20 分，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设质量为 <span class="tex-math">\mu</span> 的非相对论性微观粒子粒子处在定态波函数 <span class="tex-math tex-display">\psi_E(\vec r,\ t)=A\sin(\vec p\cdot\vec r/\hbar)\exp(-iEt/\hbar)</span> 描写的量子态下，请问如下说法中哪一个正确？</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>粒子具有确定的能量 <span class="tex-math">E</span> 和动量 <span class="tex-math">\vec p</span>.</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">E=\dfrac{\vec p^{\,2}}{2\mu}</span>.</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>粒子的能量、动量均无确定的测量值，且 <span class="tex-math">E\neq\dfrac{\vec p^{\,2}}{2\mu}</span>.</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>虽然粒子具有确定的能量 <span class="tex-math">E</span>，但其动量有 <span class="tex-math">\vec p</span> 与 <span class="tex-math">-\vec p</span> 两个可能的测量值.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>质量为 <span class="tex-math">\mu</span>、电量为 <span class="tex-math">q</span> 的带电粒子处在矢势为 <span class="tex-math">\vec A</span> 的外磁场中，<span class="tex-math">\vec B=\nabla\times\vec A</span>，其速度算符定义为： <span class="tex-math tex-display">\hat{\vec v}=\frac1\mu\left(\hat{\vec P}-\frac qc\vec A\right)</span> 式中 <span class="tex-math">\hat{\vec P}</span> 是体系的正则动量算符. 请问如下候选答案中，哪一个是粒子速度的笛卡尔直角分量算符服从的对易关系？</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">[\hat v_i,\ \hat v_j]=0</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">[\hat v_i,\ \hat v_j]=i\hbar\epsilon_{ijk}A_k</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">[\hat v_i,\ \hat v_j]=\dfrac{i\hbar q}{\mu^2c}\epsilon_{ijk}B_k</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">[\hat v_i,\ \hat v_j]=i\hbar\delta_{ij}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑自旋为 <span class="tex-math">\dfrac12</span> 的费米子. 假设对其自旋角动量 <span class="tex-math">\vec S=\hbar\vec\sigma/2</span> 沿单位基矢 <span class="tex-math tex-display">\vec n=\frac{1}{\sqrt2}(\vec e_x+\vec e_z)</span> 方向的分量 <span class="tex-math">\vec S\cdot\vec n</span> 完成了一次测量，得到了测量值 <span class="tex-math">\hbar/2</span>. 倘若紧接着对 <span class="tex-math">S_y</span> 进行一次测量，请问获得测量值为 <span class="tex-math">\hbar/2</span> 的概率是多少？</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">\dfrac12</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">-\dfrac12</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">0</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">\dfrac14</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑由二电子构成的全同费米子体系. 若体系的自旋态波函数在泡利表象中表为： <span class="tex-math tex-display">\chi(1,2)=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]</span> 请问下列候选者中哪一个有资格担当体系的空间波函数？</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p><span class="tex-math">\Psi(\vec r_1,\vec r_2)=\psi(\vec r_1)\varphi(\vec r_2)</span></p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p><span class="tex-math">\Psi(\vec r_1,\vec r_2)=\varphi(\vec r_1)\psi(\vec r_2)</span></p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p><span class="tex-math">\Psi(\vec r_1,\vec r_2)=\psi(\vec r_1)\psi(\vec r_2)</span></p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p><span class="tex-math">\Psi(\vec r_1,\vec r_2)=\dfrac{1}{\sqrt2}\bigl[\psi(\vec r_1)\varphi(\vec r_2)-\varphi(\vec r_1)\psi(\vec r_2)\bigr]</span></p>
</dd>
</dl>
</dd>
</dl>
</div>

## 三、计算题（四道题目中任选三题，共 60 分，每题 20 分. 若四题全做，则仅考虑前三题的分数，第四题的分数不再重复计入）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个质量为 <span class="tex-math">\mu</span> 的粒子处在线性中心力场 <span class="tex-math">V(r)=Kr</span> 中，设其量子态由定态波函数 <span class="tex-math tex-display">\psi_E(\vec r)=\frac{u(r)}{r}\mathscr{Y}_{lm}(\theta,\phi)</span> 描写. ① 引入无量纲的径向坐标 <span class="tex-math">\rho=r/r_0</span>，<span class="tex-math">r_0:=\sqrt[3]{\dfrac{\hbar^2}{2\mu K}}</span>，请证明径向薛定谔方程可表为： <span class="tex-math tex-display">\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u(\rho)=\varepsilon u(\rho)</span> 并把无量纲能量本征值 <span class="tex-math">\varepsilon</span> 用 <span class="tex-math">E</span> 表出（5 分）. ② 请分析 <span class="tex-math">\rho\sim0</span> 情形下径向波函数 <span class="tex-math">u(\rho)</span> 的渐近行为（5 分）. ③ 请以 <span class="tex-math">\exp(-\alpha\rho)</span> 作为 <span class="tex-math">u(\rho)</span> 在 <span class="tex-math">\rho\to\infty</span> 情形下的压制因子构造合理的束缚态试探波函数（约定变分参数 <span class="tex-math">\alpha&gt;0</span>），使用变分法求 <span class="tex-math">\varepsilon</span> 的近似值（10 分）.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设一维无限深势阱的势能为 <span class="tex-math tex-display">V(x)=\begin{cases}0, &amp; 0\le x\le a\\ \infty, &amp; x&lt;0\ \text{or}\ x&gt;a\end{cases}</span> 处在该势阱中的粒子的能量本征值记作 <span class="tex-math">E_j</span>，相应的本征态记作 <span class="tex-math">|\varphi_j\rangle</span>，<span class="tex-math">j=1,\ 2,\ \cdots</span>. 势阱中存在匀强磁场 <span class="tex-math">\boldsymbol{B}=B\vec e_z</span>，式中 <span class="tex-math">\vec e_z</span> 表示 <span class="tex-math">z</span> 轴方向单位矢量. 设想有一个自旋为 <span class="tex-math">\dfrac12</span> 的电中性旋量粒子处在这样的环境中，其总磁矩可以表为 <span class="tex-math">\boldsymbol{\mu}=\gamma\boldsymbol{S}</span>，这里 <span class="tex-math">\gamma</span> 是常数，<span class="tex-math">\boldsymbol{S}</span> 为粒子的自旋角动量. 设 <span class="tex-math">t=0</span> 时刻粒子的初始量子态为： <span class="tex-math tex-display">|\psi(0)\rangle=\frac{1}{\sqrt2}\bigl[|\varphi_1\rangle\otimes|x+\rangle+|\varphi_2\rangle\otimes|x-\rangle\bigr]</span> 式中 <span class="tex-math">|x+\rangle</span> 与 <span class="tex-math">|x-\rangle</span> 分别是自旋角动量分量算符 <span class="tex-math">S_x</span> 属于本征值 <span class="tex-math">\dfrac\hbar2</span> 与 <span class="tex-math">-\dfrac\hbar2</span> 的本征态矢量. ① 请写出 <span class="tex-math">t\ (t&gt;0)</span> 时刻粒子的态矢量 <span class="tex-math">|\psi(t)\rangle</span>（10 分）. ② 若在 <span class="tex-math">t</span> 时刻测量粒子的自旋角动量 <span class="tex-math">S_x</span>，得到结果 <span class="tex-math">\dfrac\hbar2</span> 的概率是多少？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假设自由空间中有两个质量为 <span class="tex-math">m</span>、自旋为 <span class="tex-math">\dfrac12</span> 的全同粒子，它们之间的相互作用可由按如下自旋相关势描述 <span class="tex-math tex-display">V(r,\ \vec\sigma_1,\ \vec\sigma_2)=-kr^2\vec\sigma_1\cdot\vec\sigma_2</span> 其中 <span class="tex-math">r</span> 为两粒子之间的距离，<span class="tex-math">k&gt;0</span> 为常量，而 <span class="tex-math">\vec\sigma_1</span> 和 <span class="tex-math">\vec\sigma_2</span> 分别是描写两个粒子自旋角动量的泡利算符. ① 请写出该两粒子体系的一组力学量算符完备集（5 分）. ② 请给出该体系各束缚定态的能级和相应的简并度（10 分）. ③ 请写出该体系基态，并请注明相应的量子数（5 分）.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设质量为 <span class="tex-math">\mu</span>、能量为 <span class="tex-math">E</span> 的粒子在球方势阱的势场 <span class="tex-math tex-display">V(r)=\begin{cases}-V_0, &amp; 0\le r\le a\\ 0, &amp; a&lt;r&lt;\infty\end{cases}</span> 中发生了弹性碰撞. 请使用一级玻恩近似，① 计算微分散射截面并将其用球贝塞尔函数表出（10 分）. ② 计算总截面（10 分）.</p>
<p><strong>Hint：</strong>球贝塞尔函数的显示表达式为， <span class="tex-math tex-display">j_n(\xi)=(-1)^n\xi^n\left(\frac1\xi\frac{d}{d\xi}\right)^n\left(\frac{\sin\xi}{\xi}\right),\qquad n=0,\ 1,\ 2,\ 3,\ \cdots</span> 其中 <span class="tex-math">j_0(\xi)</span>，<span class="tex-math">j_1(\xi)</span> 满足的几个定积分公式是： <span class="tex-math tex-display">\begin{align*}
\int_0^\alpha\xi^2\left[j_0(\xi)\right]^2d\xi&amp;=\frac12\left[\alpha-\frac12\sin(2\alpha)\right],\\
\int_0^\alpha\frac1\xi\left[j_1(\xi)\right]^2d\xi&amp;=\frac{1}{8\alpha^4}\left[2\alpha^4-2\alpha^2+2\alpha\sin(2\alpha)+\cos(2\alpha)-1\right],\\
\int_0^\alpha\xi^2\left[j_1(\xi)\right]^2d\xi&amp;=\frac{1}{4\alpha}\left[\alpha\sin(2\alpha)+2\cos(2\alpha)+2\alpha^2-2\right].
\end{align*}</span></p>
</dd>
</dl>
</div>
