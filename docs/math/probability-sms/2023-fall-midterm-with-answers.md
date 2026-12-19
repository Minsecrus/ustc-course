---
title: "2023 年秋季学期概率论期中试卷及参考解答"
---

# 2023 年秋季学期概率论期中试卷及参考解答

<div class="exam-links">

[试题](/math/probability-sms/2023-fall-midterm) / [答案](/math/probability-sms/2023-fall-midterm-answers) / **试题+答案** · [下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2023-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15 分）</strong> <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 是概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span> 上两个独立的随机变量且有相同的分布函数 <span class="tex-math">F(x)</span>，记 <span class="tex-math">U = \max\{X_1, X_2\}</span>，<span class="tex-math">V = \min\{X_1, X_2\}</span>。回答：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">U, V</span> 也为随机变量；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求 <span class="tex-math">(U, V)</span> 的联合分布函数。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (i) 设 <span class="tex-math tex-display">U = \frac{X+Y}{2} + \left|\frac{X-Y}{2}\right|, \quad V = \frac{X+Y}{2} - \left|\frac{X-Y}{2}\right|</span> <span class="exam-errata">（勘误：此处原答将 <span class="tex-math">X_1, X_2</span> 误记为 <span class="tex-math">X, Y</span>。）</span> 由 <span class="tex-math">\sigma</span>-代数性质，随机变量的加减、取绝对值后仍是随机变量，因此 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 均为随机变量。</p>
<p>(ii) 记 <span class="tex-math tex-display">G(x,y) = P(U \le x, V \le y)</span> 当 <span class="tex-math">y \ge x</span> 时，有 <span class="tex-math">G(x,y) = P(U \le x) = F^2(x)</span>，因为 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 独立。</p>
<p>当 <span class="tex-math">y &lt; x</span> 时，有 <span class="tex-math tex-display">\begin{align*}
G(x,y) &amp;= P(U \le y, V \le y) + P(y &lt; U \le x, V \le y) \\
       &amp;= F^2(y) + 2(F(x) - F(y))F(y) = (2F(x) - F(y))F(y)
\end{align*}</span> 综上，得 <span class="tex-math tex-display">G(x,y) = \begin{cases}
F^2(x), &amp; y \ge x \\
(2F(x) - F(y))F(y), &amp; y &lt; x
\end{cases}</span> <span class="tex-math">\square</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15 分）</strong> 设 <span class="tex-math">X</span> 服从二项分布 <span class="tex-math">B(n, p)</span>，求 <span class="tex-math">X</span> 的概率母函数和四阶矩 <span class="tex-math">\mathbb{E}[X^4]</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math tex-display">P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \quad k = 0, 1, \dots, n</span> <span class="tex-math tex-display">G_X(s) = \sum_{k=0}^{n} \binom{n}{k} p^k (1-p)^{n-k} s^k = (ps + 1 - p)^n</span> 根据概率母函数的知识， <span class="tex-math tex-display">\begin{align*}
a_1 &amp;= E(X) = G_X'(1) = np(ps + 1 - p)^{n-1}\big|_{s=1} = np \\
a_2 &amp;= E(X(X-1)) = G_X''(1) = n(n-1)p^2(ps + 1 - p)^{n-2}\big|_{s=1} = n(n-1)p^2 \\
a_3 &amp;= E(X(X-1)(X-2)) = n(n-1)(n-2)p^3 \\
a_4 &amp;= E(X(X-1)(X-2)(X-3)) = n(n-1)(n-2)(n-3)p^4
\end{align*}</span> 故 <span class="tex-math">E(X^4) = a_4 + 6a_3 + 7a_2 + a_1</span>，代入上式即可得结果。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（10 分）</strong> 对重复试验中对称的抛币随机游走 <span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span>，<span class="tex-math">S_0 = 0</span>，求 <span class="tex-math">\mathbb{E}[S_n]</span> 和 <span class="tex-math">\mathrm{Cov}(S_m, S_n)</span>。</p>
<p><strong>【解答】</strong> (i) 设 <span class="tex-math tex-display">E(S_n) = E\left(\sum_{k=1}^{n} X_k\right) = \sum_{k=1}^{n} E(X_1) = nE(X_1) = 0</span> (ii) 假设 <span class="tex-math">n \le m</span>，则 <span class="tex-math tex-display">\begin{align*}
\mathrm{Cov}(S_n, S_m) &amp;= E(S_n S_m) - E(S_n)E(S_m) = E(S_n S_m) = E\left(\sum_{k=1}^{n} X_k \cdot \sum_{k=1}^{m} X_k\right) \\
&amp;= nE(X_1^2) + (nm - n)E(X_1 X_2) = n + (nm - n) \cdot 0 = n
\end{align*}</span> 即 <span class="tex-math">\mathrm{Cov}(S_n, S_m) = \min\{m, n\}</span>。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（20 分）</strong> 小朋友放进池塘投掷 <span class="tex-math">N</span> 枚均匀硬币，<span class="tex-math">N</span> 服从参数为 <span class="tex-math">\lambda</span> 的泊松分布。记 <span class="tex-math">X, Y</span> 分别为撒出的硬币中正面和反面的个数。回答：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 独立；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求条件期望 <span class="tex-math">\mathbb{E}[N|X]</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 这是一个经典的题目，详见教材第 3.7 节例 5：</p>
<p><strong>Grimmett 3.7 节例 5.</strong> 一只母鸡产下 <span class="tex-math">N</span> 个蛋，其中 <span class="tex-math">N</span> 服从参数为 <span class="tex-math">\lambda</span> 的泊松分布。每个蛋以概率 <span class="tex-math">p = 1 - q</span> 独立孵化。令 <span class="tex-math">K</span> 为小鸡的数量。求 <span class="tex-math">\mathbb{E}(K \mid N)</span>，<span class="tex-math">\mathbb{E}(K)</span> 和 <span class="tex-math">\mathbb{E}(N \mid K)</span>。</p>
<p><strong>Grimmett 3.7 节例 5 的解答.</strong> 给定 <span class="tex-math tex-display">f_N(n) = \frac{\lambda^n}{n!} e^{-\lambda}, \quad f_{K \mid N}(k \mid n) = \binom{n}{k} p^k (1-p)^{n-k}.</span> 因此 <span class="tex-math tex-display">\psi(n) = \mathbb{E}(K \mid N = n) = \sum_{k} k f_{K \mid N}(k \mid n) = pn.</span> 从而 <span class="tex-math">\mathbb{E}(K \mid N) = \psi(N) = pN</span> 并且 <span class="tex-math tex-display">\mathbb{E}(K) = \mathbb{E}(\psi(N)) = p\mathbb{E}(N) = p\lambda.</span> 为了求 <span class="tex-math">\mathbb{E}(N \mid K)</span>，我们需要知道 <span class="tex-math">N</span> 在已知 <span class="tex-math">K</span> 下的条件概率质量函数 <span class="tex-math">f_{N \mid K}</span>。然而， <span class="tex-math tex-display">\begin{align*}
f_{N \mid K}(n \mid k) &amp;= \mathbb{P}(N = n \mid K = k) = \frac{\mathbb{P}(K = k \mid N = n)\mathbb{P}(N = n)}{\mathbb{P}(K = k)} \\
&amp;= \frac{\binom{n}{k} p^k (1-p)^{n-k} \frac{\lambda^n}{n!} e^{-\lambda}}{\sum_{m \ge k} \binom{m}{k} p^k (1-p)^{m-k} \frac{\lambda^m}{m!} e^{-\lambda}} \quad \text{当 } n \ge k \\
&amp;= \frac{(q\lambda)^{n-k}}{(n-k)!} e^{-q\lambda}.
\end{align*}</span> 因此 <span class="tex-math tex-display">\mathbb{E}(N \mid K = k) = \sum_{n \ge k} n \frac{(q\lambda)^{n-k}}{(n-k)!} e^{-q\lambda},</span> 得 <span class="tex-math">\mathbb{E}(N \mid K) = k + q\lambda</span>。<span class="exam-errata">（勘误：左端为随机变量 <span class="tex-math">K</span>，右端误作取值 <span class="tex-math">k</span>，应为 <span class="tex-math">\mathbb{E}(N \mid K) = K + q\lambda</span>（或左端改为 <span class="tex-math">\mathbb{E}(N \mid K = k)</span>）。）</span><span class="exam-note">（注：原参考解答未给出第 (i) 问的证明；第 (ii) 问直接引用上述例题，未代入本题参数 <span class="tex-math">p = q = \frac{1}{2}</span>、<span class="tex-math">K = X</span>。）</span> <span class="tex-math">\square</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（20 分）</strong> 线性代数与概率论的关联可能催生有趣的数学问题与方法，试回答两个问题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\bm{X} = (X_1, X_2, \dots, X_n)</span> 为随机向量，<span class="tex-math">\bm{X}</span> 的协方差矩阵存在并记为 <span class="tex-math">\Sigma = (\sigma_{ij})_{1\le i,j\le n}</span>，这里 <span class="tex-math">\sigma_{ij} = \mathrm{Cov}(X_i, X_j)</span>。证明：<span class="tex-math">\det(\Sigma) = 0</span> 当且仅当 <span class="tex-math">X_1, X_2, \dots, X_n</span> 线性相关的概率为 <span class="tex-math">1</span>，即存在不全为 <span class="tex-math">0</span> 且相等常值的 <span class="tex-math">a_1, a_2, \dots, a_n</span> 满足 <span class="tex-math">P(a_1 X_1 + a_2 X_2 + \dots + a_n X_n = b) = 1</span>；<span class="exam-errata">（勘误：原文“相等常值的”疑为“取常值的”，且未交代常数 <span class="tex-math">b</span> 的存在量词。）</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>试利用概率方法证明：总存在任意矩阵元为 <span class="tex-math">+1</span> 或 <span class="tex-math">-1</span> 的方阵 <span class="tex-math">A = (a_{ij})_{1\le i,j\le n,\, a_{ij}\in\{-1,1\}}</span> 满足 <span class="tex-math tex-display">\det(A) \ge \sqrt{n!}.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> (i) 设 <span class="tex-math">\Sigma</span> 为一个对称方阵，由于 <span class="tex-math">\mathrm{Cov}(X_i, X_j) = E((X_i - EX_i)(X_j - EX_j))</span>，令 <span class="tex-math">\bm{a} = (a_1, a_2, \dots, a_n)</span> 为常向量，二次型 <span class="tex-math tex-display">\bm{a}\Sigma\bm{a}^T = E\left(\sum_{k=1}^{n} a_k (X_k - EX_k)\right)^2</span> 故 <span class="tex-math">\bm{a}\Sigma\bm{a}^T \ge 0</span>，由线性代数可知 <span class="tex-math">\det(\Sigma) \ge 0</span>，且 <span class="tex-math">\det(\Sigma) = 0 \Leftrightarrow \exists \bm{a} \ne \bm{0}</span>，使得 <span class="tex-math">\bm{a}\Sigma\bm{a}^T = 0</span>，即 <span class="tex-math">\exists a_i</span> 使得 <span class="tex-math">\sum_{k=1}^{n} a_k X_k \equiv \sum_{k=1}^{n} a_k E(X_k)</span> 恒为常数，等价于 <span class="tex-math">X_i</span> 线性相关。<span class="exam-errata">（勘误：由 <span class="tex-math">E\bigl(\sum_{k=1}^{n} a_k (X_k - EX_k)\bigr)^2 = 0</span> 仅能推出 <span class="tex-math">P\!\left(\sum_{k=1}^{n} a_k X_k = \sum_{k=1}^{n} a_k E(X_k)\right) = 1</span>，而非逐点恒等；“<span class="tex-math">\exists a_i</span>”应指存在不全为 <span class="tex-math">0</span> 的常数 <span class="tex-math">a_1, \dots, a_n</span>；末句亦指概率为 <span class="tex-math">1</span> 的线性（仿射）相关。）</span></p>
<p>(ii) 取 <span class="tex-math">a_{ij}</span> 为 <span class="tex-math">\{1, -1\}</span> 上的均匀分布，令 <span class="tex-math">A_{n\times n} = (a_{ij})</span>，定义 <span class="tex-math">X_n = \det A_{n\times n}</span>。下面证明 <span class="tex-math">E(X_n^2) = n!</span>。记 <span class="tex-math">a_{ij}</span> 的代数余子式为 <span class="tex-math">A_{ij}</span>。根据拉普拉斯展开， <span class="tex-math tex-display">X_n^2 = (\det(A_{n\times n}))^2 = \left(\sum_{j=1}^{n} a_{1j} A_{1j}\right)^2</span> 展开后取期望，由对称性可得期望为 <span class="tex-math">0</span>，因此 <span class="tex-math">E(X_n^2) = \sum_{j=1}^{n} E(A_{1j}^2) = nE(X_{n-1}^2)</span>。递归证明可得 <span class="tex-math">E(X_n^2) = n!</span>。<span class="exam-note">（注：原解答默认各 <span class="tex-math">a_{ij}</span> 相互独立，“期望为 <span class="tex-math">0</span>”指交叉项期望为 <span class="tex-math">0</span>；且未写出基例 <span class="tex-math">n=1</span> 及由 <span class="tex-math">E(X_n^2)=n!</span> 推出存在满足 <span class="tex-math">\det(A) \ge \sqrt{n!}</span> 的方阵的收尾步骤（若某方阵满足 <span class="tex-math">|\det(A)| \ge \sqrt{n!}</span> 但为负，翻转某一行符号即可）。）</span> <span class="tex-math">\square</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（20 分）</strong> 称概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span> 为无原子的，若任给事件 <span class="tex-math">A \in \mathcal{F}</span>，当 <span class="tex-math">P(A) &gt; 0</span> 时均存在事件 <span class="tex-math">B \subset A</span> 满足 <span class="tex-math tex-display">0 &lt; P(B) &lt; P(A).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega</span> 为有限样本空间，证明概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span> 不是无原子的；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>举例给出一个无原子的概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span>，详细描述其三要素；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>对无原子的概率空间 <span class="tex-math">(\Omega, \mathcal{F}, P)</span>，证明任给事件 <span class="tex-math">A \in \mathcal{F}</span>，<span class="tex-math">P(A) &gt; 0</span> 及 <span class="tex-math">\varepsilon &gt; 0</span>，必存在事件 <span class="tex-math">B \subset A</span> 满足 <span class="tex-math tex-display">0 &lt; P(B) &lt; \varepsilon.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> (i) 设 <span class="tex-math">\Omega</span> 是有限集，<span class="tex-math">|F| &lt; 2^{|\Omega|}</span> 亦为有限。定义集合 <span class="tex-math">P = \{P(A) \mid P(A) &gt; 0, A \in F\}</span>，此有限集 <span class="tex-math">P</span> 中存在最小者，记为 <span class="tex-math">P(A_0)</span>。对任意 <span class="tex-math">B \in \Omega</span>，要么 <span class="tex-math">P(B) = 0</span>，要么 <span class="tex-math">P(B) \ge P(A_0)</span>，与定义矛盾。<span class="exam-errata">（勘误：原文 <span class="tex-math">|F| &lt; 2^{|\Omega|}</span> 应为 <span class="tex-math">|\mathcal{F}| \le 2^{|\Omega|}</span>；集合记号 <span class="tex-math">P</span> 与概率测度 <span class="tex-math">P</span> 重名；“<span class="tex-math">B \in \Omega</span>”应为“<span class="tex-math">B \in \mathcal{F}</span>（且 <span class="tex-math">B \subset A_0</span>）”。）</span></p>
<p>(ii) 取 <span class="tex-math">\Omega = [0, 1]</span>，<span class="tex-math">F</span> 为其上的 Lebesgue 可测集，<span class="tex-math">P</span> 取 Lebesgue 测度。若 <span class="tex-math">P(A) &gt; 0</span>，则存在满足 <span class="tex-math">1/n &lt; P(A)</span> 的整数 <span class="tex-math">n</span>。考虑 <span class="tex-math">A_i = [i/n, (i+1)/n) \cap A</span>。由测度的可加性可得 <span class="tex-math">\sum_{i=0}^{n-1} P(A_i) = P(A)</span>，故存在某 <span class="tex-math">i_0</span> 满足 <span class="tex-math">0 &lt; P(A_{i_0}) \le 1/n &lt; P(A)</span>，说明完毕。</p>
<p>(iii) 由定义，存在 <span class="tex-math">B \subseteq A</span> 使得 <span class="tex-math">0 &lt; P(B) &lt; P(A)</span>。由于 <span class="tex-math">A = B \cup (B^c \cap A)</span>，从而由 <span class="tex-math">P(A) = P(B) + P(B^c \cap A)</span> 知 <span class="tex-math">B</span> 与 <span class="tex-math">B^c \cap A</span> 中必定存在一个集合，它的测度 <span class="tex-math">&lt; \frac{P(A)}{2}</span>，记这个集合为 <span class="tex-math">A_1 \subseteq A</span>，同样的可以得到 <span class="tex-math">A_i \subseteq A_{i-1} \subseteq A_{i-2} \subseteq \dots \subseteq A</span>，且 <span class="tex-math">P(A_i) &lt; \frac{P(A)}{2^i}</span>.<span class="exam-errata">（勘误：原文严格不等号“<span class="tex-math">&lt; \frac{P(A)}{2}</span>”与“<span class="tex-math">&lt; \frac{P(A)}{2^i}</span>”应为“<span class="tex-math">\le</span>”（当 <span class="tex-math">P(B) = \frac{P(A)}{2}</span> 时不成立严格小于）；且需说明由 <span class="tex-math">0 &lt; P(B) &lt; P(A)</span> 可知 <span class="tex-math">P(A_i) &gt; 0</span>，并取 <span class="tex-math">i</span> 充分大使得 <span class="tex-math">\frac{P(A)}{2^i} &lt; \varepsilon</span>。）</span> <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>
