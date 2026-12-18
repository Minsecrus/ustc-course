---
title: "2024 年春季学期电动力学期中试卷"
---

# 2024 年春季学期电动力学期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2024-spring-midterm-answers) / [试题+答案](/physics/electrodynamics/2024-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-midterm.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-midterm.pdf)

</div>

## 提示

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>闵氏空间 <span class="tex-math">\mathbb{M}_4</span> 中洛伦兹推动变换 <span class="tex-math">x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 的非零矩阵元是： <span class="tex-math tex-display">\Lambda^0{}_0=\gamma,\quad \Lambda^0{}_j=-\gamma\beta_j,\quad \Lambda^i{}_0=-\gamma\beta^i,\quad \Lambda^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j</span> 式中 <span class="tex-math">\bm{\beta}=\beta^i\bm{e}_i</span> 为无量纲的牵连速度，<span class="tex-math">\gamma=1/\sqrt{1-\beta^2}</span>.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>电磁场强度在洛伦兹变换 <span class="tex-math">x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 下的变换法则是： <span class="tex-math tex-display">\begin{align*}
E'&amp;=\gamma E-\frac{\gamma^2}{\gamma+1}(\beta\cdot E)\beta+\gamma c\beta\times B\\
B'&amp;=\gamma B-\frac{\gamma^2}{\gamma+1}(\beta\cdot B)\beta-\frac{\gamma}{c}\beta\times E
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>球谐函数 <span class="tex-math">Y_{lm}(\theta,\phi)</span> 定义为： <span class="tex-math tex-display">Y_{lm}(\theta,\phi)=(-1)^m\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\,P_l^m(\cos\theta)e^{im\phi},\quad l\in\mathbb{N},\ m=-l,\ -l+1,\ \cdots,l-1,\ l.</span> 几个低阶的球谐函数的显示形式是： <span class="tex-math tex-display">\begin{gather*}
Y_{00}(\theta,\phi)=\frac{1}{\sqrt{4\pi}},\quad Y_{10}(\theta,\phi)=\sqrt{\frac{3}{4\pi}}\cos\theta,\quad Y_{1,\pm1}(\theta,\phi)=\mp\sqrt{\frac{3}{8\pi}}\sin\theta e^{\pm i\phi}\\
Y_{20}(\theta,\phi)=\sqrt{\frac{5}{16\pi}}\,(3\cos^2\theta-1),\quad Y_{2,\pm1}(\theta,\phi)=\mp\sqrt{\frac{15}{8\pi}}\,\cos\theta\sin\theta e^{\pm i\phi}\\
Y_{2,\pm2}(\theta,\phi)=\sqrt{\frac{15}{32\pi}}\sin^2\theta e^{\pm2i\phi}
\end{gather*}</span> 球谐函数满足的正交性关系是： <span class="tex-math tex-display">\int_0^\pi\mathrm{d}\theta\sin\theta\int_0^{2\pi}\mathrm{d}\phi\;Y_{lm}(\theta,\phi)Y^*_{l'm'}(\theta,\phi)=\delta_{ll'}\delta_{mm'}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Heaviside 阶梯函数 <span class="tex-math">\Theta(s)</span> 定义为： <span class="tex-math tex-display">\Theta(s)=\begin{cases}0, &amp; s\le0\\ 1, &amp; s&gt;0\end{cases}</span> 其满足的一个重要性质是 <span class="tex-math">\frac{\mathrm{d}\Theta(s)}{\mathrm{d}s}=\delta(s)</span>，此处 <span class="tex-math">\delta(s)</span> 是 Dirac 戴尔塔函数.</p>
</dd>
</dl>
</div>

## 简答（40分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 4-矢量场 <span class="tex-math">A_\mu(x)</span> 是电磁场的规范势，电磁场张量及其对偶分别定义为 <span class="tex-math tex-display">F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu,\qquad G^{\mu\nu}=\frac{1}{2}\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}</span></p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请问 <span class="tex-math">F_{\mu\nu}</span> 和 <span class="tex-math">G^{\mu\nu}</span> 各自有多少独立分量（3分）？</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>倘若把 <span class="tex-math">F_{\mu\nu}</span> 的物理内涵规定为 <span class="tex-math">F_{0j}=-E_j/c</span> 和 <span class="tex-math">F_{ij}=\epsilon_{ijk}B^k</span>，这里 <span class="tex-math">E_j</span> 和 <span class="tex-math">B^k</span> 分别表示电磁场电场强度与磁感应强度的笛卡尔直角分量，即 <span class="tex-math">\bm{E}=E_j\bm{e}^j</span> 和 <span class="tex-math">\bm{B}=B^k\bm{e}_k</span>，请问 <span class="tex-math">G^{\mu\nu}</span> 的物理内涵是什么（5分）？</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>4-张量 <span class="tex-math">F_{\mu\nu}</span> 和 <span class="tex-math">G^{\mu\nu}</span> 在规范变换 <span class="tex-math">A_\mu\rightsquigarrow A'_\mu=A_\mu+\partial_\mu\alpha(x)</span> 下的如何变换（2分）？</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某静电场的电场强度分布在球坐标系中表达为 <span class="tex-math">\bm{E}(r)=\frac{q\,\bm{e}_r}{4\pi\epsilon_0r^2}\Theta(r)</span>，式中 <span class="tex-math">\Theta(r)</span> 是 Heaviside 阶梯函数. 请问激发该电场强度分布的电荷体密度 <span class="tex-math">\rho(r)</span> 是什么（5分）？空间中的总电荷量是多少（5分）？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>某 4-矢量场 <span class="tex-math">A_\mu(x)</span> 的拉氏密度可表为： <span class="tex-math tex-display">\mathscr{L}=-\frac{1}{2}(\partial_\mu A_\nu)(\partial^\mu A^\nu)+\frac{1}{2}\mu^2A^\mu A_\mu</span> 式中 <span class="tex-math">\mu=mc/\hbar</span>，<span class="tex-math">m</span> 是一个具有质量量纲的常参数（4-标量），<span class="tex-math">\hbar</span> 是约化普朗克常数. 由此拉氏密度确定的拉氏方程是否具有洛伦兹变换下的协变性（5分）？此 4-矢量场能否在物理上被诠释为电磁场（5分）？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">U^\mu=\gamma(c,\ \bm{u})</span> 是点电荷 <span class="tex-math">q</span> 的 4-速度，<span class="tex-math">\bm{u}</span> 是其物理 3-速度，<span class="tex-math">\gamma=1/\sqrt{1-(\bm{u}/c)^2}</span>. 电磁场 <span class="tex-math">F_{\mu\nu}</span> 施加在点电荷 <span class="tex-math">q</span> 上的电磁力 4-矢量 <span class="tex-math">K_\mu</span> 定义为 <span class="tex-math tex-display">K_\mu=qF_{\mu\nu}U^\nu</span></p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请写出 <span class="tex-math">K_\mu</span> 在洛伦兹推动变换 <span class="tex-math">x^\mu\rightsquigarrow x'^\mu=\Lambda^\mu{}_\nu x^\nu</span> 下的变换法则（5分）.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请写出 <span class="tex-math">K_\mu</span> 诸分量的物理内涵（3分）.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>请计算 4-标量 <span class="tex-math">K_\mu U^\mu</span> 的值并指出此值成立的惯性参考系（2分）.</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 计算（60分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>电磁势 4-矢量 <span class="tex-math">A_\mu</span> 的物理内涵是 <span class="tex-math">A_\mu=(-\phi/c,\ \bm{A})</span>，这里 <span class="tex-math">\phi</span> 与 <span class="tex-math">\bm{A}</span> 分别表示电磁场的标势和矢势. 现有一点磁偶极子（其固有的磁偶极矩矢量为 <span class="tex-math">\bm{m}</span>）在实验室参考系 <span class="tex-math">\Sigma</span> 中以速度 <span class="tex-math">\bm{v}=c\bm{\beta}</span> 做匀速直线运动. 已知此磁偶极子在自身系 <span class="tex-math">\Sigma'</span> 中所激发电磁场的电磁势为： <span class="tex-math tex-display">\phi'(\bm{r}',t')=0,\qquad \bm{A}'(\bm{r}',t')=\frac{\mu_0}{4\pi}\frac{\bm{m}\times\bm{r}'}{r'^3}</span> 请通过洛伦兹推动变换求出实验室参考系中电磁场的标量势分布 <span class="tex-math">\phi(\bm{r},t)</span>（20分）.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>某电磁场在惯性参考系 <span class="tex-math">\Sigma</span> 中表现为匀强的静场，电场强度与磁感应强度分别 <span class="tex-math">\bm{E}=c\,\alpha\bm{e}_1</span> 和 <span class="tex-math">\bm{B}=\alpha(\bm{e}_1+2\bm{e}_3)</span>，式中 <span class="tex-math">c</span> 为真空中的光速，<span class="tex-math">\alpha</span> 为一非零的、有量纲的常数，<span class="tex-math">\bm{e}_1</span>，<span class="tex-math">\bm{e}_2</span> 与 <span class="tex-math">\bm{e}_3</span> 分别表示笛卡尔直角坐标系三个坐标轴方向的单位基矢. 现存在另外一个惯性参考系 <span class="tex-math">\Sigma'</span>，电磁场的场强在其中的不完整表达式是： <span class="tex-math tex-display">\bm{E}'=E'_1\bm{e}_1+c\,\alpha\bm{e}_2,\qquad \bm{B}'=\alpha(\bm{e}_1+\bm{e}_3)+B'_2\bm{e}_2</span> 请设法确定出 <span class="tex-math">\Sigma'</span> 系中电磁场强度的完整表达式（20分）.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>某氢原子的电子电荷分布在球坐标系中可表为： <span class="tex-math tex-display">\rho(r,\theta)=-\frac{er^2\cos^2\theta}{32\pi}e^{-r},\qquad 0\le r&lt;\infty,\ \ 0\le\theta\le\pi.</span> <span class="tex-math">e</span> 是电子电荷量的绝对值. 请计算氢原子电子电荷分布所有的非零电多极矩（精确到电四极矩，10分），计算其在远处的静电势分布（10分）.</p>
<p>Hint：建议使用静电势的球多极矩展开.</p>
</dd>
</dl>
</div>
