---
title: "2019 年春季学期热力学与统计物理（A）期末试卷及参考解答"
---

# 2019 年春季学期热力学与统计物理（A）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2019-spring-final) / [答案](/physics/thermodynamics-statistical-physics/2019-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2019-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2019-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2019-spring-final/2019-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2019-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2019-spring-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<p>【答题中可能用到的数学关系： <span class="tex-math tex-display">\int_{-\infty}^{\infty} e^{-x^2}dx=\sqrt{\pi}\,;\qquad
\int_0^{\infty} x^2e^{-x^2}dx=\frac{\sqrt{\pi}}{4}\,;\qquad
\int_0^{\infty} x^pe^{-x}dx=\Gamma(p+1);</span> <span class="tex-math tex-display">\int_0^{\infty} x^{p-1}\ln[1\pm\lambda e^{-x}]dx=\pm\Gamma(p)\sum_{n=1}^{\infty}n^{-(p+1)}(\mp\lambda)^n;</span> 其中 <span class="tex-math">\Gamma(p)</span> 是欧拉 <span class="tex-math">\Gamma</span> 函数。<span class="tex-math">\Gamma(p+1)=p\Gamma(p)</span>；当 <span class="tex-math">p</span> 是整数时 <span class="tex-math">\Gamma(p+1)=p!</span>；<span class="tex-math">\Gamma(1/2)=\sqrt{\pi}</span>。物理常数：电子电荷 <span class="tex-math">e=1.602\times10^{-19}</span> 库仑；Boltzmann 常数 <span class="tex-math">k_B=1.3806\times10^{-23}</span> J/K。】</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>考虑恒星里的中性碳原子。碳原子的电子基态能量为零，简并度为 9；第一激发态能量 <span class="tex-math">\varepsilon=0.82</span> eV，简并度为 5。更高能级的能量太大，可以忽略不计。恒星里的碳原子粒子数密度比较小，相互作用以及全同性不重要。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求恒星的温度为 <span class="tex-math">T</span> 时，碳原子的单粒子配分函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时处于基态和第一激发态时的碳原子数目之比。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>通过光谱测量，发现某个恒星有 10% 的碳原子处于第一激发态，求该恒星的温度。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
z&amp;=\sum_l\omega_le^{-\beta\omega_l}=9+5e^{-\beta\varepsilon}\\
\frac{a_1}{a_0}&amp;=\frac{5}{9}e^{-\beta\varepsilon}\\
\frac{\varepsilon}{k_BT}&amp;=-\ln\frac{9a_1}{5a_0}\\
T&amp;=-\frac{\varepsilon}{k_B\ln(9a_1/5a_0)}=5.5\times10^{3}\ \mathrm{K}
\end{align*}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p><span class="tex-math">N</span> 个质量为 <span class="tex-math">m</span> 的原子处于约束势 <span class="tex-math">V(\mathbf{r})=a|\mathbf{r}|</span> 中，其中 <span class="tex-math">\mathbf{r}</span> 是原子位置，<span class="tex-math">a&gt;0</span> 是约束强度。不考虑原子之间的相互作用。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时单粒子配分函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时的内能和热容。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>绝热地把约束强度 <span class="tex-math">a</span> 减低到 <span class="tex-math">a'</span>，求末态的最低温度 <span class="tex-math">T'</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\varepsilon(\mathbf{r},\mathbf{p})&amp;=\mathbf{p}^2/2m+V(\mathbf{r})\\
z&amp;=\int e^{-\beta\varepsilon(\mathbf{r},\mathbf{p})}\frac{d^3\mathbf{r}d^3\mathbf{p}}{h^3}\\
&amp;=\frac{(4\pi)^2}{h^3}\int e^{-\beta p^2/(2m)}p^2dp\int e^{-\beta ar}r^2dr\\
&amp;=\frac{(4\pi)^2}{h^3}(2mk_BT)^{3/2}\Big(\frac{k_BT}{a}\Big)^3\int e^{-p^2}p^2dp\int e^{-r}r^2dr\\
&amp;=\frac{24\pi}{a^3}\Big(\frac{2\pi m}{h^2}\Big)^{3/2}(k_BT)^{9/2}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
U&amp;=Nk_BT^2\frac{\partial\ln z}{\partial T}=\frac{9Nk_BT}{2}\\
C&amp;=\frac{9Nk_B}{2}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
S&amp;=Nk_B\ln z+\frac{U}{T}-k_B\ln N!\\
&amp;=Nk_B\ln\Big[\frac{24\pi}{a^3}\Big(\frac{2\pi m}{h^2}\Big)^{3/2}(k_BT)^{9/2}\Big]+\frac{9Nk_B}{2}-k_B\ln N!\\
&amp;=Nk_B\ln\Big[\frac{24\pi}{a'^3}\Big(\frac{2\pi m}{h^2}\Big)^{3/2}(k_BT')^{9/2}\Big]+\frac{9Nk_B}{2}-k_B\ln N!\\
\frac{T'}{T}&amp;=\Big(\frac{a'}{a}\Big)^{2/3}
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>处于磁场 <span class="tex-math">B</span> 中自旋为 1 的玻色子能量为 <span class="tex-math">\varepsilon_s(\mathbf{p})=\mathbf{p}^2/2m-\mu_BBs</span>，其中 <span class="tex-math">m</span> 是粒子质量，<span class="tex-math">\mu_B</span> 是 Bohr 磁矩，<span class="tex-math">s</span> 是自旋量子数，可能取值为 <span class="tex-math">0,\pm1</span>。假设粒子数密度为 <span class="tex-math">n</span>，且粒子间的相互作用很弱。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求高温下单位体积内磁矩 <span class="tex-math">\bar{M}=n\mu\langle s\rangle</span> 和线性磁化率 <span class="tex-math">\chi=\displaystyle\lim_{B\to0}\frac{\bar{M}}{B}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>外磁场比较小的情况下（<span class="tex-math">\mu_BB\ll k_BT</span>）发生玻色–爱因斯坦凝聚的温度 <span class="tex-math">T_c</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求低温下（<span class="tex-math">T&lt;T_c</span>）的单位体积磁矩。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\mu&amp;\le-\mu_BB\\
\lambda_s&amp;=e^{-\beta(-s\mu_BB-\mu)}=e^{\beta(s\mu_BB+\mu)}=\lambda e^{\beta s\mu_BB}\le1\\
\ln\Xi&amp;=-\sum_s\ln[1-e^{-\beta[\varepsilon_s(\mathbf{p})-\mu]}]\frac{d^3rd^3p}{h^3}-\ln[1-\lambda_1]\\
&amp;=-\frac{4\pi(2m)^{3/2}V}{h^3}\int\sum_s\ln[1-\lambda_se^{-\beta\varepsilon}]\sqrt{\varepsilon}d\varepsilon-\ln[1-\lambda_1]\\
&amp;=V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\sum_sF_{5/2}(\lambda_s)-\ln[1-\lambda_1]\\
F_\nu(\lambda)&amp;=\sum_l\frac{\lambda^l}{l^\nu}
\end{align*}</span> 高温时 <span class="tex-math">\lambda_s\ll1</span>， <span class="tex-math tex-display">\begin{align*}
\ln\Xi&amp;=V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\sum_sF_{5/2}(\lambda_s)\simeq V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\sum_s\lambda_s\\
&amp;=V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}e^{\beta\mu}[1+2\cosh\beta\mu_BB]\\
N&amp;=\lambda\frac{\partial\ln\Xi}{\partial\lambda}=V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\sum_sF_{3/2}(\lambda_s)\\
&amp;\simeq V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\sum_se^{\beta\mu+\beta\mu_BBs}\\
&amp;=V\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}e^{\beta\mu}[1+2\cosh\beta\mu_BB]\\[4pt]
M&amp;=\frac{\partial\ln\Xi}{\partial\beta\mu_BB}=\frac{N}{V}\frac{2\sinh(\beta\mu_BB)}{1+2\cosh(\beta\mu_BB)}\simeq\frac{2N}{3V}\frac{\mu_BB}{k_BT}\\
\chi&amp;=\frac{\partial M}{\partial B}=\frac{2N}{3V}\frac{\mu_B}{k_BT}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>磁场很弱时发生 BEC，<span class="tex-math">\lambda_s\simeq1</span>， <span class="tex-math tex-display">\begin{align*}
N&amp;=V\Big(\frac{2\pi mk_BT_c}{h^2}\Big)^{3/2}3F_{3/2}(1)\\
T_c&amp;=\frac{h^2}{2\pi mk_B}\Big[\frac{n}{3F_{3/2}(1)}\Big]^{2/3}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>发生 BEC 后，处于自旋 <span class="tex-math">s</span> 激发态上的粒子数密度为 <span class="tex-math tex-display">\begin{align*}
n_{s,ex}&amp;\simeq\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}F_{3/2}(1)\\
&amp;=\Big(\frac{2\pi mk_BT_c}{h^2}\Big)^{3/2}F_{3/2}(1)\Big(\frac{T}{T_c}\Big)^3\\
&amp;=\frac{n}{3}\Big(\frac{T}{T_c}\Big)^{3/2}
\end{align*}</span> 处于 <span class="tex-math">s=1</span> 基态上的粒子数密度 <span class="tex-math tex-display">n_1=n-\sum_sn_{s,ex}=n\big[1-(T/T_c)^{3/2}\big]</span> 由于处在激发态上的三种粒子数近乎相同，对磁矩贡献为零。只有处于 <span class="tex-math">s=1</span> 基态上的粒子对磁矩有贡献，因此磁矩密度为 <span class="tex-math tex-display">M=n_1\mu_B=n\mu_B\big[1-(T/T_c)^{3/2}\big]</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p><span class="tex-math">N</span> 个无相互作用的自旋为 <span class="tex-math">1/2</span> 的费米子处在一个截面积为 <span class="tex-math">A</span>，高度为 <span class="tex-math">L</span> 的柱形容器里。考虑重力场的作用，动量为 <span class="tex-math">\mathbf{p}</span> 位置在 <span class="tex-math">\mathbf{r}</span> 的粒子能量为 <span class="tex-math">\varepsilon(\mathbf{r},\mathbf{p})=\mathbf{p}^2/2m+mgz</span>，其中 <span class="tex-math">m</span> 为粒子质量，<span class="tex-math">g</span> 为重力加速度，<span class="tex-math">0&lt;z&lt;L</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求费米能 <span class="tex-math">\varepsilon_F</span>，保留到 <span class="tex-math">mgL</span> 的最低非零项。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求零温下的内能。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求粒子数密度和高度 <span class="tex-math">z</span> 的关系 <span class="tex-math">n(z)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\varepsilon(\mathbf{r},\mathbf{p})&amp;=mgz+\mathbf{p}^2/2m\\
N&amp;=2\int\Theta[\varepsilon_F-\varepsilon(\mathbf{r},\mathbf{p})]\frac{d^3rd^3p}{h^3}\\
&amp;=\frac{4\pi A(2m)^{3/2}}{mgh^3}\int_0^{mgL}d\varepsilon_r\int_0^{\varepsilon_p}d\varepsilon_p\sqrt{\varepsilon_p}\,\Theta(\varepsilon_F-\varepsilon_r-\varepsilon_p)\\
&amp;=\frac{8\pi A(2m)^{3/2}}{3mgh^3}\int_0^{mgL}d\varepsilon_r\ (\varepsilon_F-\varepsilon_r)^{3/2}\\
&amp;=\frac{16\pi A(2m)^{3/2}}{15mgh^3}\Big[\varepsilon_F^{5/2}-(\varepsilon_F-mgL)^{5/2}\Big]\\
&amp;=\frac{16\pi(2m)^{3/2}}{15mgh^3}\varepsilon_F^{5/2}\Big\{1-\Big[1-\frac{5}{2}\frac{mgL}{\varepsilon_F}+\frac{15}{8}\frac{(mgL)^2}{\varepsilon_F^2}+\cdots\Big]\Big\}\\
&amp;=\frac{8\pi V(2m)^{3/2}}{3h^3}\varepsilon_F^{3/2}\Big[1-\frac{3}{4}\frac{mgL}{\varepsilon_F}\Big]\\
\varepsilon_F^0&amp;=\frac{h^2}{2m}\Big(\frac{3n}{8\pi}\Big)^{2/3}\\
\varepsilon_F^0&amp;=\varepsilon_F\Big[1-\frac{3mgL}{4\varepsilon_F}\Big]^{2/3}\simeq\varepsilon_F^0\Big[1+\frac{\Delta\varepsilon_F}{\varepsilon_F^0}\Big]\Big[1-\frac{mgL}{2\varepsilon_F^0}\Big]\\
\varepsilon_F&amp;=\varepsilon_F^0+mgL/2
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>内能 <span class="tex-math tex-display">\begin{align*}
U&amp;=2\int\Theta[\varepsilon_F-\varepsilon(\mathbf{r},\mathbf{p})]\varepsilon(\mathbf{r},\mathbf{p})\frac{d^3rd^3p}{h^3}\\
&amp;=\frac{4\pi A(2m)^{3/2}}{mgh^3}\int_0^{mgL}d\varepsilon_r\int_0^{\varepsilon_F-\varepsilon_r}\sqrt{\varepsilon_p}(\varepsilon_r+\varepsilon_p)\\
&amp;=\frac{4\pi A(2m)^{3/2}}{mgh^3}\int_0^{mgL}d\varepsilon_r\Big[\frac{2}{3}\varepsilon_r(\varepsilon_F-\varepsilon_r)^{3/2}+\frac{2}{5}(\varepsilon_F-\varepsilon_r)^{5/2}\Big]\\
&amp;=\frac{8\pi A(2m)^{3/2}}{3mgh^3}\int_0^{mgL}d\varepsilon_r\Big[\varepsilon_F(\varepsilon_F-\varepsilon_r)^{3/2}-\frac{2}{5}(\varepsilon_F-\varepsilon_r)^{5/2}\Big]\\
&amp;=\frac{8\pi A(2m)^{3/2}}{3mgh^3}\Big\{\frac{2}{5}\varepsilon_F[\varepsilon_F^{5/2}-(\varepsilon_F-mgL)^{5/2}]-\frac{4}{35}[\varepsilon_F^{7/2}-(\varepsilon_F-mgL)^{7/2}]\Big\}\\
&amp;\simeq\frac{16\pi A(2m)^{3/2}}{15mgh^3}\varepsilon_F^{7/2}\Big\{\frac{5}{2}\frac{mgL}{\varepsilon_F}-\frac{15(mgL)^2}{8\varepsilon_F^2}-\frac{2}{7}\Big[\frac{7mgL}{2\varepsilon_F}-\frac{35(mgL)^2}{8\varepsilon_F^2}\Big]\Big\}\\
&amp;=\frac{16\pi V(2m)^{3/2}}{15h^3}\varepsilon_F^{5/2}\Big[\frac{3}{2}-\frac{5mgL}{8\varepsilon_F}\Big]=\frac{3N\varepsilon_F^0}{5}\Big(\frac{\varepsilon_F}{\varepsilon_F^0}\Big)^{5/2}\Big[1-\frac{5}{12}\frac{mgL}{\varepsilon_F^0}\Big]\\
&amp;\simeq\frac{3}{5}N\varepsilon_F^0+\frac{NmgL}{2}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
n(z)&amp;=2\int\Theta[\varepsilon_F-\varepsilon(z,\mathbf{p})]d^3p/h^3\\
&amp;=\frac{4\pi(2m)^{3/2}}{h^3}\int\Theta(\varepsilon_F-mgz-\varepsilon_p)\varepsilon_p^{1/2}d\varepsilon_p\\
&amp;=\frac{8\pi(2m)^{3/2}}{3h^3}(\varepsilon_F-mgz)^{3/2}=\frac{8\pi(2m)^{3/2}}{3h^3}(\varepsilon_F^0)^{3/2}\Big(\frac{\varepsilon_F-mgz}{\varepsilon_F^0}\Big)^{3/2}\\
&amp;\simeq\frac{N}{V}\Big[1+\frac{mg(L/2-z)}{\varepsilon_F^0}\Big]^{3/2}\\
&amp;\simeq n\Big[1+\frac{3mg(L/2-z)}{2\varepsilon_F^0}\Big]
\end{align*}</span></p>
</dd>
</dl>
<p><strong>补充解答（2018～2019 期末第四题详细解答）</strong> <span class="tex-math tex-display">D:\ \left\{\begin{array}{c}
p\ge0\\
0\le z\le L\\
p^2/2m+mgz\le\varepsilon
\end{array}\right.</span> <span class="tex-math tex-display">\Omega(\varepsilon)=\textcolor{#c00}{2}\int_D\frac{d\boldsymbol{x}d\boldsymbol{p}}{h^3}=\frac{8\pi A}{3h^3}\int_Dd(p^3)dz</span> 1．对 <span class="tex-math">p</span> 积分：<span class="tex-math">0\le p\le\sqrt{2m(\varepsilon-mgz)}</span> <span class="tex-math tex-display">\Omega(\varepsilon)=\frac{8\pi A}{3h^3}(2m)^{\frac32}\int_{D_r}(\varepsilon-mgz)^{\frac32}dz</span> 积分限： <span class="tex-math tex-display">D_r:\ \begin{cases}0\le z\le L\\ mgz\le\varepsilon\end{cases}</span> (1). 如果 <span class="tex-math">\varepsilon\le mgL</span> <span class="tex-math tex-display">\Omega(\varepsilon)=\frac{8\pi A}{3h^3}(2m)^{\frac32}\int_0^{\varepsilon/mg}(\varepsilon-mgz)^{\frac32}dz=\frac{16\pi A(2m)^{\frac32}}{15mgh^3}\varepsilon^{\frac52}</span> (2). 如果 <span class="tex-math">\varepsilon&gt;mgL</span> <span class="tex-math tex-display">\Omega(\varepsilon)=\frac{8\pi A}{3h^3}(2m)^{\frac32}\int_0^{L}(\varepsilon-mgz)^{\frac32}dz=\frac{16\pi A(2m)^{\frac32}}{15mgh^3}\Big[\varepsilon^{\frac52}-(\varepsilon-mgL)^{\frac52}\Big]</span> 费米能 <span class="tex-math">\varepsilon_F</span> 满足： <span class="tex-math tex-display">\Omega(\varepsilon_F)=N</span> 一．求费米能</p>
<p>当 <span class="tex-math">\varepsilon\gg mgL</span> 时， <span class="tex-math tex-display">\begin{align*}
N&amp;=\frac{16\pi A(2m)^{\frac32}}{15mgh^3}\varepsilon_F^{\frac52}\bigg[1-\Big(1-\frac{mgL}{\varepsilon_F}\Big)^{\frac52}\bigg]\\
&amp;=\frac{16\pi\textcolor{#c00}{A}(2m)^{\frac32}}{15mgh^3}\varepsilon_F^{\frac52}\bigg\{1-\bigg[1-\frac52\frac{mgL}{\varepsilon_F}+\frac{15}{8}\Big(\frac{mgL}{\varepsilon_F}\Big)^2+\cdots\bigg]\bigg\}\\
&amp;=\frac{8\pi\textcolor{#c00}{V}(2m)^{\frac32}}{3h^3}\varepsilon_F^{\frac32}\Big(1-\frac34\frac{mgL}{\varepsilon_F}\Big)\tag{1}
\end{align*}</span> （注意 <span class="tex-math">V=SL</span>）</p>
<p>零级近似： <span class="tex-math tex-display">\begin{equation}
N=\frac{8\pi V(2m)^{\frac32}}{3h^3}(\varepsilon_F^0)^{\frac32}\tag{2}
\end{equation}</span> <span class="tex-math tex-display">\Rightarrow\quad\varepsilon_F^0=\Big(\frac{3N}{8\pi V}\Big)^{\frac23}\frac{h^2}{2m}</span> (1) 式化为： <span class="tex-math tex-display">\varepsilon_F=\varepsilon_F^0\Big(1-\frac34\frac{mgL}{\varepsilon_F}\Big)^{-\frac23}\approx\varepsilon_F^0+\frac12mgL</span> 二．求内能 <span class="tex-math tex-display">\Omega(\varepsilon)=\begin{cases}
\dfrac{16\pi A(2m)^{\frac32}}{15mgh^3}\varepsilon^{\frac52}, &amp; \text{when }\varepsilon\le mgL\\[10pt]
\dfrac{16\pi A(2m)^{\frac32}}{15mgh^3}\Big[\varepsilon^{\frac52}-(\varepsilon-mgL)^{\frac52}\Big], &amp; \text{when }\varepsilon&gt;mgL
\end{cases}</span> 态密度： <span class="tex-math tex-display">g(\varepsilon)=\frac{d\Omega(\varepsilon)}{d\varepsilon}=\begin{cases}
\dfrac{8\pi A(2m)^{\frac32}}{3mgh^3}\varepsilon^{\frac32}, &amp; \text{when }\varepsilon\le mgL\\[10pt]
\dfrac{8\pi A(2m)^{\frac32}}{3mgh^3}\Big[\varepsilon^{\frac32}-(\varepsilon-mgL)^{\frac32}\Big], &amp; \text{when }\varepsilon&gt;mgL
\end{cases}</span> 令 <span class="tex-math tex-display">C=\frac{8\pi A(2m)^{\frac32}}{3mgh^3}</span> 内能： <span class="tex-math tex-display">\begin{align*}
U&amp;=\int_0^{\varepsilon_F}\varepsilon g(\varepsilon)d\varepsilon\\
&amp;=\int_0^{mgL}C\varepsilon^{\frac52}d\varepsilon+\int_{mgL}^{\varepsilon_F}C\Big[\varepsilon^{\frac32}-(\varepsilon-mgL)^{\frac32}\Big]\varepsilon d\varepsilon\\
&amp;=\int_0^{\varepsilon_F}C\varepsilon^{\frac52}d\varepsilon-\int_{mgL}^{\varepsilon_F}C(\varepsilon-mgL)^{\frac32}(\varepsilon-mgL+mgL)d\varepsilon\\
&amp;=\frac27C\varepsilon_F^{\frac72}-\int_{mgL}^{\varepsilon_F}C(\varepsilon-mgL)^{\frac32}(\varepsilon-mgL)d(\varepsilon-mgL)-\int_{mgL}^{\varepsilon_F}CmgL(\varepsilon-mgL)^{\frac32}d\varepsilon\\
&amp;=\frac27C\varepsilon_F^{\frac72}-\frac27C(\varepsilon_F-mgL)^{\frac72}-\frac25CmgL(\varepsilon_F-mgL)^{\frac52}\\
&amp;=\frac27C\Big(\varepsilon_F^0+\frac12mgL\Big)^{\frac72}-\frac27C\Big(\varepsilon_F^0-\frac12mgL\Big)^{\frac72}-\frac25CmgL\Big(\varepsilon_F^0-\frac12mgL\Big)^{\frac52}\\
&amp;=\frac27C(\varepsilon_F^0)^{\frac72}\bigg[1+\frac74\frac{mgL}{\varepsilon_F^0}+\frac{35}{32}\Big(\frac{mgL}{\varepsilon_F^0}\Big)^2\bigg]-\frac27C(\varepsilon_F^0)^{\frac72}\bigg[1+\frac74\frac{mgL}{\varepsilon_F^0}+\frac{35}{32}\Big(\frac{mgL}{\varepsilon_F^0}\Big)^2\bigg]\text{（原文如此）}\\
&amp;\qquad-\frac25CmgL(\varepsilon_F^0)^{\frac52}\Big(1-\frac45\frac{mgL}{\varepsilon_F^0}\Big)\text{（原文如此）}\\
&amp;=\frac35CmgL(\varepsilon_F^0)^{\frac52}+\frac12CmgL(\varepsilon_F^0)^{\frac52}\cdot\frac{mgL}{\varepsilon_F^0}
\end{align*}</span> 由 (2) 式，<span class="tex-math">N=CmgL(\varepsilon_F^0)^{\frac32}</span>，因此： <span class="tex-math tex-display">U=\frac35N\varepsilon_F^0+\frac12NmgL</span> 第三问不能用态密度做． <span class="tex-math tex-display">n=\textcolor{#c00}{2}\int_{D_p}\frac{d\boldsymbol{p}}{h^3}</span> 积分限： <span class="tex-math tex-display">D_p:\ 0\le\frac{p^2}{2m}\le\varepsilon_F-mgz</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>用如下简化模型考虑 DNA。一条 DNA 由 <span class="tex-math">N</span> 对碱基组成，它只能从一头打开，即只有前面的 <span class="tex-math">p-1</span> 个碱基对相继打开后，第 <span class="tex-math">p</span> 个才能打开。碱基对只能以一种方式结合在一起，此时能量为零；打开一个碱基对需要消耗能量 <span class="tex-math">\varepsilon</span>（<span class="tex-math">&gt;0</span>），打开后每个碱基可能处于 <span class="tex-math">G</span>（<span class="tex-math">G&gt;1</span>）个不同的状态。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求打开 <span class="tex-math">p</span> 个碱基对时需要的能量 <span class="tex-math">E_p</span> 和简并度 <span class="tex-math">\Omega_p</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求温度为 <span class="tex-math">T</span> 时，DNA 的正则配分函数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求打开的碱基对的平均个数 <span class="tex-math">\bar{p}</span> 和涨落。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在热力学极限下，即 <span class="tex-math">N\to\infty</span>，体系能否发生相变？如果可以发生相变，求发生相变的温度 <span class="tex-math">T_c</span> 和相变潜热。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
E_p&amp;=p\varepsilon\\
\Omega_p&amp;=G^{2p}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
Z&amp;=\sum_p\Omega_pe^{-\beta E_p}=\sum_{p=0}^{N}G^{2p}e^{-\beta p\varepsilon}=\sum_{p=0}^{N}\lambda^p\qquad\qquad\lambda=G^2e^{-\beta\varepsilon}\\
&amp;=\frac{1-\lambda^{N+1}}{1-\lambda}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\overline{p}&amp;=\frac1Z\sum_{p=0}^{N}p\lambda^p=\frac1Z\lambda\frac{\partial}{\partial\lambda}\sum_{p=0}^{N}\lambda^p\\
&amp;=\frac1Z\lambda\frac{\partial Z}{\partial\lambda}=\lambda\frac{\partial\ln Z}{\partial\lambda}=\frac{\partial\ln Z}{\partial\ln\lambda}\\
&amp;=(N+1)\frac{\lambda^{N+1}}{\lambda^{N+1}-1}-\frac{\lambda}{\lambda-1}\\
\overline{p^2}&amp;=\frac1Z\sum_{p=0}^{N}p^2\lambda^p=\frac1Z\frac{\partial^2Z}{\partial(\ln\lambda)^2}\\
&amp;=\frac{\partial^2\ln Z}{\partial(\ln\lambda)^2}+\overline{p}^2\\
\Delta p^2&amp;=\frac{\partial^2\ln Z}{\partial(\ln\lambda)^2}=\lambda\frac{\partial\overline{p}}{\partial\lambda}\\
&amp;=-(N+1)^2\frac{\lambda^{N+1}}{(\lambda^{N+1}-1)^2}+\frac{\lambda}{(\lambda-1)^2}
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math tex-display">\overline{p}=\begin{cases}
N-1/(\lambda-1)\simeq N &amp; \lambda&gt;1\\[6pt]
\lambda/(1-\lambda)\simeq0 &amp; \lambda&lt;1
\end{cases}</span> 因此相变温度在 <span class="tex-math">1=\lambda_c=G^2e^{-\varepsilon/(k_BT_c)}</span>，<span class="tex-math">T_c=\dfrac{\varepsilon}{2k_B\ln G}</span>。 <span class="tex-math tex-display">\begin{align*}
S/k_B&amp;=\ln Z+\beta U=\ln Z+\beta\overline{p}\varepsilon\\
&amp;=\ln\frac{1-\lambda^{N+1}}{1-\lambda}+\beta\varepsilon\Big[(N+1)\frac{\lambda^{N+1}}{\lambda^{N+1}-1}-\frac{\lambda}{\lambda-1}\Big]\\
&amp;=\begin{cases}
N\ln\lambda+N\beta\varepsilon=2N\ln G &amp; \lambda&gt;1\\
0 &amp; \lambda&lt;1
\end{cases}\\
L&amp;=T\Delta S=2Nk_BT_c\ln G=N\varepsilon
\end{align*}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
