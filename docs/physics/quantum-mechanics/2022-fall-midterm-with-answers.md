---
title: "2022 年秋季学期量子力学（A）期中试卷（杨焕雄班）及参考解答"
---

# 2022 年秋季学期量子力学（A）期中试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2022-fall-midterm) / [答案](/physics/quantum-mechanics/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-3.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>说明与提示：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>共 4 题，每题 25 分，总分 100.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Levi-Civita 全反对称张量满足的恒等式是：<span class="tex-math">\epsilon_{ijk}\epsilon_{imn}=\delta_{jm}\delta_{kn}-\delta_{jn}\delta_{km}</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>海维赛德阶梯函数 <span class="tex-math">\theta(s)</span> 的定义是： <span class="tex-math tex-display">\theta(s)=\begin{cases}1, &amp; s&gt;0\\ 0, &amp; s&lt;0\end{cases}</span> 它具有重要性质：<span class="tex-math">\dfrac{d\theta(s)}{ds}=\delta(s)</span>.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某一维量子力学粒子在 <span class="tex-math">t=0</span> 时刻的状态由波函数 <span class="tex-math tex-display">\Psi(x,\,0)=Ax^2(a-x)^2\theta(x)\theta(a-x)</span> 此处 <span class="tex-math">\theta(s)</span> 为海维赛德阶梯函数.</p>
<p>①（5 分）计算归一化常数 <span class="tex-math">A</span>.</p>
<p>②（10 分）分别求出此量子态下粒子位置坐标与动量的平均值.</p>
<p>③（10 分）计算位置坐标与动量的不确定度，检验海森堡测不准关系.</p>
<p><strong>【解答】</strong> ① 波函数的归一化条件给出： <span class="tex-math tex-display">\begin{gather*}
1=\int_{-\infty}^{\infty}dx\,|\Psi(x,0)|^2=|A|^2\int_0^a dx\,x^4(a-x)^4=|A|^2\frac{a^9}{630}\\
A=\frac{3\sqrt{70}}{a^4\sqrt{a}}
\end{gather*}</span></p>
<p>② 位置与动量的系综平均值分别为： <span class="tex-math tex-display">\begin{align*}
\langle x\rangle&amp;=\int dx\;x|\Psi(x,0)|^2=|A|^2\int_0^a dx\;x^5(a-x)^4=\frac{a}{2}\\
\langle p\rangle&amp;=\int dx\;\Psi^*(x,0)\frac{\hbar}{i}\Psi'(x,0)=-i\hbar\int_0^a x^2(a-x)^2\frac{d\bigl[x^2(a-x)^2\bigr]}{dx}=0
\end{align*}</span></p>
<p>③ 因为： <span class="tex-math tex-display">\begin{align*}
\langle x^2\rangle&amp;=\int dx\;x^2|\Psi(x,0)|^2=|A|^2\int_0^a dx\;x^6(a-x)^4=\frac{3a^2}{11}\\
\langle p^2\rangle&amp;=-\hbar^2\int dx\;\Psi^*(x,0)\Psi''(x,0)=-\hbar^2|A|^2\int_0^a x^2(a-x)^2\frac{d^2\bigl[x^2(a-x)^2\bigr]}{dx^2}=\frac{12\hbar^2}{a^2}
\end{align*}</span> 所以， <span class="tex-math tex-display">\Delta x=\frac{a}{2\sqrt{11}},\qquad \Delta p=\frac{2\sqrt{3}\,\hbar}{a}</span> 二者的乘积确实符合测不准原理的制约： <span class="tex-math tex-display">\Delta x\,\Delta p=\sqrt{\frac{3}{11}}\,\hbar\approx 0.52\hbar\geq\frac{\hbar}{2}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>质量为 <span class="tex-math">m</span> 的一维量子力学粒子在 <span class="tex-math">\delta</span>-势阱中运动： <span class="tex-math tex-display">V(x)=-\frac{\hbar^2g^2}{2m}\delta(x),\qquad g&gt;0</span></p>
<p>①（10 分）证明此体系可以处于束缚定态，相应的能量本征值与波函数分别是： <span class="tex-math tex-display">E_0=-\frac{\hbar^2g^4}{8m},\qquad \psi_0(x)=\frac{g}{\sqrt{2}}\exp\bigl[-g^2|x|/2\bigr]</span></p>
<p>②（5 分）倘若粒子的能量本征值 <span class="tex-math">E&gt;0</span>，体系也可以处于如下散射定态： <span class="tex-math tex-display">\psi(x)=\frac{1}{\sqrt{2\pi}}\theta(-x)\left[e^{ikx}-\frac{g^2}{g^2+2ik}e^{-ikx}\right]+\frac{1}{\sqrt{2\pi}}\theta(x)\frac{2ik}{g^2+2ik}e^{ikx}</span></p>
<p>③（5 分）假设初始时刻粒子处于束缚定态，<span class="tex-math">\psi(x,t)\big|_{t=0}=\psi_0(x)</span>. 倘若此时势阱强度参数发生突变 <span class="tex-math">g\to g'=ng</span>，但波函数保持不变（约定 <span class="tex-math">n&gt;1</span>）. 此时测量粒子能量获得测量值大于零的概率是多少？</p>
<p>④（5 分）同③题设，计算势阱强度突变前后体系能量系综平均值的差值.</p>
<p><strong>【解答】</strong> ① 定态薛定谔方程表为： <span class="tex-math tex-display">-\frac{\hbar^2}{2m}\psi''(x)-\frac{\hbar^2g^2}{2m}\delta(x)\psi(x)=E\psi(x)</span> 亦即： <span class="tex-math tex-display">\psi''(x)+\frac{2mE}{\hbar^2}\psi(x)+g^2\delta(x)\psi(x)=0</span> <span class="tex-math">x\to\pm\infty</span> 处上式表为 <span class="tex-math">\psi''+(2mE/\hbar^2)\psi=0</span>. 所以，仅当 <span class="tex-math">E&lt;0</span> 时才存在束缚态： <span class="tex-math tex-display">\psi_0(x)=A\bigl[\theta(x)\exp(-\kappa x)+\theta(-x)\exp(\kappa x)\bigr],\qquad \kappa=\sqrt{-\frac{2mE_0}{\hbar^2}}&gt;0</span> 上式中已经考虑了波函数在 <span class="tex-math">x=0</span> 处的连续性. 再计入波函数一阶导数在 <span class="tex-math">x=0</span> 处的跃变， <span class="tex-math tex-display">\psi_0'(0^+)-\psi_0'(0^-)=-g^2\psi_0(0)\quad\to\kappa=\frac{g^2}{2}\quad{\color{#1f4fbf}\to E_0=-\frac{\hbar^2g^4}{8m}}</span> 束缚态可以正常归一化， <span class="tex-math tex-display">1=\int_{-\infty}^{\infty}|\psi_0(x)|^2dx=2|A|^2\int_0^{\infty}\exp(-2\kappa x)dx=\frac{|A|^2}{\kappa}\quad\to\ A=\sqrt{\kappa}=\frac{g}{\sqrt{2}}</span> 所以： <span class="tex-math tex-display">\psi_0(x)=\frac{g}{\sqrt{2}}\bigl[\theta(x)\exp(-g^2x/2)+\theta(-x)\exp(g^2x/2)\bigr]=\frac{g}{\sqrt{2}}\exp\left(-\frac{g^2}{2}|x|\right)</span></p>
<p>② 倘若 <span class="tex-math">E&gt;0</span>，则定态薛定谔方程允许存在如下散射态解（假设粒子从 <span class="tex-math">x&lt;0</span> 区域向势阱入射）： <span class="tex-math tex-display">\psi(x)=\theta(-x)\bigl[Ae^{ikx}+Be^{-ikx}\bigr]+\theta(x)Ce^{ikx},\qquad k=\sqrt{\frac{2mE}{\hbar^2}}&gt;0</span> <span class="tex-math">x=0</span> 处波函数及其一阶导数满足的衔接条件给出： <span class="tex-math tex-display">A+B=C,\qquad ik(C-A+B)=-g^2C</span> 所以， <span class="tex-math tex-display">B=-\frac{g^2}{g^2+2ik}A,\qquad C=\frac{2ik}{g^2+2ik}A</span> 散射态波函数不能正常归一化，故不妨取 <span class="tex-math">A=1/\sqrt{2\pi}</span>. 如此， <span class="tex-math tex-display">\psi(x)=\frac{1}{\sqrt{2\pi}}\theta(-x)\left[e^{ikx}-\frac{g^2}{g^2+2ik}e^{-ikx}\right]+\frac{1}{\sqrt{2\pi}}\theta(x)\frac{2ik}{g^2+2ik}e^{ikx}</span></p>
<p>③ 势阱强度参数发生突变 <span class="tex-math">g\to g'=ng</span> 后，归一化束缚定态变为： <span class="tex-math tex-display">\begin{gather*}
{\psi'}_0(x)=\frac{ng}{\sqrt{2}}\bigl[\theta(x)\exp(-n^2g^2x/2)+\theta(-x)\exp(n^2g^2x/2)\bigr]\\
{E'}_0=-\frac{\hbar^2n^4g^4}{8m}=n^4E_0&lt;0
\end{gather*}</span> 此时的初始量子态 <span class="tex-math">\psi_0(x)</span> 虽然是束缚态，但却不是束缚定态. <span class="tex-math">\psi_0(x)</span> 与 <span class="tex-math">{\psi'}_0(x)</span> 的内积为： <span class="tex-math tex-display">\langle{\psi'}_0|\psi_0\rangle=ng^2\int_0^{\infty}\exp\bigl[-(n^2+1)g^2x/2\bigr]dx=\frac{2n}{(n^2+1)}</span> 此时，测量粒子能量得到测量值大于零的概率为： <span class="tex-math tex-display">P=1-|\langle{\psi'}_0|\psi_0\rangle|^2=1-\frac{4n^2}{(n^2+1)^2}=\left(\frac{n^2-1}{n^2+1}\right)^2</span></p>
<p>④ 势阱强度参数突变前，体系所处的量子态 <span class="tex-math">\psi_0(x)</span> 是束缚定态，故能量的系综平均值就是本征值 <span class="tex-math">E_0</span>： <span class="tex-math tex-display">\langle E\rangle_g=E_0=-\frac{\hbar^2g^4}{8m}</span> 强度参数发生突变后，体系的哈密顿算符表为： <span class="tex-math tex-display">\hat{H}'=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}-\frac{\hbar^2g^2}{2m}n^2\delta(x)</span> 此时能量的系综平均值为： <span class="tex-math tex-display">\begin{align*}
\langle E\rangle_{ng}&amp;=\int_{-\infty}^{\infty}\psi_0(x)^*\hat{H}'\psi_0(x)dx\\
&amp;=\frac{\hbar^2}{m}\int_0^{\infty}\bigl[\psi_0'(x)\bigr]^2dx-\frac{\hbar^2g^2}{2m}n^2\bigl[\psi_0(0)\bigr]^2\\
&amp;=-\frac{\hbar^2g^4}{8m}(2n^2-1)
\end{align*}</span> 二者的差值为： <span class="tex-math tex-display">\langle E\rangle_{ng}-\langle E\rangle_g=-\frac{\hbar^2g^4}{4m}(n^2-1)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>一维量子力学简谐振子由哈密顿算符： <span class="tex-math tex-display">\hat{H}=\frac{\hat{p}^2}{2m}+\frac{1}{2}m\omega^2\hat{x}^2</span> 描写.</p>
<p>①（15 分）计算对易子 <span class="tex-math">\bigl[\hat{H},\,\hat{p}\hat{x}\bigr]</span>. 利用计算结果证明在任一束缚定态 <span class="tex-math">\lvert n\rangle</span> 下简谐振子动能项与势能项的系综平均值相等.</p>
<p>②（10 分）倘若简谐振子处在量子态 <span class="tex-math">\lvert \psi\rangle=\sqrt{\dfrac{1}{3}}\lvert 0\rangle+\sqrt{\dfrac{2}{3}}\lvert 2\rangle</span>，请分别计算简谐振子动能与势能的系综平均值.</p>
<p><strong>【解答】</strong> ① 根据量子力学基本对易关系 <span class="tex-math">[\hat{x},\,\hat{p}]=i\hbar</span>， <span class="tex-math tex-display">\begin{align*}
\bigl[\hat{H},\,\hat{p}\hat{x}\bigr]&amp;=\hat{p}\bigl[\hat{H},\,\hat{x}\bigr]+\bigl[\hat{H},\,\hat{p}\bigr]\hat{x}\\
&amp;=\frac{\hat{p}}{2m}[\hat{p}^2,\,\hat{x}]+\frac{1}{2}m\omega^2[\hat{x}^2,\,\hat{p}]\hat{x}\\
&amp;=-i\hbar\frac{\hat{p}^2}{m}+i\hbar m\omega^2\hat{x}^2
\end{align*}</span> 亦即： <span class="tex-math tex-display">\bigl[\hat{H},\,\hat{p}\hat{x}\bigr]=-2i\hbar\hat{T}+2i\hbar\hat{V}</span> 求上式在束缚定态 <span class="tex-math">\lvert n\rangle</span> 下的平均值，结论为 <span class="tex-math">\langle T\rangle_n=\langle V\rangle_n</span>. 所以， <span class="tex-math tex-display">\langle T\rangle_n=\langle V\rangle_n=\frac{1}{2}E_n=\frac{1}{2}\left(n+\frac{1}{2}\right)\hbar\omega,\qquad n=0,\,1,\,2,\,\cdots</span></p>
<p>② 把谐振子的哈密顿算符改写为： <span class="tex-math tex-display">\hat{H}=\hbar\omega\left(\hat{a}^{\dagger}\hat{a}+\frac{1}{2}\right)</span> 式中， <span class="tex-math tex-display">\hat{a}=\frac{\hat{p}}{\sqrt{2m\hbar\omega}}-i\sqrt{\frac{m\omega}{2\hbar}}\,\hat{x},\qquad[\hat{a},\,\hat{a}^{\dagger}]=1</span> <span class="tex-math">\hat{a}^{\dagger}</span> 与 <span class="tex-math">\hat{a}</span> 是占有数算符 <span class="tex-math">\hat{N}=\hat{a}^{\dagger}\hat{a}</span> 本征值升降算符，<span class="tex-math">\hat{a}\lvert n\rangle=\sqrt{n}\,\lvert n-1\rangle</span>，<span class="tex-math">\hat{a}^{\dagger}\lvert n\rangle=\sqrt{n+1}\,\lvert n+1\rangle</span>. 所以对于量子态 <span class="tex-math tex-display">\lvert \psi\rangle=\sqrt{\frac{1}{3}}\lvert 0\rangle+\sqrt{\frac{2}{3}}\lvert 2\rangle</span> 我们有： <span class="tex-math tex-display">\hat{H}\lvert \psi\rangle=\hbar\omega\left[\frac{1}{2}\sqrt{\frac{1}{3}}\lvert 0\rangle+\left(2+\frac{1}{2}\right)\sqrt{\frac{2}{3}}\lvert 2\rangle\right]</span> 所以， <span class="tex-math tex-display">\langle E\rangle_\psi=\langle\psi|\hat{H}|\psi\rangle=\hbar\omega\left[\frac{1}{2}\cdot\frac{1}{3}+\left(2+\frac{1}{2}\right)\cdot\frac{2}{3}\right]=\frac{11}{6}\hbar\omega</span></p>
<p><strong>答案修正</strong>（第三题 ② 的补充解答）： <span class="tex-math tex-display">\begin{align}
\langle \psi\rvert\bigl[\hat{H},\hat{p}\hat{x}\bigr]\lvert \psi\rangle
&amp;=\left(\sqrt{\frac{1}{3}}\langle 0\rvert+\sqrt{\frac{2}{3}}\langle 2\rvert\right)\bigl[\hat{H},\hat{p}\hat{x}\bigr]\left(\sqrt{\frac{1}{3}}\lvert 0\rangle+\sqrt{\frac{2}{3}}\lvert 2\rangle\right)\qquad\text{(1)}\\
&amp;=\left(\sqrt{\frac{1}{3}}\frac{1}{2}\langle 0\rvert+\sqrt{\frac{2}{3}}\Bigl(2+\frac{1}{2}\Bigr)\langle 2\rvert\right)\hat{p}\hat{x}\left(\sqrt{\frac{1}{3}}\lvert 0\rangle+\sqrt{\frac{2}{3}}\lvert 2\rangle\right)\qquad\text{(2)}\\
&amp;\quad-\left(\sqrt{\frac{1}{3}}\langle 0\rvert+\sqrt{\frac{2}{3}}\langle 2\rvert\right)\hat{p}\hat{x}\left(\sqrt{\frac{1}{3}}\frac{1}{2}\lvert 0\rangle+\sqrt{\frac{2}{3}}\Bigl(2+\frac{1}{2}\Bigr)\lvert 2\rangle\right)\qquad\text{(3)}\\
&amp;=\frac{2\sqrt{2}}{3}\bigl[\langle 2\rvert\hat{p}\hat{x}\lvert 0\rangle-\langle 0\rvert\hat{p}\hat{x}\lvert 2\rangle\bigr]\qquad\text{(4)}\\
&amp;=-\frac{4}{3}i\hbar^2\omega\qquad\text{(5)}
\end{align}</span> 将第一个问的结果代入： <span class="tex-math tex-display">\langle \psi\rvert\bigl[\hat{H},\hat{p}\hat{x}\bigr]\lvert \psi\rangle=-2i\hbar\left(\langle\hat{T}\rangle-\langle V\rangle\right)=-\frac{4}{3}i\hbar^2\omega</span> 得到： <span class="tex-math tex-display">\begin{gather*}
\langle\hat{T}\rangle-\langle V\rangle=\frac{2}{3}\hbar\omega\\
\langle\hat{H}\rangle=\langle\hat{T}\rangle+\langle\hat{V}\rangle=\frac{11}{6}\hbar\omega
\end{gather*}</span> 解得粒子的动能和势能分别为： <span class="tex-math tex-display">\langle\hat{T}\rangle=\frac{5}{4}\hbar\omega,\qquad\langle\hat{V}\rangle=\frac{7}{12}\hbar\omega</span> <strong>评注：</strong>注意，<span class="tex-math">\lvert \psi\rangle</span> 不是粒子哈密顿算符的本征右矢，因此我们在（1）中得到的结论不能直接应用。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑两个彼此独立的简谐振子哈密顿算符 <span class="tex-math">\hat{H}_\pm</span>， <span class="tex-math tex-display">\hat{H}_\pm=\hbar\left(\hat{N}_\pm+\frac{1}{2}\right),\qquad\hat{N}_\pm=\hat{a}^{\dagger}_\pm\hat{a}_\pm,\qquad[\hat{a}_\pm,\,\hat{a}^{\dagger}_\pm]=1</span></p>
<p>①（15 分）利用 <span class="tex-math">\hat{a}_\pm</span> 与 <span class="tex-math">\hat{a}^{\dagger}_\pm</span> 构造如下线性厄米算符： <span class="tex-math tex-display">\begin{gather*}
\hat{J}_1=\frac{\hbar}{2}\bigl(\hat{a}^{\dagger}_+\hat{a}_-+\hat{a}^{\dagger}_-\hat{a}_+\bigr),\quad\hat{J}_2=\frac{\hbar}{2i}\bigl(\hat{a}^{\dagger}_+\hat{a}_--\hat{a}^{\dagger}_-\hat{a}_+\bigr),\\
\hat{J}_3=\frac{\hbar}{2}\bigl(\hat{a}^{\dagger}_+\hat{a}_+-\hat{a}^{\dagger}_-\hat{a}_-\bigr)
\end{gather*}</span> 请证明它们可以诠释为某量子力学体系的角动量算符，且角动量平方算符可表为： <span class="tex-math tex-display">\hat{J}^2=\frac{\hbar^2}{4}\hat{N}\bigl(\hat{N}+2\bigr)</span> 式中 <span class="tex-math">\hat{N}=\hat{N}_++\hat{N}_-</span>.</p>
<p>②（10 分）占有数算符 <span class="tex-math">\hat{N}_\pm</span> 的归一化共同本征态是： <span class="tex-math tex-display">\lvert n_+,n_-\rangle=\frac{(\hat{a}^{\dagger}_+)^{n_+}(\hat{a}^{\dagger}_-)^{n_-}}{\sqrt{n_+!\;n_-!}}\lvert 0\rangle</span> 式中 <span class="tex-math">\lvert 0\rangle</span> 是具有性质 <span class="tex-math">\hat{a}_\pm\lvert 0\rangle=0</span> 的真空态，<span class="tex-math">n_\pm</span> 是两个非负整数. 请证明 <span class="tex-math">\lvert n_+,n_-\rangle</span> 也可以诠释为 <span class="tex-math">\bigl(\hat{\bm J}^2,\,\hat{J}_3\bigr)</span> 的共同本征态，求出相应的本征值并确定相应的角量子数和磁量子数.</p>
<p><strong>【解答】</strong> ① 候选角动量算符中涉及 <span class="tex-math">a^{\dagger}_+a_+</span>，<span class="tex-math">a^{\dagger}_+a_-</span>，<span class="tex-math">a^{\dagger}_-a_+</span> 和 <span class="tex-math">a^{\dagger}_-a_-</span> 这四个由谐振子占有数升降算符构成的二次型： <span class="tex-math tex-display">\begin{align*}
&amp;[a^{\dagger}_+a_+,\,a^{\dagger}_+a_-]=a^{\dagger}_+[a_+,\,a^{\dagger}_+]a_-=a^{\dagger}_+a_-,\\
&amp;[a^{\dagger}_+a_+,\,a^{\dagger}_-a_+]=a^{\dagger}_-[a^{\dagger}_+,\,a_+]a_+=-a^{\dagger}_-a_+,\\
&amp;[a^{\dagger}_+a_+,\,a^{\dagger}_-a_-]=0,\\
&amp;[a^{\dagger}_+a_-,\,a^{\dagger}_-a_+]=a^{\dagger}_+[a_-,\,a^{\dagger}_-]a_++a^{\dagger}_-[a^{\dagger}_+,\,a_+]a_-=a^{\dagger}_+a_+-a^{\dagger}_-a_-,\\
&amp;[a^{\dagger}_+a_-,\,a^{\dagger}_-a_-]=a^{\dagger}_+[a_-,\,a^{\dagger}_-]a_-=a^{\dagger}_+a_-,\\
&amp;[a^{\dagger}_-a_+,\,a^{\dagger}_-a_-]=a^{\dagger}_-[a^{\dagger}_-,\,a_-]a_+=-a^{\dagger}_-a_+
\end{align*}</span> 所以， <span class="tex-math tex-display">\begin{align*}
[J_1,\,J_2]&amp;=\frac{\hbar^2}{4i}\bigl[a^{\dagger}_+a_-+a^{\dagger}_-a_+,\ a^{\dagger}_+a_--a^{\dagger}_-a_+\bigr]=\frac{i\hbar^2}{2}\bigl[a^{\dagger}_+a_-,\,a^{\dagger}_-a_+\bigr]\\
&amp;=i\hbar\frac{\hbar}{2}\bigl(a^{\dagger}_+a_+-a^{\dagger}_-a_-\bigr)=i\hbar J_3,\\[4pt]
[J_2,\,J_3]&amp;=\frac{\hbar^2}{4i}\bigl[a^{\dagger}_+a_--a^{\dagger}_-a_+,\ a^{\dagger}_+a_+-a^{\dagger}_-a_-\bigr]\\
&amp;=\frac{i\hbar^2}{2}\bigl(a^{\dagger}_+a_-+a^{\dagger}_-a_+\bigr)=i\hbar J_1,\\[4pt]
[J_3,\,J_1]&amp;=\frac{\hbar^2}{4}\bigl[a^{\dagger}_+a_+-a^{\dagger}_-a_-,\ a^{\dagger}_+a_-+a^{\dagger}_-a_+\bigr]=\frac{\hbar^2}{2}\bigl(a^{\dagger}_+a_--a^{\dagger}_-a_+\bigr)\\
&amp;=i\hbar\frac{\hbar}{2i}\bigl(a^{\dagger}_+a_--a^{\dagger}_-a_+\bigr)=i\hbar J_2.
\end{align*}</span> 所以，这些线性厄米算符服从对易关系 <span class="tex-math">[J_i,\,J_j]=i\hbar\epsilon_{ijk}J_k</span>，表明它们可以诠释为角动量算符的笛卡尔分量算符. 注意到： <span class="tex-math tex-display">\hat{N}^2=\bigl(\hat{N}_++\hat{N}_-\bigr)^2=\hat{N}_+^2+\hat{N}_-^2+2\hat{N}_+\hat{N}_-</span> 我们有： <span class="tex-math tex-display">\hat{J}_3^{\,2}=\frac{\hbar^2}{4}\bigl(\hat{N}_+-\hat{N}_-\bigr)^2=\frac{\hbar^2}{4}\bigl(\hat{N}_+^2+\hat{N}_-^2-2\hat{N}_+\hat{N}_-\bigr)=\frac{\hbar^2}{4}\bigl(\hat{N}^2-4\hat{N}_+\hat{N}_-\bigr)</span> <span class="tex-math tex-display">\begin{align*}
\hat{J}_1^{\,2}&amp;=\frac{\hbar^2}{4}\bigl(\hat{a}^{\dagger}_+\hat{a}_-+\hat{a}^{\dagger}_-\hat{a}_+\bigr)\bigl(\hat{a}^{\dagger}_+\hat{a}_-+\hat{a}^{\dagger}_-\hat{a}_+\bigr)\\
&amp;=\frac{\hbar^2}{4}\Bigl[(\hat{a}^{\dagger}_+)^2(\hat{a}_-)^2+(\hat{a}^{\dagger}_-)^2(\hat{a}_+)^2+\hat{a}^{\dagger}_+\hat{a}_+\hat{a}_-\hat{a}^{\dagger}_-+\hat{a}^{\dagger}_-\hat{a}_-\hat{a}_+\hat{a}^{\dagger}_+\Bigr]
\end{align*}</span> 亦即， <span class="tex-math tex-display">\begin{align*}
\hat{J}_1^{\,2}&amp;=\frac{\hbar^2}{4}\Bigl[(\hat{a}^{\dagger}_+)^2(\hat{a}_-)^2+(\hat{a}^{\dagger}_-)^2(\hat{a}_+)^2+\hat{a}^{\dagger}_+\hat{a}_++\hat{a}^{\dagger}_+\hat{a}_+\hat{a}^{\dagger}_-\hat{a}_-\\
&amp;\qquad\quad+\hat{a}^{\dagger}_-\hat{a}_-+\hat{a}^{\dagger}_-\hat{a}_-\hat{a}^{\dagger}_+\hat{a}_+\Bigr]\\
&amp;=\frac{\hbar^2}{4}\Bigl[(\hat{a}^{\dagger}_+)^2(\hat{a}_-)^2+(\hat{a}^{\dagger}_-)^2(\hat{a}_+)^2+\hat{N}+2\hat{N}_+\hat{N}_-\Bigr]
\end{align*}</span> 同理， <span class="tex-math tex-display">\hat{J}_2^{\,2}=-\frac{\hbar^2}{4}\Bigl[(\hat{a}^{\dagger}_+)^2(\hat{a}_-)^2+(\hat{a}^{\dagger}_-)^2(\hat{a}_+)^2-\hat{N}-2\hat{N}_+\hat{N}_-\Bigr]</span> 综合以上结果，我们有： <span class="tex-math tex-display">\begin{align*}
\hat{J}^2=\hat{J}_1^{\,2}+\hat{J}_2^{\,2}+\hat{J}_3^{\,2}&amp;=\frac{\hbar^2}{2}\bigl(\hat{N}+2\hat{N}_+\hat{N}_-\bigr)+\frac{\hbar^2}{4}\bigl(\hat{N}^2-4\hat{N}_+\hat{N}_-\bigr)\\
&amp;=\frac{\hbar^2}{4}\hat{N}\bigl(\hat{N}+2\bigr)
\end{align*}</span></p>
<p>② 因为 <span class="tex-math">\lvert n_+,n_-\rangle</span> 是占有数算符 <span class="tex-math">\hat{N}_+</span> 和 <span class="tex-math">\hat{N}_-</span> 的共同本征态， <span class="tex-math tex-display">\hat{N}_+\lvert n_+,n_-\rangle=n_+\lvert n_+,\,n_-\rangle,\qquad\hat{N}_-\lvert n_+,\,n_-\rangle=n_-\lvert n_+,\,n_-\rangle</span> 而 <span class="tex-math tex-display">\hat{J}_3=\frac{\hbar}{2}\bigl(\hat{N}_+-\hat{N}_-\bigr),\qquad\hat{\bm J}^2=\frac{\hbar^2}{4}\bigl(\hat{N}_++\hat{N}_-\bigr)\bigl(\hat{N}_++\hat{N}_-+2\bigr)</span> 所以， <span class="tex-math tex-display">\begin{align*}
\hat{J}_3\lvert n_+,\,n_-\rangle&amp;=\frac{\hbar}{2}(n_+-n_-)\lvert n_+,\,n_-\rangle,\\
\hat{\bm J}^2\lvert n_+,\,n_-\rangle&amp;=\frac{\hbar^2}{4}(n_++n_-)(n_++n_-+2)\lvert n_+,\,n_-\rangle
\end{align*}</span> 故角量子数与磁量子数分别为 <span class="tex-math">j=(n_++n_-)/2</span> 与 <span class="tex-math">m_j=(n_+-n_-)/2</span>.</p>
</dd>
</dl>
</div>
