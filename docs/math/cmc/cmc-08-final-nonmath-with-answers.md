---
title: "第 8 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-final-nonmath) / [答案](/math/cmc/cmc-08-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-final-nonmath/cmc-08-final-nonmath.tex) · [🗂️ 原合集（第 77-78 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 397-403 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题

1. 过单叶双曲面 $\dfrac{x^2}{4}+\dfrac{y^2}{2}-2z^2=1$ 和球面 $x^2+y^2+z^2=4$ 的交线且与直线 $\begin{cases}x=0,\\ 3y+z=0\end{cases}$ 垂直的平面方程为 ______ .

   **【解答】** $y-3z=0$.

   【思路一】：取 $x=0$，则有 $\begin{cases}y^2-4z^2=2\\ y^2+z^2=4\end{cases}$，解该方程组，得 $5z^2=2\Rightarrow z=\pm\sqrt{\dfrac25}$，代入第二个方程，得 $y^2+\dfrac25=4\Rightarrow y=\pm\sqrt{\dfrac{18}{5} }=\pm3\sqrt{\dfrac25}$，于是取点为 $\left(0,\sqrt{\dfrac25},3\sqrt{\dfrac{18}{5} }\right)$（原文如此）为交线上的点，且与直线垂直，直线的参数方程可以记成 $\begin{cases}x=0,\\ y=t,\\ z=-3t\end{cases}$ 所以直线的方向向量可以取为 $\vec{s}=(0,1,-3)$，从而由直线的点法式方程，可得平面方程为

   $$
   y-3\sqrt{\frac25}-3\left(z-\sqrt{\frac25}\right)=0\Rightarrow y-3z-3\sqrt{\frac25}+3\sqrt{\frac25}=0\Rightarrow y-3z=0.
   $$

   【思路二】：在 $\begin{cases}\dfrac{x^2}{4}+\dfrac{y^2}{2}-2z^2=1\\ x^2+y^2+z^2=4\end{cases}$ 中消去 $z$，得

   $$
   \frac{x^2}{4}+\frac{y^2}{2}-2\left(4-x^2-y^2\right)=1,\ \text{即}\ 9x^2+10y^2=36
   $$

   直线 $\begin{cases}x=0\\ 3y+z=0\end{cases}$ 的方向向量为 $\vec{s}=(1,0,0)\times(0,3,1)=(0,-1,3)$，并且所求平面方程与直线垂直，所以所求平面的一个法向量为 $\vec{n}=(0,-1,3)$，交线上其中一点为 $(2,0,0)$，因此所求平面方程为 $y-3z=0$.

2. 设可微函数 $f(x,y)$ 满足 $\dfrac{\partial f}{\partial x}=-f(x,y)$，$f\left(0,\dfrac{\pi}{2}\right)=1$，且

   $$
   \lim_{n\to\infty}\left(\frac{f(0,y+1/n)}{f(0,y)}\right)^n=e^{\cot y},
   $$

   则 $f(x,y)=\underline{ }$.

   **【解答】** $f(x,y)=e^{-x}\sin y$.

   【思路一】因为 $\dfrac{\partial f}{\partial x}=-f(x,y)$，所以两边积分，其中 $y$ 为常数，并且根据结论

   $$
   \frac{\partial f(x)}{\partial x}=-f(x)\Rightarrow f(x)=Ce^{-x},
   $$

   所以函数 $f(x,y)$ 的结构为 $f(x,y)=C(y)e^{-x}+g(y)$. 由于不需要取到所有的原函数和 $C(y)$ 的任意性，尝试取 $g(y)=0$，即取 $f(x,y)=C(y)e^{-x}$. 这样只要 $C(y)$ 取值得当，同样可以满足

   $$
   f\left(0,\frac{\pi}{2}\right)=1,\ \text{即}\ f\left(0,\frac{\pi}{2}\right)=C\left(\frac{\pi}{2}\right)=1.
   $$

   于是由第二个条件

   $$
   \begin{aligned}
   \lim_{n\to\infty}\left(\frac{f(0,y+1/n)}{f(0,y)}\right)^n&=\lim_{n\to\infty}\left(\frac{C(y+1/n)}{C(y)}\right)^n\\
   &=\lim_{n\to\infty}\left(1+\frac{C(y+1/n)-C(y)}{C(y)}\right)^n\\
   &=e^{\lim\limits_{n\to\infty}n\cdot\ln\left(1+\frac{C(y+1/n)-C(y)}{C(y)}\right)}=e^{\lim\limits_{n\to\infty}n\cdot\frac{C(y+1/n)-C(y)}{C(y)} }\\
   &=e^{\frac{1}{C(y)}\cdot\lim\limits_{n\to\infty}\frac{C(y+1/n)-C(y)}{\frac{1}{n} } }\\
   &=e^{\frac{1}{C(y)}\cdot C'(y)}=e^{\cot y}\Rightarrow\frac{C'(y)}{C(y)}=\frac{\cos y}{\sin y}\Rightarrow C(y)=C_1\sin y.
   \end{aligned}
   $$

   所以有 $f(x,y)=C_1\sin y\,e^{-x}$，从而由 $f\left(0,\dfrac{\pi}{2}\right)=1$，即 $f\left(0,\dfrac{\pi}{2}\right)=C_1=1$，即函数

   $$
   f(x,y)=\sin y\,e^{-x}
   $$

   即为满足条件的函数.

   【思路二】利用偏导数的定义，得

   $$
   \begin{aligned}
   \lim_{n\to\infty}\left(\frac{f(0,y+1/n)}{f(0,y)}\right)^n&=\lim_{n\to\infty}\left(1+\frac{f(0,y+1/n)-f(0,y)}{f(0,y)}\right)^n\\
   &=e^{\lim\limits_{n\to\infty}\frac{f(0,y+1/n)-f(0,y)}{\frac{1}{n}f(0,y)} }=\mathrm{e}^{\frac{f_y(0,y)}{f(0,y)} }
   \end{aligned}
   $$

   所给等式化为 $\mathrm{e}^{\frac{f_y(0,y)}{f(0,y)} }=\mathrm{e}^{\cot y}$，即 $\dfrac{f_y(0,y)}{f(0,y)}=\cot y$. 对 $y$ 积分得 $\ln f(0,y)=\ln\sin y+\ln C$，即 $f(0,y)=C\sin y$.

   又 $\dfrac{\partial f}{\partial x}=-f(x,y)$，解得 $f(x,y)=\varphi\mathrm{e}^{-x}$（$\varphi(y)$ 为待定函数），又 $f\left(0,\dfrac{\pi}{2}\right)=1$，得 $\varphi(y)=\sin y$，所以 $f(x,y)=\mathrm{e}^{-x}\sin y$.

3. 已知 $A$ 为 $n$ 阶可逆反对称矩阵，$b$ 为 $n$ 元列向量，设 $B=\begin{pmatrix}A & b\\ b^T & 0\end{pmatrix}$，则 $\operatorname{rank}(B)=\underline{ }$.

   **【解答】** $n$. 由于进行初等变换矩阵的秩不变，所以

   $$
   \begin{pmatrix}A & b\\ b^T & 0\end{pmatrix}\to\begin{pmatrix}A & 0\\ 0 & -b^TA^{-1}b\end{pmatrix}
   $$

   由于 $A$ 为 $n$ 阶可逆反对称矩阵，所以 $A^{-1}$ 也是反对称矩阵，于是有 $b^TA^{-1}b=0$. 因此

   $$
   \begin{pmatrix}A & 0\\ 0 & -b^TA^{-1}b\end{pmatrix}\to\begin{pmatrix}A & 0\\ 0 & 0\end{pmatrix}
   $$

   $\operatorname{rank}(A)=n$，所以 $\operatorname{rank}(B)=n$.

4. $\displaystyle\sum_{n=1}^{100}n^{-\frac12}$ 的整数部分为 ______ .

   **【解答】** 18.

   对求和式进行放大处理，得

   $$
   \begin{aligned}
   \sum_{n=1}^{100}n^{-\frac12}&=1+\sum_{n=2}^{100}n^{-\frac12}=1+\sum_{n=2}^{100}\int_{n-1}^{n}n^{-\frac12}\,\mathrm{d} x\\
   &<1+\sum_{n=2}^{100}\int_{n-1}^{n}x^{-\frac12}\,\mathrm{d} x=1+\int_1^{100}x^{-\frac12}\,\mathrm{d} x=19
   \end{aligned}
   $$

   又对其进行缩小处理，可得

   $$
   \begin{aligned}
   \sum_{n=1}^{100}n^{-\frac12}&=\sum_{n=1}^{100}\int_n^{n+1}n^{-\frac12}\,\mathrm{d} x>\sum_{n=1}^{100}\int_n^{n+1}x^{-\frac12}\,\mathrm{d} x\\
   &=\int_1^{101}x^{-\frac12}\,\mathrm{d} x=2\left(\sqrt{101}-1\right)\approx 18.1
   \end{aligned}
   $$

   所以 $\displaystyle\sum_{n=1}^{100}n^{-\frac12}$ 的整数部分为 18.

5. 曲线 $L_1: y=\dfrac13x^3+2x\ (0\le x\le 1)$ 绕直线 $L_2: y=\dfrac43x$ 旋转所生成的旋转曲面的面积为 ______ .

   **【解答】** $\dfrac{\sqrt5\left(2\sqrt2-1\right)}{3}\pi$.

   在曲线 $L_1$ 上取点 $P(x,y)$，则该点为旋转轴 $L_2$ 的距离为 $d=\dfrac15\left(x^3+2x\right)$，从而可得旋转曲面的面积微元可取为 $\mathrm{d}A=2\pi d\,\mathrm{d} s$，其中弧微分为

   $$
   \mathrm{d}s=\sqrt{1+\left[y'(x)\right]^2}\,\mathrm{d} x=\sqrt{1+\left(x^2+2\right)^2}\,\mathrm{d} x
   $$

   所以 $\mathrm{d}A=\dfrac25\pi\sqrt{1+\left(x^2+2\right)^2}\left(x^3+2x\right)\,\mathrm{d} x$，于是旋转曲面的面积为

   $$
   A=\int_0^1\mathrm{d}A=\frac25\pi\int_0^1\sqrt{1+\left(x^2+2\right)^2}\left(x^3+2x\right)\,\mathrm{d} x
   $$

   令 $x^2+2=t$，得

   $$
   A=\frac{\pi}{5}\int_2^3t\sqrt{1+t^2}\,\mathrm{d} t=\frac{\pi}{15}\left(1+t^2\right)^{\frac32}\Big|_2^3=\frac{\sqrt5\left(2\sqrt2-1\right)}{3}\pi
   $$

## 第二题

设 $0<x<\dfrac{\pi}{2}$，证明：$\dfrac{4}{\pi^2}<\dfrac{1}{x^2}-\dfrac{1}{\tan^2x}<\dfrac23$.

**【解答】** 设 $f(x)=\dfrac{1}{x^2}-\dfrac{1}{\tan^2x}\ \left(0<x<\dfrac{\pi}{2}\right)$，则

$$
f'(x)=-\frac{2}{x^3}+\frac{2\cos x}{\sin^3x}=\frac{2\left(x^3\cos x-\sin^3x\right)}{x^3\sin^3x}\tag{1}
$$

令 $\varphi(x)=\dfrac{\sin x}{\sqrt[3]{\cos x} }-x\ \left(0<x<\dfrac{\pi}{2}\right)$，则

$$
\begin{aligned}
\varphi'(x)&=\frac{\cos^{4/3}x+\frac13\cos^{-2/3}x\sin^2x}{\cos^{2/3}x}-1\\
&=\frac23\cos^{2/3}x+\frac13\cos^{-4/3}x-1
\end{aligned}
$$

由均值不等式，得

$$
\begin{aligned}
\frac23\cos^{2/3}x+\frac13\cos^{-4/3}x&=\frac13\left(\cos^{2/3}x+\cos^{2/3}x+\cos^{-4/3}x\right)\\
&>\sqrt[3]{\cos^{2/3}x\cdot\cos^{2/3}x\cdot\cos^{-4/3}x}=1
\end{aligned}
$$

所以当 $0<x<\dfrac{\pi}{2}$ 时，$\varphi'(x)>0$，从而 $\varphi(x)$ 单调增加. 又 $\varphi(0)=0$，因此 $\varphi(x)>0$，即

$$
x^3\cos x-\sin^3x<0.
$$

因此由 (1) 可得 $f'(x)<0$，从而 $f(x)$ 在区间 $\left(0,\dfrac{\pi}{2}\right)$ 上单调递减. 由于

$$
\begin{gathered}
\lim_{x\to\frac{\pi}{2}^-}f(x)=\lim_{x\to\frac{\pi}{2}^-}\left(\frac{1}{x^2}-\frac{1}{\tan^2x}\right)=\frac{4}{\pi^2},\\
\begin{aligned}
\lim_{x\to0^+}f(x)&=\lim_{x\to0^+}\left(\frac{1}{x^2}-\frac{1}{\tan^2x}\right)=\lim_{x\to0^+}\left(\frac{\tan x+x}{x}\cdot\frac{\tan x-x}{x\tan^2x}\right)\\
&=2\lim_{x\to0^+}\left(\frac{\tan x-x}{x^3}\right)=\frac23.
\end{aligned}
\end{gathered}
$$

所以当 $0<x<\dfrac{\pi}{2}$ 时，有 $\dfrac{4}{\pi^2}<\dfrac{1}{x^2}-\dfrac{1}{\tan^2x}<\dfrac23$.

## 第三题

设 $f(x)$ 为 $(-\infty,+\infty)$ 上连续的周期为 1 的周期函数，且满足 $0\le f(x)\le 1$ 与 $\displaystyle\int_0^1f(x)\,\mathrm{d} x=1$. 证明：当 $0\le x\le 13$ 时，有

$$
\int_0^{\sqrt{x} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{x+27} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{13-x} }f(t)\,\mathrm{d} t\le 11,
$$

并给出取等号的条件.

**【解答】** 由条件 $0\le f(x)\le 1$，有

$$
\begin{aligned}
&\int_0^{\sqrt{x} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{x+27} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{13-x} }f(t)\,\mathrm{d} t\\
\le{}&\sqrt{x}+\sqrt{x+27}+\sqrt{13-x}
\end{aligned}
$$

由柯西不等式：$\left(\displaystyle\sum_{i=1}^n a_ib_i\right)^2\le\displaystyle\sum_{i=1}^n a_i^2\sum_{i=1}^n b_i^2$，等号当 $a_i$ 与 $b_i$ 成比例时成立. 于是有

$$
\begin{aligned}
\sqrt{x}+\sqrt{x+27}+\sqrt{13-x}&=1\cdot\sqrt{x}+\sqrt2\cdot\sqrt{\frac12(x+27)}+\sqrt{\frac23}\cdot\sqrt{\frac32(13-x)}\\
&\le\sqrt{1+2+\frac23}\sqrt{x+\frac12(x+27)+\frac32(13-x)}=11.
\end{aligned}
$$

且等号成立的充分必要条件是

$$
\sqrt{x}=\frac12\sqrt{x+27}=\frac32\sqrt{13-x},\ \text{即}\ x=9.
$$

所以

$$
\int_0^{\sqrt{x} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{x+27} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{13-x} }f(t)\,\mathrm{d} t\le 11
$$

特别当 $x=9$ 时，有

$$
\begin{aligned}
&\int_0^{\sqrt{x} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{x+27} }f(t)\,\mathrm{d} t+\int_0^{\sqrt{13-x} }f(t)\,\mathrm{d} t\\
={}&\int_0^3f(t)\,\mathrm{d} t+\int_0^6f(t)\,\mathrm{d} t+\int_0^2f(t)\,\mathrm{d} t
\end{aligned}
$$

根据周期性以及 $\displaystyle\int_0^1f(x)\,\mathrm{d} x=1$，有

$$
\int_0^3f(t)\,\mathrm{d} t+\int_0^6f(t)\,\mathrm{d} t+\int_0^2f(t)\,\mathrm{d} t=11\int_0^1f(t)\,\mathrm{d} t=11.
$$

所以取等号的充分必要条件是 $x=9$.

## 第四题

设函数 $f(x,y,z)$ 在区域 $\Omega=\left\{(x,y,z)\mid x^2+y^2+z^2\le 1\right\}$ 上具有连续的二阶偏导数，且满足 $\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}+\dfrac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}$，计算

$$
I=\iiint\limits_{W}\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.\quad\text{（原文如此）}
$$

**【解答】** 记球面为 $\Sigma: x^2+y^2+z^2=1$ 外侧的单位法向量为 $\vec{n}=(\cos\alpha,\cos\beta,\cos\gamma)$，则 $\dfrac{\partial f}{\partial\vec{n} }=\dfrac{\partial f}{\partial x}\cos\alpha+\dfrac{\partial f}{\partial y}\cos\beta+\dfrac{\partial f}{\partial z}\cos\gamma$，考虑区间积分等式：

$$
\oiint_{\Sigma}\frac{\partial f}{\partial\vec{n} }\,\mathrm{d} S=\oiint_{\Sigma}\left(x^2+y^2+z^2\right)\frac{\partial f}{\partial\vec{n} }\,\mathrm{d} S\tag{1}
$$

对两边都利用高斯公式，得

$$
\begin{aligned}
\oiint_{\Sigma}\frac{\partial f}{\partial\vec{n} }\,\mathrm{d} S&=\oiint_{\Sigma}\left(\frac{\partial f}{\partial x}\cos\alpha+\frac{\partial f}{\partial y}\cos\beta+\frac{\partial f}{\partial z}\cos\gamma\right)\,\mathrm{d} S\\
&=\iiint\limits_{\Omega}\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)\,\mathrm{d} V\qquad\text{(2)}
\end{aligned}
$$

$$
\begin{aligned}
&\oiint_{\Sigma}\left(x^2+y^2+z^2\right)\frac{\partial f}{\partial\vec{n} }\,\mathrm{d} S\\
={}&\oiint_{\Sigma}\left(x^2+y^2+z^2\right)\left(\frac{\partial f}{\partial x}\cos\alpha+\frac{\partial f}{\partial y}\cos\beta+\frac{\partial f}{\partial z}\cos\gamma\right)\,\mathrm{d} S\\
={}&2\iiint\limits_{\Omega}\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} V\\
&+\iiint\limits_{\Omega}\left(x^2+y^2+z^2\right)\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}\right)\,\mathrm{d} V\qquad\text{(3)}
\end{aligned}
$$

将 (2)(3) 代入 (1) 并整理得

$$
\begin{aligned}
I&=\frac12\iiint\limits_{\Omega}\left[1-\left(x^2+y^2+z^2\right)\right]\sqrt{x^2+y^2+z^2}\,\mathrm{d} V\\
&=\frac12\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi}\sin\varphi\,\mathrm{d}\varphi\int_0^1\left(1-r^2\right)r^3\,\mathrm{d} r=\frac{\pi}{6}.
\end{aligned}
$$

## 第五题

设 $n$ 阶方阵 $A,B$ 满足 $AB=A+B$，证明：若存在正整数 $k$，使得 $A^k=O$（$O$ 为零矩阵），则行列式 $|B+2017A|=|B|$.

**【解答】** 由 $AB=A+B\Rightarrow(A-E)(B-E)=E$，则

$$
(A-E)(B-E)=(B-E)(A-E);
$$

化简后可得 $AB=BA$.

(1) 若 $B$ 可逆，则由 $AB=BA$ 可得 $B^{-1}A=AB^{-1}$，从而 $\left(B^{-1}A\right)^k=\left(B^{-1}\right)^kA^k=O$，所以 $B^{-1}A$ 的特征值全部为 0，则 $E+2017B^{-1}A$ 的特征值全为 1，因此 $\left|E+2017B^{-1}A\right|=1$，所以

$$
|B+2017A|=|B|\left|E+2017B^{-1}A\right|=|B|.
$$

(2) 若 $B$ 不可逆，则存在无穷多个数 $t$，使得 $B_t=tE+B$ 可逆，且有 $AB_t=B_tA$. 利用 (I) 的结论，有恒等式

$$
|B_t+2017A|=|B_t|,
$$

取 $t=0$，则有 $|B+2017A|=|B|$.

## 第六题

设 $a_n=\displaystyle\sum_{k=1}^n\frac1k-\ln n$.

- (1) 证明：极限 $\displaystyle\lim_{n\to\infty}a_n$ 存在；

  **【解答】** 利用不等式：当 $x>0$ 时，$\dfrac{x}{1+x}<\ln(1+x)<x$，有

  $$
  \begin{aligned}
  a_n-a_{n-1}&=\frac1n-\ln\frac{n}{n-1}\\
  &=\frac1n-\ln\left(1+\frac{1}{n-1}\right)\le\frac1n-\frac{\frac{1}{n-1} }{1+\frac{1}{n-1} }=0
  \end{aligned}
  $$

  $$
  \begin{aligned}
  a_n&=\sum_{k=1}^n\frac1k-\sum_{k=2}^n\ln\frac{k}{k-1}=1+\sum_{k=2}^n\left(\frac1k-\ln\frac{k}{k-1}\right)\\
  &=1+\sum_{k=2}^n\left(\frac1k-\ln\left(1+\frac{1}{k-1}\right)\right)\ge 1+\sum_{k=2}^n\left(\frac1k-\frac{1}{k-1}\right)=\frac1n>0
  \end{aligned}
  $$

  所以 $\{a_n\}$ 单调减少有下界，故 $\displaystyle\lim_{n\to\infty}a_n$ 存在.

- (2) 记 $\displaystyle\lim_{n\to\infty}a_n=C$，讨论级数 $\displaystyle\sum_{n=1}^{\infty}\left(a_n-C\right)$ 的敛散性.

  **【解答】** 显然，以 $a_n$ 为部分和的级数为 $1+\displaystyle\sum_{n=2}^{\infty}\left(\frac1n-\ln n+\ln(n-1)\right)$，则该级数收敛于 $C$，且 $a_n-C>0$，记余项为 $r_n$，则有

  $$
  \begin{aligned}
  a_n-C=-r_n&=-\sum_{k=n+1}^{\infty}\left(\frac1k-\ln k+\ln(k-1)\right)\\
  &=\sum_{k=n+1}^{\infty}\left(\ln\left(1+\frac{1}{k-1}\right)-\frac1k\right)
  \end{aligned}
  $$

  根据泰勒公式，当 $x>0$ 时，$\ln(1+x)>x-\dfrac{x^2}{2}$，所以

  $$
  a_n-C>\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac{1}{2(k-1)^2}-\frac1k\right)
  $$

  记 $b_n=\displaystyle\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac{1}{2(k-1)^2}-\frac1k\right)$，下面证明正项级数 $\displaystyle\sum_{n=1}^{\infty}b_n$ 发散. 因为

  $$
  \begin{aligned}
  c_n&\triangleq n\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac1k-\frac{1}{2(k-1)(k-2)}\right)<nb_n\\
  &<n\sum_{k=n+1}^{\infty}\left(\frac{1}{k-1}-\frac1k-\frac{1}{2k(k-1)}\right)=\frac12
  \end{aligned}
  $$

  而当 $n\to\infty$ 时，$c_n=\dfrac{n-2}{2(n-1)}\to\dfrac12$，所以 $\displaystyle\lim_{n\to\infty}nb_n=\dfrac12$. 根据比较判别法可知，级数 $\displaystyle\sum_{n=1}^{\infty}b_n$ 发散. 因此级数 $\displaystyle\sum_{n=1}^{\infty}\left(a_n-C\right)$ 发散.
