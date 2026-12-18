---
title: "2023 年春季学期数学分析 A2 期末试卷"
---

# 2023 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2023-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-final.pdf)

</div>

1. （15 分）
   设函数 $z=z(x,y)$ 是由 $z=x+y\varphi(z)$ 所确定的隐函数，$u=f(z)$，求 $\partial_x(\varphi^2(z)\partial_xu)$.

2. （15 分）
   求函数 $f(x,y)=x+y+xy$ 在曲线 $x^2+xy+y^2=3$ 上的最大方向导数。

3. （15 分）
   令区域 $D=\left\{(x,y)\in\mathbb R^2:r^2\le\frac{x^2}{a^2}+\frac{y^2}{b^2}\le R^2,\ R>r>0\right\}$. 计算极限

   $$
   \lim_{r\to0_+,R\to+\infty}\iint_D\frac{e^{-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)} }{\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2} } }\,\,\mathrm{d} x\,\mathrm{d} y.
   $$

4. （15 分）
   设 $\Sigma_+$ 是椭球面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$ 的上半部分，即 $z\ge0,\ a,b,c>0$，法向朝上，计算第二型曲面积分

   $$
   \iint_{\Sigma_+}\frac{zx}{a^2}\,\mathrm{d} y\,\mathrm{d} z+\frac{yz}{b^2}\,\mathrm{d} z\,\mathrm{d} x+\frac{z^2}{c^2}\,\mathrm{d} x\,\mathrm{d} y.
   $$

5. （10 分）
   圆盘 $D=(x,y)\in\mathbb R^2:(x-1)^2+(y-1)^2\le4$. 设二元函数 $f(x,y)\in C^2(D)$ 满足 $f(1,1)=0$，$f$ 在 $(1,1)$ 处取到极值，以及存在常数 $M>0$ 使得对任意 $(x,y)\in D$ 都有 $|\partial_x^2f(x,y)|\le M$，$|\partial_{xy}^2f(x,y)|\le M$，$|\partial_y^2f(x,y)|\le M$. 证明：

   $$
   \iint_{[0,1]^2}f(x,y)\,\,\mathrm{d} x\,\mathrm{d} y\le\frac{7M}{12}.
   $$

6. （10 分）
   证明二元函数泰勒公式的唯一性：若有

   $$
   \sum_{i+j=0}^{n}A_{ij}x^iy^j+o\left(\sqrt{x^2+y^2}^{\,n}\right)=0\quad((x,y)\to(0,0)).
   $$

   证明：$A_{ij}=0$，其中 $i,j$ 是非负整数，$i+j=0,1,\cdots,n$.

7. （10 分）
   证明：对任意实数 $x>0,\ y\in\mathbb R$，都有 $xy\le x\log x-x+e^y$.

8. （10 分）
   设函数 $f(x,y)\in C^2(R)$ 且满足 $f(0,0)=0$，$\Delta f=x^2+y^2$. 设 $\Gamma:\{x^2+y^2=1\}$ 为单位圆周。

   1. 证明：$\displaystyle\int_0^1 f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u)\,\,\mathrm{d} u=f(x(t),y(t))-f(x(0),y(0))$.

   2. 计算曲线积分 $\displaystyle\int_\Gamma f(x,y)\,\,\mathrm{d}\ell$.
