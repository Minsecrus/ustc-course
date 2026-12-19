---
title: "2015 年春季学期热学第二次测验试卷参考解答"
---

# 2015 年春季学期热学第二次测验试卷参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2015-spring-test2) / **答案** / [试题+答案](/physics/thermal-physics/2015-spring-test2-with-answers) · [下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2015-spring-test2-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2015-spring-test2/2015-spring-test2.tex)

</div>

## 题 1（选择题，共 15 小题，每小题 2 分）

<div class="exam-body" v-pre>
<p>本题共有如下 15 道小题，均为选择题，每小题 2 分。请在每一小题各选项前的（）中填上你认为正确的选项。</p>
<dl class="exam-list">
<dt><span>1.1</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>1.2</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.3</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.4</span></dt>
<dd>
<p>B 或 D（本小题 B、D 选了一个即算对）</p>
</dd>
<dt><span>1.5</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.6</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.7</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.8</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.9</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.10</span></dt>
<dd>
<p>A<span class="exam-errata">（勘误：绝热自由膨胀 <span class="tex-math">\Delta U=0</span>、<span class="tex-math">\Delta S&gt;0</span>，应为 D）</span></p>
</dd>
<dt><span>1.11</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>1.12</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>1.13</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.14</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.15</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 题 2（25 分）

<div class="exam-body" v-pre>
<p>(1) 根据 Clausius 不等式，热机经历一个循环， <span class="tex-math tex-display">\sum_i \frac{Q_i}{T_i}\le 0 \tag{1}</span> 其中 <span class="tex-math">Q_i</span> 为热机从温度为 <span class="tex-math">T_i</span> 的热源吸收的热量（吸热时 <span class="tex-math">Q_i</span> 为正，放热时 <span class="tex-math">Q_i</span> 负）。若设 <span class="tex-math">Q_j</span> 为热机从温度为 <span class="tex-math">T_j</span> 的热源吸收的热量，<span class="tex-math">Q_k</span> 为热机从温度为 <span class="tex-math">T_k</span> 的热源放出的热量，<span class="tex-math">Q_j</span>、<span class="tex-math">Q_k</span> 都为正，则上式可以改写为 <span class="tex-math tex-display">\sum_j \frac{Q_{1j}}{T_j}\le \sum_k \frac{Q_{2k}}{T_k} \tag{2}</span></p>
<p>按题意，在热机从其中吸取热量的热源中，最高温度为 <span class="tex-math">T_1</span>；在热机从其中放出热量的热源中，最低温度为 <span class="tex-math">T_2</span>。也就是 <span class="tex-math">T_j\le T_1</span>，<span class="tex-math">T_2\le T_k</span>，这样 <span class="tex-math tex-display">\frac{1}{T_1}\sum_j Q_{1j}\le \sum_j\frac{Q_{1j}}{T_j}\le\sum_k\frac{Q_{2k}}{T_k}\le\frac{1}{T_2}\sum_k Q_k \tag{3}</span> 也就有 <span class="tex-math tex-display">\frac{\sum\limits_j Q_{1j}}{\sum\limits_k Q_{2k}}\ge\frac{T_2}{T_1} \tag{4}</span> <span class="exam-errata">（勘误：由 (3) 应得 <span class="tex-math">\frac{\sum_k Q_{2k}}{\sum_j Q_{1j}}\ge\frac{T_2}{T_1}</span>；且 (3) 最右端 <span class="tex-math">Q_k</span> 应为 <span class="tex-math">Q_{2k}</span>）</span></p>
<p>按热力学第一定律，热机在该循环中对外所做的功为 <span class="tex-math tex-display">W'=\sum_j Q_{1j}-\sum_k Q_{2k} \tag{5}</span> 则热机效率满足 <span class="tex-math tex-display">\eta=\frac{W'}{\sum\limits_j Q_{1j}}=1-\frac{\sum\limits_j Q_{1j}}{\sum\limits_k Q_{2k}}\le 1-\frac{T_2}{T_1} \tag{6}</span> <span class="exam-errata">（勘误：中间项分式倒置，应为 <span class="tex-math">1-\frac{\sum_k Q_{2k}}{\sum_j Q_{1j}}</span>）</span></p>
<p>(2) 考虑任意一个可逆的循环，在温熵图上可由如图[图暂略]<span class="exam-note">（注：原解答此处缺图）</span>的封闭曲线 C 表示。设曲线 C 上最高温度为 <span class="tex-math">T_1</span>，最低温度为 <span class="tex-math">T_2</span>，与 <span class="tex-math">T_1</span>、<span class="tex-math">T_2</span> 等温线的交点（切点）分别为 a、c；设曲线 C 上熵最小值为 <span class="tex-math">S_1</span>，熵最大值为 <span class="tex-math">S_2</span>，与 <span class="tex-math">S_1</span>、<span class="tex-math">S_2</span> 等熵线的交点（切点）分别为 d、b。</p>
<p>这个循环中封闭曲线 C 上相应的 dab 段为吸热，吸热 <span class="tex-math">Q_1</span> 为该曲线到 <span class="tex-math">S</span> 轴所围的面积 <span class="tex-math">A_1</span>，而封闭曲线 C 上相应的 bcd 段为放热，放热 <span class="tex-math">Q_2</span> 为该曲线到 <span class="tex-math">S</span> 轴所围的面积 <span class="tex-math">A_2</span>。这样封闭曲线 C 循环的效率为 <span class="tex-math tex-display">\eta=\frac{Q_1-Q_2}{Q_1}=1-\frac{Q_2}{Q_1}=1-\frac{A_2}{A_1} \tag{7}</span> 从图中看出， <span class="tex-math tex-display">A_2\ge T_2\left(S_2-S_1\right),\quad A_1\le T_1\left(S_2-S_1\right) \tag{8}</span> 这样 <span class="tex-math tex-display">\eta=1-\frac{A_2}{A_1}\le 1-\frac{T_2\left(S_2-S_1\right)}{T_1\left(S_2-S_1\right)}=1-\frac{T_2}{T_1} \tag{9}</span> 也就是 <span class="tex-math tex-display">\eta\le 1-\frac{T_2}{T_1} \tag{10}</span></p>
<p>对于不可逆循环，把循环用等熵线划分，每个区间足够小而使得热机从其中吸取热量的热源中以及从其中放出热量的热源的温度 <span class="tex-math">T_{1j}</span>、<span class="tex-math">T_{2k}</span> 都是恒定，即对于该小分区相应的微循环，由高温 <span class="tex-math">T_{1j}</span> 与低温 <span class="tex-math">T_{2k}</span> 两个微过程（不一定可逆）和两条绝热线对应的绝热过程（可逆）组成，而热机的整个循环等价地看作由全体这样的微循环总的合成结果。对于不可逆循环，存在某个（或者某些）微循环，其中的高温 <span class="tex-math">T_{1j}</span> 微过程或低温 <span class="tex-math">T_{2k}</span> 微过程不可逆，按 Carnot 定理，该微循环的效率一定小于同样的高温 <span class="tex-math">T_{1j}</span> 或低温 <span class="tex-math">T_{2k}</span> 可逆的微过程加上绝热线的可逆微过程组成的微循环（微 Carnot 循环）的效率。因而整个循环效率小于可逆循环的效率，因此对于不可逆循环必有 <span class="tex-math tex-display">\eta&lt;1-\frac{T_2}{T_1} \tag{11}</span></p>
<p>[说明] 本题第 (2) 小题是作业题，同学们都做过。然而大家卷子上做的都不完全，看不到有对不可逆循环的情形加以正确讨论的，缺少这一讨论，对解题来说就是存在漏洞。本题的答题情况反映了同学平时作业存在不足，平时作业存在漏洞，一直带到考试当中。</p>
<p>熵是热力学的核心，也有人说它是热力学的灵魂，本来在教材中它是通过 Clausius 等式定义的，借助于熵也可以解决和讨论很多问题。然而对本题来说，比起借助于熵，用 Clausius 不等式证明其实更简捷，可逆与不可逆两种情形统一处理。有时对一些问题，尝试回到起初，回到本原，将更有助于问题的解决。</p>
</div>

## 题 3（25 分）

<div class="exam-body" v-pre>
<p>Maxwell 速度分布函数与速度方向无关，各向同性，速度空间体积元对立体角积分给出 Maxwell 速率分布函数 <span class="tex-math tex-display">f(v)=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}\mathrm{e}^{-\frac12 mv^2/kT}v^2 \tag{1}</span> 令 <span class="tex-math">v_p=\sqrt{2kT/m}</span>（最概然速率），并引入 <span class="tex-math tex-display">u=\frac{v}{v_p},\quad v=v_p u \tag{2}</span> 而 <span class="tex-math">\mathrm{d}v=v_p\,\mathrm{d}u</span>。从而 <span class="tex-math tex-display">f(v)\,\mathrm{d}v=\frac{4}{\sqrt{\pi}}\mathrm{e}^{-u^2}u^2\,\mathrm{d}u \tag{3}</span></p>
<p>(1) 气体分子平均速率 <span class="tex-math tex-display">\begin{aligned}
\bar{v}&amp;=\int_0^{+\infty}vf(v)\,\mathrm{d}v=v_p\int_0^{+\infty}\frac{4}{\sqrt{\pi}}\mathrm{e}^{-u^2}u^3\,\mathrm{d}u\\
&amp;=\frac{4}{\sqrt{\pi}}v_p\times\frac12\Gamma(2)=\frac{4}{\sqrt{\pi}}\sqrt{\frac{2kT}{m}}\times\frac12\times 1=\sqrt{\frac{8kT}{\pi m}}
\end{aligned}</span> 即有 <span class="tex-math tex-display">\bar{v}=\sqrt{\frac{8kT}{\pi m}} \tag{4}</span></p>
<p>(2) 气体分子均方速率 <span class="tex-math tex-display">\begin{aligned}
\overline{v^2}&amp;=\int_0^{+\infty}v^2f(v)\,\mathrm{d}v=v_p^2\int_0^{+\infty}\frac{4}{\sqrt{\pi}}\mathrm{e}^{-u^2}u^4\,\mathrm{d}u\\
&amp;=\frac{4}{\sqrt{\pi}}v_p^2\times\frac12\Gamma\Big(\frac52\Big)=\frac{4}{\sqrt{\pi}}\,\frac{2kT}{m}\times\frac12\times\frac32\times\frac12\times\sqrt{\pi}=\frac{3kT}{m}
\end{aligned}</span> 即有 <span class="tex-math tex-display">v_{\mathrm{rms}}=\sqrt{\overline{v^2}}=\sqrt{\frac{3kT}{m}} \tag{5}</span></p>
<p>(3) 单位时间内速度在 <span class="tex-math">\vec{v}</span> 附近的 <span class="tex-math">\mathrm{d}\vec{v}</span> 范围内，同器壁内表面面元 <span class="tex-math">\mathrm{d}\sigma</span>（设其法线方向沿 <span class="tex-math">x</span> 轴）碰撞的分子数为 <span class="tex-math tex-display">v_x\,\mathrm{d}\sigma\, n f(\vec{v})\,\mathrm{d}^3\vec{v} \tag{6}</span> 其中 <span class="tex-math">v_x</span> 大于零的分子才可能会与面元 <span class="tex-math">\mathrm{d}\sigma</span> 碰撞。单位时间内同 <span class="tex-math">\mathrm{d}\sigma</span> 碰撞的各种速度的总分子数 <span class="tex-math">\mathrm{d}N</span> 为 <span class="tex-math tex-display">\mathrm{d}N=n\,\mathrm{d}\sigma\iiint f(\vec{v})\,v_x\,\mathrm{d}v_x\,\mathrm{d}v_y\,\mathrm{d}v_z</span> 代入题给 Maxwell 分布函数，得 <span class="tex-math tex-display">\begin{aligned}
\mathrm{d}N&amp;=n\left(\frac{m}{2\pi kT}\right)^{3/2}\mathrm{d}\sigma\iiint\mathrm{e}^{-\frac12 m\left(v_x^2+v_y^2+v_z^2\right)/kT}v_x\,\mathrm{d}v_x\,\mathrm{d}v_y\,\mathrm{d}v_z\\
&amp;=n\left(\frac{m}{2\pi kT}\right)^{3/2}\mathrm{d}\sigma\int_0^{+\infty}\mathrm{e}^{-\frac12 mv_x^2/kT}v_x\,\mathrm{d}v_x\int_{-\infty}^{+\infty}\mathrm{d}v_y\,\mathrm{e}^{-\frac12 mv_y^2/kT}\int_{-\infty}^{+\infty}\mathrm{e}^{-\frac12 mv_z^2/kT}\,\mathrm{d}v_z\\
&amp;=n\left(\frac{m}{2\pi kT}\right)^{1/2}\mathrm{d}\sigma\int_0^{+\infty}\mathrm{e}^{-\frac12 mv_x^2/kT}v_x\,\mathrm{d}v_x
\end{aligned}</span> 最后一个等号用了 <span class="tex-math">y</span>、<span class="tex-math">z</span> 方向速度分量分布函数的归一性。最后利用题给积分公式得 <span class="tex-math tex-display">\mathrm{d}N=\frac14 n\left(\frac{8kT}{\pi m}\right)^{\frac12}\mathrm{d}\sigma \tag{7}</span> 由此得碰壁数 <span class="tex-math tex-display">\Gamma=\frac{\mathrm{d}N}{\mathrm{d}\sigma}=\frac14 n\sqrt{\frac{8kT}{\pi m}}=\frac14 n\bar{v} \tag{8}</span></p>
</div>

## 题 4（20 分）

<div class="exam-body" v-pre>
<p>(1) 考虑气体中底为面元 <span class="tex-math">\Delta S</span>、棱沿 <span class="tex-math">z</span> 方向、高为 <span class="tex-math">\Delta z</span> 的气体薄柱体，该薄柱体沿 <span class="tex-math">z</span> 方向受力平衡给出 <span class="tex-math tex-display">-p\left(z+\Delta z\right)\Delta S-p\left(z\right)\Delta S+nmg\Delta S\Delta z=0 \tag{1}</span> <span class="exam-errata">（勘误：按 (2) 及受力方向，应为 <span class="tex-math">-p(z+\Delta z)\Delta S+p(z)\Delta S-nmg\Delta S\Delta z=0</span>）</span></p>
<p>左边最后一项中取该薄柱体中总数为 <span class="tex-math">n\Delta S\Delta z</span> 的粒子受力全部相同。这样 <span class="tex-math tex-display">-p\left(z+\Delta z\right)+p\left(z\right)=nmg\Delta z \tag{2}</span> 理想气体状态方程 <span class="tex-math">p=nkT</span>，得 <span class="tex-math tex-display">\frac{\mathrm{d}p}{p}=-\frac{mg}{kT}\mathrm{d}z=-\frac{\mu g}{R\left(T_0-\alpha z\right)}\mathrm{d}z \tag{3}</span> 对此式两边进行积分给出 <span class="tex-math tex-display">\ln\frac{p}{p_0}=\frac{\mu g}{R\alpha}\ln\frac{\left(T_0-\alpha z\right)}{T_0} \tag{4}</span> 其中 <span class="tex-math">p_0</span> 为地面附近的大气压强。离地面高度 <span class="tex-math">z</span> 处的压强 <span class="tex-math tex-display">p=p_0\mathrm{e}^{\frac{\mu g}{R\alpha}\ln\left(1-\frac{\alpha z}{T_0}\right)}=p_0\left(1-\frac{\alpha z}{T_0}\right)^{\frac{\mu g}{R\alpha}} \tag{5}</span> 由理想气体状态方程 <span class="tex-math">p=nkT</span>，得分子数密度 <span class="tex-math tex-display">n=\frac{p}{kT}=\frac{p_0}{k\left(T_0-\alpha z\right)}\left(1-\frac{\alpha z}{T_0}\right)^{\frac{\mu g}{R\alpha}}=n_0\left(1-\frac{\alpha z}{T_0}\right)^{\frac{\mu g}{R\alpha}-1} \tag{6}</span></p>
<p>(2) <span class="tex-math">\alpha\to 0</span>，由 L’Hôpital 法则 <span class="tex-math tex-display">\ln\frac{p}{p_0}=\lim_{\alpha\to 0}\frac{\mu g}{R\alpha}\ln\frac{\left(T_0-\alpha z\right)}{T_0}=-\frac{\mu g}{RT_0}z=-\frac{mg}{kT_0}z \tag{7}</span> 即给出（结合理想气体状态方程 <span class="tex-math">p=nkT</span>） <span class="tex-math tex-display">p_B=p_0\mathrm{e}^{-\frac{mg}{kT_0}z},\quad n_B=n_0\mathrm{e}^{-\frac{mg}{kT_0}z} \tag{8}</span> 此即 Boltzmann 分布所给结果。</p>
<p>(3) 按题设取 <span class="tex-math">z=2000\,\mathrm{m}</span>，再取 <span class="tex-math">T_0=300\,\mathrm{K}</span> 计算得 <span class="tex-math tex-display">p=0.793p_0,\quad p_B=0.797p_0;\qquad n=0.826n_0,\quad n_B=0.797n_0 \tag{9}</span> 对于压强其相对误差为 0.47%，基本可以忽略。对于分子数密度其相对误差为 3.6%。</p>
</div>
