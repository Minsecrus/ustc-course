---
title: "2019 年秋季学期量子力学（A）期末试卷及参考解答"
---

# 2019 年秋季学期量子力学（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2019-fall-final) / [答案](/physics/quantum-mechanics/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（145 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2019-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某一维量子力学体系遵从的薛定谔方程在位置表象中可写为： <span class="tex-math tex-display">i\hbar\frac{\partial}{\partial t}\psi(x,t)=\left[-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x^2}+Kx\right]\psi(x,t)</span> 式中 <span class="tex-math">K</span> 为一非零常数，<span class="tex-math">-\infty&lt;x&lt;+\infty</span>. 倘若改取动量表象，请写出相应的薛定谔方程.</p>
<p><strong>【解答】</strong> 引入动量表象波函数 <span class="tex-math tex-display">\varphi(p,t)=\frac{1}{\sqrt{2\pi\hbar}}\int\psi(x,t)\exp(-ipx/\hbar)\,dx,</span> 薛定谔方程表为： <span class="tex-math tex-display">i\hbar\frac{\partial}{\partial t}\varphi(p,t)=\frac{p^2}{2\mu}\varphi(p,t)+i\hbar K\frac{\partial}{\partial p}\varphi(p,t).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设线性算符 <span class="tex-math">\hat a</span> 与其厄米共轭 <span class="tex-math">\hat a^\dagger</span> 满足代数关系 <span class="tex-math">\hat a\hat a^\dagger+\hat a^\dagger\hat a=1</span>，<span class="tex-math">(\hat a)^2=(\hat a^\dagger)^2=0</span>. 请问 <span class="tex-math">\hat a</span> 是否有资格作为某量子力学体系的力学量算符？</p>
<p><strong>【解答】</strong> 所给代数关系杜绝了 <span class="tex-math">\hat a=\hat a^\dagger</span> 的可能性，所以 <span class="tex-math">\hat a</span> 不是厄米算符、无资格作为量子力学体系的力学量算符.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑在中心力场 <span class="tex-math">V(r)</span> 中运动的、自旋为 <span class="tex-math">\dfrac12</span> 的微观粒子，<span class="tex-math">V(r)\neq\alpha/r</span>. 倘若在其 Hamilton 算符中计及自旋、轨道耦合项，请写出所有可能的守恒量算符？</p>
<p><strong>【解答】</strong> 守恒量有 <span class="tex-math">\hat H</span>，<span class="tex-math">\hat{\vec L}^2</span>，<span class="tex-math">\hat{\vec S}^2=\dfrac34\hbar^2</span>，<span class="tex-math">\hat{\vec J}^2</span> 和 <span class="tex-math">\hat{\vec J}=\hat{\vec L}+\hat{\vec S}</span>. 其中 <span class="tex-math">\hat{\vec S}^2</span> 平庸，可以不计入.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>某量子力学体系的哈密顿算符的本征值方程是： <span class="tex-math tex-display">\hat H|n\rangle=-\frac1n E_0|n\rangle,\qquad n=1,\ 2,\ 3,\ \cdots</span> 式中 <span class="tex-math">E_0</span> 为一具有能量量纲的正常数. 现设 <span class="tex-math">t=0</span> 时刻体系处在叠加态： <span class="tex-math tex-display">|\psi(0)\rangle=\frac{1}{2\sqrt2}|1\rangle+\frac12|2\rangle-\frac{5}{2\sqrt{10}}|3\rangle</span> 若在此态下测量体系的能量，请问其期望值是多少？</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\langle E\rangle=-\frac{11}{24}E_0</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>假设二电子构成的全同费米子体系处于自旋单态： <span class="tex-math tex-display">|\Psi\rangle=\frac{1}{\sqrt2}\bigl(|\uparrow,\downarrow\rangle-|\downarrow,\uparrow\rangle\bigr)</span> 在此态下若测得一电子自旋角动量 <span class="tex-math">s_{1z}</span> 的取值为 <span class="tex-math">\hbar/2</span>，请问另一电子自旋角动量 <span class="tex-math">s_{2z}</span> 可能的测量值有哪些？</p>
<p><strong>【解答】</strong> <span class="tex-math">s_{2z}</span> 的测量值只能是 <span class="tex-math">s_{2z}=-\dfrac{\hbar}{2}</span>.</p>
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
<p><strong>【解答】</strong> D</p>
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
<p><strong>【解答】</strong> C</p>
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
<p><strong>【解答】</strong> A</p>
<p>解释（对考生无此要求）：第二次测量前体系所处的初态为： <span class="tex-math tex-display">|\psi_0\rangle=\begin{bmatrix}\cos(\pi/8)\\ \sin(\pi/8)\end{bmatrix}</span> 而 <span class="tex-math">\hat S_y</span> 属于本征值 <span class="tex-math">\hbar/2</span> 的本征态矢量为 <span class="tex-math">\left|S_y,\dfrac\hbar2\right\rangle=\dfrac{1}{\sqrt2}\begin{pmatrix}1\\ i\end{pmatrix}</span>. 所以，在 <span class="tex-math">|\psi_0\rangle</span> 态下测量 <span class="tex-math">S_y</span> 得到测量值 <span class="tex-math">\hbar/2</span> 的概率为： <span class="tex-math tex-display">P=\left|\left\langle S_y,\frac\hbar2\middle|\psi_0\right\rangle\right|^2=\frac12\left|\left(\cos\frac\pi8-i\sin\frac\pi8\right)\right|^2=\frac12\left|\exp(-i\pi/8)\right|^2=\frac12</span></p>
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
<p><strong>【解答】</strong> C</p>
</dd>
</dl>
</div>

## 三、计算题（四道题目中任选三题，共 60 分，每题 20 分. 若四题全做，则仅考虑前三题的分数，第四题的分数不再重复计入）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个质量为 <span class="tex-math">\mu</span> 的粒子处在线性中心力场 <span class="tex-math">V(r)=Kr</span> 中，设其量子态由定态波函数 <span class="tex-math tex-display">\psi_E(\vec r)=\frac{u(r)}{r}\mathscr{Y}_{lm}(\theta,\phi)</span> 描写. ① 引入无量纲的径向坐标 <span class="tex-math">\rho=r/r_0</span>，<span class="tex-math">r_0:=\sqrt[3]{\dfrac{\hbar^2}{2\mu K}}</span>，请证明径向薛定谔方程可表为： <span class="tex-math tex-display">\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u(\rho)=\varepsilon u(\rho)</span> 并把无量纲能量本征值 <span class="tex-math">\varepsilon</span> 用 <span class="tex-math">E</span> 表出（5 分）. ② 请分析 <span class="tex-math">\rho\sim0</span> 情形下径向波函数 <span class="tex-math">u(\rho)</span> 的渐近行为（5 分）. ③ 请以 <span class="tex-math">\exp(-\alpha\rho)</span> 作为 <span class="tex-math">u(\rho)</span> 在 <span class="tex-math">\rho\to\infty</span> 情形下的压制因子构造合理的束缚态试探波函数（约定变分参数 <span class="tex-math">\alpha&gt;0</span>），使用变分法求 <span class="tex-math">\varepsilon</span> 的近似值（10 分）.</p>
<p><strong>【解答】</strong> ① <span class="tex-math">\psi_E(\vec r)</span> 满足的定态薛定谔方程为： <span class="tex-math tex-display">\begin{equation*}
\left[-\frac{\hbar^2}{2\mu}\nabla^2+Kr\right]\psi_E=E\psi_E \tag{1}
\end{equation*}</span> 在球坐标系中，倘若设 <span class="tex-math">\psi_E=R(r)\mathscr{Y}_{lm}(\theta,\phi)</span>，则因 <span class="tex-math tex-display">\nabla^2=\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right)-\frac{\hat L^2}{\hbar^2r^2}</span> 式中 <span class="tex-math">\hat L^2</span> 为轨道角动量平方算符，<span class="tex-math">\hat L^2\mathscr{Y}_{lm}=\hbar^2l(l+1)\mathscr{Y}_{lm}</span>，我们看到径向波函数 <span class="tex-math">R(r)</span> 满足的方程是： <span class="tex-math tex-display">\begin{equation*}
\left[-\frac{\hbar^2}{2\mu}\frac{d}{dr}\left(r^2\frac{d}{dr}\right)+\frac{\hbar^2l(l+1)}{2\mu r^2}+Kr\right]R=ER \tag{2}
\end{equation*}</span> 再令 <span class="tex-math">R(r)=u(r)/r</span>，(2) 式可改写为： <span class="tex-math tex-display">\begin{equation*}
\left[-\frac{\hbar^2}{2\mu K}\frac{d^2}{dr^2}+\frac{\hbar^2l(l+1)}{2\mu Kr^2}+r\right]u=\frac EKu \tag{3}
\end{equation*}</span> 现设 <span class="tex-math">r=\sqrt[3]{\dfrac{\hbar^2}{2\mu K}}\,\rho</span>，可把 (3) 式写为： <span class="tex-math tex-display">\sqrt[3]{\frac{\hbar^2}{2\mu K}}\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u=\frac EKu</span> 亦即： <span class="tex-math tex-display">\begin{equation*}
\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u=\varepsilon u \tag{4}
\end{equation*}</span> 这里，<span class="tex-math">\varepsilon=\sqrt[3]{\dfrac{2\mu}{K^2\hbar^2}}\,E</span>.</p>
<p>② 若 <span class="tex-math">\rho\to0</span>，方程 (4) 可近似表为： <span class="tex-math tex-display">\begin{equation*}
-\frac{d^2u}{d\rho^2}+\frac{l(l+1)}{\rho^2}u\approx0 \tag{5}
\end{equation*}</span> 试取方程 (5) 的特征解 <span class="tex-math">u\sim\rho^s</span>，可知 <span class="tex-math">s(s-1)-l(l+1)=0</span>. 所以，<span class="tex-math">s=l+1</span> 或者 <span class="tex-math">s=-l</span>. 但 <span class="tex-math">u\sim\rho^{-l}</span> 不满足径向波函数在 <span class="tex-math">\rho\sim0</span> 处的自然边界条件，舍去. 因此，<span class="tex-math">u(\rho)</span> 在 <span class="tex-math">\rho\approx0</span> 处的渐近行为是： <span class="tex-math tex-display">\begin{equation*}
u(\rho)\sim\rho^{l+1},\qquad l=0,\ 1,\ 2,\ \cdots \tag{6}
\end{equation*}</span></p>
<p>③ 结合 (6) 式与题设的压制因子，我们取变分法需要的试探波函数为： <span class="tex-math tex-display">\begin{equation*}
u(\alpha,\rho)=A(\alpha)\rho^{l+1}\exp(-\alpha\rho),\qquad\alpha&gt;0 \tag{7}
\end{equation*}</span> 这里 <span class="tex-math">A(\alpha)</span> 是归一化常数， <span class="tex-math tex-display">1=\int_0^\infty u^2d\rho=A^2\int_0^\infty\rho^{2l+2}\exp(-2\alpha\rho)=A^2(2\alpha)^{-2l-3}\Gamma(2l+3)=A^2\frac{(2l+2)!}{(2\alpha)^{2l+3}}</span> 所以， <span class="tex-math tex-display">A(\alpha)=\sqrt{\frac{(2\alpha)^{2l+3}}{(2l+2)!}}</span> 归一化的试探波函数写为： <span class="tex-math tex-display">\begin{equation*}
u(\alpha,\rho)=\sqrt{\frac{(2\alpha)^{2l+3}}{(2l+2)!}}\,\rho^{l+1}\exp(-\alpha\rho) \tag{8}
\end{equation*}</span> 现在计算有效哈密顿算符 <span class="tex-math">\hat H_{\mathrm{eff}}=-\dfrac{d^2}{d\rho^2}+\dfrac{l(l+1)}{\rho^2}+\rho</span> 在 <span class="tex-math">u(\alpha,\rho)</span> 下的平均值. 注意到： <span class="tex-math tex-display">\begin{align*}
\hat H_{\mathrm{eff}}u(\alpha,\rho)&amp;=\sqrt{\frac{(2\alpha)^{2l+3}}{(2l+2)!}}\left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]\left[\rho^{l+1}\exp(-\alpha\rho)\right]\\
&amp;=\sqrt{\frac{(2\alpha)^{2l+3}}{(2l+2)!}}\left[\rho^{l+2}-\alpha^2\rho^{l+1}+2\alpha(l+1)\rho^l\right]\exp(-\alpha\rho)
\end{align*}</span> 所以， <span class="tex-math tex-display">\begin{align*}
\langle H_{\mathrm{eff}}\rangle_\alpha&amp;=\int_0^\infty u^*(\alpha,\rho)\hat H_{\mathrm{eff}}u(\alpha,\rho)\,d\rho\\
&amp;=\frac{(2\alpha)^{2l+3}}{(2l+2)!}\int_0^\infty\rho^{l+1}\left[\rho^{l+2}-\alpha^2\rho^{l+1}+2\alpha(l+1)\rho^l\right]\exp(-2\alpha\rho)\,d\rho\\
&amp;=\frac{1}{(2l+2)!}\left[\frac{1}{2\alpha}\Gamma(2l+4)-\alpha^2\Gamma(2l+3)+4\alpha^2(l+1)\Gamma(2l+2)\right]\\
&amp;=\frac{1}{2\alpha}\left[2\alpha^3+2l+3\right]
\end{align*}</span> 令 <span class="tex-math">\dfrac{\partial}{\partial\alpha}\langle H_{\mathrm{eff}}\rangle_\alpha=0</span>，知变分参数 <span class="tex-math">\alpha</span> 的最佳取值为：<span class="tex-math">\alpha=\sqrt[3]{\dfrac{2l+3}{4}}</span>. 所以，无量纲能级 <span class="tex-math">\varepsilon</span> 的近似值是： <span class="tex-math tex-display">\begin{equation*}
\varepsilon\approx\langle H_{\mathrm{eff}}\rangle_\alpha\Big|_{\alpha=\sqrt[3]{\frac{2l+3}{4}}}=3\sqrt[3]{\frac{(2l+3)^2}{16}} \tag{9}
\end{equation*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设一维无限深势阱的势能为 <span class="tex-math tex-display">V(x)=\begin{cases}0, &amp; 0\le x\le a\\ \infty, &amp; x&lt;0\ \text{or}\ x&gt;a\end{cases}</span> 处在该势阱中的粒子的能量本征值记作 <span class="tex-math">E_j</span>，相应的本征态记作 <span class="tex-math">|\varphi_j\rangle</span>，<span class="tex-math">j=1,\ 2,\ \cdots</span>. 势阱中存在匀强磁场 <span class="tex-math">\boldsymbol{B}=B\vec e_z</span>，式中 <span class="tex-math">\vec e_z</span> 表示 <span class="tex-math">z</span> 轴方向单位矢量. 设想有一个自旋为 <span class="tex-math">\dfrac12</span> 的电中性旋量粒子处在这样的环境中，其总磁矩可以表为 <span class="tex-math">\boldsymbol{\mu}=\gamma\boldsymbol{S}</span>，这里 <span class="tex-math">\gamma</span> 是常数，<span class="tex-math">\boldsymbol{S}</span> 为粒子的自旋角动量. 设 <span class="tex-math">t=0</span> 时刻粒子的初始量子态为： <span class="tex-math tex-display">|\psi(0)\rangle=\frac{1}{\sqrt2}\bigl[|\varphi_1\rangle\otimes|x+\rangle+|\varphi_2\rangle\otimes|x-\rangle\bigr]</span> 式中 <span class="tex-math">|x+\rangle</span> 与 <span class="tex-math">|x-\rangle</span> 分别是自旋角动量分量算符 <span class="tex-math">S_x</span> 属于本征值 <span class="tex-math">\dfrac\hbar2</span> 与 <span class="tex-math">-\dfrac\hbar2</span> 的本征态矢量. ① 请写出 <span class="tex-math">t\ (t&gt;0)</span> 时刻粒子的态矢量 <span class="tex-math">|\psi(t)\rangle</span>（10 分）. ② 若在 <span class="tex-math">t</span> 时刻测量粒子的自旋角动量 <span class="tex-math">S_x</span>，得到结果 <span class="tex-math">\dfrac\hbar2</span> 的概率是多少？</p>
<p><strong>【解答】</strong> 粒子自旋部分的 Hamilton 算符为： <span class="tex-math tex-display">H_{\mathrm{spin}}=-\boldsymbol{\mu}\cdot\boldsymbol{B}=-\frac12\hbar\omega\sigma_z</span> 其中 <span class="tex-math">\omega=\gamma B</span>，<span class="tex-math">\sigma_z</span> 为 Pauli 矩阵. <span class="tex-math">H_{\mathrm{spin}}</span> 的本征值为 <span class="tex-math">\mp\dfrac12\hbar\omega</span>，相应的本征态为 <span class="tex-math">|z\pm\rangle</span>： <span class="tex-math tex-display">|z+\rangle=\begin{pmatrix}1\\0\end{pmatrix},\qquad|z-\rangle=\begin{pmatrix}0\\1\end{pmatrix}</span> ① 因为， <span class="tex-math tex-display">\begin{align*}
|x+\rangle&amp;=\frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}=\frac{1}{\sqrt2}\bigl[|z+\rangle+|z-\rangle\bigr],\\
|x-\rangle&amp;=\frac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}=\frac{1}{\sqrt2}\bigl[|z+\rangle-|z-\rangle\bigr]
\end{align*}</span> 我们可以把初始时刻电子的量子态等价地表示为： <span class="tex-math tex-display">|\psi(0)\rangle=\frac12\bigl[|\varphi_1\rangle+|\varphi_2\rangle\bigr]\otimes|z+\rangle+\frac12\bigl[|\varphi_1\rangle-|\varphi_2\rangle\bigr]\otimes|z-\rangle</span> 倘若体系自然演化到 <span class="tex-math">t</span> 时刻，其量子态态矢量应为： <span class="tex-math tex-display">\begin{align*}
|\psi(t)\rangle&amp;=\frac12\left[|\varphi_1\rangle e^{-iE_1t/\hbar}+|\varphi_2\rangle e^{-iE_2t/\hbar}\right]\otimes|z+\rangle e^{i\omega t/2}\\
&amp;\qquad+\frac12\left[|\varphi_1\rangle e^{-iE_1t/\hbar}-|\varphi_2\rangle e^{-iE_2t/\hbar}\right]\otimes|z-\rangle e^{-i\omega t/2}\\
&amp;=\frac12|\varphi_1\rangle e^{-iE_1t/\hbar}\otimes\left[|z+\rangle e^{i\omega t/2}+|z-\rangle e^{-i\omega t/2}\right]\\
&amp;\qquad+\frac12|\varphi_2\rangle e^{-iE_2t/\hbar}\otimes\left[|z+\rangle e^{i\omega t/2}-|z-\rangle e^{-i\omega t/2}\right]
\end{align*}</span> ② 注意到： <span class="tex-math tex-display">|z+\rangle=\frac{1}{\sqrt2}\bigl[|x+\rangle+|x-\rangle\bigr],\qquad|z-\rangle=\frac{1}{\sqrt2}\bigl[|x+\rangle-|x-\rangle\bigr]</span> 我们还可以把 <span class="tex-math">|\psi(t)\rangle</span> 写为： <span class="tex-math tex-display">\begin{align*}
|\psi(t)\rangle&amp;=\frac{1}{\sqrt2}|\varphi_1\rangle e^{-iE_1t/\hbar}\otimes\bigl[|x+\rangle\cos(\omega t/2)+i|x-\rangle\sin(\omega t/2)\bigr]\\
&amp;\qquad+\frac{1}{\sqrt2}|\varphi_2\rangle e^{-iE_2t/\hbar}\otimes\bigl[i|x+\rangle\sin(\omega t/2)+|x-\rangle\cos(\omega t/2)\bigr]
\end{align*}</span> 因此， <span class="tex-math tex-display">\langle x+|\psi(t)\rangle=\frac{1}{\sqrt2}|\varphi_1\rangle e^{-iE_1t/\hbar}\cos(\omega t/2)+\frac{i}{\sqrt2}|\varphi_2\rangle e^{-iE_2t/\hbar}\sin(\omega t/2)</span> 其模方就是所要求计算的概率： <span class="tex-math tex-display">P=\left|\langle x+|\psi(t)\rangle\right|^2=\frac12\left[\sin^2(\omega t/2)+\cos^2(\omega t/2)\right]=\frac12</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假设自由空间中有两个质量为 <span class="tex-math">m</span>、自旋为 <span class="tex-math">\dfrac12</span> 的全同粒子，它们之间的相互作用可由按如下自旋相关势描述 <span class="tex-math tex-display">V(r,\ \vec\sigma_1,\ \vec\sigma_2)=-kr^2\vec\sigma_1\cdot\vec\sigma_2</span> 其中 <span class="tex-math">r</span> 为两粒子之间的距离，<span class="tex-math">k&gt;0</span> 为常量，而 <span class="tex-math">\vec\sigma_1</span> 和 <span class="tex-math">\vec\sigma_2</span> 分别是描写两个粒子自旋角动量的泡利算符. ① 请写出该两粒子体系的一组力学量算符完备集（5 分）. ② 请给出该体系各束缚定态的能级和相应的简并度（10 分）. ③ 请写出该体系基态，并请注明相应的量子数（5 分）.</p>
<p><strong>【解答】</strong> ① CSCO 可以选为 <span class="tex-math">(H,\vec L^2,L_z,\vec S^2,S_z)</span>，依次分别为两体质心系中的 Hamilton 量、轨道角动量平方和其第三分量、总自旋平方和其第三分量，其中 Hamilton 量， <span class="tex-math tex-display">H=T+V=\frac{\vec p^{\,2}}{2\mu}-kr^2\vec\sigma_1\cdot\vec\sigma_2</span> 而折合质量为 <span class="tex-math">\mu=m/2</span>.</p>
<p>② 在 <span class="tex-math">(H,\vec L^2,L_z,\vec S^2,S_z)</span> 的共同本征态下，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 具有确定的值. 势能函数中的因子 <span class="tex-math">r^2</span> 在 <span class="tex-math">r\to\infty</span> 时趋于无穷大，欲存在束缚定态，势场必定等效于三维各向同性简谐振子的无限深球对称势阱，这要求 <span class="tex-math">k\vec\sigma_1\cdot\vec\sigma_2&lt;0</span>. 由于 <span class="tex-math tex-display">\vec\sigma_1\cdot\vec\sigma_2=\frac12\left[(\vec\sigma_1+\vec\sigma_2)^2-\vec\sigma_1^{\,2}-\vec\sigma_2^{\,2}\right]=\frac12(\vec\sigma_1+\vec\sigma_2)^2-3</span> 对自旋三重态，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2=1&gt;0</span>. 对自旋单态，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2=-3&lt;0</span>. 只有当两粒子体系处于自旋单态才可能形成束缚定态，此时 Hamilton 算符可等效地表为： <span class="tex-math tex-display">H=\frac{\vec p^{\,2}}{2\mu}+3kr^2=\frac{\vec p^{\,2}}{2\mu}+\frac12\mu\omega^2r^2</span> 式中 <span class="tex-math">\omega=\sqrt{\dfrac{6k}{\mu}}</span>. 与三维各向同性谐振子结果比较，得体系能级为： <span class="tex-math tex-display">E_N=\left(N+\frac32\right)\hbar\omega,\qquad(N=0,\ 1,\ 2,\ \cdots)</span> 其中 <span class="tex-math">N=2n_r+l</span>，这里 <span class="tex-math">l</span> 为角量子数，<span class="tex-math">n_r</span> 为径向波函数节点数. 主量子数为 <span class="tex-math">N</span> 的能级，其简并度取决于轨道角动量平方和其第三分量的可能取值. 考虑到束缚态自旋只能是单态且全同 Fermi 子体系的完整波函数必须具有交换反对称性，体系的轨道波函数应具有交换对称性，即角量子数 <span class="tex-math">l</span> 只能取偶数. 从而 <span class="tex-math">N</span> 也只能取偶数. 这样该能级简并度为： <span class="tex-math tex-display">f_N=\sum_{l=0,\,2,\,4,\,\cdots\cdots}^{N}(2l+1)=\frac12(N+1)(N+2)</span></p>
<p>③ 体系基态相应于 <span class="tex-math">n_r=l=0</span>，其完整波函数具有形式： <span class="tex-math tex-display">\psi_G(\vec r,\ \sigma_{1z},\ \sigma_{2z})\sim\exp\left(-\frac12\alpha^2r^2\right)\chi_{00}</span> 式中 <span class="tex-math">\alpha=\sqrt{\dfrac{\mu\omega}{\hbar}}=\sqrt{\dfrac{\sqrt{6k\mu}}{\hbar}}</span>，而 <span class="tex-math">\chi_{00}</span> 为自旋单态波函数.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设质量为 <span class="tex-math">\mu</span>、能量为 <span class="tex-math">E</span> 的粒子在球方势阱的势场 <span class="tex-math tex-display">V(r)=\begin{cases}-V_0, &amp; 0\le r\le a\\ 0, &amp; a&lt;r&lt;\infty\end{cases}</span> 中发生了弹性碰撞. 请使用一级玻恩近似，① 计算微分散射截面并将其用球贝塞尔函数表出（10 分）. ② 计算总截面（10 分）.</p>
<p><strong>Hint：</strong>球贝塞尔函数的显示表达式为， <span class="tex-math tex-display">j_n(\xi)=(-1)^n\xi^n\left(\frac1\xi\frac{d}{d\xi}\right)^n\left(\frac{\sin\xi}{\xi}\right),\qquad n=0,\ 1,\ 2,\ 3,\ \cdots</span> 其中 <span class="tex-math">j_0(\xi)</span>，<span class="tex-math">j_1(\xi)</span> 满足的几个定积分公式是： <span class="tex-math tex-display">\begin{align*}
\int_0^\alpha\xi^2\left[j_0(\xi)\right]^2d\xi&amp;=\frac12\left[\alpha-\frac12\sin(2\alpha)\right],\\
\int_0^\alpha\frac1\xi\left[j_1(\xi)\right]^2d\xi&amp;=\frac{1}{8\alpha^4}\left[2\alpha^4-2\alpha^2+2\alpha\sin(2\alpha)+\cos(2\alpha)-1\right],\\
\int_0^\alpha\xi^2\left[j_1(\xi)\right]^2d\xi&amp;=\frac{1}{4\alpha}\left[\alpha\sin(2\alpha)+2\cos(2\alpha)+2\alpha^2-2\right].
\end{align*}</span></p>
<p><strong>【解答】</strong> 精确到玻恩一级近似，散射振幅为： <span class="tex-math tex-display">f_B(\theta)=-\frac{2\mu}{\hbar^2q}\int_0^\infty rV(r)\sin(qr)\,dr=\frac{2\mu V_0}{\hbar^2q}\int_0^a r\sin(qr)\,dr</span> 式中 <span class="tex-math">\theta</span> 是散射角，<span class="tex-math">q=2k\sin\dfrac\theta2</span>，<span class="tex-math">k=\sqrt{2\mu E}/\hbar</span>. 上述积分可简化为： <span class="tex-math tex-display">f_B(\theta)=\frac{2\mu V_0}{\hbar^2q^3}\int_0^{qa}x\sin(x)\,dx=\frac{2\mu V_0}{\hbar^2q^3}\left[\sin(qa)-(qa)\cos(qa)\right]=\frac{2\mu V_0a^2}{\hbar^2q}j_1(qa)</span> 微分散射截面求得为： <span class="tex-math tex-display">\sigma(\theta)=|f_B(\theta)|^2=\left(\frac{2\mu V_0a^2}{\hbar^2q}\right)^2\left[j_1(qa)\right]^2</span> 总散射截面是： <span class="tex-math tex-display">\begin{align*}
\sigma_T&amp;=2\pi\int_0^\pi\sigma(\theta)\sin\theta\,d\theta=8\pi\int_0^\pi\sigma(\theta)\sin\frac\theta2\,d\left(\sin\frac\theta2\right)=\frac{2\pi}{k^2}\int_0^{2k}\sigma(\theta)q\,dq\\
&amp;=\frac{2\pi}{k^2}\left(\frac{2\mu V_0a^2}{\hbar^2}\right)^2\int_0^{2k}\frac1q\left[j_1(qa)\right]^2dq=\frac{\pi}{\mu E}\left(\frac{2\mu V_0a^2}{\hbar}\right)^2\int_0^{2ka}\frac1\xi\left[j_1(\xi)\right]^2d\xi\\
&amp;=\frac{\pi}{8\mu E}\left(\frac{2\mu V_0a^2}{\hbar}\right)^2\frac{1}{(2ka)^4}\left[2(2ka)^4-2(2ka)^2+4ka\sin(4ka)+\cos(4ka)-1\right]
\end{align*}</span></p>
</dd>
</dl>
</div>
