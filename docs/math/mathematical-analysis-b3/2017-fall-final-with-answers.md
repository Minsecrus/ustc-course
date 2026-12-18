---
title: "2017 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2017 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2017-fall-final) / [答案](/math/mathematical-analysis-b3/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2017-fall-final.pdf)

</div>

注意：

- **$\star$** $\mathbb Z_{>0}$，$\mathbb Z$，$\mathbb R$与$\mathbb R^d$分别指全体正整数的集合，全体整数的集合，全体实数的集合与$d$维欧氏空间。
- **$\star$** 除第一题之外，所有问题之解答须有完整过程。

1. （20分）在试卷或者答题纸上直接写出如下各问的答案，不要计算过程。

   **1a.** $\mathbb R^2$的子集

   $$
   \begin{gathered}
   \left\{(x_1,x_2)\in\mathbb R^2:\frac{x_1^2}{4}+\frac{x_2^2}{9}\le1\right\}
   \bigcup\left\{\left(2+\frac1n,0\right):n\in\mathbb Z_{>0}\right\}\\
   \bigcup\left\{(x_1,x_2)\in\mathbb R^2:(x_1-3)^2+x_2^2=1\right\}
   \end{gathered}
   $$

   的面积（二维Jordan测度）等于 ______ 。

   **1b.** 具体写出一个从$\mathbb R^2$的度量子空间$M_1=\{(x_1,x_2)\in\mathbb R^2:x_2-x_1^2=0\}$到另一个度量子空间$M_2=\{(x_1,x_2)\in\mathbb R^2:x_2=0\}$的同胚映射： ______ 。

   **1c.** 将4阶实方阵全体构成的线性空间$\mathrm{Mat}_4$等同于欧氏空间$\mathbb R^{4\times4}$。那么四阶正交矩阵全体$\mathrm O(4)$是$\mathrm{Mat}_4$中的 ______ 维$C^\infty$曲面。

   **1d.** $(0,+\infty)$上的函数$\dfrac1x$关于点$x_0>0$的幂级数展开式为 ______ 。

   **1e.** 极限$\displaystyle\lim_{k\to\infty}\left(\lim_{j\to\infty}\bigl(\sin(k!\pi^2)\bigr)^{2j}\right)$等于 ______ 。

   **【解答】** 每问4分，给分为0，4分，共两档。

   1a. $6\pi$；  1b. $M_1\ni(x_1,x_2)\mapsto(x_1,0)\in M_2$；  1c. $6$；
   1d. $\displaystyle\frac1{x_0}\sum_{n=0}^{\infty}(-1)^n\left(\frac{x-x_0}{x_0}\right)^n$；  1e. $0$。

2. （12分）设$f:M\to N$为度量空间之间的映射。证明关于$f$的如下两个条件等价：

   (1) 任意$N$的闭子集$A$在$f$下的原像$f^{-1}(A)$为$M$中的闭子集。

   (2) 任给$M$中的收敛点列$\{p_n\}$，$\{f(p_n)\}$在$N$中收敛。

   **【解答】** 每问6分，给分为0--6分，共7档。

   (1)$\Longrightarrow$(2) 由(1)以及闭集的余集为开集，我们知道任意$N$的开子集$U$在$f$下的原像$f^{-1}(U)$为$M$中的开子集。（2分）设$p_n\to p$ in $M$，利用反证法证明$f(p_n)\to f(p)$。若不然，通过取子列的方法，我们可以不妨设存在$\epsilon_0>0$：$d\bigl(f(p_n),f(p)\bigr)\ge\epsilon_0$ for all $n$。（2分）记$B$为$N$中以$f(p)$为中心，以$\epsilon_0$为半径的开球。由于$f^{-1}(B)$为$M$的包含$p$的开集以及$p_n\to p$，当$n$充分大时，$p_n\in f^{-1}(B)$，从而$f(p_n)\in B$。矛盾！（2分）

   (2)$\Longrightarrow$(1) 任取$N$的闭子集$A$，任取$f^{-1}(A)$中的收敛点列$p_n$，设$p_n\to p\in M$。由条件(2)，$f(p_n)$在$N$中收敛。（2分）对收敛于$p$的新混合点列$p_1,p,p_2,p,\cdots$运用条件(2)，（2分）得$f(p_n)\to f(p)$。由于$f(p_n)$属于闭集$A$，所以$f(p)\in A$，从而$p\in f^{-1}(A)$。得证$f^{-1}(A)$为闭集。（2分）

3. （8分）设$E$是$\mathbb R$的非空子集，且实数$y$是两个数列$\{x_n\}$与$\{y_n\}$的公共极限，其中$x_n$属于$E$，$y_n$是$E$的下界。证明$y$是$E$的下确界。

   **【解答】** 给分为0--8分，共9档。

   由于$y$是$E$的下界的极限，$y$亦为$E$的下界。（4分）任给$E$的下界$z$，由于$x_n\ge z$，取极限得$y\ge z$。从而得到$y$是$E$的最大下界。（4分）

4. （10分）称紧致区间$I$上的函数列$f_1,f_2,\cdots$逐点有界，是指对于任意$x\in I$，存在$M(x)>0$使得对于所有$k$成立$|f_k(x)|\le M(x)$。称$f_1,f_2,\cdots$逐点等度连续，是指对于任意$x\in I$与任意$1/m$，存在与$x$及$1/m$都有关系的$1/n$，使得对于所有$k$与所有和$x$的距离小于$1/n$的$y\in I$，成立$|f_k(x)-f_k(y)|\le1/m$。证明：紧致区间$I$上逐点有界且逐点等度连续的函数列$f_1,f_2,\cdots$必定存在一个逐点收敛的子列。

   **【解答】** 给分为0--10分共11档。这个题中的“紧致”条件是多余的，命题对于一般的区间都成立。

   任取$\epsilon>0$，对于任意$x\in I$，存在$I$中的包含$x$的开集$U_x$，任给$y\in U_x$，任给$k$，都有$|f_k(x)-f_k(y)|<\frac\epsilon3$。由于$\{f_n\}$逐点有界，利用对角线证法，可以不妨设$\{f_n\}$在$I$的一个可数稠密子集$\{a_1,a_2,\cdots\}$上逐点收敛。

   任取$x\in I$，由稠密性不妨设$a_1$属于$U_x$。由于$\{f_n(a_1)\}$收敛，那么存在$N$，当$k,\ell\ge N$时，$|f_k(a_1)-f_\ell(a_1)|<\frac\epsilon3$。此时，再由第一段中的不等式和三角不等式，成立

   $$
   |f_k(x)-f_\ell(x)|\le|f_k(x)-f_k(a_1)|+|f_k(a_1)-f_\ell(a_1)|+|f_\ell(a_1)-f_\ell(x)|<3\cdot\frac\epsilon3.
   $$

   即证$\{f_n\}$逐点收敛。

5. （12分）设$f$是$\mathbb R$上的$2\pi$周期函数且在任何紧致区间上黎曼可积。

   **5A**  证明必定存在$x_0\in\mathbb R$使得$\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)$，其中

   $$
   \sigma_Nf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)K_N(y)\,\mathrm{d} y,\qquad K_N(x)=\frac1{N+1}\left(\frac{\sin\frac{(N+1)y}{2} }{\sin\frac y2}\right)^2.
   $$

   （$K_N$ 定义式中左右两边的自变量原文如此。）

   **5B**  证明在区间$[-\pi,\pi]$上满足上述性质的点$x_0$的全体构成一个不可数集合。

   **【解答】** 5A为9分，给分为0--9分共10档。5B为3分，给分为0--3分共4档。

   **5A** 分两步证明命题。

   *Step 1.* 若$f$在$x_0$连续，那么必定成立$\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)$。（6分）这是一道作业题，过程略。

   *Step 2.* $f$一定有连续点。（3分）事实上，只需证明$f|_{[-\pi,\pi]}$在区间内部$(-\pi,\pi)$一定有连续点。由于$f$在该区间上黎曼可积，由第六章的定理知：任给$\epsilon>0$，存在开区间列$I_n$，使得$f$在$[-\pi,\pi]$上的不连续点集合可以包含于并集$\bigcup_nI_n$，并且$\sum_n|I_n|<\epsilon$。若$f$在$(\pi,\pi)$（原文如此，应为$(-\pi,\pi)$）上任意点都不连续，那么任给$1>\epsilon>0$，存在开区间列$I_n$，$[-\pi,\pi]\subset\bigcup_nI_n$，并且$\sum_n|I_n|<\epsilon$。由于$[-\pi,\pi]$紧致，所以它包含于有限个长度之和小于1的开区间，矛盾！

   **5B** $f$在$(-\pi,\pi)$上的连续点集合不可数。若不然，任给$\epsilon>0$，可数集合会包含于一列长度和小于$\epsilon$的开区间之并，再由Step 2的推理即得证。（3分）

   **补充（Step 1 的过程，原参考答案从略）**：$K_N(y)=(N+1)^{-1}\bigl|\sum_{k=0}^Ne^{iky}\bigr|^2\ge0$，展开后积分知$\int_{-\pi}^{\pi}K_N=2\pi$。给定$\varepsilon>0$，取$0<\delta<\pi$使$|y|<\delta$时$|f(x_0-y)-f(x_0)|<\varepsilon$。函数有界，设$M=\sup|f|$。将卷积分割为近段与远段，近段差的贡献至多$\varepsilon$；远段因$K_N\le[(N+1)\sin^2(\delta/2)]^{-1}$，贡献至多$2M/[(N+1)\sin^2(\delta/2)]\to0$。

6. （8分）将$n$阶实方阵全体构成的线性空间$\mathrm{Mat}_n$等同于欧氏空间$\mathbb R^{n^2}$。证明：存在$\mathrm{Mat}_n$的包含$n$阶单位矩阵$I_n$的开集$U$与$V$，对于$V$中的任意矩阵$A$，在$U$中存在唯一的矩阵$X$，使得

   $$
   X^{2018}-X^{2017}+X=A.
   $$

   **【解答】** 分为0--8分共9档。定义映射$f:\mathrm{Mat}_n\to\mathrm{Mat}_n$为$f(X)=X^{2018}-X^{2017}+X$。将$\mathrm{Mat}_n$与$\mathbb R^{n\times n}$等同起来，那么$f(X)$的每个分量都为$X$的分量们的多项式函数，从而$f\in C^1$。（2分）由于

   $$
   f(I_n+B)-f(I_n)=(I_n+B)^{2018}-(I_n+B)^{2017}+(I_n+B)-I_n=2B+r(B),\qquad\lim_{|B|\to0}\frac{|r(B)|}{|B|}=0,
   $$

   所以$df_{I_n}(B)=2B$，从而$df_{I_n}$可逆。（4分）利用逆映射定理得证。（2分）

7. （20分）称函数$f:\mathbb R^d\to\mathbb R$为*径向函数*，是指：对于任意的$x,y\in\mathbb R^d$，只要$|x|=|y|$，就有$f(x)=f(y)$，这里$|\cdot|$是$\mathbb R^d$上的欧氏范数。称函数$f:\mathbb R^d\to\mathbb R$*适当衰减*，是指$f$连续并且存在$C>0$，对于任意$x\in\mathbb R^d$成立$|f(x)|\le\frac{C}{1+|x|^{n+1} }$（指数原文如此）。

   **7A**  设函数$f:\mathbb R^d\to\mathbb R$适当衰减。证明

   $$
   f^\sharp(\xi):=\int_{\mathbb R^d}f(x)\cos(x\cdot\xi)\,\mathrm{d} x,\qquad\xi\in\mathbb R^d,
   $$

   为在$\mathbb R^d$上处处有定义的一致连续函数，这里$x\cdot\xi$为$\mathbb R^d$上向量$x$与$\xi$的欧氏内积。

   **7B**  设$f:\mathbb R^d\to\mathbb R$为适当衰减的径向函数。证明$f^\sharp:\mathbb R^d\to\mathbb R$是径向函数。

   **【解答】** 每问10分，分为0--10分共11档。

   **7A** $f^\sharp$的良定性是一道习题。（4分）

   **补充（良定性，原参考答案从略）**：$f$乘余弦在有界球上连续；在$|x|\ge1$时其绝对值不超过$C|x|^{-d-1}$，极坐标积分的尾部由$C|S^{d-1}|\int_1^\infty r^{-2}\,\mathrm{d} r<\infty$控制。故对每个$\xi$积分绝对收敛，$f^\sharp$定义良好。

   下证它一致连续。任给$\epsilon>0$，取$N$充分大使得$\int_{|x|>N}|f(x)|\,\mathrm{d} x<\frac\epsilon2$（原文如此；为使下式第一项不超过$\frac\epsilon2$，此处应取$\frac\epsilon4$）。（2分）任意取定$\xi,\eta,x\in\mathbb R^d$，定义区间$[0,1]$上的函数$\phi(t):=\cos\bigl((t\eta+(1-t)\xi)\cdot x\bigr)$。由微分中值定理，链式法则以及Cauchy-Schwarz不等式，存在$s\in(0,1)$使得

   $$
   |\cos\xi\cdot x-\cos\eta\cdot x|=|\phi(0)-\phi(1)|=|\phi'(s)|=\bigl|\sin\bigl((s\eta+(1-s)\xi)\cdot x\bigr)\bigr|\cdot|(\xi-\eta)\cdot x|\le|\xi-\eta|\cdot|x|.
   $$

   （2分）于是，当$|\xi-\eta|\ll1$时，我们有

   $$
   \begin{aligned}
   |f^\sharp(\xi)-f^\sharp(\eta)|&\le\int_{|x|>N}2|f(x)|\,\mathrm{d} x+\int_{|x|\le N}|\cos(\xi\cdot x)-\cos(\eta\cdot x)|\cdot|f(x)|\,\mathrm{d} x\\
   &\le\frac\epsilon2+\int_{|x|\le N}\frac{C|\xi-\eta||x|}{1+|x|^{n+1} }\,\mathrm{d} x\\
   &\le\frac\epsilon2+C2^dN^d|\xi-\eta|<\epsilon.\qquad\text{(2 points)}
   \end{aligned}
   $$

   **7B** 设$R:\mathbb R^d\to\mathbb R^d$为正交变换。对于一个适当衰减函数$f:\mathbb R^d\to\mathbb R$，记$Rf(x):=f(Rx)$。那么利用$x\cdot\xi=(Rx)\cdot(R\xi)$，$\det R=\pm1$以及积分换元公式，得到$(Rf)^\sharp(\xi)=(Rf^\sharp)(\xi)$。（6分）当$f$还是径向函数时，对于任意的正交变换$R$，成立$Rf=f$，由前面的关系式得$f^\sharp=Rf^\sharp$。（2分）任给两个长度相同的向量$\xi,\eta\in\mathbb R^d$，由线性代数，存在正交变换$R$将$\xi$映到$\eta$，因此$f^\sharp$亦为径向函数。（2分）

8. （10分）设$M$是$\mathbb R^3$中二维$C^1$紧致曲面。证明：对于$\mathbb R^3$中的任意平面$V$，至少存在$M$上两点的切平面分别与$V$平行或者重合。

   **【解答】** 取平面$V\subset\mathbb R^3$的单位法向量$\xi$。我们断言：$\mathbb R^3$上$C^1$函数$f(x)=x\cdot\xi$在紧致$C^1$曲面$M$上一定不取常值。用反证法。假设$M$含于某个平面$H=\{x\in\mathbb R^3:x\cdot\xi=\mathrm{const}\}$，那么$M\subset H$。因为$M$是二维曲面，任给$p\in M$，存在$H$中包含$p$的$U$，使得$U\cap M$为一个$H$的开集，通过适当缩小开集$U$使得$p\in U\subset M$。于是$M$为$H$的开集。另一方面，由于$M$为$\mathbb R^3$的闭子集，从而$M=M\cap H$为$H$的闭集。由于$H$连通，$M=H$。这与$M$紧致矛盾。（4分）

   由于$f$在紧致曲面$M$不取常值，从而$f$在$M$上不同的两点$p,q$分别取到最大值与最小值。（2分）

   于是通过Lagrange乘数法论证，$\xi$同时是曲面$M$上$p,q$处$M$的法向量。（4分）
