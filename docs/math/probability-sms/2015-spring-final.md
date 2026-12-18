---
title: "2015 年春季学期概率论期末试卷"
---

# 2015 年春季学期概率论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/pdf/2015-spring-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2015-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2015-spring-final/2015-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(10分) 设 <span class="tex-math">X_1,X_2,\ldots,X_n</span> 为独立同的参数为 1 的指数分布，令 <span class="tex-math tex-display">Y_k=X_1+X_2+\cdots+X_k,\qquad k=1,\ldots,n.</span> 求 <span class="tex-math">Y_1,Y_2,\ldots,Y_n</span> 的联合密度函数，以及 <span class="tex-math">Y_n</span> 的密度函数.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(15分) 设 <span class="tex-math">\mathbf{X}=(X_1,X_2,\ldots,X_n)</span> 服从多元正态 <span class="tex-math">N(\mathbf{0},\Sigma)</span>，这里正定矩阵 <span class="tex-math">\Sigma=(\sigma_{jk})_{j,k=1}^n</span>. 证明 <span class="tex-math tex-display">U=\sum_{k=1}^n a_kX_k\ \text{与}\ V=\sum_{k=1}^n b_kX_k\ \text{独立当且仅当}\ \sum_{j,k=1}^n a_jb_k\sigma_{jk}=0,</span> 这里 <span class="tex-math">a_1,\ldots,a_n,b_1,\ldots,b_n</span> 为实数. 并在 <span class="tex-math">b_1,\ldots,b_n</span> 不全为零时，求条件期望 <span class="tex-math">\mathbb{E}(U|V)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15分) 分别详述分布函数弱收敛与随机变量依分布收敛的定义，并证明随机变量的依概率收敛蕴含依分布收敛.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(10分) 设 <span class="tex-math">X_1,X_2,\ldots,X_n</span> 相互独立且均服从区间 <span class="tex-math">(0,1)</span> 上均匀分布，令 <span class="tex-math">Z_n=\prod_{k=1}^n(X_k)^{\frac1nX_k}</span>. 试证 <span class="tex-math">Z_n</span> 依概率收敛到某常数 <span class="tex-math">C</span>，并求 <span class="tex-math">C</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(15分) 设 <span class="tex-math">\phi(t)</span> 为特征函数. 试回答 (1) 证明 <span class="tex-math">\overline{\phi}</span>，<span class="tex-math">\phi^2</span>，<span class="tex-math">|\phi|^2</span> 与 <span class="tex-math">e^{\lambda(\phi-1)}</span> <span class="tex-math">(\lambda&gt;0)</span> 均为特征函数；(2) 判断 <span class="tex-math">\cos^2t</span> 是否是特征函数，并说明理由.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(15分) 设连续型随机变量 <span class="tex-math">X</span> 有密度 <span class="tex-math">f(x)</span>，其熵定义为（约定 <span class="tex-math">0\cdot\log0=0</span>）<span class="tex-math">H(X)=\mathbb{E}[-\log f(X)]</span>，其对密度为 <span class="tex-math">g</span> 的随机变量 <span class="tex-math">Y</span> 的相对熵为（假定当 <span class="tex-math">g(x)=0</span> 时也有 <span class="tex-math">f(x)=0</span>，此时约定 <span class="tex-math">0\cdot\log\frac00=0</span>） <span class="tex-math tex-display">D(X\|Y)=\mathbb{E}\Bigl[\log\frac{f(X)}{g(X)}\Bigr].</span> 回答 (1) 求参数为 <span class="tex-math">\lambda</span> 的指数分布和标准正态分布的熵；(2) <span class="tex-math">[0,1]</span> 上均匀分布 <span class="tex-math">X_1</span> 与参数为 <span class="tex-math">\lambda</span> 的指数分布 <span class="tex-math">Y_1</span>，参数为 <span class="tex-math">\lambda</span> 的指数分布 <span class="tex-math">X_2</span> 与标准正态分布 <span class="tex-math">Y_2</span>，在这两种情况下求相对熵；(3) 给定 <span class="tex-math">X</span> 的均值 <span class="tex-math">\mu</span> 和方差 <span class="tex-math">\sigma^2</span> <span class="tex-math">(\sigma&gt;0)</span>，问 <span class="tex-math">X</span> 为何种随机变量时熵 <span class="tex-math">H(X)</span> 最大？试说明理由.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(10分) 设 <span class="tex-math">\{X_k\}</span> 为相互独立的随机变量列，<span class="tex-math">X_k</span> 服从 <span class="tex-math">[-k,k]</span> 上均匀分布，记 <span class="tex-math">S_n=\sum_{k=1}^nX_k</span>. 试选择适当的常数 <span class="tex-math">a,b&gt;0</span>，证明 <span class="tex-math tex-display">\frac{1}{bn^a}S_n\xrightarrow{\mathrm{D}}N(0,1).</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>(10分) 设 <span class="tex-math">\{X_k\}_{k\ge1}</span> 独立同分布，<span class="tex-math">P(X_1=1)=1-P(X_1=0)=p</span> <span class="tex-math">(0&lt;p&lt;1)</span>，令 <span class="tex-math">Y_k=X_kX_{k+1}</span>，<span class="tex-math">S_n=\sum_{k=1}^nY_k</span>. 试证 <span class="tex-math tex-display">\frac1nS_n\xrightarrow{\mathrm{a.s.}}p^2.</span></p>
</dd>
</dl>
</div>
