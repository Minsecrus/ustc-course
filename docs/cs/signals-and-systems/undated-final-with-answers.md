---
title: "信号与系统期末试卷（年份不详，部分题目）及参考解答"
---

# 信号与系统期末试卷（年份不详，部分题目）及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/undated-final) / [答案](/cs/signals-and-systems/undated-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-final-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-final/undated-final.tex) · [🗂️ 原合集（第 17-19,30-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

<div class="exam-body" v-pre>
<p><em>说明：本卷来源于 2020.6.4 习题课讲解幻灯片，原卷不完整，仅保留了以下几道题（一、3，一、4，一、6，一、7，四），题号沿用原卷编号。</em></p>
</div>

## 一、

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>已知信号 <span class="tex-math">x(t)</span> 的傅里叶频谱 <span class="tex-math">X(j\omega)</span> 如图 1.3 所示，试求 <span class="tex-math">x(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1.3</p>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
X'(j\omega)&amp;=u(\omega+1)-2u(\omega)+u(\omega-1)\xrightarrow{\ \mathrm{CFT}^{-1}\ }-jtx(t),\\
X''(j\omega)&amp;=\delta(\omega+1)-2\delta(\omega)+\delta(\omega-1)\xrightarrow{\ \mathrm{CFT}^{-1}\ }-t^2x(t).
\end{aligned}</span> 由于 <span class="tex-math">\mathrm e^{j\omega_0t}\xrightarrow{\ \mathrm{CFT}\ }2\pi\delta(\omega-\omega_0)</span>， <span class="tex-math tex-display">\delta(\omega+1)-2\delta(\omega)+\delta(\omega-1)\xrightarrow{\ \mathrm{CFT}^{-1}\ }\frac{1}{2\pi}(\mathrm e^{-jt}-2+\mathrm e^{jt})=\frac{\cos t-1}{\pi},</span> 所以 <span class="tex-math tex-display">x(t)=\frac{1-\cos t}{\pi t^2}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>差分方程 <span class="tex-math">y[n]-0.5y[n-1]=x[n]</span> 描述一个起始松弛的离散时间系统，试求当输入信号 <span class="tex-math">x[n]=1+(-1)^n</span>，<span class="tex-math">-\infty&lt;n&lt;\infty</span> 时系统的输出 <span class="tex-math">y[n]</span>。</p>
<p><strong>【解答】</strong> 频率响应 <span class="tex-math">H(\mathrm e^{j\Omega})=1/(1-0.5\mathrm e^{-j\Omega})</span>，且 <span class="tex-math">\mathrm e^{j\Omega_0n}\xrightarrow{\ H(\mathrm e^{j\Omega})\ }H(\mathrm e^{j\Omega_0})\mathrm e^{j\Omega_0n}</span>。</p>
<p><span class="tex-math">x[n]=1+(-1)^n=\mathrm e^{j0n}+\mathrm e^{j\pi n}</span>，故 <span class="tex-math tex-display">y[n]=H(\mathrm e^{j0})\mathrm e^{j0n}+H(\mathrm e^{j\pi})\mathrm e^{j\pi n}
=\frac{1}{1-0.5}\cdot1+\frac{1}{1-0.5\mathrm e^{-j\pi}}\cdot(-1)^n=2+\frac23(-1)^n.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>某一个实的连续时间因果稳定系统具有最小相移，其频率响应 <span class="tex-math">H(\omega)</span> 满足关系 <span class="tex-math tex-display">|H(\omega)|^2=\frac{\omega^2+9}{\omega^4+5\omega^2+4},</span> 试求系统函数 <span class="tex-math">H(s)</span>，并概画出零极点图和收敛域。</p>
<p><strong>【解答】</strong> 由于实系统的频谱响应满足共轭对称性，即 <span class="tex-math">H^*(\omega)=H(-\omega)</span>，则 <span class="tex-math">|H(\omega)|^2=H(\omega)H^*(\omega)=H(\omega)H(-\omega)</span>。</p>
<p>由于系统稳定，<span class="tex-math">H(\omega)=H(s)\big|_{s=j\omega}</span>，得到 <span class="tex-math">|H(s)|^2=H(s)H(-s)</span>。所以 <span class="tex-math tex-display">|H(s)|^2=\frac{9-s^2}{4-5s^2+s^4}=\frac{(3-s)(3+s)}{(s+2)(s-2)(s+1)(s-1)}
=\frac{3+s}{(s+2)(s+1)}\cdot\frac{3-s}{(-s+2)(-s+1)}.</span> 取左半平面的零极点（最小相移），得到 <span class="tex-math tex-display">H(s)=\frac{s+3}{(s+2)(s+1)}.</span> 系统因果，所以收敛域为 <span class="tex-math">\operatorname{Re}\{s\}&gt;-1</span>。零点 <span class="tex-math">s=-3</span>，极点 <span class="tex-math">s=-1,-2</span>：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)=\dfrac{\sin(\pi t)}{\pi t}</span>，<span class="tex-math">y(t)=\Bigl[\dfrac{\sin(\pi t/2)}{\pi t}\Bigr]^2</span>，求 <span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的互相关函数 <span class="tex-math">R_{xy}(t)</span>。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">y(t)</span> 是实偶函数，所以 <span class="tex-math">R_{xy}(t)=x(t)*y^*(-t)=x(t)*y(t)</span>，<span class="tex-math">\mathcal F\{R_{xy}(t)\}=X(j\omega)Y(j\omega)</span>。 <span class="tex-math tex-display">x(t)=\frac{\sin\pi t}{\pi t}\xrightarrow{\ \mathrm{CFT}\ }X(j\omega)=\begin{cases}1,&amp;-\pi&lt;\omega&lt;\pi,\\0,&amp;\text{else},\end{cases}</span> <span class="tex-math tex-display">y_0(t)=\frac{\sin(\pi t/2)}{\pi t}\xrightarrow{\ \mathrm{CFT}\ }Y_0(j\omega)=\begin{cases}1,&amp;-\pi/2&lt;\omega&lt;\pi/2,\\0,&amp;\text{else},\end{cases}</span> <span class="tex-math tex-display">y(t)=y_0(t)\times y_0(t)\xrightarrow{\ \mathrm{CFT}\ }Y(j\omega)=Y_0(j\omega)*Y_0(j\omega)/2\pi
=\begin{cases}(\omega+\pi)/2\pi,&amp;-\pi&lt;\omega&lt;0,\\-(\omega-\pi)/2\pi,&amp;0&lt;\omega&lt;\pi,\\0,&amp;\text{else}.\end{cases}</span> 因此 <span class="tex-math">X(j\omega)Y(j\omega)=Y(j\omega)</span>， <span class="tex-math tex-display">R_{xy}(t)=\mathcal F^{-1}\{Y(j\omega)\}=y(t)=\Bigl[\frac{\sin(\pi t/2)}{\pi t}\Bigr]^2.</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>某一个稳定的 LTI 系统，已知其系统函数 <span class="tex-math">H(z)</span> 的零点为 <span class="tex-math">z_1=-4</span>，<span class="tex-math">z_2=2</span>，极点为 <span class="tex-math">p_1=-0.25</span>，<span class="tex-math">p_2=0.5</span>。而且该系统对于常数序列的放大系数为 <span class="tex-math">-1</span>。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统所对应的差分方程，给出它由一阶系统级联实现的方框图；（4 分）</p>
<p><strong>【解答】</strong> 系统函数 <span class="tex-math">H(z)=A\dfrac{1+4z^{-1}}{1+\frac14z^{-1}}\cdot\dfrac{1-2z^{-1}}{1-\frac12z^{-1}}</span>。系统稳定，所以收敛域为 <span class="tex-math">|z|&gt;\frac12</span>。</p>
<p>系统对常数序列的放大系数为 <span class="tex-math">-1</span>，将 <span class="tex-math">z=1</span> 代入 <span class="tex-math">H(z)</span>，得到 <span class="tex-math">A=\frac18</span>， <span class="tex-math tex-display">H(z)=\frac{1+2z^{-1}-8z^{-2}}{8-2z^{-1}-z^{-2}}.</span> 所以差分方程为 <span class="tex-math">8y[n]-2y[n-1]-y[n-2]=x[n]+2x[n-1]-8x[n-2]</span>，即 <span class="tex-math tex-display">y[n]-\tfrac14y[n-1]-\tfrac18y[n-2]=\tfrac18x[n]+\tfrac14x[n-1]-x[n-2].</span> 一阶系统级联实现：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>概画该系统的幅频响应特性曲线和相频响应特性曲线；（6 分）</p>
<p><strong>【解答】</strong> 系统的两对零极点 <span class="tex-math">\{z_1=-4,\ p_1=-\frac14\}</span>，<span class="tex-math">\{z_2=2,\ p_2=\frac12\}</span> 都是关于原点（单位圆）成反比例对称，所以系统是一个全通系统，<span class="tex-math">|H(\mathrm e^{j\Omega})|=1</span>。利用几何求值法，<span class="tex-math">\Omega=0</span> 时 <span class="tex-math">\varphi(\Omega)=\pi</span>，<span class="tex-math">\Omega=\pi</span> 时 <span class="tex-math">\varphi(\Omega)=-\pi</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x[n]=(0.5)^{n-3}u[n]</span> 时，已知 <span class="tex-math">y[0]=-4</span>，<span class="tex-math">y[-1]=8</span>，求该系统的零输入响应 <span class="tex-math">y_{zi}[n]</span> 和零状态响应 <span class="tex-math">y_{zs}[n]</span>。（10 分）</p>
<p><strong>【解答】</strong> 对差分方程两边取单边 <span class="tex-math">z</span> 变换，输入信号是因果信号，则 <span class="tex-math tex-display">\begin{aligned}
&amp;Y_u(z)-\tfrac14\bigl(Y_u(z)z^{-1}+y[-1]\bigr)-\tfrac18\bigl(Y_u(z)z^{-2}+y[-1]z^{-1}+y[-2]\bigr)\\
&amp;\qquad=\tfrac18X_u(z)+\tfrac14X_u(z)z^{-1}-X_u(z)z^{-2},\\
&amp;Y_u(z)=\frac{\frac18+\frac14z^{-1}-z^{-2}}{1-\frac14z^{-1}-\frac18z^{-2}}X_u(z)
+\frac{\frac14y[-1]+\frac18y[-2]+\frac18y[-1]z^{-1}}{1-\frac14z^{-1}-\frac18z^{-2}}.
\end{aligned}</span> 利用前推求得 <span class="tex-math tex-display">y[-2]=8y[0]-2y[-1]-x[0]+2x[-1]+8x[-2]=8\times(-4)-2\times8-8=-56.</span> 所以 <span class="tex-math tex-display">\begin{aligned}
Y_{uzi}(z)&amp;=\frac{-5+z^{-1}}{1-\frac14z^{-1}-\frac18z^{-2}}=\frac{-5+z^{-1}}{(1-\frac12z^{-1})(1+\frac14z^{-1})}
=\frac{-2}{1-\frac12z^{-1}}+\frac{-3}{1+\frac14z^{-1}},\\
Y_{uzs}(z)&amp;=\frac{\frac18(1+2z^{-1}-8z^{-2})}{1-\frac14z^{-1}-\frac18z^{-2}}\cdot\frac{8}{1-\frac12z^{-1}}
=\frac{34}{1-\frac12z^{-1}}+\frac{-18}{(1-\frac12z^{-1})^2}+\frac{-15}{1+\frac14z^{-1}}.
\end{aligned}</span> 因此 <span class="tex-math tex-display">\begin{aligned}
y_{zi}[n]&amp;=-2\bigl(\tfrac12\bigr)^nu[n]-3\bigl(-\tfrac14\bigr)^nu[n],\\
y_{zs}[n]&amp;=34\bigl(\tfrac12\bigr)^nu[n]-18(n+1)\bigl(\tfrac12\bigr)^nu[n]-15\bigl(-\tfrac14\bigr)^nu[n].
\end{aligned}</span></p>
</dd>
</dl>
</div>
