---
title: "第 3 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-prelim-math) / [答案](/math/cmc/cmc-03-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-prelim-math/cmc-03-prelim-math.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 95-100 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

<div class="exam-body" v-pre>
<p>已知四点 <span class="tex-math">(1,2,7),(4,3,3),(5,-1,6),(\sqrt{7},\sqrt{7},0)</span>. 试求过这四点的球面方程。</p>
<p><strong>【解答】</strong> 设所求球面的球心为 <span class="tex-math">(\bar{x},\bar{y},\bar{z})</span>，则有 <span class="tex-math tex-display">\begin{align*}
&amp;(\bar{x}-1)^2+(\bar{y}-2)^2+(\bar{z}-7)^2=(\bar{x}-4)^2+(\bar{y}-3)^2+(\bar{z}-3)^2\\
={}&amp;(\bar{x}-5)^2+(\bar{y}+1)^2+(\bar{z}-6)^2=\bigl(\bar{x}-\sqrt{7}\bigr)^2+\bigl(\bar{y}-\sqrt{7}\bigr)^2+(\bar{z})^2
\end{align*}</span> 即 <span class="tex-math tex-display">\begin{cases}
3\bar{x}+\bar{y}-\bar{z}=-10,\ \text{（原文如此）}\\
4\bar{x}-3\bar{y}-\bar{z}=4,\\
\bigl(\sqrt{7}-1\bigr)\bar{x}+\bigl(\sqrt{7}-2\bigr)\bar{y}-7\bar{z}=-20.
\end{cases}
\qquad\Rightarrow\ (\bar{x},\bar{y},\bar{z})=(1,-1,3).</span> 而 <span class="tex-math">(\bar{x}-1)^2+(\bar{y}-2)^2+(\bar{z}-7)^2=25</span>. 于是所求球面方程为 <span class="tex-math tex-display">(x-1)^2+(y+1)^2+(z-3)^2=25.</span></p>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f_1,f_2,\cdots,f_n</span> 为 <span class="tex-math">[0,1]</span> 上的非负连续函数，求证：存在 <span class="tex-math">\xi\in[0,1]</span>，使得 <span class="tex-math tex-display">\prod_{k=1}^{n}f_k(\xi)\le\prod_{k=1}^{n}\int_0^1 f_k(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">a_k=\displaystyle\int_0^1 f_k(x)\,\mathrm{d}x,\ \forall k=1,2,\cdots,n</span>. 当某个 <span class="tex-math">a_k=0</span> 时，结论是平凡的.</p>
<p>下面设 <span class="tex-math">a_k&gt;0\ (\forall k=1,2,\cdots,n)</span>. 于是有 <span class="tex-math tex-display">\int_0^1\sqrt[n]{\prod_{k=1}^{n}\frac{f_k(x)}{a_k}}\,\mathrm{d}x\le\int_0^1\frac{1}{n}\sum_{k=1}^{n}\frac{f_k(x)}{a_k}\,\mathrm{d}x=1.</span> 由此立即可得存在 <span class="tex-math">\xi\in[0,1]</span>，使得 <span class="tex-math">\displaystyle\sqrt[n]{\prod_{k=1}^{n}\frac{f_k(\xi)}{a_k}}\le 1</span>. 结论得证.</p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">F^n</span> 是数域 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 维列空间，<span class="tex-math">\sigma: F^n\to F^n</span> 是一个线性变换。若 <span class="tex-math tex-display">\forall A\in M_n(F),\ \sigma(A\alpha)=A\sigma(\alpha),\ (\forall\alpha\in V),</span> 证明：<span class="tex-math">\sigma=\lambda\cdot\mathrm{id}_{F^n}</span>，其中 <span class="tex-math">\lambda</span> 是 <span class="tex-math">F</span> 中的某个数，<span class="tex-math">\mathrm{id}_{F^n}</span> 表示恒同变换。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\sigma</span> 在 <span class="tex-math">F^n</span> 的标准基 <span class="tex-math">\varepsilon_1,\cdots,\varepsilon_n</span> 下的矩阵为 <span class="tex-math">B</span>，则 <span class="tex-math tex-display">\sigma(\alpha)=B\alpha,\ (\forall\alpha\in F^n).</span> 由条件：<span class="tex-math">\forall A\in M_n(F),\ \sigma(A\alpha)=A\sigma(\alpha),\ (\forall\alpha\in F^n)</span>，有 <span class="tex-math">BA\alpha=AB\alpha,\ \forall\alpha\in F^n</span>. 故 <span class="tex-math">BA=AB\ (\forall A\in M_n(F))</span>.</p>
<p>设 <span class="tex-math">B=(b_{ij})</span>，取 <span class="tex-math">A=\operatorname{diag}(1,\cdots,1,c,1,\cdots,1)</span>，其中 <span class="tex-math">c\ne 0,1</span>，则由 <span class="tex-math">AB=BA</span> 可得 <span class="tex-math">b_{ij}=0,\ \forall i\ne j</span>. 又取 <span class="tex-math tex-display">A=I_n-E_{ii}-E_{jj}+E_{ij}+E_{ji},</span> 这里 <span class="tex-math">E_{st}</span> 是 <span class="tex-math">(s,t)</span>-位置为 1，其他位置为 0 的矩阵，则由 <span class="tex-math">AB=BA</span> 可得 <span class="tex-math">a_{ii}=a_{jj}\ (\forall i,j)</span>. 取 <span class="tex-math">\lambda=a_{11}</span>，故 <span class="tex-math">B=\lambda I_n</span>，从而 <span class="tex-math">\sigma=\lambda\cdot\mathrm{id}_{F^n}</span>.</p>
</div>

## 四、（本题 10 分）

<div class="exam-body" v-pre>
<p>对于 <span class="tex-math">\triangle ABC</span>，求 <span class="tex-math">3\sin A+4\sin B+18\sin C</span> 的最大值。</p>
<p><strong>【解答】</strong> 三角形的三个角 <span class="tex-math">A,B,C</span> 的取值范围为 <span class="tex-math tex-display">(A,B,C)\in D\equiv\bigl\{(\alpha,\beta,\gamma)\bigm|\alpha+\beta+\gamma=\pi,\ \alpha&gt;0,\ \beta&gt;0,\ \gamma&gt;0\bigr\}.</span> 首先考虑 <span class="tex-math">3\sin A+4\sin B+18\sin C</span> 在 <span class="tex-math">D</span> 的闭包 <span class="tex-math tex-display">E=\bigl\{(\alpha,\beta,\gamma)\bigm|\alpha+\beta+\gamma=\pi,\ \alpha\ge 0,\ \beta\ge 0,\ \gamma\ge 0\bigr\}</span> 上的最大值. 有 <span class="tex-math tex-display">\begin{align*}
&amp;\max_{(A,B,C)\in E}\bigl(3\sin A+4\sin B+18\sin C\bigr)\\
={}&amp;\max_{\substack{A+C\le\pi\\ A,C\ge 0}}\bigl(3\sin A+4\sin(A+C)+18\sin C\bigr)\\
={}&amp;\max_{0\le C\le\pi}\ \max_{0\le A\le\pi-C}\Bigl(\bigl(3+4\cos C\bigr)\sin A+4\sin C\cos A+18\sin C\Bigr)\\
={}&amp;\max_{0\le C\le\pi}\Bigl(\sqrt{(3+4\cos C)^2+16\sin^2 C}+18\sin C\Bigr)\\
={}&amp;\max_{0\le C\le\pi}\Bigl(\sqrt{25+24\cos C}+18\sin C\Bigr)
\end{align*}</span> 考虑 <span class="tex-math">f(C)=\sqrt{25+24\cos C}+18\sin C,\ 0\le C\le\pi</span>. 容易知道 <span class="tex-math tex-display">f(C)\ge f(\pi-C),\ \forall C\in\Bigl[0,\frac{\pi}{2}\Bigr].</span> 直接计算导数，有 <span class="tex-math tex-display">f'(C)=18\cos C-\frac{12\sin C}{\sqrt{25+24\cos C}}.</span> 令 <span class="tex-math">f'(C)=0</span>，即 <span class="tex-math">(8\cos C-1)(27\cos^2C+32\cos C+4)=0</span>. 从而它在 <span class="tex-math">\Bigl[0,\dfrac{\pi}{2}\Bigr]</span> 范围内的解为 <span class="tex-math">C=\arccos\dfrac{1}{8}</span>. 于是 <span class="tex-math tex-display">\begin{align*}
&amp;\max_{0\le C\le\pi}f(C)=\max_{0\le C\le\pi/2}f(C)=\max\Bigl\{f\Bigl(\arccos\frac{1}{8}\Bigr),f(0),f\Bigl(\frac{\pi}{2}\Bigr)\Bigr\}\\
={}&amp;\max\Bigl\{\frac{35\sqrt{7}}{4},7,23\Bigr\}=\frac{35\sqrt{7}}{4}.
\end{align*}</span> 由此可得 <span class="tex-math tex-display">\max_{(A,B,C)\in E}\bigl(3\sin A+4\sin B+18\sin C\bigr)=\frac{35\sqrt{7}}{4}.</span> 另一方面，不难看到 <span class="tex-math">3\sin A+4\sin B+18\sin C</span> 在 <span class="tex-math">E</span> 的边界上（<span class="tex-math">A,B,C</span> 之一为 0）的最大值为 22. 所以所求最大值为 <span class="tex-math">\dfrac{35\sqrt{7}}{4}</span>.</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>对于任何实数 <span class="tex-math">\alpha</span>，求证存在取值于 <span class="tex-math">\{-1,1\}</span> 的数列 <span class="tex-math">\{a_n\}_{n\ge 1}</span> 满足 <span class="tex-math tex-display">\lim_{n\to+\infty}\Biggl(\sum_{k=1}^{n}\sqrt{n+a_k}-n^{\frac{3}{2}}\Biggr)=\alpha.</span></p>
<p><strong>【解答】</strong> 由泰勒展开式，<span class="tex-math">\forall x\in\Bigl[-\dfrac{1}{2},\dfrac{1}{2}\Bigr]</span>，存在 <span class="tex-math">\forall\xi\in\Bigl[-\dfrac{1}{2},\dfrac{1}{2}\Bigr]</span> 使得 <span class="tex-math tex-display">\sqrt{1+x}=1+\frac{x}{2}-\frac{x^2}{8(1+\xi)^{\frac{3}{2}}}.</span> 从而 <span class="tex-math">\Bigl|\sqrt{1+x}-\Bigl(1+\dfrac{x}{2}\Bigr)\Bigr|\le x^2,\ \forall x\in\Bigl[-\dfrac{1}{2},\dfrac{1}{2}\Bigr]</span>. 于是当 <span class="tex-math">n\ge 2</span> 时，不管怎么选取只取值 <span class="tex-math">\pm1</span> 的数列 <span class="tex-math">\{a_n\}_{n\ge 1}</span> 均有 <span class="tex-math tex-display">\begin{align*}
&amp;\sum_{k=1}^{n}\Biggl|\sqrt{n+a_k}-n^{\frac{3}{2}}-\sum_{k=1}^{n}\frac{a_k}{2\sqrt{n}}\Biggr|=\sqrt{n}\sum_{k=1}^{n}\Biggl|\sqrt{1+\frac{a_k}{n}}-\sum_{k=1}^{n}\Bigl(1+\frac{a_k}{2n}\Bigr)\Biggr|\\
\le{}&amp;\sqrt{n}\sum_{k=1}^{n}\Bigl(\frac{a_k}{n}\Bigr)^2\le\frac{1}{\sqrt{n}}.
\end{align*}</span> 可以有很多种方法选取只取值为 <span class="tex-math">\pm1</span> 的数列 <span class="tex-math">\{a_n\}_{n\ge 1}</span> 使得 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\sum_{k=1}^{n}\frac{a_k}{2\sqrt{n}}=\alpha</span>. 此时成立 <span class="tex-math tex-display">\lim_{n\to+\infty}\Biggl(\sum_{k=1}^{n}\sqrt{n+a_k}-n^{\frac{3}{2}}\Biggr)=\alpha.</span> 例如，我们可以按以下方式选取：取 <span class="tex-math">a_1=1</span>，依次定义 <span class="tex-math tex-display">a_{n+1}=\begin{cases}
1,\ \displaystyle\sum_{k=1}^{n}a_k&lt;2\alpha\sqrt{n},\\[2ex]
-1,\ \displaystyle\sum_{k=1}^{n}a_k\ge 2\alpha\sqrt{n}.
\end{cases}</span> 记 <span class="tex-math">y_n=\dfrac{1}{\sqrt{n}}\displaystyle\sum_{k=1}^{n}a_k,\ n=1,2,\cdots</span>，我们有 <span class="tex-math">-\sqrt{n}\le y_n\le\sqrt{n}</span>. 若 <span class="tex-math">y_n&gt;2\alpha</span>，有 <span class="tex-math tex-display">y_{n+1}-y_n=\frac{y_n\sqrt{n}-1}{\sqrt{n+1}}-y_n=-\frac{\sqrt{n+1}+\sqrt{n}+y_n}{\sqrt{n+1}\bigl(\sqrt{n+1}+\sqrt{n}\bigr)}</span> 这时 <span class="tex-math">-\dfrac{2}{\sqrt{n+1}}&lt;y_{n+1}-y_n&lt;0</span>；而当 <span class="tex-math">y_n&lt;2\alpha</span> 时，我们有 <span class="tex-math tex-display">y_{n+1}-y_n=\frac{y_n\sqrt{n}+1}{\sqrt{n+1}}-y_n=\frac{\sqrt{n+1}+\sqrt{n}-y_n}{\sqrt{n+1}\bigl(\sqrt{n+1}+\sqrt{n}\bigr)}</span> 这时 <span class="tex-math">0&lt;y_{n+1}-y_n&lt;\dfrac{2}{\sqrt{n+1}}</span>；于是当 <span class="tex-math">y_{n+1}-2\alpha,\ y_n-2\alpha</span> 同号时， <span class="tex-math tex-display">|y_{n+1}-2\alpha|\le|y_n-2\alpha|,</span> 当 <span class="tex-math">y_{n+1}-2\alpha,\ y_n-2\alpha</span> 异号时， <span class="tex-math tex-display">|y_{n+1}-2\alpha|\le|y_{n+1}-y_n|\le\frac{2}{\sqrt{n+1}}.</span> 一般地有 <span class="tex-math">|y_{n+1}-2\alpha|\le\max\Bigl(|y_n-2\alpha|,\dfrac{2}{\sqrt{n+1}}\Bigr)</span>.</p>
<p>注意到对任何 <span class="tex-math">N&gt;0</span>，总有 <span class="tex-math">m\ge N</span>，使得 <span class="tex-math">y_{m+1}-2\alpha,\ y_m-2\alpha</span> 异号. 由上面的讨论可以得到 <span class="tex-math tex-display">|y_k-2\alpha|\le\frac{2}{\sqrt{m+1}}\le\frac{2}{\sqrt{N+1}},\ \forall k=m+1,m+2,\cdots.</span> 因此，有 <span class="tex-math">\displaystyle\lim_{n\to+\infty}y_n=2\alpha</span>.</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是数域 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 阶方阵。证明：<span class="tex-math">A</span> 相似于 <span class="tex-math">\begin{pmatrix}B&amp;0\\0&amp;C\end{pmatrix}</span>，其中 <span class="tex-math">B</span> 是可逆矩阵，<span class="tex-math">C</span> 是幂零阵，即存在 <span class="tex-math">m</span> 使得 <span class="tex-math">C^m=0</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">V</span> 是 <span class="tex-math">F</span> 上 <span class="tex-math">n</span> 维线性空间，<span class="tex-math">\sigma</span> 是 <span class="tex-math">V</span> 上的线性变换，它在 <span class="tex-math">V</span> 的一组基下的矩阵为 <span class="tex-math">A</span>. 下面证明存在 <span class="tex-math">\sigma</span>-不变子空间 <span class="tex-math">V_1,V_2</span> 满足 <span class="tex-math">V=V_1\oplus V_2</span>，且 <span class="tex-math">\sigma|_{V_1}</span> 是同构，<span class="tex-math">\sigma|_{V_2}</span> 是幂零变换.</p>
<p>首先有子空间升链：<span class="tex-math">\operatorname{Ker}\sigma\subseteq\operatorname{Ker}\sigma^2\subseteq\cdots\subseteq\operatorname{Ker}\sigma^k</span>，从而存在正整数 <span class="tex-math">m</span> 使得 <span class="tex-math">\operatorname{Ker}\sigma^m=\operatorname{Ker}\sigma^{m+i}\ (i=1,2,\cdots)</span>. 进而有 <span class="tex-math">\operatorname{Ker}\sigma^m=\operatorname{Ker}\sigma^{2m}</span>.</p>
<p>下面证明 <span class="tex-math">V=\operatorname{Ker}\sigma^m\oplus\operatorname{Im}\sigma^m</span>.</p>
<p><span class="tex-math">\forall\alpha\in\operatorname{Ker}\sigma^m\cap\operatorname{Im}\sigma^m</span>，由 <span class="tex-math">\alpha\in\operatorname{Im}\sigma^m</span>，存在 <span class="tex-math">\beta\in V</span>，使得 <span class="tex-math">\alpha=\sigma^m(\beta)</span>. 由此 <span class="tex-math">0=\sigma^m(\alpha)=\sigma^{2m}(\beta)</span>，所以 <span class="tex-math">\beta\in\operatorname{Ker}\sigma^{2m}</span>，从而 <span class="tex-math">\beta\in\operatorname{Ker}\sigma^m=\operatorname{Ker}\sigma^{2m}</span>. 故 <span class="tex-math tex-display">\alpha=\sigma^m(\beta)=0,\ \operatorname{Ker}\sigma^m\cap\operatorname{Im}\sigma^m=(0),</span> 从而 <span class="tex-math">V=\operatorname{Ker}\sigma^m\oplus\operatorname{Im}\sigma^m</span>.</p>
<p>由 <span class="tex-math">\sigma(\operatorname{Ker}\sigma^m)\subseteq\operatorname{Ker}\sigma^m,\ \sigma(\operatorname{Im}\sigma^m)\subseteq\operatorname{Im}\sigma^m</span>，知 <span class="tex-math">\operatorname{Ker}\sigma^m,\operatorname{Im}\sigma^m</span> 是 <span class="tex-math">\sigma</span>-不变子空间. 又由 <span class="tex-math">\sigma^m(\operatorname{Ker}\sigma^m)=(0)</span> 知 <span class="tex-math">\sigma|_{\operatorname{Ker}\sigma^m}</span> 是幂零变换. 由 <span class="tex-math">\sigma(\operatorname{Im}\sigma^m)\subseteq\operatorname{Im}\sigma^m</span> 知 <span class="tex-math">\sigma|_{\operatorname{Im}\sigma^m}</span> 是满线性变换，从而可逆.</p>
<p>从 <span class="tex-math">V_1=\operatorname{Im}\sigma^m,\ V_2=\ker\sigma^m</span> 中各找一组基 <span class="tex-math">\alpha_1,\cdots,\alpha_s;\ \beta_1,\cdots,\beta_t</span>，合并成 <span class="tex-math">V</span> 的一组基，<span class="tex-math">\sigma</span> 在此基下的矩阵为 <span class="tex-math">\begin{pmatrix}B&amp;0\\0&amp;C\end{pmatrix}</span>，其中 <span class="tex-math">B</span> 是 <span class="tex-math">\sigma|_{V_1}</span> 在基 <span class="tex-math">\alpha_1,\cdots,\alpha_s</span> 下的矩阵，从而可逆；<span class="tex-math">C</span> 是 <span class="tex-math">\sigma|_{V_2}</span> 在基 <span class="tex-math">\beta_1,\cdots,\beta_t</span> 下的矩阵，是幂零矩阵. 从而 <span class="tex-math">A</span> 相似于 <span class="tex-math">\begin{pmatrix}B&amp;0\\0&amp;C\end{pmatrix}</span>，其中 <span class="tex-math">B</span> 是可逆矩阵，<span class="tex-math">C</span> 是幂零矩阵.</p>
<p>【注】如果视 <span class="tex-math">F</span> 为复数域直接用若当标准型证明，证明正确可给 10 分：</p>
<p>存在可逆矩阵 <span class="tex-math">P</span>，使得 <span class="tex-math tex-display">P^{-1}AP=\operatorname{diag}\bigl(J(\lambda_1,n_1),\cdots,J(\lambda_s,n_s),J(0,m_1),\cdots,J(0,m_t)\bigr)</span> 其中 <span class="tex-math">J(\lambda_i,n_i)</span> 是特征值为 <span class="tex-math">\lambda_i</span> 的阶为 <span class="tex-math">n_i</span> 的若当块，<span class="tex-math">\lambda_i\ne 0</span>；<span class="tex-math">J(0,m_j)</span> 是特征值为 0 的阶为 <span class="tex-math">m_j</span> 的若当块. 令 <span class="tex-math tex-display">B=\operatorname{diag}\bigl(J(\lambda_1,n_1),\cdots,J(\lambda_s,n_s)\bigr),\quad C=\operatorname{diag}\bigl(J(0,m_1),\cdots,J(0,m_t)\bigr)</span> 则 <span class="tex-math">B</span> 为可逆矩阵，<span class="tex-math">C</span> 为幂零矩阵，<span class="tex-math">A</span> 相似于 <span class="tex-math">\begin{pmatrix}B&amp;0\\0&amp;C\end{pmatrix}</span>.</p>
</div>

## 七、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">F(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上的单调递减函数，<span class="tex-math">\displaystyle\lim_{x\to+\infty}F(x)=0</span>，且 <span class="tex-math tex-display">\lim_{n\to+\infty}\int_0^{+\infty}F(t)\sin\frac{t}{n}\,\mathrm{d}t=0.</span> 证明：(i) <span class="tex-math">\displaystyle\lim_{x\to+\infty}xF(x)=0</span>；(ii) <span class="tex-math">\displaystyle\lim_{x\to 0}\int_0^{+\infty}F(t)\sin(xt)\,\mathrm{d}t=0</span>.</p>
<p><strong>【解答】</strong> 首先对于任何 <span class="tex-math">x\in R</span>，不难由关于无穷积分收敛性的 Dirichlet 判别法得到 <span class="tex-math">\displaystyle\int_0^{+\infty}F(t)\sin(xt)\,\mathrm{d}t</span> 收敛. 记 <span class="tex-math tex-display">f(x)=\int_0^{+\infty}F(t)\sin(xt)\,dt,\ \forall x\in R.</span> 由于 <span class="tex-math">F</span> 单调下降， <span class="tex-math tex-display">\begin{align*}
&amp;\int_{2k\pi}^{(2k+2)\pi}F(nt)\sin(t)\,\mathrm{d}t\\
={}&amp;\int_0^{\pi}\bigl(F(2nk\pi+nt)-F(2nk\pi+2n\pi-nt)\bigr)\sin(t)\,\mathrm{d}t\ge 0,\ \forall k=0,1,2,\cdots
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{align*}
f\Bigl(\frac{1}{n}\Bigr)&amp;=\int_0^{+\infty}F(t)\sin\frac{t}{n}\,\mathrm{d}t=\int_0^{+\infty}nF(nt)\sin t\,\mathrm{d}t\\
&amp;=\sum_{k=0}^{\infty}\int_{2k\pi}^{(2k+2)\pi}nF(nt)\sin(t)\,\mathrm{d}t\\
&amp;\ge\int_0^{2\pi}nF(nt)\sin(t)\,\mathrm{d}t=\int_0^{\pi}n\bigl(F(nt)-F(2n\pi-nt)\bigr)\sin(t)\,\mathrm{d}t\\
&amp;\ge\int_0^{\pi/2}n\bigl(F(nt)-F(2n\pi-nt)\bigr)\sin(t)\,\mathrm{d}t\\
&amp;\ge n\Bigl[F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr]\int_0^{\pi/2}\sin(t)\,\mathrm{d}t=n\Bigl[F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr]\ge 0.
\end{align*}</span> 结合 <span class="tex-math">\displaystyle\lim_{n\to+\infty}f\Bigl(\frac{1}{n}\Bigr)=0</span> 得 <span class="tex-math">\displaystyle\lim_{n\to+\infty}n\Bigl[F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr]=0</span>.</p>
<p>这样，任取 <span class="tex-math">\delta&gt;0</span>，有 <span class="tex-math">N&gt;0</span> 使得当 <span class="tex-math">n&gt;N</span> 时，有 <span class="tex-math tex-display">n\Bigl|F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr|\le\delta.</span> 从而对于任何 <span class="tex-math">m&gt;0,\ n&gt;N</span> 有 <span class="tex-math tex-display">\begin{align*}
0\le nF\Bigl(\frac{n\pi}{2}\Bigr)&amp;\le\sum_{k=0}^{m}n\Bigl|F\Bigl(\frac{3^kn\pi}{2}\Bigr)-F\Bigl(\frac{3^{k+1}n\pi}{2}\Bigr)\Bigr|+nF\Bigl(\frac{3^{m+1}n\pi}{2}\Bigr)\\
&amp;\le\sum_{k=0}^{m}\frac{\delta}{3^k}+nF\Bigl(\frac{3^{m+1}n\pi}{2}\Bigr)\le\frac{3\delta}{2}+nF\Bigl(\frac{3^{m+1}n\pi}{2}\Bigr).
\end{align*}</span> 上式中令 <span class="tex-math">m\to+\infty</span>，由 <span class="tex-math">\displaystyle\lim_{x\to+\infty}F(x)=0</span> 得到 <span class="tex-math tex-display">0\le nF\Bigl(\frac{n\pi}{2}\Bigr)\le\frac{3\delta}{2},\ \forall n&gt;N.</span> 所以 <span class="tex-math">\displaystyle\lim_{n\to+\infty}nF\Bigl(\frac{n\pi}{2}\Bigr)=0</span>. 进一步利用单调性，当 <span class="tex-math">x&gt;\dfrac{\pi}{2}</span> 时，有 <span class="tex-math tex-display">0\le xF(x)\le\pi\Bigl[\frac{2x}{\pi}\Bigr]F\Bigl(\Bigl[\frac{2x}{\pi}\Bigr]\cdot\frac{\pi}{2}\Bigr),</span> 其中 <span class="tex-math">[s]</span> 表示实数 <span class="tex-math">s</span> 的整数部分. 于是可得 <span class="tex-math">\displaystyle\lim_{x\to+\infty}xF(x)=0</span>.</p>
<p>从而又知 <span class="tex-math">xF(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上有界，设上界为 <span class="tex-math">M\ge 0</span>. <span class="tex-math">\forall\varepsilon\in(0,\pi)</span>，当 <span class="tex-math">x&gt;0</span> 时有 <span class="tex-math tex-display">\begin{align*}
0\le f(x)=\int_0^{+\infty}x^{-1}F(x^{-1}t)\sin t\,\mathrm{d}t&amp;\le\int_0^{\pi}x^{-1}tH(x^{-1}t)\frac{\sin t}{t}\,\mathrm{d}t\\
&amp;\le x^{-1}\varepsilon H\bigl(x^{-1}\varepsilon\bigr)\int_{\varepsilon}^{\pi}\frac{\sin t}{t}\,\mathrm{d}t+M\varepsilon,\ \forall x&gt;0.
\end{align*}</span> 于是 <span class="tex-math">0\le\displaystyle\varlimsup_{x\to 0^+}f(x)\le M\varepsilon</span>. 由 <span class="tex-math">\varepsilon\in(0,\pi)</span> 的任意性，可得 <span class="tex-math">\displaystyle\lim_{x\to 0^+}f(x)=0</span>. 进而因 <span class="tex-math">f</span> 是奇函数推得 <span class="tex-math">\displaystyle\lim_{x\to 0}f(x)=0</span>.</p>
</div>
