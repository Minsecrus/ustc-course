---
title: "2023 年秋季学期几何学基础期末试卷（A 卷）"
---

# 2023 年秋季学期几何学基础期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/foundations-of-geometry/2023-fall-final-answers) / [试题+答案](/math/foundations-of-geometry/2023-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-final.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-final.pdf)

</div>

{ 注：}若在答题中使用线性代数结果，需给出证明，否则不得分。

## 一、（15分）

利用仿射变换将方程 $x^2+y^2+z^2+xy+yz+zx+x+y+z+c=0$ 化成无交叉项形式（$c\in\mathbb{R}$ 为常数），并按 $c$ 分类判断曲面的类型。

## 二、（15分）

设 $p_1=[1,0,0],\, p_2=[2,3,1],\, p_3=[1,0,2]$ 为射影平面 $\mathbb{R}\mathbb{P}^2$ 中三个点。求三条射影直线 $p_1p_2, p_2p_3, p_3p_1$ 的方程并求出所有保持这三条射影直线不动的射影变换。

## 三、（15分，原印20分）

设 $f \in \mathbb{R}[x,y]$ 为二次多项式且 $f(x,y)=0$ 有 $2$ 个以上的解（“$2$ 个以上的”为卷面手写补充）。设 $F(x,y,z)$ 为 $f(x,y)$ 的齐次化。求证：$f(x,y)=0$ 是一个圆当且仅当 $F(x,y,z)=0$ 包含点 $[1, \pm\mathrm{i}, 0]$。

## 四、（20分，原印15分）

求证：对一个 $\mathbb{R}\mathbb{P}^1$ 上的非平凡射影变换 $\varphi \neq \mathrm{Id}$，下列三个陈述等价：

1. $\varphi^2 = \mathrm{Id}$；
2. 存在两个相异的点 $p,q \in \mathbb{R}\mathbb{P}^1$ 满足 $\varphi(p)=q$ 且 $\varphi(q)=p$；
3. 设 $\varphi$ 由矩阵 $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ 表示，则 $a+d=0$。

## 五、（20分，原印15分）

求证：$\mathbb{R}\mathbb{P}^2$ 上任意射影变换均存在不动点。

## 六、（10+5分）

$x_1, x_2 \in \mathbb{R}^2$ 为两个不共线的非零向量。令 $\Gamma = \{nx_1 + mx_2 \mid m,n \in \mathbb{Z}\}$ 为 $\mathbb{R}^2$ 的子集。

1. 令 $GL_2(\mathbb{R})$ 为 $\mathbb{R}^2$ 上所有可逆线性变换构成的群。求证：$\{g \in GL_2(\mathbb{R}) \mid g(\Gamma) = \Gamma\}$ 是 $GL_2(\mathbb{R})$ 的一个无限子群。
2. 现在将 $\mathbb{R}^2 = \mathbb{C}$ 视为复平面，令 $GL_1(\mathbb{C})$ 为 $\mathbb{C}$ 上可逆复线性变换构成的群。求证：$\{g \in GL_1(\mathbb{C}) \mid g(\Gamma) = \Gamma\}$ 是 $GL_1(\mathbb{C})$ 的一个有限子群。（提示：$\mathbb{C}$ 上的复线性变换均为 $z \mapsto az$ 型，其中 $a \in \mathbb{C}$ 是固定常数，$z \in \mathbb{C}$ 是变元）
