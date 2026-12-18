---
title: "2024 年秋季学期理论力学第一次期中试卷（袁业飞班）及参考解答"
---

# 2024 年秋季学期理论力学第一次期中试卷（袁业飞班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2024-fall-midterm1-yyf) / [答案](/physics/theoretical-mechanics/2024-fall-midterm1-yyf-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2024-fall-midterm1-yyf-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2024-fall-midterm1-yyf-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2024-fall-midterm1-yyf/2024-fall-midterm1-yyf.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2024-fall-midterm1-yyf-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2024-fall-midterm1-yyf-2.pdf)

</div>

## 一、变分法与莫陪督原理（25 分）

<div class="exam-body" v-pre>
<p>莫陪督原理说给定空间中的两个点 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>，能量（守恒）为 <span class="tex-math">E</span> 的粒子的轨道由以下的作用量取极值决定； <span class="tex-math tex-display">S=\int_A^B p(x,y,z)\,\mathrm{d}s=\int_A^B\sqrt{2m\bigl(E-V(x,y,z)\bigr)}\,\mathrm{d}s</span> 其中 <span class="tex-math">V</span> 为粒子的势能，<span class="tex-math">s</span> 为粒子轨道的长度. 考虑粒子在万有引力场中的抛体运动，其中 <span class="tex-math">x</span> 为水平坐标，<span class="tex-math">y</span> 为垂向坐标（垂直向上），粒子的势能函数为 <span class="tex-math">V=mgy</span>. 试根据变分原理 <span class="tex-math">\delta S=0</span>，得到欧拉-拉格朗日方程以及轨道满足的方程，进一步积分得到粒子的运动轨道.</p>
<p><strong>【解答】</strong> 将 <span class="tex-math">V=mgy</span> 代入作用量，发现作用量仅为 <span class="tex-math">y</span> 坐标的泛函： <span class="tex-math tex-display">S[y]=\int_A^B\sqrt{2m(E-mgy)}\,\mathrm{d}s</span> 故其变分可以表示为 <span class="tex-math tex-display">\begin{align*}
\delta S&amp;=S[y+\delta y]-S[y]\\
&amp;=\int_A^B\Bigl[\sqrt{2m(E-mgy)}-\sqrt{2m\bigl(E-mg(y+\delta y)\bigr)}\Bigr]\,\mathrm{d}s\\
&amp;=\int_A^B\left(\frac{\mathrm{d}}{\mathrm{d}y}\sqrt{2m(E-mgy)}\right)\delta y\,\mathrm{d}s\\
&amp;=\int_A^B\left(-mg\sqrt{\frac{m}{2(E-mgy)}}\right)\delta y\,\mathrm{d}s
\end{align*}</span> （原卷所附解答至此为止。）</p>
</div>

## 二、最小作用量原理（25 分）

<div class="exam-body" v-pre>
<p>讨论相空间中的最小作用量原理. 相空间就是由系统的广义坐标 <span class="tex-math">(q_\alpha)</span> 和正则动量 <span class="tex-math">(p_\alpha)</span> 张成的 <span class="tex-math">2s</span> 为流形（空间）. 假定系统的哈密顿量为 <span class="tex-math">H=H(q_\alpha,p_\alpha,t)</span>，引入如下作用量： <span class="tex-math tex-display">S[q_\alpha,p_\alpha]\equiv\int_{t_0}^{t_1}(\dot q_\alpha p_\alpha-H)\,\mathrm{d}t</span> 即 <span class="tex-math">S[q_\alpha,p_\alpha]</span> 是定义在向空间的泛函. 分别对 <span class="tex-math">q_\alpha,p_\alpha</span> 变分： <span class="tex-math tex-display">q_\alpha\to q_\alpha+\delta q_\alpha,\qquad p_\alpha\to p_\alpha+\delta p_\alpha</span> 这里 <span class="tex-math">\delta q_\alpha</span> 与 <span class="tex-math">\delta p_\alpha</span> 是独立的. 系统的初值和终值条件分别为 <span class="tex-math">\delta q_\alpha(t_0)=0</span>, <span class="tex-math">\delta q_\alpha(t_1)=0</span>. 试根据最小作用量原理推导出系统的动力学方程. 请问：为什么我们不需要 <span class="tex-math">\delta p_\alpha(t_0)=0</span>, <span class="tex-math">\delta p_\alpha(t_1)=0</span> 这样的初值和终值条件？</p>
<p><strong>【解答】</strong> 直接对作用量 <span class="tex-math">S</span> 进行变分： <span class="tex-math tex-display">\begin{align*}
\delta S&amp;=\int_{t_0}^{t_1}\Bigl\{(\dot q_\alpha+\delta\dot q_\alpha)(p_\alpha+\delta p_\alpha)-H(q_\alpha+\delta q_\alpha,p_\alpha+\delta p_\alpha,t)-\bigl[\dot q_\alpha p_\alpha-H(q_\alpha,p_\alpha,t)\bigr]\Bigr\}\,\mathrm{d}t\\
&amp;=\int_{t_0}^{t_1}\left[\left(-\dot p_\alpha-\frac{\partial H}{\partial q_\alpha}\right)\delta q_\alpha+\left[q_\alpha-\frac{\partial H}{\partial p_\alpha}\right]\delta p_\alpha+\frac{\mathrm{d}}{\mathrm{d}t}(\delta q_\alpha p_\alpha)\right]\,\mathrm{d}t
\end{align*}</span> 考虑边界条件 <span class="tex-math">\delta q_\alpha(t_0)=0</span>, <span class="tex-math">\delta q_\alpha(t_1)=0</span>，最终得到： <span class="tex-math tex-display">\delta S\simeq\int_{t_0}^{t_1}\left[\left(-\dot p_\alpha-\frac{\partial H}{\partial q_\alpha}\right)\delta q_\alpha+q_\alpha-\frac{\partial H}{\partial p_\alpha}\delta p_\alpha\right]\,\mathrm{d}t</span> 为满足 <span class="tex-math">\delta S=0</span>，应有： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial H}{\partial q_\alpha}=-\dot p_\alpha\\[2ex]
\dfrac{\partial H}{\partial p_\alpha}=q_\alpha
\end{cases}</span> <span class="tex-math">\delta S</span> 的被积函数中对时间的全导数项（边界项）为 <span class="tex-math">\delta q_\alpha p_\alpha</span>，故无需考虑 <span class="tex-math">\delta p_\alpha</span> 的边界条件.</p>
</div>

## 三、拉格朗日力学（25 分）

<div class="exam-body" v-pre>
<p>讨论行星在球对称太阳引力场中的运动. 在牛顿力学框架内，为了模拟广义相对论效应，Paczynski &amp; Witta (1980) 提出著名的牛顿势： <span class="tex-math tex-display">V(r)=-\frac{GM_\odot}{r-R_s}</span> 其中 <span class="tex-math">R_s\equiv 2GM_\odot/c^2</span> 为太阳的 Schwarzschild 半径.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出行星的拉格朗日量，并根据欧拉-拉格朗日方程得到行星运动的动力学方程；</p>
<p><strong>【解答】</strong> 考虑在球坐标 <span class="tex-math">\{r,\phi,\theta\}</span> 中描述行星的运动，则行星的拉格朗日量： <span class="tex-math tex-display">\begin{align*}
\mathcal{L}&amp;=\frac12 m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2\right)-mV(r)\\
&amp;=\frac12 m\left(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2\right)+\frac{GmM_\odot}{r-\frac{2GM_\odot}{c^2}}
\end{align*}</span> Euler-Lagrange Eq.: <span class="tex-math tex-display">\begin{gather*}
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot r}=\frac{\partial\mathcal{L}}{\partial r}\Longrightarrow\ddot r=r(\dot\theta^2+\sin^2\theta\,\dot\phi^2)-\frac{GM_\odot}{(r-R_s)^2}\\
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot\theta}=\frac{\partial\mathcal{L}}{\partial\theta}\Longrightarrow 2r\dot r\dot\theta+r^2\ddot\theta=r^2\dot\phi^2\sin\theta\cos\theta\\
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot\phi}=\frac{\partial\mathcal{L}}{\partial\phi}\Longrightarrow\frac{\mathrm{d}(r^2\sin^2\theta\,\dot\phi)}{\mathrm{d}t}=0
\end{gather*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>得到所有的首积分（运动积分），以及径向运动的等效势，大致画出角动量不为零时等效势的示意图.</p>
</dd>
</dl>
</div>

## 四、运动积分与对称性（25 分）

<div class="exam-body" v-pre>
<p>一维谐振子的拉格朗日量为： <span class="tex-math tex-display">L=\frac12 m\dot x^2-\frac12 m\omega^2x^2</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>验证在如下的双参数 <span class="tex-math">(A,B)</span> 变换下， <span class="tex-math tex-display">x'=x+A\sin\omega t+B\cos\omega t</span> 系统的作用量不变（对称性！）；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用以上发现的对称定找到系统的两个运动积分，并解释他们的物理含义；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用以上的两个运动积分，写出谐振子的解：<span class="tex-math">x=x(t)</span>.</p>
</dd>
</dl>
</div>
