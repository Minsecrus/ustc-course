---
title: "2023 年秋季学期几何学基础期末试卷（A 卷）及参考解答"
---

# 2023 年秋季学期几何学基础期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/foundations-of-geometry/2023-fall-final) / [答案](/math/foundations-of-geometry/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2023-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p><span><strong>注：</strong></span>若在答题中使用线性代数结果，需给出证明，否则不得分。</p>
</div>

## 一、（15分）

<div class="exam-body" v-pre>
<p>利用仿射变换将方程 <span class="tex-math">x^2+y^2+z^2+xy+yz+zx+x+y+z+c=0</span> 化成无交叉项形式（<span class="tex-math">c\in\mathbb{R}</span> 为常数），并按 <span class="tex-math">c</span> 分类判断曲面的类型。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原方程} \equiv (x+y)^2 + (y+z)^2 + (z+x)^2 + (x+y) + (y+z) + (z+x) + 2c = 0.</span> 作仿射变换 <span class="tex-math">x' = x+y,\; y' = y+z,\; z' = z+x</span>，得 <span class="tex-math tex-display">x'^2 + y'^2 + z'^2 + x' + y' + z' + 2c = 0. \tag*{\textcolor{#c00}{$10'$}}</span> 作仿射变换 <span class="tex-math">x_1 = x' + \frac{1}{2},\; y_1 = y' + \frac{1}{2},\; z_1 = z' + \frac{1}{2}</span>，得 <span class="tex-math tex-display">x_1^2 + y_1^2 + z_1^2 + 2c - \frac{3}{4} = 0.</span> 故曲面为 <span class="tex-math tex-display">\begin{cases}
    \text{椭球面}, &amp; c &lt; \dfrac{3}{8}, \\[6pt]
    \text{单点},   &amp; c = \dfrac{3}{8}, \\[6pt]
    \text{空集},   &amp; c &gt; \dfrac{3}{8}.
  \end{cases}
  \tag*{\textcolor{#c00}{$5'$}}</span></p>
</div>

## 二、（15分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">p_1=[1,0,0],\, p_2=[2,3,1],\, p_3=[1,0,2]</span> 为射影平面 <span class="tex-math">\mathbb{R}\mathbb{P}^2</span> 中三个点。求三条射影直线 <span class="tex-math">p_1p_2, p_2p_3, p_3p_1</span> 的方程并求出所有保持这三条射影直线不动的射影变换。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">[x,y,z]</span> 为 <span class="tex-math">\mathbb{R}\mathbb{P}^2</span> 的齐次坐标。</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>三条射影直线的方程为： <span class="tex-math tex-display">\begin{align*}
    p_1p_2 &amp;: y - 3z = 0, \\
    p_2p_3 &amp;: 2x - y - z = 0, \\
    p_3p_1 &amp;: y = 0. \tag*{\textcolor{#c00}{$9'$}}
\end{align*}</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>变换 <span class="tex-math">T</span> 保直线 <span class="tex-math">p_1p_2, p_2p_3, p_3p_1</span> 不动 <span class="tex-math">\Leftrightarrow T(p_i) = p_i,\; i=1,2,3</span>。</p>
<p>设 <span class="tex-math">T</span> 由矩阵 <span class="tex-math">A \in GL_3(\mathbb{R})</span> 表示，则 <span class="tex-math tex-display">A\begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \lambda_1\begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \quad
    A\begin{pmatrix} 2 \\ 3 \\ 1 \end{pmatrix} = \lambda_2\begin{pmatrix} 2 \\ 3 \\ 1 \end{pmatrix}, \quad
    A\begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} = \lambda_3\begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}, \quad
    \lambda_1, \lambda_2, \lambda_3 \neq 0.</span> 令 <span class="tex-math tex-display">P = \begin{pmatrix} 1 &amp; 2 &amp; 1 \\ 0 &amp; 3 &amp; 0 \\ 0 &amp; 1 &amp; 2 \end{pmatrix},
    \quad \text{则}\, AP = PD, \quad
    \text{其中}\, D = \begin{pmatrix} \lambda_1 &amp; &amp; \\ &amp; \lambda_2 &amp; \\ &amp; &amp; \lambda_3 \end{pmatrix}.</span> 则 <span class="tex-math">[A]</span> 保直线 <span class="tex-math">\Leftrightarrow A = PDP^{-1}</span>。<span style="color: red!70!black"><span class="nodecor"><span class="tex-math">6'</span></span></span></p>
</dd>
</dl>
</div>

## 三、（15分，原印20分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in \mathbb{R}[x,y]</span> 为二次多项式且 <span class="tex-math">f(x,y)=0</span> 有 <span class="tex-math">2</span> 个以上的解（“<span class="tex-math">2</span> 个以上的”为卷面手写补充）。设 <span class="tex-math">F(x,y,z)</span> 为 <span class="tex-math">f(x,y)</span> 的齐次化。求证：<span class="tex-math">f(x,y)=0</span> 是一个圆当且仅当 <span class="tex-math">F(x,y,z)=0</span> 包含点 <span class="tex-math">[1, \pm\mathrm{i}, 0]</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(\Rightarrow)</span> 设 <span class="tex-math">f=0</span> 是圆，则 <span class="tex-math">f(x,y) = (x-a)^2 + (y-b)^2 - r^2</span>。齐次化得 <span class="tex-math tex-display">F(x,y,z) = (x-az)^2 + (y-bz)^2 - r^2 z^2.</span> 令 <span class="tex-math">z=0</span>，则 <span class="tex-math">x^2+y^2=0</span>，由此知 <span class="tex-math">[1,\pm\mathrm{i},0]</span> 是 <span class="tex-math">F(x,y,z)=0</span> 的解。<span style="color: red!70!black"><span class="nodecor"><span class="tex-math">5'</span></span></span></p>
<p><span class="tex-math">(\Leftarrow)</span> 因 <span class="tex-math">F(x,y,z)</span> 为齐次 <span class="tex-math">2</span> 次多项式，由 <span class="tex-math">[1,\pm\mathrm{i},0]</span> 为 <span class="tex-math">F(x,y,z)=0</span> 的解，得 <span class="tex-math">F(x,y,0) = ax^2 + bxy + cy^2</span> 在 <span class="tex-math">(1,\pm\mathrm{i})</span> 处取值为 <span class="tex-math">0</span>， <span class="tex-math tex-display">\begin{align*}
  &amp;\Rightarrow b = 0,\; a = c \\
  &amp;\Rightarrow F(x,y,z) = ax^2 + ay^2 + zG(x,y,z),\quad G(x,y,z) \text{ 为一次齐次多项式,} \\
  &amp;\Rightarrow f(x,y) = ax^2 + ay^2 + g(x,y),\quad g(x,y) \text{ 为一次多项式,} \\
  &amp;\Rightarrow f(x,y) = 0 \Leftrightarrow (x-\alpha)^2 + (y-\beta)^2 = \gamma.
\end{align*}</span> 又 <span class="tex-math">\#\{f(x,y)=0\} &gt; 1 \Rightarrow \gamma &gt; 0 \Rightarrow f(x,y)=0</span> 为圆。 <span class="tex-math">\square</span><span style="color: red!70!black"><span class="tex-math">10'</span></span></p>
</div>

## 四、（20分，原印15分）

<div class="exam-body" v-pre>
<p>求证：对一个 <span class="tex-math">\mathbb{R}\mathbb{P}^1</span> 上的非平凡射影变换 <span class="tex-math">\varphi \neq \mathrm{Id}</span>，下列三个陈述等价：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\varphi^2 = \mathrm{Id}</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>存在两个相异的点 <span class="tex-math">p,q \in \mathbb{R}\mathbb{P}^1</span> 满足 <span class="tex-math">\varphi(p)=q</span> 且 <span class="tex-math">\varphi(q)=p</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\varphi</span> 由矩阵 <span class="tex-math">A = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}</span> 表示，则 <span class="tex-math">a+d=0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math">(1 \Rightarrow 2)</span> <span class="tex-math">\varphi \neq \mathrm{Id} \Rightarrow \exists\, p \in \mathbb{R}\mathbb{P}^1 \text{ s.t. } \varphi(p) \neq p</span>。取 <span class="tex-math">q = \varphi(p)</span>，则 <span class="tex-math">\varphi(q) = \varphi^2(p) = p</span>。<span style="color: red!70!black"><span class="nodecor"><span class="tex-math">5'</span></span></span></p>
<p><span class="tex-math">(2 \Rightarrow 1)</span> 由结构定理，存在射影变换 <span class="tex-math">\psi \colon \mathbb{R}\mathbb{P}^1 \to \mathbb{R}\mathbb{P}^1 \text{ s.t. } \psi(p) = [1,0],\; \psi(q) = [0,1]</span>。</p>
<p>令变换 <span class="tex-math">\Phi = \psi \circ \varphi \circ \psi^{-1}</span>，则 <span class="tex-math">\Phi([1,0]) = [0,1]</span>，<span class="tex-math">\Phi([0,1]) = [1,0]</span>。<span style="color: red!70!black"><span class="nodecor"><span class="tex-math">2'</span> or 讨论</span></span></p>
<p>设 <span class="tex-math">\Phi</span> 由 <span class="tex-math">\begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}</span> 表示，则 <span class="tex-math tex-display">\begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \lambda \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \quad
  \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} \begin{pmatrix} 0 \\ 1 \end{pmatrix} = \mu \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad \lambda,\mu \neq 0,</span> <span class="tex-math tex-display">\Rightarrow \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} = \begin{pmatrix} 0 &amp; \mu \\ \lambda &amp; 0 \end{pmatrix},\; \lambda,\mu \neq 0
  \Rightarrow \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}^2 = \begin{pmatrix} 0 &amp; \mu \\ \lambda &amp; 0 \end{pmatrix}^2 = \begin{pmatrix} \lambda\mu &amp; 0 \\ 0 &amp; \lambda\mu \end{pmatrix}.</span> <span class="tex-math">\Rightarrow \Phi^2 = \mathrm{Id} \Rightarrow \varphi^2 = \mathrm{Id}</span>。<span style="color: red!70!black"><span class="nodecor"><span class="tex-math">10'</span></span></span></p>
<p><span class="tex-math">(1 \Leftrightarrow 3)</span> <span class="tex-math tex-display">\begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}^2
  = \begin{pmatrix} a^2+bc &amp; b(a+d) \\ c(a+d) &amp; d^2+bc \end{pmatrix}
  = \begin{pmatrix} \lambda &amp; 0 \\ 0 &amp; \lambda \end{pmatrix} \quad (\lambda \neq 0) \quad (\equiv \varphi^2 = \mathrm{Id})</span> <span class="tex-math">\Leftrightarrow a+d = 0</span>（细节？）。 <span class="tex-math">\square</span><span style="color: red!70!black"><span class="tex-math">5'</span></span></p>
</div>

## 五、（20分，原印15分）

<div class="exam-body" v-pre>
<p>求证：<span class="tex-math">\mathbb{R}\mathbb{P}^2</span> 上任意射影变换均存在不动点。</p>
<p><strong>【解答】</strong> 设射影变换 <span class="tex-math">\varphi \colon \mathbb{R}\mathbb{P}^2 \to \mathbb{R}\mathbb{P}^2</span> 由矩阵 <span class="tex-math">A \in GL_3(\mathbb{R})</span> 诱导。</p>
<p><span class="tex-math">\varphi(p) = p</span> 有解 <span class="tex-math">p \in \mathbb{R}\mathbb{P}^2</span> 等价于方程 <span class="tex-math">Ax = \lambda x</span> 对某 <span class="tex-math">\lambda \in \mathbb{R}\setminus\{0\}</span> 有非零解 <span class="tex-math">x \neq 0</span>（<span class="tex-math">x \in \mathbb{R}^3</span>） <span class="tex-math tex-display">\begin{align*}
  &amp;\Leftrightarrow \exists\, \lambda \neq 0 \text{ s.t. 方程}\, (A - \lambda I_3)x = 0 \text{ 有非零解}\quad \left(I_3 = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}\right) \\
  &amp;\Leftrightarrow \exists\, \lambda \neq 0 \text{ s.t. 矩阵}\, A - \lambda I_3 \text{ 的三个行向量共面（$x$ 可取该平面法向量）} \\
  &amp;\Leftrightarrow \exists\, \lambda \neq 0 \text{ s.t. } \det(A - \lambda I_3) = 0. \tag*{\textcolor{#c00}{$10'$}}
\end{align*}</span> 由行列式展开知以 <span class="tex-math">\lambda</span> 为参数的函数 <span class="tex-math">f(\lambda) = \det(A - \lambda I_3)</span> 为一三次多项式，且首项系数为 <span class="tex-math">-1</span>。故 <span class="tex-math tex-display">\lim_{\lambda\to+\infty} f(\lambda) = -\infty, \qquad \lim_{\lambda\to-\infty} f(\lambda) = +\infty. \tag*{\textcolor{#c00}{$4'$}}</span> 由介值定理知 <span class="tex-math">\exists\, \lambda_0 \in \mathbb{R}\text{ s.t. } f(\lambda_0) = 0</span>。</p>
<p>又 <span class="tex-math">A \in GL_3(\mathbb{R}) \Rightarrow f(0) = \det(A) \neq 0</span>，故 <span class="tex-math">\lambda_0 \neq 0</span>。 <span class="tex-math">\square</span><span style="color: red!70!black">（余 <span class="tex-math">6'</span>，原件分项数字涂改）</span></p>
</div>

## 六、（10+5分）

<div class="exam-body" v-pre>
<p><span class="tex-math">x_1, x_2 \in \mathbb{R}^2</span> 为两个不共线的非零向量。令 <span class="tex-math">\Gamma = \{nx_1 + mx_2 \mid m,n \in \mathbb{Z}\}</span> 为 <span class="tex-math">\mathbb{R}^2</span> 的子集。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>令 <span class="tex-math">GL_2(\mathbb{R})</span> 为 <span class="tex-math">\mathbb{R}^2</span> 上所有可逆线性变换构成的群。求证：<span class="tex-math">\{g \in GL_2(\mathbb{R}) \mid g(\Gamma) = \Gamma\}</span> 是 <span class="tex-math">GL_2(\mathbb{R})</span> 的一个无限子群。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现在将 <span class="tex-math">\mathbb{R}^2 = \mathbb{C}</span> 视为复平面，令 <span class="tex-math">GL_1(\mathbb{C})</span> 为 <span class="tex-math">\mathbb{C}</span> 上可逆复线性变换构成的群。求证：<span class="tex-math">\{g \in GL_1(\mathbb{C}) \mid g(\Gamma) = \Gamma\}</span> 是 <span class="tex-math">GL_1(\mathbb{C})</span> 的一个有限子群。（提示：<span class="tex-math">\mathbb{C}</span> 上的复线性变换均为 <span class="tex-math">z \mapsto az</span> 型，其中 <span class="tex-math">a \in \mathbb{C}</span> 是固定常数，<span class="tex-math">z \in \mathbb{C}</span> 是变元）</p>
</dd>
</dl>
<p><strong>【解答】</strong> 验证子群：略。<span style="color: red!70!black"><span class="nodecor"><span class="tex-math">4+4</span></span></span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">x_1 = \begin{pmatrix} x_{11} \\ x_{21} \end{pmatrix}, \quad
    x_2 = \begin{pmatrix} x_{12} \\ x_{22} \end{pmatrix}, \quad
    \text{令}\, \Phi = \begin{pmatrix} x_{11} &amp; x_{12} \\ x_{21} &amp; x_{22} \end{pmatrix}.</span> 则 <span class="tex-math tex-display">\begin{align*}
    A(\Gamma) \subseteq \Gamma &amp;\Rightarrow \exists\, Z \in \mathbb{Z}^{2\times 2} \text{ s.t. } A\Phi = \Phi Z, \\
    A^{-1}(\Gamma) \subseteq \Gamma &amp;\Rightarrow \exists\, Z' \in \mathbb{Z}^{2\times 2} \text{ s.t. } A^{-1}\Phi = \Phi Z'.
\end{align*}</span> 于是 <span class="tex-math tex-display">A(\Gamma) = \Gamma \Rightarrow ZZ' = (\Phi^{-1}A\Phi)(\Phi^{-1}A^{-1}\Phi) = I_2 \;\text{\&amp;}\; Z'Z = I_2 \Rightarrow Z \in GL_2(\mathbb{Z}).
    \tag*{\textcolor{#c00}{$3$}}</span> 反之，对 <span class="tex-math">Z \in GL_2(\mathbb{Z})</span>，<span class="tex-math">A = \Phi Z \Phi^{-1}</span> 满足 <span class="tex-math">A(\Gamma) = \Gamma</span>。因此 <span class="tex-math tex-display">\{g \in GL_2(\mathbb{R}) \mid g(\Gamma) = \Gamma\} = \Phi GL_2(\mathbb{Z}) \Phi^{-1}.</span> 由于 <span class="tex-math">GL_2(\mathbb{Z})</span> 为无限群（例如 <span class="tex-math">\begin{pmatrix} n &amp; n+1 \\ n-1 &amp; n \end{pmatrix} \in GL_2(\mathbb{Z})</span>），1) 得证。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha \in \mathbb{C}^* \text{ s.t. } \alpha\Gamma = \Gamma</span>，取 <span class="tex-math">\Gamma_0</span> 是 <span class="tex-math">\Gamma</span> 中长度最小的非 <span class="tex-math">0</span> 向量构成之集，则 <span class="tex-math">\alpha\Gamma_0 \subseteq \Gamma_0</span>。由此知 <span class="tex-math">|\alpha| = 1</span>（<span style="color: red!70!black"><span class="tex-math">2</span></span>），即 <span class="tex-math">\alpha = \mathrm{e}^{\mathrm{i}\theta}</span> 表示旋转变换。又 <span class="tex-math">\Gamma_0</span> 是有限集，故满足 <span class="tex-math">\mathrm{e}^{\mathrm{i}\theta}\Gamma_0 \subseteq \Gamma_0</span> 的 <span class="tex-math">\theta</span> 只有有限个。故 <span class="tex-math">\{g \in GL_1(\mathbb{C}) \mid g(\Gamma) = \Gamma\}</span> 为有限群。 <span class="tex-math">\square</span><span style="color: red!70!black"><span class="tex-math">2</span></span></p>
</dd>
</dl>
</div>
