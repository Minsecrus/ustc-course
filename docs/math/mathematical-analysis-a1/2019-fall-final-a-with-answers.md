---
title: "2019 年秋季学期数学分析 A1 期末试卷（A 卷）及参考解答"
---

# 2019 年秋季学期数学分析 A1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2019-fall-final-a) / [答案](/math/mathematical-analysis-a1/2019-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2019-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2019-fall-final-a/2019-fall-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2019-fall-final-a.pdf)

</div>

$\bullet$ $\mathbb R$ 表示全体实数集合，$\mathbb N$ 表示全体非负整数集合，$\mathbb N^*$ 表示全体正整数集合。

### 一、（20分）

直接写出如下各类积分的答案，不要中间过程。

- (a) $\displaystyle\int\sin^3x\cos x\,\mathrm{d} x$；
- (b) $\displaystyle\int_0^1x^{2020}\,\mathrm{d} x$；
- (c) $\displaystyle\int_0^1\frac{\mathrm dx}{\sqrt x}$；
- (d) $\displaystyle\int_{-\infty}^{+\infty}\frac{\mathrm dx}{1+x^2}$。

**【解答】** 每问5分。答案依次为

$$
\frac{\sin^4x}{4}+C,\qquad\frac1{2021},\qquad2,\qquad\pi.
$$

### 二、（15分）

- (a) 设 $f$ 是有限闭区间 $[a,b]$ 上的有界函数。叙述 $f$ 在 $[a,b]$ 上黎曼可积的定义，以及 $f$ 在 $[a,b]$ 上的黎曼积分 $\int_a^bf(x)\,\mathrm{d} x$ 的定义。

  **【解答】** 评分：写出黎曼可积的定义得5分，写出黎曼积分的定义得1分。

  有界函数 $f$ 在 $[a,b]$ 上黎曼可积，是指存在 $I\in\mathbb R$，使对任意 $\varepsilon>0$，存在 $\delta>0$，对任意分割 $P:a=x_0<\cdots<x_n=b$ 及任意标记点 $\xi_i\in[x_{i-1},x_i]$，只要 $\|P\|=\max_i(x_i-x_{i-1})<\delta$，便有

  $$
  \left|\sum_{i=1}^nf(\xi_i)(x_i-x_{i-1})-I\right|<\varepsilon.
  $$

  此 $I$ 唯一，定义为 $\int_a^bf(x)\,\,\mathrm{d} x$。唯一性可对两个候选值取同一足够细的标记分割，再用三角不等式证明。
  等价地，令 $L(f,P)$、$U(f,P)$ 为各小区间下确界、上确界乘区间长度之和，可积当且仅当 $\sup_PL(f,P)=\inf_PU(f,P)$，公共值即积分。

- (b) 叙述一个刻画有限闭区间 $[a,b]$ 上函数 $f$ 黎曼可积的充分必要条件，并由之推导出 $[a,b]$ 上的单调函数一定黎曼可积。

  **【解答】** 评分：写出 Lebesgue 定理得5分。由于 $[a,b]$ 上的单调函数有界（2分），并且只有至多可数个间断点（2分），由 Lebesgue 定理得到可积性质。

  另一种写法：有界函数 $f$ 黎曼可积的充要条件是：任给 $\varepsilon>0$，存在分割 $P$ 使 $U(f,P)-L(f,P)<\varepsilon$。
  若 $f$ 单调不减，则 $f(a)\le f(x)\le f(b)$，故有界。把区间 $n$ 等分，得

  $$
  U(f,P_n)-L(f,P_n)=\frac{b-a}{n}\sum_{i=1}^n(f(x_i)-f(x_{i-1}))
  =\frac{(b-a)(f(b)-f(a))}{n}.
  $$

  取 $n>(b-a)(f(b)-f(a))/\varepsilon$ 即得判据。单调不增时对 $-f$ 应用同一论证，故闭区间上的单调函数均黎曼可积。

### 三、（15分）

- (a) 设 $n$ 为正整数，设 $f$ 在 $\mathbb R$ 上有 $(n+1)$ 阶导函数，写出 $f$ 的带 Lagrange 余项的 $n$ 次 Maclaurin 展开式。

  **【解答】** 评分：5分。

  对 $x\ne0$，有 $\xi$ 严格位于 $0,x$ 之间，使

  $$
  f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(0)}{k!}x^k+
  \frac{f^{(n+1)}(\xi)}{(n+1)!}x^{n+1}.
  $$

  当 $x=0$ 时等式直接为 $f(0)=f(0)$，余项为零。验证时令 $P_n$ 为上述多项式，$c=[f(x)-P_n(x)]/x^{n+1}$，并令 $G(t)=f(t)-P_n(t)-ct^{n+1}$。$G(x)=0$ 且 $G^{(k)}(0)=0$ 对 $0\le k\le n$ 成立。逐次应用 Rolle 定理得区间内部某 $\xi$ 满足 $G^{(n+1)}(\xi)=0$，推出公式。这里只需 $f^{(n+1)}$ 存在。

- (b) 称级数 $\sum_{k=1}^{\infty}a_k$ 收敛，是指部分和数列 $\{S_n\}$ 收敛，其中 $S_n=a_1+\cdots+a_n$。证明：对于任意实数 $x$，如下两个级数

  $$
  \sum_{k=1}^{\infty}\frac{x^k}{k!},\qquad\sum_{k=1}^{\infty}(-1)^k\frac{x^{2k} }{(2k)!}
  $$

  分别收敛于 $e^x-1$，$\cos x-1$。

  **【解答】** 评分：两小问各5分，写出两个函数的带 Lagrange 或者 Cauchy 余项的 Maclaurin 展开式各得3分，固定 $x$，当展开式阶数趋于无穷时，余项趋于零（2分）。

  固定 $x\in\mathbb R$。若 $x=0$ 结论直接成立。令 $a_m=|x|^m/m!$，则 $a_{m+1}/a_m=|x|/(m+1)\to0$，故 $a_m\to0$。
  Taylor公式给出

  $$
  e^x=\sum_{k=0}^n\frac{x^k}{k!}+R_n,\qquad |R_n|\le e^{|x|}\frac{|x|^{n+1} }{(n+1)!}\to0.
  $$

  因此从第1项开始的有限部分和趋于 $e^x-1$。
  同理，把 $\cos x$ 展开到 $2n+1$ 阶，奇数阶零点导数为0，且余项绝对值不超过 $|x|^{2n+2}/(2n+2)!\to0$。故

  $$
  \boxed{\sum_{k=1}^{\infty}\frac{x^k}{k!}=e^x-1,\qquad
  \sum_{k=1}^{\infty}(-1)^k\frac{x^{2k} }{(2k)!}=\cos x-1.}
  $$

### 四、（共18分）

计算题，要求完整解答过程。

**【解答】** 评分：(1--3)各6分，过程正确但结果错误扣两分。

- (1) 求不定积分 $\displaystyle\int\frac{\sqrt[3]{1+\sqrt[4]x} }{\sqrt x}\,\mathrm{d} x$，$x>0$。

  **【解答】** 答案为

  $$
  \frac{12}7(1+\sqrt[4]x)^{7/3}-3(1+\sqrt[4]x)^{4/3}+C.
  $$

  令 $t=x^{1/4}>0$，则 $x=t^4$，$\mathrm dx=4t^3\,\mathrm dt$，$\sqrt{x}=t^2$。再令 $u=1+t$，可得

  $$
  \int \frac{(1+x^{1/4})^{1/3} }{\sqrt{x} }\,\mathrm dx
  =4\int t(1+t)^{1/3}\,\mathrm dt
  =4\int(u^{4/3}-u^{1/3})\,\mathrm du
  =\frac{12}7u^{7/3}-3u^{4/3}+C.
  $$

  代回 $u=1+x^{1/4}$，即得所求原函数。

- (2) 计算 $\displaystyle\int_0^{\pi/2}\cos^{100}x\,\mathrm{d} x$。

  **【解答】** 答案为 $\dfrac{(99)!!}{(100)!!}\dfrac\pi2$。

  记 $I_m=\int_0^{\pi/2}\cos^m x\,\mathrm dx$。对 $m\ge2$，分部积分得到 $I_m=(m-1)\int_0^{\pi/2}\cos^{m-2}x\sin^2x\,\mathrm dx=(m-1)(I_{m-2}-I_m)$，即 $I_m=\frac{m-1}{m}I_{m-2}$。由 $I_0=\pi/2$，

  $$
  I_{100}=\frac{99!!}{100!!}\frac{\pi}{2}=\frac{\pi}{2^{101} }\binom{100}{50}.
  $$

- (3) 求使无穷积分 $\displaystyle\int_2^{\infty}e^{ax}x^b(\ln x)^c\,\mathrm{d} x$ 收敛的所有实数三元组 $(a,b,c)$。

  **【解答】** 所求的三元数组 $(a,b,c)$ 全体构成如下集合

  $$
  \mathbb R_{<0}\times\mathbb R^2\ \cup\ \{0\}\times\mathbb R_{<-1}\times\mathbb R\ \cup\ \{(0,-1)\}\times\mathbb R_{<-1}.
  $$

  被积函数在 $[2,\infty)$ 连续且正。由于 $b\ln x+c\ln\ln x=o(x)$，当 $a>0$ 时被积函数趋于 $+\infty$，最终大于1，故积分发散；当 $a<0$ 时，最终有
  $e^{ax}x^b(\ln x)^c\le e^{ax/2}$，故积分收敛。
  当 $a=0$，对任意 $\eta>0$，有 $(\ln x)^c=o(x^\eta)$ 及 $x^{-\eta}=o((\ln x)^c)$。
  若 $b<-1$，选 $p\in(b,-1)$，被积函数为 $o(x^p)$，故收敛；若 $b>-1$，选 $p\in(-1,b)$，被积函数与 $x^p$ 的比趋于 $+\infty$，故发散。
  若 $b=-1$，令 $u=\ln x$，积分化为 $\int_{\ln2}^\infty u^c\,\,\mathrm{d} u$，当且仅当 $c<-1$ 收敛。
  因此全部参数为

  $$
  \boxed{\{a<0\}\ \cup\ \{a=0,\ b<-1\}\ \cup\ \{a=0,\ b=-1,\ c<-1\},}
  $$

  各集合中未限制的参数均可取任意实数。

### 五、（10分）

设 $x\in[1,+\infty)$，设 $n\in\mathbb N^*$。

- (a) 证明如下恒等式

  $$
  \begin{aligned}
  \int_x^{+\infty}t^{-1}e^{x-t}\,\mathrm{d} t
  &=\frac1x-\frac1{x^2}+\frac{2!}{x^3}-\cdots+\frac{(-1)^{n-1}(n-1)!}{x^n}\\
  &\quad+(-1)^nn!\int_x^{+\infty}\frac{e^{x-t} }{t^{n+1} }\,\mathrm{d} t.
  \end{aligned}
  $$

  **【解答】** 利用分部积分以及归纳法或者递推得证（4分）。

  具体地，固定 $x\ge1$，令 $I_k=\int_x^\infty e^{x-t}t^{-k}\,\,\mathrm{d} t$。因 $0\le I_k\le x^{-k}$，各积分收敛。先在 $[x,R]$ 分部积分，再令 $R\to\infty$，边界 $e^{x-R}R^{-k}\to0$，得

  $$
  I_k=x^{-k}-kI_{k+1}.
  $$

  由此式对 $n$ 归纳可得

  $$
  I_1=\sum_{k=1}^{n}\frac{(-1)^{k-1}(k-1)!}{x^k}+(-1)^nn!I_{n+1}.
  $$

  将 $I_1,I_{n+1}$ 的定义代回，正是题设恒等式。

- (b) 设 $u_{n-1}(x)=\dfrac{(-1)^{n-1}(n-1)!}{x^n}$。证明级数 $\sum_{m=0}^{\infty}u_m(x)$ 不收敛。

  **【解答】** 由于 $\lim_{n\to\infty}|u_{n-1}(x)|=+\infty$，则级数发散（2分）。

- (c) 当 $x$ 充分大时，请问能适当取部分和 $S_n(x)=\sum_{m=0}^nu_m(x)$ 来近似 $\int_x^{+\infty}t^{-1}e^{x-t}\,\mathrm{d} t$ 吗？说明理由。

  **【解答】** 分析合理即可得4分。记 $f(x)=\int_x^{\infty}t^{-1}e^{x-t}\,\mathrm{d} t$。那么当 $x\ge2n$ 时，我们有

  $$
  \begin{aligned}
  |f(x)-S_n(x)|&=(n+1)!\int_x^{\infty}\frac{e^{x-t}\,\mathrm{d} t}{t^{n+2} }\\
  &\le(n+1)!\int_x^{\infty}\frac{\mathrm dt}{t^{n+2} }=\frac{n!}{x^{n+1} }\le\frac1{2^{n+1}n^2}.
  \end{aligned}
  $$

  所以当 $x\gg1$ 时，取 $n=[x/2]$，那么 $S_n(x)$ 可以很好地近似 $f(x)$。

### 六$^\star$、（8分）

设 $\mathbb R$ 上的函数 $f$ 有任意阶导数，并且对于任意 $k\in\mathbb N$，存在 $C_k>0$ 使得

$$
\sup_{x\in\mathbb R}\bigl(|x|^k|f(x)|+|f^{(k)}(x)|\bigr)\le C_k.
$$

证明：对于任意 $k,\ell\in\mathbb N$，存在 $C_{k,\ell}>0$ 使得

$$
\sup_{x\in\mathbb R}|x|^k|f^{(\ell)}(x)|\le C_{k,\ell}.
$$

**【解答】** 观察到，可以约化为证明：对于任意 $k\in\mathbb N^*$，存在 $D_k>0$，对于任意绝对值大于2的数 $x\in\mathbb R$，成立

$$
|x|^k|f'(x)|\le D_k.\qquad(\star)\tag{1}
$$

(4分) 任给 $\epsilon>0$，由 Taylor 定理，存在 $\theta\in(0,1)$，使得

$$
f(x+\epsilon)-f(x)=f'(x)\epsilon+\frac12 f''(x+\theta\epsilon)\epsilon^2.
$$

于是，我们有

$$
|f'(x)|\le\frac{|f(x+\epsilon)|+|f(x)|}\epsilon+\frac12|f''(x+\theta\epsilon)|\epsilon.
$$

将 $\epsilon=1/|x|^k$ 代入上式，并利用已知条件，得到

$$
\begin{aligned}
|f'(x)|&\le\frac{C_2}2|x|^{-k}+|x|^{-k}\cdot|x|^{2k}\bigl(|f(x)|+|f(x+|x|^{-k})|\bigr)\\
&\le\frac{C_2}2|x|^{-k}+C_{2k}|x|^{-k}\\
&\quad+|x|^{-k}\cdot\bigl(2|x+|x|^{-k}|\bigr)^{2k}|f(x+|x|^{-k})|\\
&\le\bigl(C_2/2+(2^{2k}+1)C_{2k}\bigr)|x|^{-k}.
\end{aligned}
$$

取 $D_k=C_2/2+(2^{2k}+1)C_{2k}$，即证($\star$)。（4分）

### 七$^\star$、（14分）

设 $u,v$ 为 $\mathbb R$ 上的有界函数，并且它们都只有有限个间断点，再设 $u,v$ 其中之一在一个有限区间外恒为零，定义 $u$ 与 $v$ 的卷积为

$$
u*v(x)=\int_{-\infty}^{\infty}u(x-y)v(y)\,\mathrm{d} y.
$$

- (a) 证明：$u*v$ 在 $\mathbb R$ 上一致连续。

  **【解答】** 一共6分，可以分三个步骤证明。

  (a1) 由于 $u*v=v*u$，所以可不妨设 $u$ 在一个有限区间外等于零，设 $M=\sup_{x\in\mathbb R}(|v|+1)$。（2分）

  (a2) 设 $u$ 连续，那么 $u$ 在 $\mathbb R$ 上一致连续。由之以及 $v$ 有界，可以证明 $u*v$ 一致连续。事实上，任取 $x,y$，我们有

  $$
  \begin{aligned}
  |u*v(x)-u*v(y)|&=\left|\int\bigl(u(x-t)-u(y-t)\bigr)v(t)\,\mathrm{d} t\right|\\
  &\le M\int|u(x-t)-u(y-t)|\,\mathrm{d} t.
  \end{aligned}
  $$

  再由 $u$ 一致连续并且在一个有限区间外为零，即证 $u*v$ 一致连续。

  (a3) 任取 $\epsilon>0$，设 $M=\sup_{x\in\mathbb R}(|v|+1)$。模仿习题6.5.2的证明，可以取得 $\tilde u\in C_0^0(\mathbb R)$：

  $$
  \int|u-\tilde u|<\frac\epsilon{4M}.
  $$

  再由三角不等式，得到

  $$
  \begin{aligned}
  |u*v(x)-u*v(y)|
  &\le|(u-\tilde u)*v(x)|+|\tilde u*v(x)-\tilde u*v(y)|\\
  &\quad+|(\tilde u-u)*v(y)|\\
  &\le2M\int_{-\infty}^{\infty}|u-\tilde u|+|\tilde u*v(x)-\tilde u*v(y)|.
  \end{aligned}
  $$

  再由(a1)以及上面的不等式即证 $u*v$ 一致连续。（2分）

- (b) 设 $a>0$，如下定义 $\mathbb R$ 上的函数 $H_a(x)$：当 $0<x<a$ 时 $H_a(x)=1/a$，在其他地方 $H_a(x)$ 恒为0。设 $k$ 为大于1的整数，设 $a_0\ge a_1\ge\cdots\ge a_k$ 为正数。证明：

  $$
  u_k(x):=H_{a_0}*H_{a_1}*\cdots*H_{a_k}(x)
  $$

  具有 $(k-1)$ 阶连续导数，并且任给 $1\le j\le k-1$，成立估计

  $$
  \sup_{x\in\mathbb R}\left|u_k^{(j)}(x)\right|\le\frac{2^j}{a_0a_1\cdots a_j}.
  $$

  **【解答】** 一共8分，可以分如下四个步骤证明。

  (b1) 设 $u\in C^0(\mathbb R)$，那么

  $$
  u*H_a(x)=a^{-1}\int_0^au(x-t)\,\mathrm{d} t=a^{-1}\int_{x-a}^xu(t)\,\mathrm{d} t
  $$

  属于 $C^1$，其导函数为 $(u(x)-u(x-a))/a$。因此若 $u\in C^k$，那么 $u*H_a\in C^{k+1}$。（2分）

  (b2) 直接计算知道 $H_{a_0}*H_{a_1}(x)$ 在区间 $[0,a_0+a_1]$ 之外等于零，并且在 $[0,a_1]$ 的斜率为 $1/(a_0a_1)$，在 $[a_1,a_0]$ 为常数，在 $[a_0,a_0+a_1]$ 线性单调下降到零。从而 $H_{a_0}*H_{a_1}$ 连续且在一个有限区间之外等于零。由(b1)以及递推得到

  $$
  u_k(x):=H_{a_0}*\cdots*H_{a_{k-2} }*(H_{a_{k-1} }*H_{a_k})(x)\in C^{k-1}.
  $$

  （2分）

  (b3) 任给 $a>0$，定义将函数映成函数的平移算子 $\tau_a$ 为 $(\tau_au)(x)=u(x-a)$。那么由(b1)，如果 $u\in C^0(\mathbb R)$，那么 $(u*H_a)'=\frac{1-\tau_a}{a}(u)$，其中“1”表示恒等算子。于是我们得到当 $j\le k-1$ 时，

  $$
  u_k^{(j)}=\left(\prod_{i=0}^{j-1}\frac{1-\tau_{a_i} }{a_i}\right)(H_{a_j}*\cdots*H_{a_k}).
  $$

  上式中的乘积符号 $\prod$ 表示算子们 $\frac{1-\tau_{a_i} }{a_i}$ 的复合，由于 $\tau_a\tau_b=\tau_b\tau_a$，我们不必在意它们的先后次序。（2分）

  (b4) 设 $u,v$ 满足(a)的条件，并且 $u,v$ 都在一个有限区间外等于零，$w\in C^0(\mathbb R)$，那么成立 $(u*v)*w=u*(v*w)$。令 $w=1$ 得

  $$
  \int u*v=\int u\cdot\int v.
  $$

  由以上两式，我们得到

  $$
  \begin{aligned}
  |u_k^{(j)}(x)|&\le\frac{2^j}{a_0\cdots a_{j-1} }\sup|H_{a_j}*\cdots*H_{a_k}|\\
  &\le\frac{2^j}{a_0\cdots a_{j-1}a_j}\int H_{a_{j+1} }*\cdots*H_{a_k}
  =\frac{2^j}{a_0\cdots a_j}.
  \end{aligned}
  $$

  （2分）
