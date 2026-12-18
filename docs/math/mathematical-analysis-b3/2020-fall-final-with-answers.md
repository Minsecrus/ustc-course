---
title: "2020 年秋季学期数学分析 B3 期末试卷（回忆版）及参考解答"
---

# 2020 年秋季学期数学分析 B3 期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2020-fall-final) / [答案](/math/mathematical-analysis-b3/2020-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2020-fall-final.pdf)

</div>

授课教师：陈卿、张永兵；回忆整理：李轩宇。题目可能有部分地方记忆有出入；判断题与填空题的具体题目未能回忆。

1. 判断题（16分）关于$\mathbb R^2$的拓扑性质和可积性的一些结论，相关结论大都在书上课后题中。（具体题目缺失）

2. 填空题（24分）（具体题目缺失）

3. （10分）令

   $$
   T(\alpha_1,\alpha_2)=\frac{5}{a\cos\alpha_1}+\frac{7}{b\cos\alpha_2},\qquad\alpha_1,\alpha_2\in\left(0,\frac\pi2\right),
   $$

   约束条件$5\tan\alpha_1+7\tan\alpha_2=1$。

   （1）求约束条件下$T$极值点满足的另一条件；

   （2）利用Hesse矩阵判断上述极值点是极大值点还是极小值点。

   **【解答】** （补充解答，回忆稿无答案）式子要求$a,b\ne0$。取$u=\tan\alpha_1$，$v=\tan\alpha_2$，则$u,v>0$，$5u+7v=1$，

   $$
   T=\frac5a\sqrt{1+u^2}+\frac7b\sqrt{1+v^2}.
   $$

   （1）沿直线令$v=(1-5u)/7$，$0<u<1/5$。驻点须满足

   $$
   \frac{u}{a\sqrt{1+u^2} }=\frac{v}{b\sqrt{1+v^2} },\quad\text{即}\quad\frac{\sin\alpha_1}{a}=\frac{\sin\alpha_2}{b}.
   $$

   （2）$T$关于$(u,v)$的Hesse矩阵为对角矩阵，对角元为$5/[a(1+u^2)^{3/2}]$与$7/[b(1+v^2)^{3/2}]$。若$a,b>0$，其在约束切向$(1,-5/7)$上正定，沿约束的一阶导数在两端分别为负、正，故有唯一内点全局极小值。若$a,b<0$，符号全部相反，得唯一内点全局极大值。若$ab<0$，驻点等式两侧异号，开线段上没有极值点。

4. （9分）设$D=[0,1]\times[0,1]$，$D$上连续函数列$\{f_n\}$关于$n$单调递减趋于0，求证

   $$
   \lim_{n\to\infty}\int_Df_n\,\mathrm{d}\sigma=0.
   $$

   **【解答】** （补充解答）由单调递减趋于零，知$f_n(P)\ge0$。给定$\varepsilon>0$，令$U_n=\{P\in D:f_n(P)<\varepsilon\}$，则$U_n$在$D$中相对开，随$n$递增，且覆盖紧集$D$。取有限子覆盖并记最大指标为$N$，即得$U_N=D$。所以$n\ge N$时，$0\le f_n(P)<\varepsilon$对所有$P\in D$成立。从而

   $$
   0\le\int_Df_n\,\mathrm{d}\sigma\le\varepsilon|D|=\varepsilon.
   $$

   由$\varepsilon$任意，所求极限为零。

5. （15分）令$\gamma(t)=x_0+tv$，$x_0,v\in\mathbb R^3$为固定向量，$|v|=1$。令

   $$
   F(x,t)=|x-\gamma(t)|-t,\qquad t\ge0.
   $$

   证明：

   （1）对固定的$x\in\mathbb R^3$，$F(x,t)$关于$t$单调递减；

   （2）$\lim\limits_{t\to\infty}F(x,t)$存在；

   （3）令$g_\gamma(x)=\lim\limits_{t\to\infty}F(x,t)$，证明$g_\gamma(t)$（原文如此，应为$g_\gamma(x)$）一致连续。

   **【解答】** （补充解答）令$w=x-x_0$。

   （1）对$t_2\ge t_1$，三角不等式给出$|w-t_2v|\le|w-t_1v|+(t_2-t_1)$，故$F$单调不增（这里允许相等）。

   （2）反三角不等式给出$F(x,t)\ge-|w|$，故有限极限存在。进一步，对$t>0$有

   $$
   |w-tv|-t=\frac{|w|^2/t-2w\cdot v}{|w/t-v|+1}\longrightarrow-w\cdot v.
   $$

   （3）因此$g_\gamma(x)=-(x-x_0)\cdot v$，它满足$|g_\gamma(x)-g_\gamma(y)|\le|x-y|$，故一致连续。

6. （15分）设$\varphi:\mathbb R^3\to\mathbb R^3$满足

   $$
   |\varphi(x)-\varphi(y)|\ge\frac12|x-y|,\quad\forall x,y\in\mathbb R^3.
   $$

   证明：（1）$\varphi$是单射；（2）$d\varphi$处处可逆；（3）$\varphi$是满射。

   **【解答】** （回忆者提示）六（3）：证明$\varphi(\mathbb R^3)$是闭集，再利用前面的小问证它是开集。

   （补充解答）回忆稿题面未写明$\varphi$的正则性；第（2）问涉及$d\varphi$，以下按$\varphi$为$C^1$映射理解。

   （1）若$\varphi(x)=\varphi(y)$，则$0=|\varphi(x)-\varphi(y)|\ge\frac12|x-y|\ge0$，故$x=y$，所以$\varphi$单射。

   （2）对每个方向$h$，将距离下界用于$x+sh$与$x$，除以$|s|$再令$s\to0$，得$|d\varphi_x(h)|\ge|h|/2$。线性映射$d\varphi_x:\mathbb R^3\to\mathbb R^3$单射，故可逆。

   （3）由逆映射定理，$\varphi$的像是开集。若$\varphi(x_j)\to y$，则$|x_j-x_k|\le2|\varphi(x_j)-\varphi(x_k)|$，所以$\{x_j\}$为Cauchy列，$x_j\to x\in\mathbb R^3$。连续性给出$y=\varphi(x)$，像因而闭。$\mathbb R^3$连通，非空且既开又闭的像为全空间。

   注：若不补正则性，结论（3）可以不成立。例如令$h(s)=s$（$s<0$），$h(s)=s+1$（$s\ge0$），取$\varphi(x)=(h(x_1),x_2,x_3)$。该映射满足距离下界，但在$x_1=0$不连续，且像遗漏$[0,1)\times\mathbb R^2$。

7. （16分）始（原文如此，应为“设”）$\mathbb M(3)$为9维实线性空间，令$M=\{A\in\mathbb M(3)\mid AA^T=I_3\}$。

   （1）证明存在$I_3$一个邻域$V$，$M\cap V$为$\mathbb M(3)$中3维曲面；

   （2）$M\cap V$可以表示为$A=(a_{ij})$中哪三个变量的图？（选择题，选项未回忆）

   （3）证明$M$为$\mathbb M(3)$中3维曲面；

   （4）判断：$M$是否紧致？是否道路联通？

   前三小问需要过程，最后一问不用。

   **【解答】** （补充解答）

   （1）令$\operatorname{Sym}(3)$为六维实对称矩阵空间，定义光滑映射

   $$
   \Phi:\mathbb M(3)\longrightarrow\operatorname{Sym}(3),\qquad\Phi(A)=AA^{\mathsf T}-I_3.
   $$

   有$M=\Phi^{-1}(0)$，且$D\Phi(I_3)H=H+H^{\mathsf T}$。给定任意对称矩阵$S$，取$H=S/2$即得$D\Phi(I_3)H=S$，故该导数秩为6。由隐函数定理的局部水平集形式，存在$I_3$的邻域$V$，使$M\cap V$是$\mathbb R^9$中维数$9-6=3$的光滑曲面。

   （2）在$I_3$附近，$M$的切空间是$T_{I_3}M=\{H:H+H^{\mathsf T}=0\}$。将$A$投影到所选择的三个矩阵元，该投影在$I_3$处的微分就是提取$H$的相应分量。反对称矩阵的对角元为零，且$h_{ij}=-h_{ji}$，所以这三个分量线性独立当且仅当从

   $$
   \{a_{12},a_{21}\},\qquad\{a_{13},a_{31}\},\qquad\{a_{23},a_{32}\}
   $$

   中各取一项。对这$2^3=8$种选择，逆映射定理保证所取三元是局部坐标，其余六元是它们的$C^1$函数；反过来，若是$C^1$图，坐标投影的微分必可逆，故没有其他选择。回忆稿未列选项，无法指定原选项编号。

   （3）仍令$\Phi(A)=AA^{\mathsf T}-I_3$。对$A\in M$，$D\Phi(A)H=HA^{\mathsf T}+AH^{\mathsf T}$。给定任意$S=S^{\mathsf T}$，取$H=SA/2$，利用$A^{\mathsf T}A=AA^{\mathsf T}=I_3$，得

   $$
   HA^{\mathsf T}=S/2,\qquad AH^{\mathsf T}=AA^{\mathsf T}S^{\mathsf T}/2=S/2.
   $$

   所以$D\Phi(A)$满射，$0$是正则值。由正则值定理，$M$为$\mathbb R^9$中的三维光滑曲面。

   （4）$M$紧致，但不道路连通。理由：$M$是连续映射$A\mapsto AA^{\mathsf T}-I_3$的零点集，因而闭；正交矩阵每个元素绝对值至多为1，故有界，所以紧致。若在$M$内存在连接$I_3$与$\operatorname{diag}(1,1,-1)$的道路，则其行列式是从1到$-1$的连续函数，但在$M$上只能取$\pm1$，与介值定理矛盾。
