---
title: "2024 年春季学期电动力学期中试卷参考解答"
---

# 2024 年春季学期电动力学期中试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2024-spring-midterm) / **答案** / [试题+答案](/physics/electrodynamics/2024-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-midterm.pdf)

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
<dl class="exam-list">
<dt><span><span class="tex-math">\blacksquare</span></span></dt>
<dd>
<p><span class="tex-math">F_{\mu\nu}</span> 与 <span class="tex-math">G^{\mu\nu}</span> 各有 6 个独立分量.</p>
</dd>
<dt><span><span class="tex-math">\blacksquare</span></span></dt>
<dd>
<p><span class="tex-math">G^{\mu\nu}</span> 的物理内涵是：<span class="tex-math">G^{0i}=B^i,\quad G^{ij}=-\frac{1}{c}\epsilon^{ijk}E_k</span>.</p>
</dd>
<dt><span><span class="tex-math">\blacksquare</span></span></dt>
<dd>
<p><span class="tex-math">F_{\mu\nu}</span> 和 <span class="tex-math">G^{\mu\nu}</span> 均是规范变换下的不变量.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电场强度分布的散度是： <span class="tex-math tex-display">\begin{align*}
\bm{\nabla}\cdot\bm{E}(r)&amp;=\frac{q}{4\pi\epsilon_0}\bm{\nabla}\cdot\left[\frac{\bm{e}_r\,\Theta(r)}{r^2}\right]\\
&amp;=\frac{q}{4\pi\epsilon_0}\bm{\nabla}\cdot\left\{\left[\Theta(r)\sin\theta\right]\frac{\bm{e}_r}{r^2\sin\theta}\right\}\\
&amp;=\frac{q}{4\pi\epsilon_0}\bm{\nabla}\left[\Theta(r)\sin\theta\right]\cdot\frac{\bm{e}_r}{r^2\sin\theta}\\
&amp;=\frac{q}{4\pi\epsilon_0r^2}\delta(r)
\end{align*}</span> 将此式与电高斯定律 <span class="tex-math">\bm{\nabla}\cdot\bm{E}=\rho/\epsilon_0</span> 比较，可知激发该场强分布的电荷体密度是 <span class="tex-math">\rho(r)=q\delta(r)/4\pi r^2</span>. 空间中的总电荷量是 <span class="tex-math">\int\rho\,\mathrm{d}^3x=q</span>，它表达的是一个占据坐标原点的点电荷.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以 4-矢量场 <span class="tex-math">A_\mu(x)</span> 作为广义坐标建立的拉氏方程是： <span class="tex-math tex-display">0=\frac{\partial\mathscr{L}}{\partial A_\mu(x)}-\partial_\nu\left[\frac{\partial\mathscr{L}}{\partial\partial_\nu A_\mu(x)}\right]=\mu^2A^\mu(x)+\partial_\nu\partial^\nu A^\mu(x)</span> 它明显地具有洛伦兹变换下的协变性. 但此拉氏方程不具有规范变换 <span class="tex-math">A_\mu(x)\to A'_\mu(x)=A_\mu(x)+\partial_\mu\theta(x)</span> 下的不变性，此 4-矢量场不是规范场，不能诠释为电磁场.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span><span class="tex-math">\blacksquare</span></span></dt>
<dd>
<p><span class="tex-math">K_\mu</span> 是 4-矢量，它在洛伦兹推动变换下的变换法则是：<span class="tex-math">K_\mu\rightsquigarrow K'_\mu=K_\nu\,\widetilde{\Lambda}^\nu{}_\mu</span>. 这里 <span class="tex-math">\widetilde{\Lambda}^\nu{}_\mu</span> 是逆洛伦兹变换，<span class="tex-math">\widetilde{\Lambda}^\nu{}_\mu=\eta_{\mu\rho}\Lambda^\rho{}_\sigma\eta^{\sigma\nu}</span>. 对于逆洛伦兹推动变换， <span class="tex-math tex-display">\widetilde{\Lambda}^0{}_0=\gamma,\quad \widetilde{\Lambda}^0{}_j=\gamma\beta_j,\quad \widetilde{\Lambda}^i{}_0=\gamma\beta^i,\quad \widetilde{\Lambda}^i{}_j=\delta^i_j+\frac{\gamma^2}{\gamma+1}\beta^i\beta_j</span></p>
</dd>
<dt><span><span class="tex-math">\blacksquare</span></span></dt>
<dd>
<p><span class="tex-math">K_\mu</span> 诸分量的物理内涵是： <span class="tex-math tex-display">K_\mu=(K_0,\ \bm{K}),\qquad K_0=-\frac{\gamma}{c}q\bm{E}\cdot\bm{u},\quad \bm{K}=\gamma q\left(\bm{E}+\bm{u}\times\bm{B}\right)</span></p>
</dd>
<dt><span><span class="tex-math">\blacksquare</span></span></dt>
<dd>
<p><span class="tex-math">K_\mu U^\mu=0</span>. 这个结论成立于任意惯性参考系.</p>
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
<p>实验室里电磁势 <span class="tex-math">A_\mu(x)</span> 与磁偶极子自身参考系里的电磁势 <span class="tex-math">A'_\mu(x')</span> 的关系是： <span class="tex-math tex-display">A_\mu(x)=A'_\nu(x')\,\Lambda^\nu{}_\mu</span> 所以，实验室系中电磁场的标量势分布是： <span class="tex-math tex-display">\phi(x)=-cA_0(x)=-cA'_\nu(x')\,\Lambda^\nu{}_0=-cA'_i(x')\,\Lambda^i{}_0=\gamma c\beta^iA'_i(x')=\gamma c\bm{\beta}\cdot\bm{A}'(\bm{r}',t')</span> 式中 <span class="tex-math">\gamma=1/\sqrt{1-\bm{\beta}^2}</span>. 注意到同一时空点的位置坐标在实验室系和磁偶极子自身系中的联系是 <span class="tex-math">x'^\mu=\Lambda^\mu{}_\nu x^\nu</span>，即： <span class="tex-math tex-display">\bm{r}'=\bm{r}+\frac{\gamma^2}{\gamma+1}\bm{\beta}(\bm{\beta}\cdot\bm{r})-\gamma\bm{\beta}ct</span> 由此知： <span class="tex-math tex-display">r'^2=(r+ct)(r-ct)+\gamma^2(\bm{\beta}\cdot\bm{r}-ct)^2</span> 实验室里电磁场的标量势最终求得为： <span class="tex-math tex-display">\phi(\bm{r},t)=\gamma c\bm{\beta}\cdot\bm{A}'(\bm{r}',t')=\frac{\gamma c\mu_0}{4\pi}\,\frac{\bm{\beta}\cdot(\bm{m}\times\bm{r})}{\left[(r+ct)(r-ct)+\gamma^2(\bm{\beta}\cdot\bm{r}-ct)^2\right]^{3/2}}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>由电磁场强可以构造两个 4-标量，即 <span class="tex-math">F_{\mu\nu}F^{\mu\nu}\propto\bm{B}^2-\bm{E}^2/c^2</span> 和 <span class="tex-math">F_{\mu\nu}G^{\mu\nu}\propto\bm{E}\cdot\bm{B}</span>. 可以在惯性系 <span class="tex-math">\Sigma</span> 中计算出这两个 4-标量的取值： <span class="tex-math tex-display">\begin{align*}
\bm{B}^2-\frac{\bm{E}^2}{c^2}&amp;=5\alpha^2-\alpha^2=4\alpha^2\\
\bm{E}\cdot\bm{B}&amp;=c\alpha^2
\end{align*}</span> 若在 <span class="tex-math">\Sigma'</span> 系中计算，则为： <span class="tex-math tex-display">\begin{align*}
\bm{B}'^2-\frac{\bm{E}'^2}{c^2}&amp;=\alpha^2+(B'_2)^2-\left(\frac{E'_1}{c}\right)^2\\
\bm{E}'\cdot\bm{B}'&amp;=\alpha E'_1+c\alpha B'_2
\end{align*}</span> 所以， <span class="tex-math tex-display">B'_2+\frac{E'_1}{c}=\alpha,\qquad B'_2-\frac{E'_1}{c}=3\alpha</span> 由此解得 <span class="tex-math">B'_2=2\alpha</span>，<span class="tex-math">E'_1=-c\alpha</span>. 电磁场强在 <span class="tex-math">\Sigma'</span> 系中的完整表达式是： <span class="tex-math tex-display">\bm{E}'=-c\alpha\bm{e}_1+c\alpha\bm{e}_2,\qquad \bm{B}'=\alpha\bm{e}_1+2\alpha\bm{e}_2+\alpha\bm{e}_3</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>精确到电四极矩，体系的电多极矩可表为： <span class="tex-math tex-display">q_{lm}=\int\mathrm{d}^3x\,\rho(\bm{x})r^lY_{lm}(\theta,\phi),\qquad(l=0,1,2)</span> 因为题设 <span class="tex-math">\rho(\bm{x})</span> 在球坐标系中的表达式与方位角 <span class="tex-math">\phi</span> 无关，故非零的电多极矩只有 <span class="tex-math">q_{l0}</span>： <span class="tex-math tex-display">q_{l0}=\int_0^\infty\mathrm{d}r\,r^{l+2}\int\mathrm{d}\Omega\,\rho(r,\theta)Y_{l0}(\theta,\phi)</span> 计及“提示”中枚举的球谐函数表达式 <span class="tex-math tex-display">Y_{00}(\theta,\phi)=\frac{1}{\sqrt{4\pi}},\qquad Y_{10}(\theta,\phi)=\sqrt{\frac{3}{4\pi}}\cos\theta,\qquad Y_{20}(\theta,\phi)=\sqrt{\frac{5}{16\pi}}\,(3\cos^2\theta-1)</span> 体系的电荷体密度可表为： <span class="tex-math tex-display">\rho(r,\theta)=-\frac{e}{32\pi}r^2\exp(-r)\,\cos^2\theta=-\frac{e}{48\sqrt{5\pi}}\,r^2\exp(-r)\left[\sqrt{5}Y_{00}(\theta,\phi)+2Y_{20}(\theta,\phi)\right]</span> 所以， <span class="tex-math tex-display">\begin{align*}
q_{l0}&amp;=-\frac{e}{48\sqrt{5\pi}}\int_0^\infty\mathrm{d}r\,r^{l+4}\exp(-r)\int\mathrm{d}\Omega\left[\sqrt{5}Y_{00}(\theta,\phi)+2Y_{20}(\theta,\phi)\right]Y_{l0}(\theta,\phi)\\
&amp;=-\frac{e}{48\sqrt{5\pi}}\,\Gamma(l+5)\left[\sqrt{5}\delta_{l0}+2\delta_{l2}\right]\\
&amp;=-\frac{e}{48\sqrt{5\pi}}\left(\sqrt{5}\cdot4!\,\delta_{l0}+2\cdot6!\,\delta_{l2}\right)
\end{align*}</span> 换言之，此氢原子中电子电荷分布非零的电多极矩为： <span class="tex-math tex-display">q_{00}=-\frac{e}{\sqrt{4\pi}},\qquad q_{20}=-6e\sqrt{\frac{5}{\pi}}</span> 它们激发的静电势分布是： <span class="tex-math tex-display">\begin{align*}
\varphi(r,\theta)&amp;=\frac{1}{\epsilon_0}\sum_{lm}\frac{1}{2l+1}\frac{q_{lm}}{r^{l+1}}Y_{lm}(\theta,\phi)=\frac{1}{\epsilon_0}\left[\frac{q_{00}}{r}Y_{00}(\theta,\phi)+\frac{q_{20}}{5r^3}Y_{20}(\theta,\phi)\right]\\
&amp;=-\frac{1}{4\pi\epsilon_0}\frac{e}{r}\left[1+\frac{6}{r^2}(3\cos^2\theta-1)\right]
\end{align*}</span> 若不使用球多极展开，则计算过程略繁. 计算结果应是：体系的总电荷量为 <span class="tex-math">Q=-e</span>，电偶极矩为零 <span class="tex-math">(\bm{p}=0)</span>，电四极矩张量非零的笛卡尔分量是 <span class="tex-math">D_{11}=D_{22}=12e</span>，<span class="tex-math">D_{33}=-24e</span>. 静电势的表达式同上.</p>
</dd>
</dl>
</div>
