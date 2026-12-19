---
title: "2024 年春季学期力学（B）期末试卷（A 卷）参考解答"
---

# 2024 年春季学期力学（B）期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/physics/mechanics/2024-spring-final-b) / **答案** / [试题+答案](/physics/mechanics/2024-spring-final-b-with-answers) · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2024-spring-final-b-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2024-spring-final-b/2024-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：本次考试为半开卷考试。计算或证明题不能简单给出结果，需写出分析过程。</p>
</div>

## 一、选择题（每题 3 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 二、简答题（每题 5 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>答：火车在拐弯时所作的运动不是平动。（2分）</p>
<p>刚体作平动时固联其上的任一条直线，在各时刻的位置（方位）始终彼此平行。若将火车的车厢看作一个刚体，当火车作直线运行时，车厢上各部分具有平行运动的轨迹、相同的运动速度和加速度，选取车厢上的任一点都可代替车厢整体的运动，这就是火车的平动。但当火车拐弯时，车厢上各部分的速度和加速度都不相同，即固联在刚体上任一条直线，在各时刻的位置不能保持彼此平行，所以火车拐弯时的运动不是平动。（3分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>答：北半球的河流对右岸冲刷的厉害。（2分）</p>
<p>在地球转动系中，流体受科里奥利力 <span class="tex-math">\vec f=-2m\vec\omega\times\vec v</span> 的作用，北半球的流体受到沿流体运动方向向右的惯性力，故北半球的河流对右岸冲刷的厉害。（3分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>答：忽略流体粘滞性的假想流体为理想流体。（2分）</p>
<p>实际流体具有粘滞性，在流体流动时会引起能量损失，给分析流体运动带来困难，引入理想流体模型，忽略粘滞性，可以简化问题，分析运动规律，之后再加入粘滞性的影响，对结果加以修正，可得到实际流体的运动规律，使实际问题得到解决。（2分）</p>
<p>自然界不存在理想流体。（1分）</p>
</dd>
</dl>
</div>

## 三、计算与证明题（共 70 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以抛体所达最大高度处为计时起点和坐标原点，建立图示坐标 <span class="tex-math">o</span>-<span class="tex-math">xy</span>，抛体以速度 <span class="tex-math">v</span> 做平抛运动。</p>
<p>设命中时间为 <span class="tex-math">t_1</span>，由自由落体公式： <span class="tex-math tex-display">l\sin\theta=\tfrac12 g t_1^2,\quad t_1=\sqrt{2l\sin\theta/g}\tag*{（2 分）}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2024-spring-final-b-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>命中点 <span class="tex-math">x</span> 坐标为： <span class="tex-math tex-display">x_1=vt_1=v\sqrt{2l\sin\theta/g}\tag*{（1 分）}</span> 由图中几何关系，观测者的 <span class="tex-math">x</span> 坐标： <span class="tex-math tex-display">x_2=l\cos\theta\tag*{（1 分）}</span> 所以，观测者与命中点间的距离： <span class="tex-math tex-display">D=|x_2-x_1|=\left|l\cos\theta-v\sqrt{2l\sin\theta/g}\right|\tag*{（2 分）}</span> 当 <span class="tex-math">x_1&lt;x_2</span>，即 <span class="tex-math">v\sqrt{2l\sin\theta/g}&lt;l\cos\theta</span>，<span class="tex-math">v&lt;l\cos\theta\sqrt{\dfrac{g}{2l\sin\theta}}</span> 时，则抛体在未达到观察员前即命中目标。（2分）</p>
<p>当 <span class="tex-math">x_1&gt;x_2</span>，即 <span class="tex-math">v&gt;l\cos\theta\sqrt{\dfrac{g}{2l\sin\theta}}</span> 时，则抛体在飞越观察员后才命中目标。（2分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>开始时 <span class="tex-math">A</span> 的左行速度记为 <span class="tex-math">v_A</span>，<span class="tex-math">B</span> 的右行速度记为 <span class="tex-math">v_B</span>，由整个系统的动量和机械能守恒，可得 <span class="tex-math tex-display">\begin{align*}
Mv_A&amp;=mv_B\qquad\text{（2 分）}\\
\frac12 Mv_A^2+\frac12 mv_B^2&amp;=E_k\qquad\text{（2 分）}
\end{align*}</span> 解得 <span class="tex-math tex-display">\begin{align*}
v_A&amp;=\sqrt{\frac{2mE_k}{M(M+m)}}\qquad\text{（1 分）}\\
v_B&amp;=\sqrt{\frac{2ME_k}{m(M+m)}}\qquad\text{（1 分）}
\end{align*}</span> 两者的相对速度大小为 <span class="tex-math tex-display">u=v_A+v_B=\sqrt{\frac{2(M+m)E_k}{Mm}}\tag*{（2 分）}</span> <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 在以后的弹性碰撞中，碰撞后分离速度大小恒等于碰撞前接近速度大小，故 <span class="tex-math">B</span> 相对 <span class="tex-math">A</span> 的速度大小始终为上述 <span class="tex-math">u</span> 值。<span class="tex-math">B</span> 的运动周期等于 <span class="tex-math">B</span> 相对于 <span class="tex-math">A</span> 的左、右往返各碰撞一次的合计时间，即有（2分） <span class="tex-math tex-display">T=\frac{L}{u}=L\sqrt{\frac{Mm}{2(M+m)E_k}}\tag*{（2 分）}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）设火星和飞船的质量分别为 <span class="tex-math">M</span> 和 <span class="tex-math">m</span>，飞船沿椭圆轨道运行时，飞船与火星中心的距离为 <span class="tex-math">r</span>，飞船速度为 <span class="tex-math">v</span>。</p>
<p>飞船初始做匀速圆周运动，有 <span class="tex-math tex-display">\frac{mv_0^2}{R+H}=\frac{GMm}{(R+H)^2}\tag*{（2 分）}</span> 喷气前后，飞船满足能量守恒和角动量守恒，有 <span class="tex-math tex-display">\begin{cases}
\dfrac12 mv^2-G\dfrac{Mm}{r}=\dfrac12\left[v_0^2+(\alpha v_0)^2\right]-G\dfrac{Mm}{R+H}\\[2mm]
rv=v_0(R+H)
\end{cases}\tag*{（4 分）}</span> <span class="exam-errata">（勘误：第一式右端动能项漏写质量 <span class="tex-math">m</span>，应为 <span class="tex-math">\frac12 m\left[v_0^2+(\alpha v_0)^2\right]</span>）</span></p>
<p>联立可得 <span class="tex-math tex-display">(1-\alpha^2)r^2-2r(R+H)+(R+H)^2=0</span> 即，近火星点高度 <span class="tex-math tex-display">h_1=r_1-R=\frac{H+R}{1+\alpha}-R=\frac{H-\alpha R}{1+\alpha}\tag*{（1 分）}</span> 远火星点高度 <span class="tex-math tex-display">h_2=r_2-R=\frac{H+R}{1-\alpha}-R=\frac{H+\alpha R}{1-\alpha}\tag*{（1 分）}</span> （2）原轨道周期为： <span class="tex-math tex-display">T_0=\frac{2\pi(R+H)}{v_0}\tag*{（2 分）}</span> 新轨道长轴为： <span class="tex-math tex-display">2a=\frac{H+R}{1+\alpha}+\frac{H+R}{1-\alpha}=2\,\frac{H+R}{1-\alpha^2}\tag*{（2 分）}</span> 由周期定律，有 <span class="tex-math tex-display">\frac{a^3}{T^2}=\frac{(R+H)^3}{T_0^2}\ \to\ T=\frac{2\pi(R+H)^{1.5}}{\sqrt{GM}\,(1-\alpha^2)^{1.5}}\tag*{（2 分）}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（1）设静摩擦力 <span class="tex-math">f</span> 向左 <span class="tex-math tex-display">\begin{align*}
ma_C&amp;=F\cos\theta-f\qquad\text{（2 分）}\\
kmR^2\beta&amp;=rF+Rf\qquad\text{（2 分）}\\
a_C&amp;=R\beta\qquad\text{（2 分）}\\
\therefore\quad a_C&amp;=\frac{F(r+R\cos\theta)}{mR(1+k)}\qquad\text{（2 分）}
\end{align*}</span> （2） <span class="tex-math tex-display">f=F\cos\theta-ma_C=\frac{F(kR\cos\theta-r)}{R(1+k)}\tag*{（2 分）}</span> 当 <span class="tex-math">\cos\theta&gt;\dfrac{r}{kR}</span> 时，<span class="tex-math">f</span> 朝左；</p>
<p>当 <span class="tex-math">\cos\theta&lt;\dfrac{r}{kR}</span> 时，<span class="tex-math">f</span> 朝右；</p>
<p>当 <span class="tex-math">\cos\theta=\dfrac{r}{kR}</span> 时，<span class="tex-math">f</span> 为零。（1分）</p>
<p>（3）设地面对轮子的弹力为 <span class="tex-math">N</span>，则 <span class="tex-math tex-display">N=mg+F\sin\theta\tag*{（2 分）}</span> 因 <span class="tex-math">f\le\mu N</span>， <span class="tex-math tex-display">\therefore\quad \mu\ge\frac{F(kR\cos\theta-r)}{R(1+k)(mg+F\sin\theta)}\tag*{（2 分）}</span> 当 <span class="tex-math">\cos\theta&gt;\dfrac{r}{kR}</span> 时，<span class="tex-math">\mu\ge\dfrac{F(kR\cos\theta-r)}{R(1+k)(mg+F\sin\theta)}</span>；</p>
<p>当 <span class="tex-math">\cos\theta&lt;\dfrac{r}{kR}</span> 时，<span class="tex-math">\mu\ge\dfrac{F(r-kR\cos\theta)}{R(1+k)(mg+F\sin\theta)}</span>；</p>
<p>当 <span class="tex-math">\cos\theta=\dfrac{r}{kR}</span> 时，<span class="tex-math">\mu</span> 为任意值。（1分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>波源与反射面区域即 <span class="tex-math">O</span>-<span class="tex-math">MN</span> 区域：</p>
<p>由波源 <span class="tex-math">O</span> 发出的沿 <span class="tex-math">x</span> 轴负方向传播的波为 <span class="tex-math tex-display">\xi_1(x,t)=A\cos\left(\frac{2\pi}{T}t+\frac{2\pi}{\lambda}x\right)\tag*{（1 分）}</span> 这一入射波在反射面 <span class="tex-math">x=-\dfrac34\lambda</span> 处引起振动为 <span class="tex-math tex-display">\xi_1\left(-\frac34\lambda,t\right)=A\cos\left[\frac{2\pi}{T}t+\frac{2\pi}{\lambda}\left(\frac34\lambda\right)\right]=A\cos\left(\frac{2\pi}{T}t-\frac{3\pi}{2}\right)\tag*{（1 分）}</span> <span class="exam-errata">（勘误：中间一式应为 <span class="tex-math">\frac{2\pi}{\lambda}\left(-\frac34\lambda\right)</span>）</span></p>
<p>由于反射面为波密介质，反射波存在的相位突变，则反射波为 <span class="tex-math tex-display">\xi_2(x,t)=A\cos\left[\left(\frac{2\pi}{T}t-\frac{3\pi}{2}\right)+\frac{2\pi}{\lambda}\left(x+\frac34\lambda\right)+\pi\right]=A\cos\left(\frac{2\pi}{T}t-\frac{2\pi}{\lambda}x\right)\tag*{（2 分）}</span> <span class="exam-errata">（勘误：中间一式中 <span class="tex-math">\frac{2\pi}{\lambda}\left(x+\frac34\lambda\right)</span> 前应为负号）</span></p>
<p>合成波为入射波与反射波的叠加，因而 <span class="tex-math tex-display">\begin{align*}
\xi(x,t)&amp;=\xi_1(x,t)+\xi_2(x,t)=A\cos\left(\frac{2\pi}{T}t+\frac{2\pi}{\lambda}x\right)+A\cos\left(\frac{2\pi}{T}t-\frac{2\pi}{\lambda}x\right)\\
&amp;=2A\cos\left(\frac{2\pi}{\lambda}x\right)\cos\left(\frac{2\pi}{T}t\right)\tag*{（2 分）}
\end{align*}</span> 上式表明：<span class="tex-math">O</span>-<span class="tex-math">MN</span> 区域的合成波为驻波，在 <span class="tex-math">x=0,\ -\dfrac{\lambda}{2}</span> 两处为波腹；在 <span class="tex-math">x=-\dfrac{\lambda}{4},\ -\dfrac34\lambda</span> 两处为波节。（2分）</p>
<p>波源 <span class="tex-math">O</span> 以右区域的合成波：</p>
<p>波源 <span class="tex-math">O</span> 沿正方向发出的波 <span class="tex-math tex-display">\xi_3(x,t)=A\cos\left(\frac{2\pi}{T}t-\frac{2\pi}{\lambda}x\right)\tag*{（1 分）}</span> 与反射波 <span class="tex-math">\xi_2</span> 的叠加即 <span class="tex-math tex-display">\begin{align*}
\xi(x,t)&amp;=\xi_3(x,t)+\xi_2(x,t)=A\cos\left(\frac{2\pi}{T}t-\frac{2\pi}{\lambda}x\right)+A\cos\left(\frac{2\pi}{T}t-\frac{2\pi}{\lambda}x\right)\\
&amp;=2A\cos\left(\frac{2\pi}{T}t-\frac{2\pi}{\lambda}x\right)\tag*{（2 分）}
\end{align*}</span> 上式表明：波源 <span class="tex-math">O</span> 以右区域的合成波是振幅为 <span class="tex-math">2A</span> 的行波，将 <span class="tex-math">\tau=\dfrac34 T</span> 代入驻波方程，则有 <span class="tex-math tex-display">\xi\left(x,\frac34 T\right)=2A\cos\left(\frac{2\pi}{\lambda}x\right)\cos\left(\frac{2\pi}{T}\cdot\frac34 T\right)=0\tag*{（2 分）}</span> 这表明：在 <span class="tex-math">\tau=\dfrac34 T</span> 时 <span class="tex-math">O</span>-<span class="tex-math">MN</span> 区域的波形是与 <span class="tex-math">x</span> 轴重合的直线。（1分）</p>
<p>将 <span class="tex-math">\tau=\dfrac34 T</span> 代入行波方程，则有 <span class="tex-math tex-display">\xi\left(x,\frac34 T\right)=2A\cos\left(\frac{2\pi}{T}\cdot\frac34 T-\frac{2\pi}{\lambda}x\right)=2A\cos\left(\frac{3\pi}{2}-\frac{2\pi}{\lambda}x\right)\tag*{（2 分）}</span> 根据这一波函数可得 <span class="tex-math">\tau=\dfrac34 T</span> 时波源以右区域的波形，波源左方的波形由沿 <span class="tex-math">x</span> 轴负方向传播的波 <span class="tex-math">\xi_1</span> 和反射波 <span class="tex-math">\xi_2</span> 叠加的 <span class="tex-math">\xi</span> 给出，在 <span class="tex-math">\tau=\dfrac34 T</span> 时为 0。<span class="tex-math">\tau=\dfrac34 T</span> 时，波形图如图所示（红色曲线）。（2分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2024-spring-final-b-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
