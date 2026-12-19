---
title: "2020 年秋季学期概率论与数理统计（A）期中试卷及参考解答"
---

# 2020 年秋季学期概率论与数理统计（A）期中试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2020-fall-midterm-a) / [答案](/math/probability-and-statistics/2020-fall-midterm-a-answers) / **试题+答案** · [下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2020-fall-midterm-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2020-fall-midterm-a/2020-fall-midterm-a.tex)

</div>

## 一、填空判断选择题（每题 3 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设一次试验中 <span class="tex-math">A</span> 发生的概率为 <span class="tex-math">p</span>，现独立重复进行 <span class="tex-math">n</span> 次，则 <span class="tex-math">A</span> 至少发生一次的概率为 <span class="blank"></span>，至多发生一次的概率为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">A</span> 发生的次数为 <span class="tex-math">X</span>，则 <span class="tex-math">X\sim B(n,p)</span>. <span class="tex-math tex-display">\begin{align*}
P(\text{至少发生一次}) &amp;= P(X\ge 1) = 1-P(X=0) = 1-C_n^0p^0(1-p)^n = 1-(1-p)^n,\\
P(\text{至多发生一次}) &amp;= P(X=0)+P(X=1) = C_n^0p^0(1-p)^n + C_n^1p(1-p)^{n-1}\\
&amp;= (1-p)^n + np(1-p)^{n-1}.
\end{align*}</span> 答案：<span class="tex-math">1-(1-p)^n</span>；<span class="tex-math">(1-p)^n+np(1-p)^{n-1}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知随机事件 <span class="tex-math">A</span> 的概率 <span class="tex-math">P(A)=0.5</span>，随机事件 <span class="tex-math">B</span> 的概率 <span class="tex-math">P(B)=0.6</span> 及条件概率 <span class="tex-math">P(B\mid A)=0.8</span>，则和事件 <span class="tex-math">A\cup B</span> 的概率 <span class="tex-math">P(A\cup B)=</span> <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
P(A\cup B) &amp;= P(A)+P(B)-P(AB) = P(A)+P(B)-P(B\mid A)P(A)\\
&amp;= 0.5+0.6-0.8\times 0.5 = 0.7.
\end{align*}</span> 答案：<span class="tex-math">0.7</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 都服从正态分布，且他们不相关，则 <span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 一定独立</td>
<td style="text-align: left;">(B) <span class="tex-math">(X,Y)</span> 服从二元正态</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 未必独立</td>
<td style="text-align: left;">(D) <span class="tex-math">X+Y</span> 服从一维正态分布</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> 由于 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的联合分布未知，故不相关未必独立.</p>
<p>答案：C.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">F_1(x)</span> 与 <span class="tex-math">F_2(x)</span> 分别为随机变量 <span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span> 的分布函数. 为使 <span class="tex-math">F(x)=aF_1(x)-bF_2(x)</span> 是某一随机变量的分布函数，在下列给定的各组数值中应取</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">a=\frac{3}{5}</span>,<span class="tex-math">b=-\frac{2}{5}</span>.</td>
<td style="text-align: left;">(B) <span class="tex-math">a=\frac{2}{3}</span>,<span class="tex-math">b=\frac{2}{3}</span>.</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">a=-\frac{1}{2}</span>,<span class="tex-math">b=\frac{3}{2}</span>.</td>
<td style="text-align: left;">(D) <span class="tex-math">a=\frac{1}{2}</span>,<span class="tex-math">b=-\frac{3}{2}</span>.</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> 由分布函数的规范性，有 <span class="tex-math tex-display">\lim_{x\to+\infty}F(x)=a-b=1.</span> 由分布函数的非负性，有 <span class="tex-math tex-display">aF_1(x)-bF_2(x)\ge 0,\ \forall x\in R.</span> 即对二元函数 <span class="tex-math">f(u,v)=au-bv</span>，有 <span class="tex-math">\min\limits_{(u,v)\in[0,1]^2}f(u,v)\ge 0</span>，从而 <span class="tex-math tex-display">\begin{cases} a\ge 0\\ b\le 0\\ a-b\ge 0\end{cases}</span> 综上，有 <span class="tex-math tex-display">\begin{cases} a\ge 0\\ b\le 0\\ a-b=1\end{cases}</span> 符合条件的仅有 <span class="tex-math">A</span>.</p>
<p>答案：A.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设随机变量 X 服从正态分布 N<span class="tex-math">(0,1)</span>，对给定的 <span class="tex-math">\alpha\ (0&lt;\alpha&lt;1)</span>，数 <span class="tex-math">u_\alpha</span> 满足 <span class="tex-math">P\{X&gt;u_\alpha\}=\alpha</span>，若 <span class="tex-math">P\{|X|&lt;x\}=\alpha</span>，则 <span class="tex-math">x</span> 等于 <span class="blank"></span>.</p>
<p>(A) <span class="tex-math">u_{\frac{\alpha}{2}}</span>(B) <span class="tex-math">u_{\frac{1-\alpha}{2}}</span>(C) <span class="tex-math">u_{1-\frac{\alpha}{2}}</span>(D) <span class="tex-math">u_{1-\alpha}</span>.</p>
<p><strong>【解答】</strong> 由正态分布的对称性，有 <span class="tex-math tex-display">\alpha=P(|X|\le x)=1-2P(X&gt;x),</span> 即 <span class="tex-math">P(X&gt;x)=\frac{1-\alpha}{2}</span>，则 <span class="tex-math">x=u_{\frac{1-\alpha}{2}}</span>.</p>
<p>答案：B.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从正态分布 <span class="tex-math">N(\mu,\sigma^2)\ (\sigma&gt;0)</span>，且二次方程 <span class="tex-math">y^2+4y+X=0</span> 无实根的概率为 <span class="tex-math">\frac12</span>，则 <span class="tex-math">\mu=</span> <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 二次方程无实根的概率 <span class="tex-math">p</span> 为 <span class="tex-math tex-display">p=P(16-4X&lt;0)=P(X&gt;4)=P(X-\mu&gt;4-\mu)=\frac12,</span> 则 <span class="tex-math">4-\mu=0</span>，即 <span class="tex-math">\mu=4</span>.</p>
<p>答案：<span class="tex-math">4</span>.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>一实习生用同一台机器接连独立地制造 3 个同种零件，第 <span class="tex-math">i</span> 个零件是不合格品的概率 <span class="tex-math">p_i=\frac{1}{i+1}\ (i=1,2,3)</span>，以 X 表示 3 个零件中合格品的个数，则 <span class="tex-math">P(X=2)=</span> <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">A_i=</span>“第 <span class="tex-math">i</span> 个零件合格”，则 <span class="tex-math tex-display">\begin{align*}
P(X=2) &amp;= P(\bar A_1A_2A_3)+P(A_1\bar A_2A_3)+P(A_1A_2\bar A_3)\\
&amp;= (1-p_1)p_2p_3+p_1(1-p_2)p_3+p_1p_2(1-p_3)\\
&amp;= \frac12\cdot\frac23\cdot\frac34+\frac12\cdot\frac13\cdot\frac34+\frac12\cdot\frac23\cdot\frac14 = \frac{11}{24}.
\end{align*}</span> <span class="exam-errata">（勘误：第二行 <span class="tex-math">p_i</span> 与 <span class="tex-math">1-p_i</span> 写反，应为 <span class="tex-math">p_1(1-p_2)(1-p_3)+(1-p_1)p_2(1-p_3)+(1-p_1)(1-p_2)p_3</span>）</span> 答案：<span class="tex-math">\frac{11}{24}</span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立，同分布于期望为 <span class="tex-math">\frac1\lambda</span> 的指数分布，则 <span class="tex-math">\min\{X,Y\}</span> 服从参数为 <span class="blank"></span>的 <span class="blank"></span>分布.</p>
<p><strong>【解答】</strong> <span class="tex-math">F_X(t)=F_Y(t)=(1-\mathrm{e}^{-\lambda t})I(t&gt;0)</span>，则 <span class="tex-math">Z\coloneqq\min\{X,Y\}</span> 的分布函数为 <span class="tex-math tex-display">\begin{align*}
F_Z(z) &amp;= P(\min\{X,Y\}\le z) = 1-P(X&gt;z,Y&gt;z)\\
&amp;= 1-(1-F_X(z))(1-F_Y(z)) = (1-\mathrm{e}^{-2\lambda z})I(z&gt;0),
\end{align*}</span> 即 <span class="tex-math">Z\sim \mathrm{Exp}(2\lambda)</span>.</p>
<p>答案：<span class="tex-math">2\lambda</span>；指数.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{Var}(X)=\mathrm{Var}(Z)</span>，<span class="tex-math">\mathrm{Var}(Y)=4\,\mathrm{Var}(X)</span>，相关系数 <span class="tex-math">\rho_{X,Y}=-1</span>，<span class="tex-math">\rho_{X,Z}=1/2</span>，则 <span class="tex-math">\rho_{X,Y+Z}=</span> <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 要求 <span class="tex-math">\rho_{X,Y+Z}=\dfrac{\mathrm{Cov}(X,Y+Z)}{\sqrt{\mathrm{Var}(X)\mathrm{Var}(Y+Z)}}</span>. <span class="tex-math tex-display">\begin{align*}
\mathrm{Cov}(X,Y+Z) &amp;= \mathrm{Cov}(X,Y)+\mathrm{Cov}(X,Z)\\
&amp;= \rho_{X,Y}\sqrt{\mathrm{Var}(X)\mathrm{Var}(Y)}+\rho_{X,Z}\sqrt{\mathrm{Var}(X)\mathrm{Var}(Z)}\\
&amp;= -2\mathrm{Var}(X)+\frac12\mathrm{Var}(X) = -\frac32\mathrm{Var}(X).
\end{align*}</span> 由于 <span class="tex-math">\rho_{X,Y}=-1</span>，则存在 <span class="tex-math">a&lt;0</span>，<span class="tex-math">b\in R</span>，使得 <span class="tex-math">Y=aX+b</span>，又 <span class="tex-math">\mathrm{Var}(Y)=4\mathrm{Var}(X)</span>，则 <span class="tex-math">a=-2</span>，从而 <span class="tex-math tex-display">\begin{align*}
\mathrm{Var}(Y+Z) &amp;= \mathrm{Var}(Y)+\mathrm{Var}(Z)+2\mathrm{Cov}(Y,Z)\\
&amp;= 5\mathrm{Var}(X)-4\mathrm{Cov}(X,Z) = 3\mathrm{Var}(X).
\end{align*}</span> 则 <span class="tex-math">\rho_{X,Y+Z}=\dfrac{-\frac32\mathrm{Var}(X)}{\sqrt3\,\mathrm{Var}(X)}=-\dfrac{\sqrt3}{2}</span>.</p>
<p>答案：<span class="tex-math">-\frac{\sqrt3}{2}</span>.</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 和 <span class="tex-math">g(x)</span> 为两个概率密度函数，则 <span class="tex-math">af(x)+bg(x)</span> 也是概率密度函数的充要条件为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
af(x)+bg(x)\text{ 为密度函数} &amp;\iff \int_{-\infty}^{\infty} \bigl(af(x)+bg(x)\bigr)\,\mathrm{d}x=a+b=1;\ af(x)+bg(x)\ge 0,\ \forall x\in R\\
&amp;\iff a+b=1,\ a\ge 0,\ b\ge 0.
\end{align*}</span> 答案：<span class="tex-math">a+b=1</span>，<span class="tex-math">a\ge 0</span>，<span class="tex-math">b\ge 0</span>.</p>
</dd>
</dl>
</div>

## 二、

<div class="exam-body" v-pre>
<p>假定某种病菌在全人口中的带菌率为 10%，又在检测时. 带菌者呈阳、阴性反应的概率为 0.95 和 0.05，而不带菌者呈阳、阴性反应的概率则为 0.01 和 0.99.</p>
<p>(1) 现某人被测出呈阳性反应，则该人确为带菌者的概率多少？</p>
<p>(2) 今某人又独立地检测两次，发现 1 次呈阳性反应，1 次呈阴性反应. 问在三次检测中 2 次阳性 1 次阴性的情况下，“该人为带菌者”的概率是多少？</p>
<p><strong>【解答】</strong> (1) 记 <span class="tex-math">A=</span>“检测呈阳性”，<span class="tex-math">B=</span>“该人带菌”，则所求概率即为 <span class="tex-math tex-display">\begin{align*}
P(B\mid A) &amp;= \frac{P(AB)}{P(A)} = \frac{P(A\mid B)P(B)}{P(A\mid B)P(B)+P(A\mid \overline B)P(\overline B)}\\
&amp;= \frac{0.95\times 0.1}{0.95\times 0.1+0.01\times 0.9} = \frac{95}{104}\approx 0.9135.
\end{align*}</span></p>
<p>(2) 记 <span class="tex-math">C=</span>“三次检测中 2 次阳性 1 次阴性”，则所求概率即为 <span class="tex-math tex-display">\begin{align*}
P(B\mid C) &amp;= \frac{P(C\mid B)P(B)}{P(C\mid B)P(B)+P(C\mid \overline B)P(\overline B)}\\
&amp;= \frac{0.95\cdot C_2^1\cdot 0.05\cdot 0.95\times 0.1}{0.95\cdot C_2^1\cdot 0.05\cdot 0.95\times 0.1+0.01\cdot C_2^1\cdot 0.01\cdot 0.99\times 0.9}\\
&amp;= \frac{45125}{46016}\approx 0.9806.
\end{align*}</span></p>
</div>

## 三、

<div class="exam-body" v-pre>
<p>二维随机变量 <span class="tex-math">(X,Y)</span> 的密度函数为： <span class="tex-math tex-display">f(x,y)=\begin{cases} A\mathrm{e}^{-(3x+4y)}, &amp; (x&gt;0,y&gt;0)\\ 0, &amp; \text{其他}\end{cases}</span> (1) 试求系数 <span class="tex-math">A=</span>?</p>
<p>(2) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 是否独立?</p>
<p>(3) 试求 <span class="tex-math">Z=X+Y</span> 的密度函数 <span class="tex-math">f_Z(z)</span>;</p>
<p>(4) 试求 <span class="tex-math">\mathrm{Var}(X\mid X+Y=1)</span>.</p>
<p><strong>【解答】</strong> (1) 由规范性，有 <span class="tex-math tex-display">1=\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}f(x,y)\,\mathrm{d}x\,\mathrm{d}y = A\int_0^{\infty}\int_0^{\infty}\mathrm{e}^{-3x-4y}\,\mathrm{d}x\,\mathrm{d}y=\frac{A}{12},</span> 则 <span class="tex-math">A=12</span>.</p>
<p>(2) <span class="tex-math tex-display">f_X(x)=\int_{-\infty}^{\infty}f(x,y)\,\mathrm{d}y = 3\mathrm{e}^{-3x}I(x&gt;0)\int_0^{\infty}4\mathrm{e}^{-4y}\,\mathrm{d}y = 3\mathrm{e}^{-3x}I(x&gt;0).</span> 同理有 <span class="tex-math">f_Y(y)=4\mathrm{e}^{-4y}I(y&gt;0)</span>，则 <span class="tex-math">f(x,y)=f_X(x)f_Y(y)</span>，<span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立.</p>
<p>(3) 由卷积公式，有 <span class="tex-math tex-display">f_Z(z)=\int_{-\infty}^{\infty}f(x,z-x)\,\mathrm{d}x=\int_0^z 12\mathrm{e}^{x-4z}I(z&gt;0)\,\mathrm{d}x = 12(\mathrm{e}^{-3z}-\mathrm{e}^{-4z})I(z&gt;0).</span></p>
<p>(4) <span class="tex-math">X</span> 与 <span class="tex-math">Z=X+Y</span> 的联合分布函数为 <span class="tex-math tex-display">\begin{align*}
F_{XZ}(x,z) &amp;= P(X\le x,X+Y\le z) = \iint\limits_{\substack{u\le x\\ u+v\le z}} f(u,v)\,\mathrm{d}u\,\mathrm{d}v\\
&amp;= \begin{cases}
\int_0^z\int_0^{z-u}12\mathrm{e}^{-3u-4v}\,\mathrm{d}v\,\mathrm{d}u, &amp; 0&lt;z\le x\\
\int_0^x\int_0^{z-u}12\mathrm{e}^{-3u-4v}\,\mathrm{d}v\,\mathrm{d}u, &amp; 0&lt;x&lt;z\\
0, &amp; \text{else}
\end{cases}\\
&amp;= \begin{cases}
1-\mathrm{e}^{-3z}+3\mathrm{e}^{-4z}-3\mathrm{e}^{-5z}, &amp; 0&lt;z\le x\\
1-\mathrm{e}^{-3x}+3\mathrm{e}^{-4z}-3\mathrm{e}^{x-4z}, &amp; 0&lt;x&lt;z\\
0, &amp; \text{else}
\end{cases}
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">0&lt;z\le x</span> 分支应为 <span class="tex-math">1-4\mathrm{e}^{-3z}+3\mathrm{e}^{-4z}</span>）</span> 则给定 <span class="tex-math">Z=X+Y=1</span> 的条件下，<span class="tex-math">X</span> 的条件密度为 <span class="tex-math tex-display">f_{X\mid Z=1}(x\mid z=1)=\frac{f_{XZ}(x,1)}{f_Z(1)}=\frac{\mathrm{e}^x}{\mathrm{e}-1}I(0&lt;x&lt;1).</span> 从而 <span class="tex-math">E(X\mid X+Y=1)=\frac{1}{\mathrm{e}-1}</span>，<span class="tex-math">E(X^2\mid X+Y=1)=\frac{\mathrm{e}-2}{\mathrm{e}-1}</span>，故 <span class="tex-math tex-display">\begin{align*}
\mathrm{Var}(X\mid X+Y=1) &amp;= E(X^2\mid X+Y=1)-\bigl(E(X\mid X+Y=1)\bigr)^2\\
&amp;= \frac{\mathrm{e}^2-3\mathrm{e}+1}{(\mathrm{e}-1)^2}.
\end{align*}</span></p>
</div>

## 四、

<div class="exam-body" v-pre>
<p>在一家保险公司里有 10000 个老人参加保险，每人每年付 200 元保险费，在一年内一个人死亡的概率为 0.017，死亡时其家属可向保险公司领取 10000 元的保险金，问：</p>
<p>(1) 保险公司亏本的概率多大?</p>
<p>(2) 保险公司一年的利润不少于 10 万元且不超过 20 万元的概率多大?</p>
<p><strong>【解答】</strong> (1) 对 <span class="tex-math">n=10000</span>，<span class="tex-math">p=0.017</span>，记 <span class="tex-math tex-display">X_i=\begin{cases}1, &amp; i\text{ 老人在年内死亡}\\ 0, &amp; \text{否则}\end{cases}</span> 则 <span class="tex-math">X_1,\dots,X_n\overset{\text{i.i.d.}}{\sim}B(1,p)</span>. 由中心极限定理，亏本概率 <span class="tex-math">p</span> 为 <span class="tex-math tex-display">\begin{align*}
p &amp;= P\left(10000\sum_{i=1}^n X_i&gt;2000000\right) = P\left(\sum_{i=1}^n X_i&gt;200\right)\\
&amp;= P\left(\frac{\sum\limits_{i=1}^n X_i-np}{\sqrt{np(1-p)}}&gt;\frac{200-np}{\sqrt{np(1-p)}}\right)
\approx 1-\Phi\left(\frac{200-np}{\sqrt{np(1-p)}}\right)\\
&amp;\approx 1-\Phi(2.32)\approx 0.01.
\end{align*}</span></p>
<p>(2) 利用中心极限定理，所求概率 <span class="tex-math">p'</span> 为 <span class="tex-math tex-display">\begin{align*}
p' &amp;= P\left(100000\le 2000000-10000\sum_{i=1}^n X_i\le 200000\right) = P\left(180\le\sum_{i=1}^n X_i\le 190\right)\\
&amp;= P\left(\frac{180-np}{\sqrt{np(1-p)}}\le\frac{\sum\limits_{i=1}^n X_i-np}{\sqrt{np(1-p)}}\le\frac{190-np}{\sqrt{np(1-p)}}\right)\\
&amp;\approx \Phi(1.55)-\Phi(0.77)\approx 0.16.
\end{align*}</span></p>
</div>

### 以下两题选做一题，只算一题得分

## 五、

<div class="exam-body" v-pre>
<p>设某两个风险 <span class="tex-math">(X,Y)</span> 服从二元正态分布 <span class="tex-math">N\bigl(\mu,2\mu,\sigma^2,2\sigma^2,\sqrt2/4\bigr)</span>，某投资者购买了一个基于这两只风险和的金融衍生品（欧式看涨期权），即到期收益为 <span class="tex-math tex-display">(X+Y-3\mu)_+=\max\{X+Y-3\mu,0\}.</span> (1) 求到期收益的均值 <span class="tex-math">\mathbb{E}\left[(X+Y-3\mu)_+\right]</span>.</p>
<p>(2) 求到期收益的方差 <span class="tex-math">\mathrm{Var}\left[(X+Y-3\mu)_+\right]</span>.</p>
<p><strong>【解答】</strong> (1) 由于 <span class="tex-math">Z\coloneqq X+Y-3\mu\sim N(0,4\sigma^2)</span>，则 <span class="tex-math tex-display">E[(X+Y-3\mu)_+]=EZ_+=\int_0^{\infty}zf_Z(z)\,\mathrm{d}z=\int_0^{\infty}\frac{z}{\sqrt{8\pi\sigma^2}}\mathrm{e}^{-\frac{z^2}{8\sigma^2}}\,\mathrm{d}z=\sqrt{\frac{2}{\pi}}\,\sigma.</span></p>
<p>(2) <span class="tex-math tex-display">E[(X+Y-3\mu)_+^2]=EZ_+^2=\int_0^{\infty}z^2f_Z(z)\,\mathrm{d}z=\int_0^{\infty}\frac{z^2}{\sqrt{8\pi\sigma^2}}\mathrm{e}^{-\frac{z^2}{8\sigma^2}}\,\mathrm{d}z=2\sigma^2,</span> 则 <span class="tex-math">\mathrm{Var}[(X+Y-3\mu)_+]=EZ_+^2-(EZ_+)^2=\left(2-\frac{2}{\pi}\right)\sigma^2</span>.</p>
</div>

## 六、

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">U_1,\cdots,U_n</span> 为在 <span class="tex-math">(0,1)</span> 中均匀分布的独立随机变量. 对 <span class="tex-math">0&lt;x&lt;1</span> 定义 <span class="tex-math tex-display">I(X\le x)=\begin{cases}1, &amp; X\le x,\\ 0, &amp; X&gt;x,\end{cases}</span> 并记 <span class="tex-math">F_n(x)=\dfrac1n\sum\limits_{k=1}^n I(U_k\le x)</span>，<span class="tex-math">0\le x\le 1</span>，这是 <span class="tex-math">U_1,\cdots,U_n</span> 的经验分布函数。试求</p>
<p>(1) <span class="tex-math">F_n(x)</span> 的均值和方差.</p>
<p>(2) <span class="tex-math">F_n(x)</span> 与 <span class="tex-math">F_n(y)</span> 的协方差 <span class="tex-math">(0&lt;x,y&lt;1)</span>.</p>
<p><strong>【解答】</strong> (1) 由于 <span class="tex-math">0\le x\le 1</span>，则有 <span class="tex-math tex-display">EF_n(x)=\frac1n\sum_{k=1}^n EI(U_k\le x)=P(U_1\le x)=x,</span> <span class="tex-math tex-display">\begin{align*}
\mathrm{Var}(F_n(x)) &amp;= \frac1n\mathrm{Var}(I(U_1\le x)) = \frac1n\left(EI^2(U_1\le x)-[EI(U_1\le x)]^2\right)\\
&amp;= \frac1n\left(EI(U_1\le x)-[EI(U_1\le x)]^2\right) = \frac{x-x^2}{n}.
\end{align*}</span></p>
<p>(2) 由于 <span class="tex-math">0&lt;x,y&lt;1</span>，则 <span class="tex-math tex-display">\begin{align*}
\mathrm{Cov}(F_n(x),F_n(y)) &amp;= \mathrm{Cov}\left(\frac1n\sum_{k=1}^n I(U_k\le x),\ \frac1n\sum_{l=1}^n I(U_l\le y)\right)\\
&amp;= \frac{1}{n^2}\sum_{k=1}^n\mathrm{Cov}\left(I(U_k\le x),\ \sum_{l=1}^n I(U_l\le y)\right)\\
&amp;= \frac{1}{n^2}\sum_{k=1}^n\mathrm{Cov}\bigl(I(U_k\le x),I(U_k\le y)\bigr)\\
&amp;= \frac1n\mathrm{Cov}\bigl(I(U_1\le x),I(U_1\le y)\bigr)\\
&amp;= \frac1n\bigl(E[I(U_1\le x)I(U_1\le y)]-EI(U_1\le x)\,EI(U_1\le y)\bigr)\\
&amp;= \frac{\min\{x,y\}-xy}{n}.
\end{align*}</span></p>
</div>

### 附录

<div class="exam-body" v-pre>
<p>分布及分位数：<span class="tex-math">\Phi(0.77)=0.78</span>，<span class="tex-math">\Phi(1.55)=0.94</span>，<span class="tex-math">\Phi(2.32)=0.99</span>.</p>
</div>
