---
title: "2022 年秋季学期线性代数 B2 期末试卷及参考解答"
---

# 2022 年秋季学期线性代数 B2 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b2/2022-fall-final) / [答案](/math/linear-algebra-b2/2022-fall-final-answers) / **试题+答案** · [下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2022-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; -1 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix}</span> 的 Jordan 标准型为 <span class="blank"></span>，最小多项式为 <span class="blank"></span>，奇异值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 解：<span class="tex-math">\operatorname{diag}(J_2(1), J_2(1))</span>；<span class="tex-math">(x-1)^2</span>；略。</p>
<p>特征值显然均为 <span class="tex-math">1</span>，且 <span class="tex-math tex-display">\operatorname{rank}(A - I) = 2,\qquad \operatorname{rank}(A - I)^2 = 0.</span> 那么 <span class="tex-math tex-display">J = \operatorname{diag}(J_2(1), J_2(1)).</span> 最小多项式显然为 <span class="tex-math tex-display">d_A(x) = (x - 1)^2.</span> 又 <span class="tex-math tex-display">A^T A = \begin{pmatrix} 1 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; -1 \\ 1 &amp; 0 &amp; 2 &amp; 0 \\ 0 &amp; -1 &amp; 0 &amp; 2 \end{pmatrix},</span> <span class="tex-math tex-display">\varphi_{A^T A}(\lambda) = \lambda^4 - 6\lambda^3 + 11\lambda^2 - 6\lambda + 1.</span> 给出近似解： <span class="tex-math tex-display">\lambda_1 = 0.382\text{（二重）},\quad \lambda_2 = 2.62,\quad \lambda_3 = \frac{2184}{987}.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">\lambda_2 \approx 2.618</span> 应为二重，且无 <span class="tex-math">\lambda_3 = \frac{2184}{987}</span>）</span>最后别忘记开根号。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 &amp; -1 \\ 2 &amp; -1 &amp; 2 \\ 1 &amp; -2 &amp; -2 \end{pmatrix}</span> 的正交相似标准型为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 解：<span class="tex-math">\begin{pmatrix} 3 &amp; 0 &amp; 0 \\ 0 &amp; -2 &amp; \sqrt{5} \\ 0 &amp; -\sqrt{5} &amp; -2 \end{pmatrix}</span>。</p>
<p>注意 <span class="tex-math">A</span> 不是反对称阵，但是经检验他是规范阵 <span class="tex-math tex-display">A^T A = AA^T = 9I.</span> 那么只需要求其特征值即可，有 <span class="tex-math">\lambda = 3</span> 或 <span class="tex-math">-2 \pm \sqrt{5}i</span>，则正交相似标准型为 <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; 0 &amp; 0 \\ 0 &amp; -2 &amp; \sqrt{5} \\ 0 &amp; -\sqrt{5} &amp; -2 \end{pmatrix}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>酉空间 <span class="tex-math">\mathbb{C}^3</span> 中内积为标准内积，即 <span class="tex-math">(x, y) = x^* y</span>，对向量组 <span class="tex-math">\begin{pmatrix} 1 \\ i \\ 1 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ i \end{pmatrix}, \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix}</span> 做正交化得到的一组标准正交基为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 解：<span class="tex-math">\dfrac{\sqrt{3}}{3}\begin{pmatrix} 1 \\ i \\ 1 \end{pmatrix}</span>，<span class="tex-math">\dfrac{\sqrt{2}}{2}\begin{pmatrix} 0 \\ 1 \\ i \end{pmatrix}</span>，<span class="tex-math">\dfrac{\sqrt{6}}{3}\begin{pmatrix} -1 \\ -\frac{1}{2}i \\ \frac{1}{2}i \end{pmatrix}</span><span class="exam-errata">（勘误：第三向量有误，按 <span class="tex-math">(x,y)=x^* y</span> 正交化应为 <span class="tex-math">\frac{\sqrt{6}}{3}(-1,\frac{1}{2}i,\frac{1}{2})^T</span>）</span>。</p>
<p>在酉空间中我们一定要注意内积定义，酉空间内积有两种定义方式：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">(u, v) = u^* G v</span> 时，这里 <span class="tex-math">G</span> 为复正定阵，对一组基 <span class="tex-math">\{\alpha_1, \ldots, \alpha_n\}</span> 做 Schmidt 正交化，先有 <span class="tex-math tex-display">\beta_i = \alpha_i - \frac{(\beta_1, \alpha_i)}{(\beta_1, \beta_1)}\beta_1 - \cdots - \frac{(\beta_{i-1}, \alpha_i)}{(\beta_{i-1}, \beta_{i-1})}\beta_{i-1},</span> 再对 <span class="tex-math">\beta_n</span> 做标准化即可。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">(u, v) = u G v^*</span> 时，这里 <span class="tex-math">G</span> 为复正定阵，对一组基 <span class="tex-math">\{\alpha_1, \ldots, \alpha_n\}</span> 做 Schmidt 正交化，先有 <span class="tex-math tex-display">\beta_i = \alpha_i - \frac{(\alpha_i, \beta_1)}{(\beta_1, \beta_1)}\beta_1 - \cdots - \frac{(\alpha_i, \beta_{i-1})}{(\beta_{i-1}, \beta_{i-1})}\beta_{i-1},</span> <strong>RK</strong>：这是我们在欧氏空间常常写作的样子，但是在欧氏空间内积是对称的。</p>
<p>再对 <span class="tex-math">\beta_n</span> 做标准化即可。</p>
</dd>
</dl>
<p><strong>RK</strong>：或者我们可以边做正交化边标准化，这里我们拿欧氏空间举例（酉空间形式是相似的，不过要注意内积定义），对一组基 <span class="tex-math">\{\alpha_1, \ldots, \alpha_n\}</span> 做 Schmidt 正交化，<span class="tex-math">\{\gamma_1, \cdots, \gamma_{n-1}\}</span> 是 <span class="tex-math">\{\beta_1, \cdots, \beta_{n-1}\}</span> 标准化得到的，则 <span class="tex-math tex-display">\beta_n = \alpha_n - \sum_{i=1}^{n-1} (\alpha_n, \gamma_i)\gamma_i,</span> 再对 <span class="tex-math">\beta_n</span> 标准化即可。</p>
</dd>
</dl>
</div>

## 二、证明题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>、</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha</span> 是欧氏空间 <span class="tex-math">\mathbb{R}^n</span> 中的一个单位向量，记矩阵 <span class="tex-math">H = I_n - 2\alpha\alpha^T</span>，定义映射 <span class="tex-math">\mathcal{H} : x \in \mathbb{R}^n \to Hx \in \mathbb{R}^n</span>。求证：<span class="tex-math">\mathcal{H}</span> 是（关于某个 <span class="tex-math">n - 1</span> 维超平面的）反射变换。</p>
<p><strong>【解答】</strong> 证：首先求其特征值。由 <span class="tex-math tex-display">|I_m - AB| = \lambda^{m-n}|I_n - BA|</span> <span class="exam-errata">（勘误：上式漏写 <span class="tex-math">\lambda</span>，应为 <span class="tex-math">|\lambda I_m - AB| = \lambda^{m-n}|\lambda I_n - BA|</span>）</span>，<span class="tex-math">\mathcal{H}</span> 的特征多项式为 <span class="tex-math tex-display">\det\bigl((\lambda - 1)I_n + 2\alpha\alpha^T\bigr) = (\lambda - 1)^{n-1}(\lambda - 1 + 2) = (\lambda - 1)^{n-1}(\lambda + 1).</span> 则其特征值为 <span class="tex-math">1</span>（<span class="tex-math">n - 1</span> 重）和 <span class="tex-math">-1</span>（一重）。</p>
<p>下面再证明 <span class="tex-math">\mathcal{H}</span> 是正交变换： <span class="tex-math tex-display">\begin{align*}
HH^T &amp;= \bigl(I_n - 2\alpha\alpha^T\bigr)\bigl(I_n - 2\alpha\alpha^T\bigr) \\
     &amp;= I_n - 4\alpha\alpha^T + 4\alpha\bigl(\alpha^T\alpha\bigr)\alpha^T \\
     &amp;= I_n.
\end{align*}</span> 又正交阵 <span class="tex-math">H</span> 有正交相似标准型，且其特征值无虚数，那么它可以相似对角化，也就是说 <span class="tex-math">\mathbb{R}^n</span> 可以分解成 <span class="tex-math">H</span> 的特征子空间的直和。</p>
<p>注意 <span class="tex-math">H</span> 为正交阵，不同特征值对应的特征向量正交，我们可以取特征值为 <span class="tex-math">1</span> 的特征子空间一组标准正交基（不然可以标准正交化），再取特征值为 <span class="tex-math">-1</span> 的特征子空间的一个单位向量，把这两个向量组合并，这样我们就取得了 <span class="tex-math">\mathbb{R}^n</span> 一组标准正交基，也就是说映射 <span class="tex-math">\mathcal{H}</span> 把 <span class="tex-math">\mathbb{R}^n</span> 中一个方向上的向量变为反向，其他方向的向量不变，特征值为 <span class="tex-math">-1</span> 的特征向量就是题目中 <span class="tex-math">n - 1</span> 维超平面的法向量。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p>给定矩阵 <span class="tex-math">A \in F^{m\times n},\ B \in F^{n\times p}</span>。定义线性映射 <span class="tex-math">\mathcal{A} : x \in F^n \to Ax \in F^m</span> 与 <span class="tex-math">\mathcal{B} : y \in F^p \to By \in F^n</span>。记 <span class="tex-math">U = \ker(\mathcal{AB})</span>，求证：<span class="tex-math">\operatorname{Im}(\mathcal{B}\mid u) \subset \ker(\mathcal{A})</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">\mathcal{B}\mid u</span>，应为限制 <span class="tex-math">\mathcal{B}|_U</span>）</span>，并由此证明 <span class="tex-math">r(AB) \ge r(A) + r(B) - n</span>。</p>
<p><strong>【解答】</strong> 证：考虑限制 <span class="tex-math tex-display">\mathcal{B} : \ker(\mathcal{AB}) \to F^n.</span> 设 <span class="tex-math">\alpha \in \ker(\mathcal{AB})</span>，则 <span class="tex-math tex-display">\mathcal{AB}\alpha = 0,</span> 那么 <span class="tex-math">\alpha \in \ker(\mathcal{A})</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\mathcal{B}\alpha \in \ker(\mathcal{A})</span>）</span>，即 <span class="tex-math tex-display">\operatorname{Im}(\mathcal{B}\mid u) \subset \ker(\mathcal{A}),</span> 有 <span class="tex-math tex-display">\dim\ker(\mathcal{A}) \ge \dim\operatorname{Im}(\mathcal{B}\mid u).</span> 分别考虑以下的维数公式：</p>
<p>对 <span class="tex-math">\mathcal{A}</span> 有 <span class="tex-math tex-display">\dim\ker\mathcal{A} + \dim\operatorname{Im}\mathcal{A} = n.</span> 对限制 <span class="tex-math">\mathcal{B} : \ker(\mathcal{AB}) \to F^n</span> 有 <span class="tex-math tex-display">\dim\operatorname{Im}(\mathcal{B})\mid\ker(\mathcal{AB}) = \dim\ker(\mathcal{AB}) - \dim\ker(\mathcal{B})\mid\ker(\mathcal{AB}).</span> 对 <span class="tex-math">\mathcal{AB}</span> 有 <span class="tex-math tex-display">\dim\ker(\mathcal{AB}) = p - r(AB).</span> 又 <span class="tex-math">\ker(\mathcal{B}) \subset \ker(\mathcal{AB})</span>，<span class="tex-math">\ker(\mathcal{B})\mid\ker(\mathcal{AB}) = \ker(\mathcal{B})</span>，对 <span class="tex-math">\mathcal{B}</span> 有 <span class="tex-math tex-display">\dim\ker(\mathcal{B}) = p - r(B).</span> 逐个代入就有结果 <span class="tex-math tex-display">r(AB) \ge r(A) + r(B) - n.</span></p>
</dd>
<dt><span>、</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是欧氏空间 <span class="tex-math">V</span> 上的规范变换，<span class="tex-math">W \subset V</span> 是 <span class="tex-math">\mathcal{A}</span> 的不变子空间，求证 <span class="tex-math">W^\perp</span> 也是 <span class="tex-math">\mathcal{A}</span> 的不变子空间。</p>
<p><strong>【解答】</strong> 证：设 <span class="tex-math">\alpha_1, \alpha_2, \ldots, \alpha_r</span> 是 <span class="tex-math">W</span> 的一组标准正交基，将其扩充为 <span class="tex-math">V</span> 的一组标准正交基 <span class="tex-math">M := \{\alpha_1, \alpha_2, \ldots, \alpha_n\}</span>。由于 <span class="tex-math">W</span> 为 <span class="tex-math">\mathcal{A}</span> 的不变子空间，所以 <span class="tex-math tex-display">\mathcal{A}(\alpha_1, \alpha_2, \ldots, \alpha_n) = (\alpha_1, \alpha_2, \ldots, \alpha_n)\begin{pmatrix} A_{11} &amp; A_{12} \\ O &amp; A_{22} \end{pmatrix},</span> 其中 <span class="tex-math">A_{11} \in \mathbb{R}^{r\times r},\ A_2 \in \mathbb{R}^{(n-r)\times(n-r)}</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">A_2</span>，应为 <span class="tex-math">A_{22}</span>）</span>。由于 <span class="tex-math">\mathcal{A}</span> 为规范变换，故 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">M</span> 下的矩阵为规范矩阵，从而 <span class="tex-math">A_{12} = 0</span>。于是 <span class="tex-math tex-display">\mathcal{A}(\alpha_{r+1}, \alpha_{r+2}, \ldots, \alpha_n) = (\alpha_{r+1}, \alpha_{r+2}, \ldots, \alpha_n) A_{22}.</span> 因此，<span class="tex-math">W^\perp = \langle \alpha_{r+1}, \ldots, \alpha_n \rangle</span> 也是 <span class="tex-math">\mathcal{A}</span> 的不变子空间。</p>
<p><strong>RK</strong>：这里我们用到了一个引理：</p>
<p>设实分块方阵 <span class="tex-math">A = \begin{pmatrix} A_{11} &amp; A_{12} \\ 0 &amp; A_{22} \end{pmatrix}</span> 或 <span class="tex-math">A = \begin{pmatrix} A_{11} &amp; 0 \\ A_{21} &amp; A_{22} \end{pmatrix}</span>。则 <span class="tex-math">A</span> 为规范方阵当且仅当 <span class="tex-math">A_{12} = 0</span>（或 <span class="tex-math">A_{21} = 0</span>），且 <span class="tex-math">A_{11}, A_{22}</span> 为规范方阵。</p>
<p>证：比较 <span class="tex-math">A^T A</span> 与 <span class="tex-math">AA^T</span> 两边元素易得。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实对称半正定方阵，且 <span class="tex-math">A</span> 的对角元全为 <span class="tex-math">0</span>，求证：<span class="tex-math">A = 0</span>。</p>
<p><strong>【解答】</strong> 证：半正定 <span class="tex-math">\Rightarrow</span> 各阶主子式非负。</p>
<p>先考虑一个对角元 <span class="tex-math">a_{ii}</span>，取二阶主子式，并考虑对称性： <span class="tex-math tex-display">\begin{vmatrix} a_{ii} &amp; a_{ij} \\ a_{ji} &amp; a_{jj} \end{vmatrix} = 0 - a_{ij}^2 \ge 0,</span> 则 <span class="tex-math tex-display">a_{ij} = a_{ji} = 0\quad \forall j\text{ 成立。}</span> 又每个对角元均为 <span class="tex-math">0</span>，则 <span class="tex-math tex-display">a_{ij} = 0\quad \forall i, j\text{ 成立，}</span> 就有 <span class="tex-math">A = 0</span>。</p>
</dd>
<dt><span>、</span></dt>
<dd>
<p><span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵，记 <span class="tex-math">Z(A) = \{B \mid AB = BA\}</span>，求证：<span class="tex-math">Z(A)</span> 是复线性空间，且下列条件等价：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\dim Z(A) = n</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的最小多项式 <span class="tex-math">d_A(x)</span> 等于其特征多项式 <span class="tex-math">\varphi_A(x)</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">Z(A)</span> 中任意矩阵 <span class="tex-math">B</span> 都可以写成 <span class="tex-math">A</span> 的多项式的形式。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证：先证明复线性空间。</p>
<p>首先 <span class="tex-math">0, I \in Z(A)</span>。又对 <span class="tex-math">\forall X, Y \in Z(A)</span>，<span class="tex-math">\lambda, \mu \in \mathbb{C}</span> 有 <span class="tex-math tex-display">A(\lambda X + \mu Y) = \lambda AX + \mu AY = \lambda XA + \mu YA = (\lambda X + \mu Y)A,</span> 即 <span class="tex-math">Z(A)</span> 是复线性空间。</p>
<p>这三条等价关系的核心是第二条。先给出要使用的书上有理标准型的定理，证明过程略。</p>
<p><strong>定理 4.4.4</strong>：设线性变换 <span class="tex-math">\mathcal{A} : V \to V</span> 在基 <span class="tex-math">\{\alpha_1, \cdots, \alpha_n\}</span> 下的矩阵是 <span class="tex-math">A</span>，并设 <span class="tex-math tex-display">P(x)(xI_n - A)Q(x) = D(x) := \operatorname{diag}(1, \cdots, 1, f_{t+1}, \cdots, f_n),</span> 其中 <span class="tex-math">P(x), Q(x)</span> 是可逆多项式矩阵，<span class="tex-math">f_i(x)</span> 是首一多项式。令 <span class="tex-math tex-display">(\beta_1, \cdots, \beta_n) = (\alpha_1, \cdots, \alpha_n)P(x)^{-1},</span> 则下列结果成立：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\beta_1 = \cdots = \beta_t = \mathbf{0}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>对于 <span class="tex-math">i &gt; t</span>，<span class="tex-math">\beta_i</span> 的最小多项式是 <span class="tex-math">f_i(x)</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">V</span> 是循环子空间 <span class="tex-math">F[x]\beta_i\ (t + 1 \le i \le n)</span> 的直和。</p>
</dd>
</dl>
<p><strong>定理 4.4.5（有理标准形）</strong>：设 <span class="tex-math">A</span> 是域 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 阶方阵，设多项式方阵 <span class="tex-math">xI_n - A</span> 的 Smith 标准形为： <span class="tex-math tex-display">S(x) = \operatorname{diag}(1, \cdots, 1, d_{t+1}(x), \cdots, d_n(x)),</span> 则：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征多项式 <span class="tex-math">\varphi_A(x) = d_{t+1}(x)\cdots d_n(x)</span>，最小多项式 <span class="tex-math">d_A(x) = d_n(x)</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">B_i\ (i = t + 1, \cdots, n)</span> 是不变因子 <span class="tex-math">d_i(x)</span> 的友阵，则 <span class="tex-math">A</span> 相似于准对角阵 <span class="tex-math">\operatorname{diag}(B_{t+1}, \cdots, B_n)</span>。</p>
</dd>
</dl>
<p><strong>推论 4.4.6</strong>：设 <span class="tex-math">d_i(x)\ (i = t + 1, \cdots, n)</span> 的初等因子组是 <span class="tex-math">\{p_{ij}^{e_{ij}}(x) \mid 1 \le j \le j_i\}</span>，并设 <span class="tex-math">B_{ij}</span> 是 <span class="tex-math">p_{ij}^{e_{ij}}(x)</span> 的友阵，则 <span class="tex-math">A</span> 相似于以 <span class="tex-math">B_{ij}\ (t + 1 \le i \le n,\ 1 \le j \le j_i)</span> 为准对角阵块的准对角阵。</p>
<p>此条推论同时说明了特征方阵的初等因子与 Jordan 标准型的 Jordan 块是一一对应的。</p>
<p>先证明 <span class="tex-math">(2) \Rightarrow (3)</span>。</p>
<p>由定理 4.4.4 我们得到（2）的一个等价条件：存在一个向量 <span class="tex-math">\beta</span> s.t. <span class="tex-math tex-display">V = \mathbb{C}^{n\times 1} = \mathbb{C}[\mathcal{A}]\beta.</span> 证：设 <span class="tex-math">V = \mathbb{C}^{n\times 1}</span> 和 <span class="tex-math">\mathcal{A} : X \to AX,\ V \to V</span>。</p>
<p><span class="tex-math">A</span> 的特征方阵 <span class="tex-math">\lambda I - A</span> 相抵于 Smith 标准型 <span class="tex-math tex-display">S(\lambda) = (I(s), d_{s+1}(\lambda), \cdots, d_n(\lambda)).</span> 又 <span class="tex-math">\varphi_A(x) = d_A(x)</span> 等价于 <span class="tex-math">d_{s+1}(\lambda) = \cdots = d_n(\lambda) = 1</span><span class="exam-errata">（勘误：应为 <span class="tex-math">d_{s+1}(\lambda) = \cdots = d_{n-1}(\lambda) = 1</span>（不含 <span class="tex-math">d_n(\lambda)</span>），且前式变量作 <span class="tex-math">x</span>）</span>即得（定理 4.4.4）。</p>
<p>设 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 可交换，那么 <span class="tex-math">V</span> 上线性变换 <span class="tex-math">\mathcal{B} : y \to By</span> 与 <span class="tex-math">\mathcal{A} : X \to AX</span> 可交换。 <span class="tex-math tex-display">\mathcal{B}\beta \in V = \mathbb{C}[A]\beta,</span> 即存在 <span class="tex-math">g(x)</span> s.t. <span class="tex-math tex-display">\mathcal{B}\beta = g(\mathcal{A})\beta.</span> 又 <span class="tex-math">\forall v \in V</span> 可以写成 <span class="tex-math">v = h(\mathcal{A})\beta</span>，其中 <span class="tex-math">h</span> 为多项式，就有 <span class="tex-math tex-display">\mathcal{B}v = \mathcal{B}h(\mathcal{A})\beta = h(\mathcal{A})\mathcal{B}\beta = h(\mathcal{A})g(\mathcal{A})\beta = g(\mathcal{A})h(\mathcal{A})\beta = g(\mathcal{A})v,</span> 也就是 <span class="tex-math">\mathcal{B} = g(\mathcal{A})</span>，即 <span class="tex-math">B = g(A)</span>。</p>
<p>（1）与（2）等价的证明：</p>
<p>我们不妨直接考虑 Jordan 标准型。</p>
<p><strong>引理 1</strong>：与单个 Jordan 块可交换的矩阵 <span class="tex-math">B</span> 构成的线性空间维数等于此 Jordan 块的阶数。</p>
<p>证：<span class="tex-math">N_n = J_n(\lambda) - \lambda I_n</span> 也与 <span class="tex-math">B</span> 可交换，比较两边元素即可，<span class="tex-math">B</span> 形如 <span class="tex-math tex-display">\begin{pmatrix}
b_{11} &amp; b_{12} &amp; \dots  &amp; b_{1n} \\
       &amp; \ddots &amp; \ddots &amp; \vdots \\
       &amp;        &amp;        &amp; b_{12} \\
       &amp;        &amp;        &amp; b_{11}
\end{pmatrix}.</span></p>
<p><strong>引理 2</strong>：与两个及以上相同特征值 Jordan 块构成的 Jordan 标准型 <span class="tex-math">J</span> 可交换的矩阵构成的线性空间维数比 <span class="tex-math">J</span> 的阶数大。</p>
<p>证：考虑两个相同特征值 Jordan 块构成的 Jordan 标准型 <span class="tex-math">J</span> 即可，<span class="tex-math">J - \lambda I_n</span> 也与 <span class="tex-math">B</span> 可交换，比较两边元素立得。</p>
<p>再给出一个（2）的等价条件：<span class="tex-math">A</span> 的 Jordan 标准型的每个特征值对应的 Jordan 块都只有一个（这是推论 4.4.6 的直接结果）。结合上面的引理和等价条件就说明（1）与（2）等价。</p>
<p><strong>RK</strong>：事实上，利用此方法配合中国剩余定理可以得到 <span class="tex-math">(2) \Rightarrow (3)</span> 的另外一种证法。</p>
<p><span class="tex-math">(3) \Rightarrow (1)</span>：</p>
<p>先由引理二<span class="exam-errata">（勘误：应同时结合引理 1 与引理 2（原文仅作引理二））</span>我们知道 <span class="tex-math tex-display">\dim Z(A) \ge n.</span> 又特征多项式零化 <span class="tex-math">A</span>，那么 <span class="tex-math tex-display">\dim Z(A) \le n,</span> 则 <span class="tex-math">\dim Z(A) = n</span>。</p>
<p>至此我们证明了这三个命题是等价的。</p>
<p><strong>RK</strong>：给出扩充版的等价条件：</p>
<p><span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵，记 <span class="tex-math">Z(A) = \{B \mid AB = BA\}</span>，则 <span class="tex-math">Z(A)</span> 是复线性空间，且下列条件等价：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\dim Z(A) = n</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的最小多项式 <span class="tex-math">d_A(x)</span> 等于其特征多项式 <span class="tex-math">\varphi_A(x)</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">Z(A)</span> 中任意矩阵 <span class="tex-math">B</span> 都可以写成 <span class="tex-math">A</span> 的多项式的形式</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>存在一个向量 <span class="tex-math">\beta</span> s.t. <span class="tex-math">V = \mathbb{C}^{n\times 1} = \mathbb{C}[\mathcal{A}]\beta</span></p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}</span> 是循环变换</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征方阵的行列式因子为 <span class="tex-math">1, \cdots, 1, f(x)</span></p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征方阵的不变因子为 <span class="tex-math">1, \cdots, 1, f(x)</span></p>
</dd>
<dt><span>（8）</span></dt>
<dd>
<p><span class="tex-math">A</span> 任意一个特征值的特征子空间维数为 <span class="tex-math">1</span>（<span class="tex-math">r(A - \lambda_i I) = n - 1</span>）</p>
</dd>
<dt><span>（9）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征方阵的初等因子组为 <span class="tex-math">p_1(x)^{r_1}, \cdots, p_k(x)^{r_k}</span>，其中 <span class="tex-math">p_1(x), \cdots, p_k(x)</span> 为数域 <span class="tex-math">F</span> 上互异的首一多项式</p>
</dd>
<dt><span>（10）</span></dt>
<dd>
<p><span class="tex-math">A</span> 的 Jordan 标准型的每个特征值对应的 Jordan 块都只有一个</p>
</dd>
<dt><span>（11）</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}</span> 在一组基下的矩阵为友阵</p>
</dd>
</dl>
<p>其余等价条件均是书上定理的简单推论，在这里不再证明了。</p>
</dd>
</dl>
</div>
