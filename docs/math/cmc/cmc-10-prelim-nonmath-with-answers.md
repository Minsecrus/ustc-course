---
title: "第 10 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 10 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-10-prelim-nonmath) / [答案](/math/cmc/cmc-10-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-10-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-10-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-10-prelim-nonmath/cmc-10-prelim-nonmath.tex) · [🗂️ 原合集（第 27 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 204-209 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题满分 24 分，共 4 小题，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha\in(0,1)</span>，则 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\left[(n+1)^{\alpha}-n^{\alpha}\right]=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 【思路一】因为 <span class="tex-math">\left(1+\dfrac{1}{n}\right)^{\alpha}&lt;1+\dfrac{1}{n}</span>，所以 <span class="tex-math tex-display">0&lt;(n+1)^{\alpha}-n^{\alpha}=n^{\alpha}\left[\left(1+\frac{1}{n}\right)^{\alpha}-1\right]&lt;n^{\alpha}\left(1+\frac{1}{n}-1\right)=\frac{1}{n^{1-\alpha}}\to 0\ (n\to 0)\text{（原文如此）}</span> 所以由夹逼准则可得 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\left[(n+1)^{\alpha}-n^{\alpha}\right]=0</span>.</p>
<p>【思路二】 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to+\infty}\left[(n+1)^{\alpha}-n^{\alpha}\right]&amp;=\lim_{x\to0^+}\frac{(1+x)^{\alpha}-1}{x^{\alpha}}\\
&amp;=\lim_{x\to0^+}\frac{\alpha x}{x^{\alpha}}=\alpha\lim_{x\to0^+}x^{1-\alpha}=0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若曲线 <span class="tex-math">y=y(x)</span> 由 <span class="tex-math">\begin{cases}x=t+\cos t\\ \mathrm{e}^{y}+ty+\sin t=1\end{cases}</span> 确定，则此曲线在 <span class="tex-math">t=0</span> 对应点处的切线方程为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">t=0</span> 时，<span class="tex-math">x=1</span> 且 <span class="tex-math">\mathrm{e}^{y}=1</span>，即 <span class="tex-math">y=0</span>，即求点 <span class="tex-math">(1,0)</span> 处曲线 <span class="tex-math">y=y(x)</span> 的切线方程. 在方程组两端对 <span class="tex-math">t</span> 求导，得 <span class="tex-math tex-display">\begin{cases}x'(t)=1-\sin t\\ \mathrm{e}^{y}\cdot y'(t)+y+ty'(t)+\cos t=0\end{cases}</span> 将 <span class="tex-math">t=0</span>，<span class="tex-math">y=0</span> 代入方程，得 <span class="tex-math">x'(0)=1</span>，<span class="tex-math">y'(0)=-1</span>，所以 <span class="tex-math">\left.\dfrac{\mathrm{d}y}{\mathrm{d}x}\right|_{x=0}=\dfrac{y'(0)}{x'(0)}=-1</span>，所以切线方程为 <span class="tex-math">y-0=(-1)(x-1)</span>，即 <span class="tex-math">y=-x+1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int\frac{\ln\left(x+\sqrt{1+x^2}\right)}{\left(1+x^2\right)^{3/2}}\,\mathrm{d}x=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 【思路一】典型三角代换结构 <span class="tex-math">\sqrt{1+x^2}</span>，令 <span class="tex-math">x=\tan t</span>，<span class="tex-math">\mathrm{d}x=\sec^2t\,\mathrm{d}t</span>，所以 <span class="tex-math tex-display">\begin{align*}
F(x)&amp;=\int\frac{\ln\left(x+\sqrt{1+x^2}\right)}{\left(1+x^2\right)^{3/2}}\,\mathrm{d}x=\int\frac{\ln(\sec t+\tan t)}{\sec t}\,\mathrm{d}t\\
&amp;=\int\ln(\sec t+\tan t)\,\mathrm{d}(\sin t)=\sin t\ln(\sec t+\tan t)-\int\frac{\sin t}{\cos t}\,\mathrm{d}t\\
&amp;=\sin t\ln(\sec t+\tan t)+\ln|\cos t|+C
\end{align*}</span> 由于 <span class="tex-math">\tan t=\dfrac{x}{1}</span>，所以 <span class="tex-math">\cos t=\dfrac{1}{\sqrt{1+x^2}}</span>，<span class="tex-math">\sin t=\dfrac{x}{\sqrt{1+x^2}}</span>，<span class="tex-math">\sec t=\sqrt{1+x^2}</span>，代入得原积分为 <span class="tex-math tex-display">\begin{align*}
F(x)&amp;=\frac{x}{\sqrt{1+x^2}}\ln\left(\sqrt{1+x^2}+x\right)+\ln\frac{1}{\sqrt{1+x^2}}+C\\
\text{或}\quad&amp;\frac{x}{\sqrt{1+x^2}}\ln\left(\sqrt{1+x^2}+x\right)-\frac{1}{2}\ln\left(1+x^2\right)+C
\end{align*}</span></p>
<p>【思路二】 <span class="tex-math tex-display">\begin{align*}
F(x)&amp;=\int\ln\left(x+\sqrt{1+x^2}\right)\,\mathrm{d}\frac{x}{\sqrt{1+x^2}}\\
&amp;=\frac{x}{\sqrt{1+x^2}}\ln\left(x+\sqrt{1+x^2}\right)-\int\frac{x}{x^2+1}\,\mathrm{d}x\\
&amp;=\frac{x}{\sqrt{1+x^2}}\ln\left(x+\sqrt{1+x^2}\right)-\frac{1}{2}\ln\left(x^2+1\right)+C
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{1-\cos x\sqrt{\cos 2x}\sqrt[3]{\cos 3x}}{x^2}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 【思路一】 <span class="tex-math tex-display">\begin{align*}
A&amp;=\lim_{x\to0}\frac{1-\cos x\sqrt{\cos 2x}\sqrt[3]{\cos 3x}}{x^2}\\
&amp;=\lim_{x\to0}\frac{1-\cos x+\cos x\left(1-\sqrt{\cos 2x}\sqrt[3]{\cos 3x}\right)}{x^2}\\
&amp;=\frac{1}{2}+\lim_{x\to0}\frac{1-\sqrt{\cos 2x}\sqrt[3]{\cos 3x}}{x^2}\\
&amp;=\frac{1}{2}+\lim_{x\to0}\frac{1-\sqrt{\cos 2x}+\sqrt{\cos 2x}\left(1-\sqrt[3]{\cos 3x}\right)}{x^2}\\
&amp;=\frac{1}{2}+\lim_{x\to0}\left[\frac{1-\sqrt{(\cos 2x-1)+1}}{x^2}+\frac{1-\sqrt[3]{(\cos 3x-1)+1}}{x^2}\right]\\
&amp;=\frac{1}{2}+\lim_{x\to0}\frac{1-\cos 2x}{2x^2}+\lim_{x\to0}\frac{1-\cos 3x}{3x^2}\\
&amp;=\frac{1}{2}+1+\frac{3}{2}=3.
\end{align*}</span></p>
<p>【思路二】带皮亚诺余项的麦克劳林公式，有 <span class="tex-math tex-display">\begin{gather*}
\cos x=1-\frac{x^2}{2}+o\left(x^2\right),\quad(\cos 2x)^{\frac{1}{2}}=1-x^2+o\left(x^2\right)\\
(\cos 3x)^{\frac{1}{3}}=1-\frac{3x^2}{2}+o\left(x^2\right)
\end{gather*}</span> 所以 <span class="tex-math">\cos x(\cos 2x)^{\frac{1}{2}}(\cos 3x)^{\frac{1}{3}}=1-3x^2+o\left(x^2\right)</span>，代入得 <span class="tex-math tex-display">A=\lim_{x\to0}\frac{3x^2+o\left(x^2\right)}{x^2}=3.</span></p>
</dd>
</dl>
</div>

## 二（本题满分 8 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(t)</span> 在 <span class="tex-math">t\neq0</span> 时一阶连续可导，且 <span class="tex-math">f(1)=0</span>，求函数 <span class="tex-math">f\left(x^2-y^2\right)</span>，使得曲线积分 <span class="tex-math tex-display">\int_L y\left[2-f\left(x^2-y^2\right)\right]\,\mathrm{d}x+xf\left(x^2-y^2\right)\,\mathrm{d}y</span> 与路径无关，其中 <span class="tex-math">L</span> 为任一不与直线 <span class="tex-math">y=\pm x</span> 相交的分段光滑曲线.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">P(x,y)=y\left[2-f\left(x^2-y^2\right)\right]</span>，<span class="tex-math">Q(x,y)=xf\left(x^2-y^2\right)</span>，于是 <span class="tex-math tex-display">\begin{align*}
\frac{\partial P(x,y)}{\partial y}&amp;=2-f\left(x^2-y^2\right)+y\left[-f'\left(x^2-y^2\right)(-2y)\right]\\
&amp;=2-f\left(x^2-y^2\right)+2y^2f'\left(x^2-y^2\right)\\
\frac{\partial Q(x,y)}{\partial x}&amp;=f\left(x^2-y^2\right)+2x^2f'\left(x^2-y^2\right)
\end{align*}</span> 由积分与路径无关的条件 <span class="tex-math">\dfrac{\partial P(x,y)}{\partial y}=\dfrac{\partial Q(x,y)}{\partial x}</span>，代入结果整理得 <span class="tex-math tex-display">\left(x^2-y^2\right)f'\left(x^2-y^2\right)+f\left(x^2-y^2\right)-1=0</span> 令 <span class="tex-math">x^2-y^2=u</span>，即 <span class="tex-math">uf'(u)+f(u)-1=0</span>，分离变量得 <span class="tex-math">\dfrac{\mathrm{d}f(u)}{1-f(u)}=\dfrac{1}{u}\,\mathrm{d}u</span>，由分离变量法，两端积分，得 <span class="tex-math">\dfrac{1}{1-f(u)}=C_1u</span>，即 <span class="tex-math">f(u)=1+\dfrac{C}{u}</span>，由 <span class="tex-math">f(1)=0</span>，得 <span class="tex-math">C=-1</span>，即 <span class="tex-math tex-display">f\left(x^2-y^2\right)=1-\frac{1}{x^2-y^2}.</span></p>
<p>【注】其中微分方程 <span class="tex-math">uf'(u)+f(u)-1=0</span> 的通解可以通过改写微分方程为 <span class="tex-math">\left[uf(u)\right]'=1</span>，得到通解为 <span class="tex-math">uf(u)=u+C</span>.</p>
</div>

## 三（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">1\leq f(x)\leq 3</span>. 证明： <span class="tex-math tex-display">1\leq\int_0^1f(x)\,\mathrm{d}x\int_0^1\frac{1}{f(x)}\,\mathrm{d}x\leq\frac{4}{3}.</span></p>
<p><strong>【解答】</strong> 由柯西不等式，得 <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm{d}x\int_0^1\frac{1}{f(x)}\,\mathrm{d}x\geq\left[\int_0^1\sqrt{f(x)}\sqrt{\frac{1}{f(x)}}\,\mathrm{d}x\right]^2=1</span> 又由于 <span class="tex-math">\left[f(x)-1\right]\left[f(x)-3\right]\leq0</span>，则 <span class="tex-math">\dfrac{\left[f(x)-1\right]\left[f(x)-3\right]}{f(x)}\leq0</span>，即 <span class="tex-math">f(x)+\dfrac{3}{f(x)}\leq4</span>，所以 <span class="tex-math">\displaystyle\int_0^1\left[f(x)+\frac{3}{f(x)}\right]\,\mathrm{d}x\leq4</span>. 由于 <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm{d}x\int_0^1\frac{3}{f(x)}\,\mathrm{d}x\leq\frac{1}{4}\left[\int_0^1f(x)\,\mathrm{d}x+\int_0^1\frac{3}{f(x)}\,\mathrm{d}x\right]^2\leq4</span> 所以 <span class="tex-math">\displaystyle1\leq\int_0^1f(x)\,\mathrm{d}x\int_0^1\frac{1}{f(x)}\,\mathrm{d}x\leq\frac{4}{3}</span>.</p>
</div>

## 四（本题满分 12 分）

<div class="exam-body" v-pre>
<p>计算三重积分 <span class="tex-math">\displaystyle\iiint\limits_{(V)}\left(x^2+y^2\right)\,\mathrm{d}V</span>，其中 <span class="tex-math">(V)</span> 是由 <span class="tex-math tex-display">x^2+y^2+(z-2)^2\geq4,\quad x^2+y^2+(z-1)^2\leq9</span> 及 <span class="tex-math">z\geq0</span> 所围成的空间图形.</p>
<p><strong>【解答】</strong> 画图（关键），考虑区域的特殊性，采用容易计算的整体减去容易计算的部分来完成计算，从而分成三个部分来讨论：</p>
<p>第一部分：整个大球 <span class="tex-math">(V_1)</span> 的积分：采用球坐标换元，令 <span class="tex-math tex-display">\begin{gather*}
x=r\sin\varphi\cos\theta,\ y=r\sin\varphi\sin\theta,\ z=1+r\cos\varphi\\
0\leq r\leq3,\ 0\leq\varphi\leq\pi,\ 0\leq\theta\leq2\pi.
\end{gather*}</span> 于是有 <span class="tex-math tex-display">\iiint\limits_{(V_1)}\left(x^2+y^2\right)\,\mathrm{d}V=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi}\,\mathrm{d}\varphi\int_0^3r^2\sin^2\varphi\cdot r^2\sin\varphi\,\mathrm{d}r=\frac{648\pi}{5}</span> 第二部分：小球 <span class="tex-math">(V_2)</span> 的积分：采用球坐标换元，令 <span class="tex-math tex-display">\begin{gather*}
x=r\sin\varphi\cos\theta,\ y=r\sin\varphi\sin\theta,\ z=2+r\cos\varphi\\
0\leq r\leq2,\ 0\leq\varphi\leq\pi,\ 0\leq\theta\leq2\pi.
\end{gather*}</span> 于是有 <span class="tex-math tex-display">\iiint\limits_{(V_2)}\left(x^2+y^2\right)\,\mathrm{d}V=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi}\,\mathrm{d}\varphi\int_0^2r^2\sin^2\varphi\cdot r^2\sin\varphi\,\mathrm{d}r=\frac{256\pi}{15}</span> 第三部分：大球 <span class="tex-math">z=0</span> 下部分的积分 <span class="tex-math">(V_3)</span>，采用柱坐标： <span class="tex-math tex-display">\begin{gather*}
x=r\cos\theta,\ y=r\sin\theta,\ 1-\sqrt{9-r^2}\leq z\leq0\\
0\leq r\leq2\sqrt{2},\ 0\leq\theta\leq2\pi
\end{gather*}</span> 于是有 <span class="tex-math tex-display">\iiint\limits_{(V_2)}\left(x^2+y^2\right)\,\mathrm{d}V=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{2\sqrt{2}}r\,\mathrm{d}r\int_{1-\sqrt{9-r^2}}^{0}r^2\,\mathrm{d}z=\frac{136\pi}{5}</span> （上式积分区域 <span class="tex-math">(V_2)</span> 原文如此，应为 <span class="tex-math">(V_3)</span>）</p>
<p>所以最终的积分为 <span class="tex-math tex-display">\begin{align*}
\iiint\limits_{(V)}\left(x^2+y^2\right)\,\mathrm{d}V&amp;=\iiint\limits_{(V_1)}-\iiint\limits_{(V_2)}-\iiint\limits_{(V_3)}\\
&amp;=\frac{648}{5}\pi-\frac{256}{15}\pi-\frac{136}{5}\pi=\frac{256}{3}\pi.
\end{align*}</span></p>
</div>

## 五（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)</span> 在区域 <span class="tex-math">D</span> 内可微，且 <span class="tex-math">\sqrt{\left(\dfrac{\partial f}{\partial x}\right)^2+\left(\dfrac{\partial f}{\partial y}\right)^2}\leq M</span>，<span class="tex-math">A(x_1,y_1)</span>，<span class="tex-math">B(x_2,y_2)</span> 是 <span class="tex-math">D</span> 内两点，线段 <span class="tex-math">AB</span> 包含在 <span class="tex-math">D</span> 内. 证明： <span class="tex-math tex-display">\left|f(x_1,y_1)-f(x_2,y_2)\right|\leq M|AB|,</span> 其中 <span class="tex-math">|AB|</span> 表示线段 <span class="tex-math">AB</span> 的长度.</p>
<p><strong>【解答】</strong> 作辅助函数 <span class="tex-math">\varphi(t)=f\left[x_1+t(x_2-x_1),\,y_1+t(y_2-y_1)\right]</span>，显然函数 <span class="tex-math">\varphi(t)</span> 在 <span class="tex-math">[0,1]</span> 上可导. 根据拉格朗日中值定理，存在 <span class="tex-math">c\in(0,1)</span>，使得 <span class="tex-math tex-display">\varphi(1)-\varphi(0)=\varphi'(c)=\frac{\partial f(u,v)}{\partial u}(x_2-x_1)+\frac{\partial f(u,v)}{\partial v}(y_2-y_1)</span> 所以 <span class="tex-math">\left|\varphi(1)-\varphi(0)\right|=\left|f(x_1,y_1)-f(x_2,y_2)\right|</span> <span class="tex-math tex-display">\begin{align*}
&amp;=\left|\frac{\partial f(u,v)}{\partial u}(x_2-x_1)+\frac{\partial f(u,v)}{\partial v}(y_2-y_1)\right|\\
&amp;\leq\sqrt{\left[\frac{\partial f(u,v)}{\partial u}\right]^2+\left[\frac{\partial f(u,v)}{\partial v}\right]^2}\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\leq M|AB|.
\end{align*}</span></p>
</div>

## 六（本题满分 14 分）

<div class="exam-body" v-pre>
<p>证明：对于连续函数 <span class="tex-math">f(x)&gt;0</span>，有 <span class="tex-math tex-display">\ln\int_0^1f(x)\,\mathrm{d}x\geq\int_0^1\ln f(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，所以 <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm{d}x=\lim_{n\to+\infty}\frac{1}{n}\sum_{k=1}^{n}f(x_k),\quad x_k\in\left[\frac{k-1}{n},\frac{k}{n}\right].</span> 由算术几何不等式 <span class="tex-math">\left[f(x_1)f(x_2)\cdots f(x_n)\right]^{\frac{1}{n}}\leq\dfrac{1}{n}\displaystyle\sum_{k=1}^{n}f(x_k)</span>. 于是有 <span class="tex-math tex-display">\frac{1}{n}\sum_{k=1}^{n}\ln f(x_k)\leq\ln\left[\frac{1}{n}\sum_{k=1}^{n}f(x_k)\right]</span> 根据 <span class="tex-math">\ln x</span> 的连续性，两边取极限，得 <span class="tex-math tex-display">\lim_{n\to+\infty}\frac{1}{n}\sum_{k=1}^{n}\ln f(x_k)\leq\lim_{n\to+\infty}\ln\left[\frac{1}{n}\sum_{k=1}^{n}f(x_k)\right]</span> 即 <span class="tex-math">\displaystyle\ln\int_0^1f(x)\,\mathrm{d}x\geq\int_0^1\ln f(x)\,\mathrm{d}x</span>.</p>
</div>

## 七（本题满分 14 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">\{a_k\}</span>，<span class="tex-math">\{b_k\}</span> 是正数数列，且 <span class="tex-math">b_{k+1}-b_k\geq\delta&gt;0</span>，<span class="tex-math">k=1,2,\cdots</span>，<span class="tex-math">\delta</span> 为一常数. 证明：若级数 <span class="tex-math">\displaystyle\sum_{k=1}^{+\infty}a_k</span> 收敛，则级数 <span class="tex-math">\displaystyle\sum_{k=1}^{+\infty}\frac{k\sqrt[k]{(a_1a_2\cdots a_k)(b_1b_2\cdots b_k)}}{b_{k+1}b_k}</span> 收敛.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">S_k=\displaystyle\sum_{i=1}^{k}a_ib_i</span>，<span class="tex-math">a_kb_k=S_k-S_{k-1}</span>， <span class="tex-math tex-display">\begin{gather*}
S_0=0,\ a_k=\frac{S_k-S_{k-1}}{b_k},\ k=1,2,\cdots\\
\begin{aligned}
\sum_{k=1}^{N}a_k&amp;=\sum_{k=1}^{N}\frac{S_k-S_{k-1}}{b_k}=\sum_{k=1}^{N-1}\left(\frac{S_k}{b_k}-\frac{S_k}{b_{k+1}}\right)+\frac{S_N}{b_N}\\
&amp;=\sum_{k=1}^{N-1}\frac{b_{k+1}-b_k}{b_kb_{k+1}}S_k+\frac{S_N}{b_N}\geq\sum_{k=1}^{N-1}\frac{\delta}{b_kb_{k+1}}S_k
\end{aligned}
\end{gather*}</span> 所以 <span class="tex-math">\displaystyle\sum_{k=1}^{+\infty}\frac{S_k}{b_kb_{k+1}}</span> 收敛. 由不等式 <span class="tex-math tex-display">\sqrt[k]{(a_1a_2\cdots a_k)(b_1b_2\cdots b_k)}\leq\frac{a_1b_1+a_2b_2+\cdots+a_kb_k}{k}=\frac{S_k}{k}</span> 可知 <span class="tex-math">\displaystyle\sum_{k=1}^{+\infty}\frac{k\sqrt[k]{(a_1a_2\cdots a_k)(b_1b_2\cdots b_k)}}{b_{k+1}b_k}\leq\sum_{k=1}^{+\infty}\frac{S_k}{b_kb_{k+1}}</span>，故原不等式成立.</p>
</div>
