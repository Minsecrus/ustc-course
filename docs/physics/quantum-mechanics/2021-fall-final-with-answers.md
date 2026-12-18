---
title: "2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答"
---

# 2021 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2021-fall-final) / [答案](/physics/quantum-mechanics/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（132 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2021-fall-final-2.pdf)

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
<p><strong>【解答】</strong> 按照微扰论的零级近似，散射波 <span class="tex-math">l</span> 分波的相移 <span class="tex-math">\delta_l</span> 满足： <span class="tex-math tex-display">\sin\delta_l\approx-\frac{2\mu k}{\hbar^2}\int_0^\infty V(r)\,[j_l(kr)]^2\,r^2dr=-\beta\,ka\,[j_l(ka)]^2\approx-\beta\,\frac{(ka)^{2l+1}}{[(2l+1)!!]^2}</span> 因为 <span class="tex-math">ka\ll1</span>，只需要考虑 <span class="tex-math">l=0</span> 的 <span class="tex-math">s</span> 分波相移对散射振幅的贡献： <span class="tex-math tex-display">\delta_0\approx\sin\delta_0\approx-\beta ka</span> 所以，散射振幅为： <span class="tex-math tex-display">f(\theta)\approx\frac{1}{k}\exp(i\delta_0)\sin\delta_0=-\beta a\exp(-i\beta ka)</span> 微分散射截面与总截面分别为： <span class="tex-math tex-display">\sigma(\theta)=\left|f(\theta)\right|^2\approx\beta^2a^2</span> 和 <span class="tex-math tex-display">\sigma_T\approx4\pi\beta^2a^2</span></p>
<p><span><strong>相移的计算也可以直接求解薛定谔方程：</strong></span></p>
<p><span class="tex-math">l</span> 分波的径向波函数 <span class="tex-math">u_l(r)</span> 服从的薛定谔方程为： <span class="tex-math tex-display">\frac{\mathrm{d}^2u_l(r)}{\mathrm{d}r^2}-\frac{l(l+1)}{r^2}u_l(r)+\left[k^2-\frac{2\mu}{\hbar^2}V(r)\right]u_l(r)=0,\quad k^2=\frac{2\mu E}{\hbar^2}&gt;0</span> 对于题设的球壳势场，<span class="tex-math">s</span> 分波 <span class="tex-math">u_0(r)</span> 满足如下薛定谔方程， <span class="tex-math tex-display">\frac{\mathrm{d}^2u_0(r)}{\mathrm{d}r^2}+\left[k^2-\frac{\beta}{a}\delta(r-a)\right]u_0(r)=0</span> 倘若 <span class="tex-math">r\neq a</span>，上式简化为： <span class="tex-math tex-display">\frac{\mathrm{d}^2u_0(r)}{\mathrm{d}r^2}+k^2u_0(r)=0</span> 其满足散射问题的解是： <span class="tex-math tex-display">u_0(r)=A\sin(kr)\Theta(a-r)+B\sin(kr+\delta_0)\Theta(r-a)</span> <span class="tex-math">r=a</span> 处 <span class="tex-math">u_0(r)</span> 须满足边界条件： <span class="tex-math tex-display">u_0(a+\epsilon)=u_0(a+\epsilon)\text{（原文如此）},\quad u_0'(a+\epsilon)-u_0'(a-\epsilon)=\frac{\beta}{a}u_0(a)</span> 亦即， <span class="tex-math tex-display">A\sin(ka)=B\sin(ka+\delta_0),\quad A\left[k\cos(ka)+\frac{\beta}{a}\sin(ka)\right]=Bk\cos(ka+\delta_0)</span> 联立此二式求解，得： <span class="tex-math tex-display">\tan(ka+\delta_0)=\frac{\tan(ka)}{1+\frac{\beta}{ka}\tan(ka)},\quad\to\ \tan\delta_0=-\frac{2\beta\sin^2(ka)}{2(ka)+\beta\sin(2ka)}</span> 因为 <span class="tex-math">0&lt;ka\ll1</span>，<span class="tex-math">\to\ \sin(ka)\approx ka,\ \sin(2ka)\approx2ka</span>，上面得出的相移表达式还可以进一步简化为： <span class="tex-math tex-display">\delta_0\approx\sin\delta_0\approx\tan\delta_0\approx-\frac{\beta(ka)}{1+\beta}\approx-\beta(ka)</span> 最后一步使用了 <span class="tex-math">0&lt;\beta\ll1</span> 的题设条件. 显然，这与直接使用微扰论求出的相移表达式一致，但计算啰嗦了.</p>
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
<p><strong>【解答】</strong> ① 氢原子的能量本征值方程是 <span class="tex-math tex-display">H\psi_{nlm}(\bm{r})=E_n\psi_{nlm}(\bm{r}),\quad E_n=\frac{E_1}{n^2},\quad E_1=-\frac{\mu e^4}{2\hbar^2}</span> 所以， <span class="tex-math tex-display">\begin{align*}
\Psi(\bm{r},t)&amp;=\exp\left(-iHt/\hbar\right)\Psi(\bm{r},0)\\
&amp;=\frac{1}{\sqrt5}\exp\left(-iHt/\hbar\right)\Big[\sqrt3\,\psi_{100}(\bm{r})+\psi_{211}(\bm{r})-i\,\psi_{21,-1}(\bm{r})\Big]\\
&amp;=\frac{1}{\sqrt5}\Big[\sqrt3\,e^{-iE_1t/\hbar}\psi_{100}(\bm{r})+e^{-iE_1t/4\hbar}\psi_{211}(\bm{r})-i\,e^{-iE_1t/4\hbar}\psi_{21,-1}(\bm{r})\Big]
\end{align*}</span></p>
<p>② <span class="tex-math">\Psi(\bm{r},t)</span> 态下体系能量的系综平均值为： <span class="tex-math tex-display">\langle E\rangle=\frac{1}{5}\left[3E_1+2\times\frac{E_1}{4}\right]=\frac{7E_1}{10}=-\frac{7\mu e^4}{20\hbar^2}</span> 它不随时间变化。</p>
<p>③ <span class="tex-math">t</span> 时刻体系轨道角动量量子数取值 <span class="tex-math">l=m=1</span> 的概率为： <span class="tex-math tex-display">P_{l=m=1}=\left|\frac{1}{\sqrt5}\exp\left(-iE_1t/4\hbar\right)\right|^2=\frac{1}{5}=0.2</span></p>
<p>④ 测量完成后，体系所处的量子态为 <span class="tex-math">\psi_{21,-1}(\bm{r})</span>.</p>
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
<p><strong>【解答】</strong> ① 设 <span class="tex-math">\lvert n\rangle</span> 是哈密顿算符 <span class="tex-math">\hat H</span> 与力学量算符 <span class="tex-math">\hat A</span> 的某个共同本征态， <span class="tex-math tex-display">\hat H\lvert n\rangle=\epsilon_n\lvert n\rangle,\quad \hat A\lvert n\rangle=a_n\lvert n\rangle</span> 按题设，<span class="tex-math">a_n\neq0</span>. 因为 <span class="tex-math">\big[\hat B,\hat H\big]=0</span> 与 <span class="tex-math">\hat A\hat B+\hat B\hat A=0</span>，我们看到： <span class="tex-math tex-display">\hat H\left[\hat B\lvert n\rangle\right]=\hat B\left[\hat H\lvert n\rangle\right]=\hat B\left[\epsilon_n\lvert n\rangle\right]=\epsilon_n\left[\hat B\lvert n\rangle\right]</span> 以及， <span class="tex-math tex-display">\hat A\left[\hat B\lvert n\rangle\right]=-\hat B\left[\hat A\lvert n\rangle\right]=-\hat B\left[a_n\lvert n\rangle\right]=-a_n\left[\hat B\lvert n\rangle\right]</span> 前一个方程表明 <span class="tex-math">\lvert n\rangle</span> 与 <span class="tex-math">\hat B\lvert n\rangle</span> 均是哈密顿算符 <span class="tex-math">\hat H</span> 属于同一本征值 <span class="tex-math">\epsilon_n</span> 的本征矢量，后一方程表明 <span class="tex-math">\lvert n\rangle</span> 与 <span class="tex-math">\hat B\lvert n\rangle</span> 是另一力学量算符 <span class="tex-math">\hat A</span> 属于不同本征值 <span class="tex-math">a_n</span> 与 <span class="tex-math">-a_n</span> 的本征矢量. 所以， <span class="tex-math tex-display">\hat B\lvert n\rangle\neq b_n\lvert n\rangle,\quad \langle n|\hat B|n\rangle=0</span> 亦即能量本征值 <span class="tex-math">\epsilon_n</span> 是简并的. 鉴于 <span class="tex-math">\epsilon_n</span> 选择上的任意性，我们得知体系的所有能量本征值均是简并的.</p>
<p>② 很明显， <span class="tex-math tex-display">\mathrm{tr}\big(\hat B\big)=\sum_n\langle n|\hat B|n\rangle=\sum_n0=0</span> 因为 <span class="tex-math">\lvert n\rangle</span> 与 <span class="tex-math">\hat B\lvert n\rangle</span> 成对出现，它们分别是力学量算符 <span class="tex-math">\hat A</span> 属于本征值 <span class="tex-math">a_n</span> 与 <span class="tex-math">-a_n</span> 的归一化本征矢量， <span class="tex-math tex-display">\langle n|n\rangle=1,\quad \left[\langle n\rvert\hat B^\dagger\right]\left[\hat B\lvert n\rangle\right]=\langle n|\hat B^2|n\rangle=1</span> 我们有： <span class="tex-math tex-display">\begin{align*}
\mathrm{tr}\big(\hat A\big)&amp;=\sum_n\langle n|\hat A|n\rangle=\frac12\sum_n\langle n|\hat A|n\rangle+\frac12\sum_n\left[\langle n\rvert\hat B^\dagger\right]\hat A\left[\hat B\lvert n\rangle\right]\\
&amp;=\frac12\sum_n\langle n|\big(\hat A+\hat B\hat A\hat B\big)|n\rangle\\
&amp;=\frac12\sum_n a_n\langle n|\big(\hat I-\hat B^2\big)|n\rangle\\
&amp;=\frac12\sum_n a_n\,(1-1)\\
&amp;=0
\end{align*}</span></p>
<p><span><strong>文昊助教提供了更简洁的证明方法：</strong></span></p>
<p>因为力学量算符 <span class="tex-math">\hat A</span> 与 <span class="tex-math">\hat B</span> 均无零本征值，它们的逆算符必然存在. 因此二者的反对易意味着 <span class="tex-math tex-display">\hat A=-\hat B^{-1}\hat A\hat B,\quad \hat B=-\hat A^{-1}\hat B\hat A</span> 所以， <span class="tex-math tex-display">\mathrm{tr}\big(\hat A\big)=-\,\mathrm{tr}\big(\hat B^{-1}\hat A\hat B\big)=\mathrm{tr}\big(\hat A\hat B\hat B^{-1}\big)=-\,\mathrm{tr}\big(\hat A\big),\quad\to\ \mathrm{tr}\big(\hat A\big)=0</span> 同理有 <span class="tex-math">\mathrm{tr}\big(\hat B\big)=0</span>.</p>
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
<p><strong>【解答】</strong> ① 因为 <span class="tex-math">\sigma_i\sigma_j=\delta_{ij}+i\epsilon_{ijk}\sigma_k</span>，倘若设 <span class="tex-math">\bm{\sigma}\cdot\bm{n}</span> 的本征值方程为 <span class="tex-math">\bm{\sigma}\cdot\bm{n}\lvert \lambda\rangle=\lambda\lvert \lambda\rangle</span>，不难看到： <span class="tex-math tex-display">\lambda^2\lvert \lambda\rangle=(\bm{\sigma}\cdot\bm{n})^2\lvert \lambda\rangle=\sigma_i\sigma_jn_in_j\lvert \lambda\rangle=(\delta_{ij}+i\epsilon_{ijk}\sigma_k)n_in_j\lvert \lambda\rangle=n_in_i\lvert \lambda\rangle=\lvert \lambda\rangle</span> 所以： <span class="tex-math tex-display">\lambda^2=1,\qquad \lambda=\pm1</span> 在泡利表象中，<span class="tex-math">\bm{\sigma}\cdot\bm{n}</span> 属于本征值 <span class="tex-math">\lambda_\uparrow=1</span> 的归一化本征矢量可取为： <span class="tex-math tex-display">\lvert \uparrow\rangle=\begin{bmatrix}\cos(\theta/2)\\ \sin(\theta/2)\,e^{i\phi}\end{bmatrix}=\cos(\theta/2)\left\lvert \frac 12\right\rangle+\sin(\theta/2)\,e^{i\phi}\left\lvert -\frac 12\right\rangle</span> <span class="tex-math">\bm{\sigma}\cdot\bm{n}</span> 属于本征值 <span class="tex-math">\lambda_\downarrow=-1</span> 的归一化本征矢量可取为： <span class="tex-math tex-display">\lvert \downarrow\rangle=\begin{bmatrix}\sin(\theta/2)\\ -\cos(\theta/2)\,e^{i\phi}\end{bmatrix}=\sin(\theta/2)\left\lvert \frac 12\right\rangle-\cos(\theta/2)\,e^{i\phi}\left\lvert -\frac 12\right\rangle</span> 由此知： <span class="tex-math tex-display">\left\lvert \frac 12\right\rangle=\cos(\theta/2)\lvert \uparrow\rangle+\sin(\theta/2)\lvert \downarrow\rangle,\quad \left\lvert -\frac 12\right\rangle=\sin(\theta/2)\,e^{-i\phi}\lvert \uparrow\rangle-\cos(\theta/2)\,e^{-i\phi}\lvert \downarrow\rangle</span> 二输入自旋态可分别表达为： <span class="tex-math tex-display">\lvert \psi_1\rangle=\left[\frac{\sqrt3}{2}\cos(\theta/2)-\frac12\sin(\theta/2)\,e^{-i\phi}\right]\lvert \uparrow\rangle+\left[\frac{\sqrt3}{2}\sin(\theta/2)+\frac12\cos(\theta/2)\,e^{-i\phi}\right]\lvert \downarrow\rangle</span> 和 <span class="tex-math tex-display">\lvert \psi_2\rangle=\left[\frac12\cos(\theta/2)-\frac{\sqrt3}{2}\sin(\theta/2)\,e^{-i\phi}\right]\lvert \uparrow\rangle+\left[\frac12\sin(\theta/2)+\frac{\sqrt3}{2}\cos(\theta/2)\,e^{-i\phi}\right]\lvert \downarrow\rangle</span> 在二输入态下测量 <span class="tex-math">\bm{\sigma}\cdot\bm{n}</span> 获得测量值为 <span class="tex-math">\lambda_\uparrow=1</span> 的概率分别为： <span class="tex-math tex-display">P_{1\uparrow}=\left|\langle\uparrow|\psi_1\rangle\right|^2=\frac34\cos^2(\theta/2)+\frac14\sin^2(\theta/2)-\frac{\sqrt3}{4}\sin\theta\cos\phi</span> 和 <span class="tex-math tex-display">P_{2\uparrow}=\left|\langle\uparrow|\psi_1\rangle\right|^2\text{（原文如此）}=\frac14\cos^2(\theta/2)+\frac34\sin^2(\theta/2)-\frac{\sqrt3}{4}\sin\theta\cos\phi</span> <span class="tex-math">P_{1\uparrow}=P_{2\uparrow}</span> 的条件是： <span class="tex-math tex-display">\cos(\theta/2)=\pm\sin(\theta/2)</span> 注意到极角 <span class="tex-math">\theta</span> 的定义域是 <span class="tex-math">0\leq\theta\leq\pi</span>，此条件仅在 <span class="tex-math">\theta=\pi/2</span> 情形下才能成立（方位角 <span class="tex-math">\phi</span> 的取值无限制）.</p>
<p>② 时间演化算符是： <span class="tex-math tex-display">\hat U(t)=e^{-it\hat H/\hbar}=\exp\left(-i\omega t\,\bm{\sigma}\cdot\bm{n}\right)=\sum_{n=0}^{\infty}\frac{(-i\omega t)^n}{n!}\,(\bm{\sigma}\cdot\bm{n})^n</span> 注意到 <span class="tex-math">(\bm{\sigma}\cdot\bm{n})^2=I</span>，上式可简化为： <span class="tex-math tex-display">\hat U(t)=\cos(\omega t)-i\sin(\omega t)\,(\bm{\sigma}\cdot\bm{n})</span> 任意的自旋态 <span class="tex-math">\lvert \psi\rangle</span> 要演化到其正交态，必然要保证条件： <span class="tex-math tex-display">0=\langle\psi|\hat U(t)|\psi\rangle=\cos(\omega t)-i\sin(\omega t)\,\langle\psi|(\bm{\sigma}\cdot\bm{n})|\psi\rangle</span> 厄米算符（例如 <span class="tex-math">\bm{\sigma}\cdot\bm{n}</span>）在任意量子态下的平均值均为实数. 计及这一要素，上面的条件可重新表为： <span class="tex-math tex-display">\cos(\omega t)=0,\qquad\to\ t=\left(\frac{2n+1}{2\omega}\right)\pi,\quad n=0,\,1,\,2,\,\cdots</span> 以及 <span class="tex-math tex-display">\langle\psi|(\bm{\sigma}\cdot\bm{n})|\psi\rangle=0</span> 对于给定的两个初始自旋态而言，我们有： <span class="tex-math tex-display">(\bm{\sigma}\cdot\bm{n})\lvert \psi_1\rangle=\left[\frac{\sqrt3}{2}\cos(\theta/2)-\frac12\sin(\theta/2)\,e^{-i\phi}\right]\lvert \uparrow\rangle-\left[\frac{\sqrt3}{2}\sin(\theta/2)+\frac12\cos(\theta/2)\,e^{-i\phi}\right]\lvert \downarrow\rangle</span> 与 <span class="tex-math tex-display">(\bm{\sigma}\cdot\bm{n})\lvert \psi_2\rangle=\left[\frac12\cos(\theta/2)-\frac{\sqrt3}{2}\sin(\theta/2)\,e^{-i\phi}\right]\lvert \uparrow\rangle-\left[\frac12\sin(\theta/2)+\frac{\sqrt3}{2}\cos(\theta/2)\,e^{-i\phi}\right]\lvert \downarrow\rangle</span> 由此知： <span class="tex-math tex-display">\begin{align*}
\langle\psi_1|(\bm{\sigma}\cdot\bm{n})|\psi_1\rangle&amp;=\frac12\cos\theta-\frac{\sqrt3}{2}\sin\theta\cos\phi\\
\langle\psi_2|(\bm{\sigma}\cdot\bm{n})|\psi_2\rangle&amp;=-\frac12\cos\theta-\frac{\sqrt3}{2}\sin\theta\cos\phi
\end{align*}</span> 所以，<span class="tex-math">\langle\psi_1|(\bm{\sigma}\cdot\bm{n})|\psi_1\rangle=\langle\psi_2|(\bm{\sigma}\cdot\bm{n})|\psi_2\rangle=0</span> 的成立要求极角取值 <span class="tex-math">\theta=\pi/2</span> 与方位角取值 <span class="tex-math">\phi=\pi/2</span> 或者 <span class="tex-math">\phi=3\pi/2</span>. 换言之，<span class="tex-math">\bm{n}=(0,\,\pm1,\,0)</span>.</p>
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
<p><strong>【解答】</strong> ① 对于自旋为零的二玻色子构成的体系，其基态波函数为： <span class="tex-math tex-display">\phi_B^{(0)}(x_1,x_2)=\frac{2}{a}\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right),\quad 0\leq x_1,\,x_2\leq a</span> 体系的基态能量为： <span class="tex-math tex-display">E_B^{(0)}=\frac{\pi^2\hbar^2}{\mu a^2}</span> 体系第一激发态的波函数为： <span class="tex-math tex-display">\phi_B^{(1)}(x_1,x_2)=\frac{\sqrt2}{a}\left[\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{2\pi x_2}{a}\right)+\sin\left(\frac{2\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right)\right],\quad 0\leq x_1,\,x_2\leq a</span> 体系第一激发态能量为： <span class="tex-math tex-display">E_B^{(1)}=\frac{5\pi^2\hbar^2}{2\mu a^2}</span></p>
<p>② 计及粒子之间微弱的相互作用之后，二全同玻色子体系基态能量的修正为： <span class="tex-math tex-display">\Delta E_B^{(0)}=\int_0^a\mathrm{d}x_1\int_0^a\mathrm{d}x_2V(x_1,x_2)\left|\psi_B^{(0)}(x_1,x_2)\right|^2\approx3V_0\frac{b}{a}</span> 而第一激发态能量的修正为： <span class="tex-math tex-display">\Delta E_B^{(1)}=\int_0^a\mathrm{d}x_1\int_0^a\mathrm{d}x_2V(x_1,x_2)\left|\psi_B^{(1)}(x_1,x_2)\right|^2\approx4V_0\frac{b}{a}</span></p>
<p>③ 对于由两个旋量粒子构成的全同费米子体系，其基态波函数的空间因子应关于二粒子交换反对称： <span class="tex-math tex-display">\phi_F^{(0)}(x_1,x_2)=\frac{\sqrt2}{a}\left[\sin\left(\frac{\pi x_1}{a}\right)\sin\left(\frac{2\pi x_2}{a}\right)-\sin\left(\frac{2\pi x_1}{a}\right)\sin\left(\frac{\pi x_2}{a}\right)\right],\quad 0\leq x_1,\,x_2\leq a</span> 体系的基态能量为： <span class="tex-math tex-display">E_F^{(0)}=\frac{5\pi^2\hbar^2}{2\mu a^2}</span></p>
<p>④ 计及二粒子之间的相互作用后，二全同费米子体系基态能量的修正为： <span class="tex-math tex-display">\Delta E_F^{(0)}=\int_0^a\mathrm{d}x_1\int_0^a\mathrm{d}x_2V(x_1,x_2)\left|\psi_F^{(0)}(x_1,x_2)\right|^2\approx V_0\frac{5\pi^2b^3}{3a^3}</span></p>
<p>⑤ 因为 <span class="tex-math">0&lt;\dfrac{b}{a}\ll1</span>，我们看到： <span class="tex-math tex-display">\Delta E_F^{(0)}\ll\Delta E_B^{(0)}</span> 这是因为存在泡利不相容原理，二全同费米子不能占据空间同一位置. 所以，二费米子之间的短程相互作用对能级的修正并不重要.</p>
</dd>
</dl>
</div>
