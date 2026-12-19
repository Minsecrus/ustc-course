---
title: "2021 年秋季学期线性代数 B2 期末试卷及参考解答"
---

# 2021 年秋季学期线性代数 B2 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b2/2021-fall-final) / [答案](/math/linear-algebra-b2/2021-fall-final-answers) / **试题+答案** · [下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2021-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2021-fall-final/2021-fall-final.tex)

</div>

## 一、填空题（30 分，每空 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>. 则 <span class="tex-math">A</span> 的 Jordan 标准形是 <span class="blank"></span>，<span class="tex-math">A</span> 的最小多项式是 <span class="blank"></span>，<span class="tex-math">A</span> 的奇异值是 <span class="blank"></span>. <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}: x \to Ax</span> 的二维不变子空间为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{diag}(J_2(1), 1)</span>；<span class="tex-math">(x - 1)^2</span>；<span class="tex-math">1, \sqrt{\frac{3 \pm \sqrt{5}}{2}}</span>；<span class="tex-math">\left\langle \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} \right\rangle</span> 或 <span class="tex-math">\left\langle \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} \right\rangle</span>.</p>
<p>显然特征值为 <span class="tex-math">\lambda = 1</span>（三重）. 又 <span class="tex-math tex-display">r(A - I) = 1, \qquad r(A - I)^2 = 0,</span> 则 <span class="tex-math tex-display">J = \operatorname{diag}(J_2(1), 1).</span> 由有理标准型知识知道最小多项式为 <span class="tex-math tex-display">d_A(x) = (x - 1)^2.</span> 另一方面， <span class="tex-math tex-display">AA^T = \begin{pmatrix} 2 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{pmatrix},</span> 其特征值为 <span class="tex-math">1, \frac{3 \pm \sqrt{5}}{2}</span>，则 <span class="tex-math">A</span> 的奇异值为 <span class="tex-math">1, \sqrt{\frac{3 \pm \sqrt{5}}{2}}</span>.</p>
<p><span class="tex-math">\mathcal{A}</span> 的二维不变子空间必然包含其特征子空间，具体证明请仿照 23 年期末第四题（3）. 逐个检验二维线性空间就有 <span class="tex-math">\mathcal{A}</span> 的二维不变子空间 <span class="tex-math tex-display">\left\langle \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} \right\rangle
  \quad\text{或}\quad
  \left\langle \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} \right\rangle.</span> <span class="exam-note">（注：原解答仅列出上述两个二维不变子空间；实际上对任意非零 <span class="tex-math">(a, b) \in \mathbb{R}^2</span>，<span class="tex-math">\left\langle (1,0,0)^T, (0,a,b)^T \right\rangle</span> 均为 <span class="tex-math">\mathcal{A}</span> 的二维不变子空间）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在四维欧式空间 <span class="tex-math">\mathbb{R}^4</span> 中，<span class="tex-math">W</span> 是由 <span class="tex-math">\alpha_1 = (1, 0, 1, 0)</span> 与 <span class="tex-math">\alpha_2 = (0, 1, 0, 1)</span> 生成的子空间。向量 <span class="tex-math">\alpha = (1, 1, -1, -1)</span> 在 <span class="tex-math">W</span> 中的正交投影向量 <span class="tex-math">\beta</span>（即满足 <span class="tex-math">\alpha - \beta \in W^\perp</span> 且在 <span class="tex-math">W</span> 中的向量 <span class="tex-math">\beta</span>）是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(0, 0, 0, 0)</span>.</p>
<p>先标准正交化 <span class="tex-math">\alpha_1, \alpha_2</span>，注意其已经正交，只需单位化. 又注意到 <span class="tex-math">\alpha</span> 实际上已经正交于 <span class="tex-math">\alpha_1, \alpha_2</span>，则 <span class="tex-math tex-display">\beta = (0, 0, 0, 0).</span> <strong>RK：</strong>补充不同内积定义下的酉空间上求正交投影的方法：</p>
<p>（1）<span class="tex-math">(u, v) = u^* G v</span> 时，这里 <span class="tex-math">G</span> 为复正定阵，给定 <span class="tex-math">W</span> 一组标准正交基 <span class="tex-math">\{\alpha_1, \dots, \alpha_n\}</span>，对任意 <span class="tex-math">\alpha \in V</span>，<span class="tex-math">\alpha</span> 在 <span class="tex-math">W</span> 上的正交投影存在唯一且 <span class="tex-math tex-display">P\alpha = (\alpha_1, \alpha)\alpha_1 + (\alpha_2, \alpha)\alpha_2 + \cdots + (\alpha_n, \alpha)\alpha_n.</span></p>
<p>（2）<span class="tex-math">(u, v) = u G v^*</span> 时，这里 <span class="tex-math">G</span> 为复正定阵，给定 <span class="tex-math">W</span> 一组标准正交基 <span class="tex-math">\{\alpha_1, \dots, \alpha_n\}</span>，对任意 <span class="tex-math">\alpha \in V</span>，<span class="tex-math">\alpha</span> 在 <span class="tex-math">W</span> 上的正交投影存在唯一且 <span class="tex-math tex-display">P\alpha = (\alpha, \alpha_1)\alpha_1 + (\alpha, \alpha_2)\alpha_2 + \cdots + (\alpha, \alpha_n)\alpha_n.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>复方阵 <span class="tex-math">A = \begin{pmatrix} 0 &amp; i &amp; 1 \\ -i &amp; 0 &amp; i \\ 1 &amp; -i &amp; 0 \end{pmatrix}</span> 的酉相似标准形为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{diag}(1, 1, -2)</span>.</p>
<p><span class="tex-math">A</span> 有特征值 <span class="tex-math">\lambda_1 = 1</span>（二重），<span class="tex-math">\lambda_2 = -2</span>. 又 <span class="tex-math tex-display">r(A - I) = 1,</span> 则 <span class="tex-math tex-display">J = \operatorname{diag}(1, 1, -2).</span></p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>给定数域 <span class="tex-math">\mathbb{F}</span> 上的 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span>，定义 <span class="tex-math">V = \mathbb{F}^{n\times n}</span> 上的线性变换 <span class="tex-math">\mathcal{A}: X \to AX - XA</span>. 如果 <span class="tex-math">A</span> 可以对角化，<span class="tex-math">\mathcal{A}</span> 是否也可以对角化？请说明理由。</p>
<p><strong>【解答】</strong> <strong>证：</strong>可以对角化.</p>
<p><span class="tex-math">A</span> 可以对角化，则存在可逆阵 <span class="tex-math">P</span> 使得 <span class="tex-math tex-display">P^{-1}AP = D = \operatorname{diag}(\lambda_1, \dots, \lambda_n).</span> 我们考虑构造一组基使得 <span class="tex-math">\mathcal{A}</span> 在这组基下为对角阵，注意一组基经过可逆线性变换之后还是一组基.</p>
<p>先取 <span class="tex-math">\mathbb{F}^{n\times n}</span> 自然基 <span class="tex-math tex-display">E = \{E_{ij} \mid 1 \le i, j \le n\}.</span> 构造 <span class="tex-math tex-display">M = \{X_{ij} \mid 1 \le i, j \le n\},</span> 其中 <span class="tex-math">X_{ij} = PE_{ij}P^{-1}</span>. 则 <span class="tex-math tex-display">\begin{align*}
  \mathcal{A}(X_{ij}) &amp;= AX_{ij} - X_{ij}A \\
  &amp;= PDP^{-1}PE_{ij}P^{-1} - PE_{ij}P^{-1}PDP^{-1} \\
  &amp;= P(DE_{ij} - E_{ij}D)P^{-1} \\
  &amp;= P(\lambda_i E_{ij} - E_{ij}\lambda_j)P^{-1} \\
  &amp;= (\lambda_i - \lambda_j)X_{ij}.
\end{align*}</span> 这就说明了 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">M = \{X_{ij} \mid 1 \le i, j \le n\}</span> 下的矩阵为对角阵.</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵，<span class="tex-math">k</span> 为正整数。用 Jordan 标准形证明： <span class="tex-math tex-display">\operatorname{rank}A^k - \operatorname{rank}A^{k+1} \ge \operatorname{rank}A^{k+1} - \operatorname{rank}A^{k+2}.</span></p>
<p><strong>【解答】</strong> <strong>证：</strong>相似的矩阵秩相同，不妨考虑 Jordan 标准型.</p>
<p>首先可逆阵自然满足等号成立（特征值均非零），或考虑 <span class="tex-math">\lambda \neq 0</span> 时有 <span class="tex-math tex-display">r(J(\lambda)) = r(J^k(\lambda)).</span> 再考虑特征值为 <span class="tex-math">0</span> 的 Jordan 块：</p>
<p>一阶 Jordan 块有 <span class="tex-math tex-display">J_1^k(0) = J_1(0),</span> 秩不变.</p>
<p><span class="tex-math">J_n(0) = N_n</span> 有性质 <span class="tex-math tex-display">r(N_n^k) = \begin{cases} n - k, &amp; k &lt; n, \\ 0, &amp; k \ge n, \end{cases}</span> 即 <span class="tex-math tex-display">r(N_n^k) - r(N_n^{k+1}) = \begin{cases} 1, &amp; k &lt; n, \\ 0, &amp; k \ge n. \end{cases}</span> 综合以上结果就有 <span class="tex-math">\operatorname{rank}A^k - \operatorname{rank}A^{k+1} \ge \operatorname{rank}A^{k+1} - \operatorname{rank}A^{k+2}</span>.</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>设矩阵 <span class="tex-math">A = {\begin{pmatrix} \frac{2}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} \\ \frac{2}{3} &amp; -\frac{1}{3} &amp; \frac{2}{3} \\ \frac{1}{3} &amp; -\frac{2}{3} &amp; -\frac{2}{3} \end{pmatrix}}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求矩阵 <span class="tex-math">A</span> 的正交相似标准形.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}: x \to Ax \in \mathbb{R}^3</span>. 证明：<span class="tex-math">\mathcal{A}</span> 是绕过原点的直线 <span class="tex-math">l</span> 的旋转变换，并求变换的轴 <span class="tex-math">l</span> 及旋转角度 <span class="tex-math">\theta</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math">\det(A) = 1</span>，有特征值 <span class="tex-math tex-display">\lambda_1 = 1, \qquad \lambda_2 = -\frac{2}{3} + \frac{\sqrt{5}}{3}i, \qquad \lambda_3 = -\frac{2}{3} - \frac{\sqrt{5}}{3}i.</span> 那么其正交相似标准型为 <span class="tex-math tex-display">{\begin{pmatrix}
    1 &amp; 0 &amp; 0 \\
    0 &amp; -\frac{2}{3} &amp; \frac{\sqrt{5}}{3} \\
    0 &amp; -\frac{\sqrt{5}}{3} &amp; \frac{2}{3}
  \end{pmatrix}}</span> <span class="exam-errata">（勘误：<span class="tex-math">(3,3)</span> 元应为 <span class="tex-math">-\frac{2}{3}</span>）</span>.</p>
<p>2. 先给出一般性方法：对三阶正交阵 <span class="tex-math">A</span> 且 <span class="tex-math">\det(A) = 1</span>，存在正交阵 <span class="tex-math">T</span> 使得 <span class="tex-math tex-display">T^T AT = \begin{pmatrix}
    1 &amp; 0 &amp; 0 \\
    0 &amp; \cos\theta &amp; -\sin\theta \\
    0 &amp; \sin\theta &amp; \cos\theta
  \end{pmatrix},</span> 即其正交相似标准型为旋转变换. 旋转轴为特征值 <span class="tex-math">1</span> 对应特征向量的所在直线，旋转角有 <span class="tex-math tex-display">\cos\theta = \frac{\operatorname{tr}(A) - 1}{2},</span> 由 <span class="tex-math">A</span> 与 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; \cos\theta &amp; -\sin\theta \\ 0 &amp; \sin\theta &amp; \cos\theta \end{pmatrix}</span> 相似立得.</p>
<p>对本题来说，<span class="tex-math">\lambda_1 = 1</span> 对应特征向量为 <span class="tex-math">\begin{pmatrix} 2 \\ 1 \\ 0 \end{pmatrix}</span>，旋转轴为直线 <span class="tex-math tex-display">l : \begin{pmatrix} 2 \\ 1 \\ 0 \end{pmatrix}t, \qquad \text{这里 } t \in \mathbb{R},</span> 旋转角为 <span class="tex-math">\arccos\left(-\dfrac{2}{3}\right)</span>.</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal{A}</span> 是有限维欧式空间 <span class="tex-math">V</span> 上的线性变换。证明： <span class="tex-math tex-display">V = \operatorname{Im}\mathcal{A} \oplus \operatorname{Ker}\mathcal{A}.</span></p>
<p><strong>【解答】</strong> <strong>证：</strong>本题题目有误，反例可以由 23 年期末第三题给出，如： <span class="tex-math tex-display">\mathcal{A}: x \to \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}x, \qquad x \in \mathbb{R}^2,</span> 则 <span class="tex-math">\begin{pmatrix} 1 \\ 0 \end{pmatrix} \in \operatorname{Im}\mathcal{A}</span>，<span class="tex-math">\begin{pmatrix} 1 \\ 0 \end{pmatrix} \in \ker\mathcal{A}</span>，因为 <span class="tex-math tex-display">\mathcal{A}\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \end{pmatrix},</span> 则 <span class="tex-math">\operatorname{Im}\mathcal{A} + \ker\mathcal{A}</span> 不是直和.</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B</span> 为同阶实对称方阵，且 <span class="tex-math">A \ge B \ge 0</span>（即 <span class="tex-math">A \ge 0,\ B \ge 0</span> 且 <span class="tex-math">B - A \ge 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">A - B \ge 0</span>）</span>）. 证明：<span class="tex-math">\sqrt{A} \ge \sqrt{B}</span>.</p>
<p><strong>【解答】</strong> <strong>证法 1：</strong><span class="tex-math">\sqrt{A} - \sqrt{B}</span> 仍然是对称阵，有正交相似标准型，即存在正交矩阵 <span class="tex-math">P</span>，使得 <span class="tex-math tex-display">P^T(\sqrt{A} - \sqrt{B})P = \operatorname{diag}(\lambda_1, \dots, \lambda_n).</span> 设 <span class="tex-math">P^T\sqrt{A}P = (a_{ij})</span>，<span class="tex-math">P^T\sqrt{B}P = (b_{ij})</span>. 于是 <span class="tex-math tex-display">a_{ij} = b_{ij},\ i \neq j; \qquad a_{ii} - b_{ii} = \lambda_i,\ 1 \le i \le n.</span> 设 <span class="tex-math tex-display">C = (c_{ij}) = P^T(A - B)P = (a_{ij})^2 - (b_{ij})^2,</span> <span class="exam-errata">（勘误：<span class="tex-math">(a_{ij})^2</span>、<span class="tex-math">(b_{ij})^2</span> 指矩阵平方而非逐元平方）</span> 则 <span class="tex-math tex-display">c_{ii} = \sum_{j=1}^{n} a_{ij}^2 - \sum_{j=1}^{n} b_{ij}^2 = \lambda_i(a_{ii} + b_{ii}).</span> 因为 <span class="tex-math">P^T\sqrt{A}P,\ P^T\sqrt{B}P \ge 0,\ C \ge 0</span>，所以 <span class="tex-math tex-display">a_{ii}, b_{ii} \ge 0, \qquad \lambda_i(a_{ii} + b_{ii}) \ge 0, \qquad 1 \le i \le n.</span> 如果 <span class="tex-math">a_{ii} &gt; 0</span>，则有 <span class="tex-math">\lambda_i \ge 0</span>，否则 <span class="tex-math">a_{ii} = b_{ii} = \lambda_i = 0</span>.</p>
<p><strong>证法 2：</strong>设 <span class="tex-math">\sqrt{A} - \sqrt{B}</span> 特征值 <span class="tex-math">\lambda</span> 的特征向量为 <span class="tex-math">\alpha</span>，则 <span class="tex-math tex-display">(\sqrt{A} - \sqrt{B})\alpha = \lambda\alpha,</span> 即 <span class="tex-math tex-display">\sqrt{A}\alpha = (\sqrt{B} + \lambda I)\alpha, \qquad (\sqrt{A} - \lambda I)\alpha = \sqrt{B}\alpha.</span> 左乘转置就可以得到 <span class="tex-math tex-display">\begin{align*}
  \alpha^T(A - B)\alpha &amp;= 2\lambda\alpha^T\sqrt{B}\alpha + \lambda^2\alpha^T\alpha, \\
  \alpha^T(A - B)\alpha &amp;= 2\lambda\alpha^T\sqrt{A}\alpha - \lambda^2\alpha^T\alpha.
\end{align*}</span> 因此有 <span class="tex-math tex-display">\alpha^T(A - B)\alpha = \lambda\alpha^T(\sqrt{A} + \sqrt{B})\alpha.</span> 如果 <span class="tex-math">\alpha^T(\sqrt{A} + \sqrt{B})\alpha &gt; 0</span>，则有 <span class="tex-math">\lambda \ge 0</span>. 否则 <span class="tex-math">\alpha^T\sqrt{A}\alpha = 0,\ \alpha^T\sqrt{B}\alpha = 0</span>. 根据定义也有 <span class="tex-math">\alpha^T A\alpha = 0,\ \alpha^T B\alpha = 0</span>. 由上式可以得到 <span class="tex-math">\lambda = 0</span>. 综上所述 <span class="tex-math">\lambda \ge 0</span>.</p>
<p><strong>证法 3：</strong>设有相合规范型 <span class="tex-math tex-display">P^T(\sqrt{A} + \sqrt{B})P = \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix},</span> 并设 <span class="tex-math tex-display">P^T\sqrt{A}P = \begin{pmatrix} A_1 &amp; A_2 \\ A_3 &amp; A_4 \end{pmatrix},
  \qquad
  P^T\sqrt{B}P = \begin{pmatrix} B_1 &amp; B_2 \\ B_3 &amp; B_4 \end{pmatrix},</span> 则 <span class="tex-math tex-display">A_1 + B_1 = I, \qquad A_2 + B_2 = A_3 + B_3 = O = A_4 + B_4.</span> 因为 <span class="tex-math">A_4, B_4</span> 半正定，所以 <span class="tex-math">A_4 = B_4 = O</span>. 再根据 22 期末第五题可以得到，<span class="tex-math">A_2 = A_3 = B_2 = B_3 = O</span>. 存在 <span class="tex-math">r</span> 阶正交矩阵 <span class="tex-math">P_1</span>，使得 <span class="tex-math">P_1^T A_1 P_2 = \operatorname{diag}(\lambda_1, \dots, \lambda_r)</span><span class="exam-errata">（勘误：左端 <span class="tex-math">P_2</span> 应为 <span class="tex-math">P_1</span>）</span>，取 <span class="tex-math">P_2 = P\operatorname{diag}(P_1, I_{n-r})</span>，有 <span class="tex-math tex-display">P_2^T\sqrt{A}P_2 = \operatorname{diag}(\lambda_1, \dots, \lambda_r, O), \qquad P_2^T\sqrt{B}P_2 = \operatorname{diag}(1 - \lambda_1, \dots, 1 - \lambda_r, O),</span> 所以 <span class="tex-math tex-display">P_2^T(\sqrt{A} - \sqrt{B})P_2 = \operatorname{diag}(2\lambda_1 - 1, \dots, 2\lambda_r - 1, 0).</span> 设 <span class="tex-math">C = \sqrt{A} + \sqrt{B}</span>, <span class="tex-math tex-display">\begin{align*}
  P_2^T(A - B)P_2 &amp;= P_2^T(\sqrt{A} - \sqrt{B})(\sqrt{A} + \sqrt{B})P_2 + P_2^T(\sqrt{B}\sqrt{A} - \sqrt{A}\sqrt{B})P_2 \\
  &amp;= \operatorname{diag}(2\lambda_1 - 1, \dots, 2\lambda_r - 1, O) P_2^{-1} P_2^{-T} \operatorname{diag}(I_r, O) + P_2^T(\sqrt{B}\sqrt{A} - \sqrt{A}\sqrt{B})P_2.
\end{align*}</span> 第二个式子是反对称矩阵，所以对角元素为 <span class="tex-math">0</span>. <span class="tex-math">P_2^{-1}P_2^{-T}</span> 是正定矩阵，所以对角元素大于 <span class="tex-math">0</span>，根据 <span class="tex-math">A - B</span> 是半正定的，所以上式对角元素 <span class="tex-math tex-display">2\lambda_i - 1 \ge 0.</span> 因此 <span class="tex-math">\sqrt{A} - \sqrt{B}</span> 是半正定矩阵。</p>
</div>
