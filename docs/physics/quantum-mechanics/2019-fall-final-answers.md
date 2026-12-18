---
title: "2019 年秋季学期量子力学（A）期末试卷参考解答"
---

# 2019 年秋季学期量子力学（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2019-fall-final) / **答案** / [试题+答案](/physics/quantum-mechanics/2019-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2019-fall-final-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2019-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2019-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>引入动量表象波函数 <span class="tex-math tex-display">\varphi(p,t)=\frac{1}{\sqrt{2\pi\hbar}}\int\psi(x,t)\exp(-ipx/\hbar)\,dx,</span> 薛定谔方程表为： <span class="tex-math tex-display">i\hbar\frac{\partial}{\partial t}\varphi(p,t)=\frac{p^2}{2\mu}\varphi(p,t)+i\hbar K\frac{\partial}{\partial p}\varphi(p,t).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>所给代数关系杜绝了 <span class="tex-math">\hat a=\hat a^\dagger</span> 的可能性，所以 <span class="tex-math">\hat a</span> 不是厄米算符、无资格作为量子力学体系的力学量算符.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>守恒量有 <span class="tex-math">\hat H</span>，<span class="tex-math">\hat{\vec L}^2</span>，<span class="tex-math">\hat{\vec S}^2=\dfrac34\hbar^2</span>，<span class="tex-math">\hat{\vec J}^2</span> 和 <span class="tex-math">\hat{\vec J}=\hat{\vec L}+\hat{\vec S}</span>. 其中 <span class="tex-math">\hat{\vec S}^2</span> 平庸，可以不计入.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\langle E\rangle=-\frac{11}{24}E_0</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">s_{2z}</span> 的测量值只能是 <span class="tex-math">s_{2z}=-\dfrac{\hbar}{2}</span>.</p>
</dd>
</dl>
</div>

## 二、单项选择题（20 分，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>A</p>
<p>解释（对考生无此要求）：第二次测量前体系所处的初态为： <span class="tex-math tex-display">|\psi_0\rangle=\begin{bmatrix}\cos(\pi/8)\\ \sin(\pi/8)\end{bmatrix}</span> 而 <span class="tex-math">\hat S_y</span> 属于本征值 <span class="tex-math">\hbar/2</span> 的本征态矢量为 <span class="tex-math">\left|S_y,\dfrac\hbar2\right\rangle=\dfrac{1}{\sqrt2}\begin{pmatrix}1\\ i\end{pmatrix}</span>. 所以，在 <span class="tex-math">|\psi_0\rangle</span> 态下测量 <span class="tex-math">S_y</span> 得到测量值 <span class="tex-math">\hbar/2</span> 的概率为： <span class="tex-math tex-display">P=\left|\left\langle S_y,\frac\hbar2\middle|\psi_0\right\rangle\right|^2=\frac12\left|\left(\cos\frac\pi8-i\sin\frac\pi8\right)\right|^2=\frac12\left|\exp(-i\pi/8)\right|^2=\frac12</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 三、计算题（四道题目中任选三题，共 60 分，每题 20 分. 若四题全做，则仅考虑前三题的分数，第四题的分数不再重复计入）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>① <span class="tex-math">\psi_E(\vec r)</span> 满足的定态薛定谔方程为： <span class="tex-math tex-display">\begin{equation*}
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
<p>粒子自旋部分的 Hamilton 算符为： <span class="tex-math tex-display">H_{\mathrm{spin}}=-\boldsymbol{\mu}\cdot\boldsymbol{B}=-\frac12\hbar\omega\sigma_z</span> 其中 <span class="tex-math">\omega=\gamma B</span>，<span class="tex-math">\sigma_z</span> 为 Pauli 矩阵. <span class="tex-math">H_{\mathrm{spin}}</span> 的本征值为 <span class="tex-math">\mp\dfrac12\hbar\omega</span>，相应的本征态为 <span class="tex-math">|z\pm\rangle</span>： <span class="tex-math tex-display">|z+\rangle=\begin{pmatrix}1\\0\end{pmatrix},\qquad|z-\rangle=\begin{pmatrix}0\\1\end{pmatrix}</span> ① 因为， <span class="tex-math tex-display">\begin{align*}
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
<p>① CSCO 可以选为 <span class="tex-math">(H,\vec L^2,L_z,\vec S^2,S_z)</span>，依次分别为两体质心系中的 Hamilton 量、轨道角动量平方和其第三分量、总自旋平方和其第三分量，其中 Hamilton 量， <span class="tex-math tex-display">H=T+V=\frac{\vec p^{\,2}}{2\mu}-kr^2\vec\sigma_1\cdot\vec\sigma_2</span> 而折合质量为 <span class="tex-math">\mu=m/2</span>.</p>
<p>② 在 <span class="tex-math">(H,\vec L^2,L_z,\vec S^2,S_z)</span> 的共同本征态下，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2</span> 具有确定的值. 势能函数中的因子 <span class="tex-math">r^2</span> 在 <span class="tex-math">r\to\infty</span> 时趋于无穷大，欲存在束缚定态，势场必定等效于三维各向同性简谐振子的无限深球对称势阱，这要求 <span class="tex-math">k\vec\sigma_1\cdot\vec\sigma_2&lt;0</span>. 由于 <span class="tex-math tex-display">\vec\sigma_1\cdot\vec\sigma_2=\frac12\left[(\vec\sigma_1+\vec\sigma_2)^2-\vec\sigma_1^{\,2}-\vec\sigma_2^{\,2}\right]=\frac12(\vec\sigma_1+\vec\sigma_2)^2-3</span> 对自旋三重态，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2=1&gt;0</span>. 对自旋单态，<span class="tex-math">\vec\sigma_1\cdot\vec\sigma_2=-3&lt;0</span>. 只有当两粒子体系处于自旋单态才可能形成束缚定态，此时 Hamilton 算符可等效地表为： <span class="tex-math tex-display">H=\frac{\vec p^{\,2}}{2\mu}+3kr^2=\frac{\vec p^{\,2}}{2\mu}+\frac12\mu\omega^2r^2</span> 式中 <span class="tex-math">\omega=\sqrt{\dfrac{6k}{\mu}}</span>. 与三维各向同性谐振子结果比较，得体系能级为： <span class="tex-math tex-display">E_N=\left(N+\frac32\right)\hbar\omega,\qquad(N=0,\ 1,\ 2,\ \cdots)</span> 其中 <span class="tex-math">N=2n_r+l</span>，这里 <span class="tex-math">l</span> 为角量子数，<span class="tex-math">n_r</span> 为径向波函数节点数. 主量子数为 <span class="tex-math">N</span> 的能级，其简并度取决于轨道角动量平方和其第三分量的可能取值. 考虑到束缚态自旋只能是单态且全同 Fermi 子体系的完整波函数必须具有交换反对称性，体系的轨道波函数应具有交换对称性，即角量子数 <span class="tex-math">l</span> 只能取偶数. 从而 <span class="tex-math">N</span> 也只能取偶数. 这样该能级简并度为： <span class="tex-math tex-display">f_N=\sum_{l=0,\,2,\,4,\,\cdots\cdots}^{N}(2l+1)=\frac12(N+1)(N+2)</span></p>
<p>③ 体系基态相应于 <span class="tex-math">n_r=l=0</span>，其完整波函数具有形式： <span class="tex-math tex-display">\psi_G(\vec r,\ \sigma_{1z},\ \sigma_{2z})\sim\exp\left(-\frac12\alpha^2r^2\right)\chi_{00}</span> 式中 <span class="tex-math">\alpha=\sqrt{\dfrac{\mu\omega}{\hbar}}=\sqrt{\dfrac{\sqrt{6k\mu}}{\hbar}}</span>，而 <span class="tex-math">\chi_{00}</span> 为自旋单态波函数.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>精确到玻恩一级近似，散射振幅为： <span class="tex-math tex-display">f_B(\theta)=-\frac{2\mu}{\hbar^2q}\int_0^\infty rV(r)\sin(qr)\,dr=\frac{2\mu V_0}{\hbar^2q}\int_0^a r\sin(qr)\,dr</span> 式中 <span class="tex-math">\theta</span> 是散射角，<span class="tex-math">q=2k\sin\dfrac\theta2</span>，<span class="tex-math">k=\sqrt{2\mu E}/\hbar</span>. 上述积分可简化为： <span class="tex-math tex-display">f_B(\theta)=\frac{2\mu V_0}{\hbar^2q^3}\int_0^{qa}x\sin(x)\,dx=\frac{2\mu V_0}{\hbar^2q^3}\left[\sin(qa)-(qa)\cos(qa)\right]=\frac{2\mu V_0a^2}{\hbar^2q}j_1(qa)</span> 微分散射截面求得为： <span class="tex-math tex-display">\sigma(\theta)=|f_B(\theta)|^2=\left(\frac{2\mu V_0a^2}{\hbar^2q}\right)^2\left[j_1(qa)\right]^2</span> 总散射截面是： <span class="tex-math tex-display">\begin{align*}
\sigma_T&amp;=2\pi\int_0^\pi\sigma(\theta)\sin\theta\,d\theta=8\pi\int_0^\pi\sigma(\theta)\sin\frac\theta2\,d\left(\sin\frac\theta2\right)=\frac{2\pi}{k^2}\int_0^{2k}\sigma(\theta)q\,dq\\
&amp;=\frac{2\pi}{k^2}\left(\frac{2\mu V_0a^2}{\hbar^2}\right)^2\int_0^{2k}\frac1q\left[j_1(qa)\right]^2dq=\frac{\pi}{\mu E}\left(\frac{2\mu V_0a^2}{\hbar}\right)^2\int_0^{2ka}\frac1\xi\left[j_1(\xi)\right]^2d\xi\\
&amp;=\frac{\pi}{8\mu E}\left(\frac{2\mu V_0a^2}{\hbar}\right)^2\frac{1}{(2ka)^4}\left[2(2ka)^4-2(2ka)^2+4ka\sin(4ka)+\cos(4ka)-1\right]
\end{align*}</span></p>
</dd>
</dl>
</div>
