---
title: "2024 年春季学期电动力学期末试卷"
---

# 2024 年春季学期电动力学期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2024-spring-final-answers) / [试题+答案](/physics/electrodynamics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-final.pdf)

</div>

## 提示

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>闵氏空间<span class="tex-math">\mathbb{M}_4</span>中洛仑兹推动变换<span class="tex-math">x^\mu\to x'^\mu=\Lambda^\mu{}_\nu x^\nu</span>的非零矩阵元是： <span class="tex-math tex-display">\Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j</span> 式中<span class="tex-math">\bm{\beta}=\beta^i\bm{e}_i</span>为无量纲的牵连速度，<span class="tex-math">\gamma=1/\sqrt{1-\beta^2}</span>. 电磁场强度在洛仑兹推动变换下的变换法则是： <span class="tex-math tex-display">\begin{align*}
\bm{E}'&amp;=\gamma\bm{E}-\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{E})\bm{\beta}+\gamma c\bm{\beta}\times\bm{B}\\
\bm{B}'&amp;=\gamma\bm{B}-\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{B})\bm{\beta}-\frac{\gamma}{c}\bm{\beta}\times\bm{E}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>3维欧氏空间<span class="tex-math">\mathbb{E}_3</span>中存在着如下矢量分析恒等式： <span class="tex-math tex-display">\begin{align*}
\bm{\nabla}\left(\frac{\bm{a}\cdot\bm{r}}{r^3}\right)&amp;=-\left[\frac{3(\bm{a}\cdot\bm{r})\bm{r}}{r^5}-\frac{\bm{a}}{r^3}\right]+\frac{4\pi}{3}\bm{a}\delta^{(3)}(\bm{r})\,,\\
\bm{\nabla}\cdot\left[\frac{3(\bm{a}\cdot\bm{r})\bm{r}}{r^5}-\frac{\bm{a}}{r^3}\right]&amp;=-\frac{8\pi}{3}(\bm{a}\cdot\bm{\nabla})\delta^{(3)}(\bm{r})
\end{align*}</span> 式中<span class="tex-math">\bm{a}</span>是一个非零的常矢量，<span class="tex-math">\bm{r}=r\bm{e}_r</span>为场点相对于坐标原点的位置矢量.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>电磁场的能量动量张量是： <span class="tex-math tex-display">\Theta^{\mu\nu}=\frac{1}{\mu_0}\eta^{\nu\sigma}F^{\mu\rho}F_{\rho\sigma}+\frac{1}{4\mu_0}\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}</span> 其中<span class="tex-math">u=-\Theta^{00}</span>称为电磁场的能量体密度，<span class="tex-math">\Theta^{0i}</span>分量称为电磁场的能流密度矢量，<span class="tex-math">\bm{S}=-c\Theta^{0i}\bm{e}_i</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Lorenz规范下无界空间中的推迟势： <span class="tex-math tex-display">\phi(t,\bm{x})=\frac{1}{4\pi\epsilon_0}\int_V\mathrm{d}^3x'\,\frac{\rho(t-r/c,\bm{x}')}{r},\qquad
\bm{A}(t,\bm{x})=\frac{\mu_0}{4\pi}\int_V\mathrm{d}^3x'\,\frac{\bm{j}(t-r/c,\bm{x}')}{r}</span> 其中<span class="tex-math">t'</span>是隐函数方程<span class="tex-math">t'=t-r(t')/c</span>的解. 在远场区，分布在小区域(<span class="tex-math">L\sim\sqrt[3]{V}</span>)中的交变电流(<span class="tex-math">k=\omega/c</span>)激发的推迟矢势的近似表达式为： <span class="tex-math tex-display">\bm{A}(t,\bm{x})\approx\frac{\mu_0e^{ikR}}{4\pi R}\,\dot{\bm{p}}-i\frac{\mu_0k\,e^{ikR}}{4\pi R^2}\left(\bm{m}\times\bm{x}+\frac{1}{6}x_i\bm{e}_k\dot{\widetilde{\mathscr{D}}}{}^{ik}\right)+\mathscr{O}\big((kL)^2\big)</span> 式中<span class="tex-math">R=|\bm{x}|</span>. 电荷电流体系的多极矩分别是： <span class="tex-math tex-display">\bm{p}=\int_V\mathrm{d}^3x'\,\rho(t,\bm{x}')\bm{x}',\qquad
\widetilde{\mathscr{D}}_{ij}=3\int_V\mathrm{d}^3x'\,x'_ix'_j\rho(t,\bm{x}'),\qquad
\bm{m}=\frac{1}{2}\int_V\mathrm{d}^3x'\bm{x}'\times\bm{j}(t,\bm{x}').</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>设电荷电流分布在区域<span class="tex-math">V</span>中，<span class="tex-math">S=\partial V</span>是<span class="tex-math">V</span>的边界面，则存在如下普适的电磁学恒等式： <span class="tex-math tex-display">\oint_S\mathrm{d}\bm{\sigma}\cdot\Big[f(t,\bm{r})g(t,\bm{r})\bm{j}(t,\bm{r})\Big]=0</span> 式中<span class="tex-math">\bm{j}(t,\bm{r})</span>是电流密度矢量，<span class="tex-math">f(t,\bm{r})</span>与<span class="tex-math">g(t,\bm{r})</span>是两个任意的标量函数.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>球坐标系中的基矢的性质： <span class="tex-math tex-display">\begin{gather*}
\bm{\nabla}\times\bm{e}_r=\bm{\nabla}\times\left(\frac{\bm{e}_\theta}{r}\right)=\bm{\nabla}\times\left(\frac{\bm{e}_\phi}{r\sin\theta}\right)=0,\\
\bm{\nabla}\cdot\left(\frac{\bm{e}_r}{r^2\sin\theta}\right)=\bm{\nabla}\cdot\left(\frac{\bm{e}_\theta}{r\sin\theta}\right)=\bm{\nabla}\cdot\left(\frac{\bm{e}_\phi}{r}\right)=0
\end{gather*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>在3维欧氏空间<span class="tex-math">\mathbb{E}_3</span>中，我们默认使用<span class="tex-math">\bm{e}_1</span>，<span class="tex-math">\bm{e}_2</span>和<span class="tex-math">\bm{e}_3</span>表示整体笛卡尔直角坐标系的单位基矢， <span class="tex-math tex-display">\bm{e}_i\cdot\bm{e}_j=\delta_{ij},\qquad \bm{e}_i\times\bm{e}_j=\epsilon_{ijk}\bm{e}_k</span> 球坐标系基矢与笛卡尔直角坐标系基矢之间的关系可表为： <span class="tex-math tex-display">\begin{align*}
&amp;\bm{e}_\phi=-\bm{e}_1\sin\phi+\bm{e}_2\cos\phi,\qquad \bm{e}_r=\bm{e}_3\cos\theta+\bm{e}_1\sin\theta\cos\phi+\bm{e}_2\sin\theta\sin\phi,\\
&amp;\bm{e}_\theta=-\bm{e}_3\sin\theta+\bm{e}_1\cos\theta\cos\phi+\bm{e}_2\cos\theta\sin\phi
\end{align*}</span> 或者等价地， <span class="tex-math tex-display">\begin{align*}
&amp;\bm{e}_3=\bm{e}_r\cos\theta-\bm{e}_\theta\sin\theta,\qquad \bm{e}_1=\bm{e}_r\sin\theta\cos\phi+\bm{e}_\theta\cos\theta\cos\phi-\bm{e}_\phi\sin\phi,\\
&amp;\bm{e}_2=\bm{e}_r\sin\theta\sin\phi+\bm{e}_\theta\cos\theta\sin\phi+\bm{e}_\phi\cos\phi
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>球谐函数： <span class="tex-math tex-display">Y_{lm}(\theta,\phi)=\sqrt{\frac{(2l+1)}{4\pi}\,\frac{(l-m)!}{(l+m)!}}\;P_l^m(\cos\theta)\mathrm{e}^{im\phi},\qquad -l\le m\le l</span> 其中<span class="tex-math">P_l^m(\cos\theta)</span>为缔合勒让德多项式. 球谐函数的正交性公式和完备性条件分别为： <span class="tex-math tex-display">\begin{gather*}
\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi}\mathrm{d}\theta\ \sin\theta\,Y^*_{lm}(\theta,\phi)Y_{l'm'}(\theta,\phi)=\delta_{ll'}\delta_{mm'}\\
\sum_{l=0}^{\infty}\sum_{m=-l}^{l}Y^*_{lm}(\theta,\phi)Y_{lm}(\theta',\phi')=\frac{1}{\sin\theta}\delta(\theta-\theta')\delta(\phi-\phi')
\end{gather*}</span> 几个低阶球谐函数的显示表达式是： <span class="tex-math tex-display">\begin{align*}
&amp;Y_{00}(\theta,\phi)=\frac{1}{\sqrt{4\pi}},\quad Y_{10}(\theta,\phi)=\sqrt{\frac{3}{4\pi}}\cos\theta,\quad Y_{1,\pm1}(\theta,\phi)=\mp\sqrt{\frac{3}{8\pi}}\sin\theta\mathrm{e}^{\pm i\phi},\\
&amp;Y_{20}(\theta,\phi)=\sqrt{\frac{5}{16\pi}}(3\cos^2\theta-1),\quad Y_{2,\pm1}(\theta,\phi)=\mp\sqrt{\frac{15}{8\pi}}\cos\theta\sin\theta\mathrm{e}^{\pm i\phi},\\
&amp;Y_{2,\pm2}(\theta,\phi)=\sqrt{\frac{15}{32\pi}}\sin^2\theta\mathrm{e}^{\pm 2i\phi}
\end{align*}</span></p>
</dd>
</dl>
</div>

## 简答（40分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>自由电磁场的动力学由如下拉格朗日密度 <span class="tex-math tex-display">\mathscr{L}(x)=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}</span> 描写，<span class="tex-math">F_{\mu\nu}(x)=\partial_\mu A_\nu(x)-\partial_\nu A_\mu(x)</span>，此处<span class="tex-math">A_\mu(x)</span>是一个4-矢量场，称为电磁场的规范势. 请问上述拉格朗日密度是在哪个规范下表出的(5分)？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>坐标原点(<span class="tex-math">\bm{r}=0</span>)被一电偶极矩为<span class="tex-math">\bm{p}</span>的电偶极子所占据，其激发的静电场电场强度分布可表为： <span class="tex-math tex-display">\bm{E}(\bm{r})=\frac{1}{4\pi\epsilon_0r^5}\Big[3(\bm{p}\cdot\bm{r})\bm{r}-r^2\bm{p}\Big]-\frac{\bm{p}}{3\epsilon_0}\delta^{(3)}(\bm{r})</span> 请写出此电偶极子的电荷体密度<span class="tex-math">\rho(\bm{r})</span>(2分). 空间各场点处电场强度的散度与旋度分别是多少(3分)？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>磁偶极子与外静磁场<span class="tex-math">\bm{B}</span>之间的相互作用能量是<span class="tex-math">W=\bm{\mu}\cdot\bm{B}</span>，这里<span class="tex-math">\bm{\mu}</span>是磁偶极子的磁偶极矩矢量. 倘若把磁偶极子置于非均匀外磁场<span class="tex-math">\bm{B}</span>中，请写出外磁场施加给磁偶极子的洛仑兹力(5分).</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>库仑规范中有无推迟势(2分)？ 若有，请写出无界空间中推迟势的表达式(3分).</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设介质1和介质2分别为寻常的绝缘电介质和导体(视为理想导体). 请写出电磁波在二者分界面<span class="tex-math">S</span>上电场强度<span class="tex-math">\bm{E}</span>、磁场强度<span class="tex-math">\bm{H}</span>满足的边界条件(5分)？</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在电磁相互作用体系中，与能量动量守恒定律<span class="tex-math">\partial_\mu\big[\Theta^{\mu\nu}(x)+T^{\mu\nu}_{\text{matter}}(x)\big]=0</span>相联系的对称性是什么对称性(5分)？ 这里约定<span class="tex-math">\Theta^{\mu\nu}(x)</span>和<span class="tex-math">T^{\mu\nu}_{\text{matter}}(x)</span>分别是电磁场与电荷电流系统的能量动量张量.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设<span class="tex-math">\bm{E}</span>和<span class="tex-math">\bm{B}</span>分别为电磁场的电场强度与磁感应强度分布，由它们可以构造出3-标量： <span class="tex-math tex-display">w=\frac{1}{2}\epsilon_0\bm{E}^2-\frac{1}{2\mu_0}\bm{B}^2</span> 请问<span class="tex-math">w</span>的取值是否与惯性参考系的选择无关(3分)？ 是否可以将<span class="tex-math">w</span>解释为电磁场的能量体密度(2分)？</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>时变电流<span class="tex-math">\bm{J}(\bm{r},t)</span>分布在区域<span class="tex-math">V</span>中，<span class="tex-math">P</span>是<span class="tex-math">V</span>中的某个场点，其相对于坐标原点<span class="tex-math">O</span>(也取在<span class="tex-math">V</span>内)的位置矢量为<span class="tex-math">\bm{r}=x_i\bm{e}^i</span>，<span class="tex-math">x_i</span>是<span class="tex-math">P</span>点的笛卡尔直角坐标. 请把体积分 <span class="tex-math tex-display">\int_V x_iJ_j(\bm{r},t)\mathrm{d}^3x</span> 按照电流分布的电多极矩、磁多极矩以及它们的时间导数表出(5分).</p>
</dd>
</dl>
</div>

## 计算（60分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9.</span></dt>
<dd>
<p>设<span class="tex-math">u</span>和<span class="tex-math">\bm{S}</span>分别表示电磁场的能量体密度和能流密度矢量. 试分析 <span class="tex-math tex-display">\bm{S}^2-c^2u^2</span> 在洛仑兹推动变换下的变换性质(20分).</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>点电荷<span class="tex-math">q</span>沿<span class="tex-math">z</span>轴相对于坐标原点做角频率为<span class="tex-math">\omega=ck</span>的简谐振动，其在初始时刻(<span class="tex-math">t=0</span>)的电偶极矩矢量为<span class="tex-math">\bm{p}_0=ql\bm{e}_3</span>.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>计算此振荡电偶极子激发的辐射电磁场场强并将它们在球坐标系中表出(10分).</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>计算此振荡电偶极子激发的辐射电磁场在<span class="tex-math">t</span>时刻(<span class="tex-math">t&gt;0</span>)能流密度矢量与辐射功率的瞬时值(5分).</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>计算平均辐射功率(5分).</p>
</dd>
</dl>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>一列平面电磁波沿<span class="tex-math">z</span>轴方向传播，其电场强度矢量可表为如下复数形式： <span class="tex-math tex-display">\bm{E}(\bm{r},t)=E_0(\bm{e}_1-i\bm{e}_2)\exp[i(kz-\omega t)]</span> 式中<span class="tex-math">k=\omega/c</span>.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>请指明此平面电磁波的极化特性(5分).</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>请确定出此平面电磁波磁感应强度的复数形式(5分).</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>请求出此平面电磁波的平均能流密度矢量<span class="tex-math">\langle\bm{S}\rangle</span>(5分).</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>请为此平面电磁波赋予一组电磁势<span class="tex-math">\phi(\bm{r},t)</span>和<span class="tex-math">\bm{A}(\bm{r},t)</span>，并明确指出所选择的规范(5分).</p>
</dd>
</dl>
</dd>
</dl>
</div>
