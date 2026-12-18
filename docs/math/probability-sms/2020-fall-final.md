---
title: "2020 年秋季学期概率论期末试卷"
---

# 2020 年秋季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2020-fall-final/2020-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(15分)</strong> 2020年12月，中国科学技术大学潘建伟、陆朝阳等与人合作构建了76个光子的“九章”量子计算机，实现了具有实用前景的“高斯玻色取样”任务的快速求解。“九章”实现的玻色取样牵涉到矩阵的积和式： <span class="tex-math tex-display">\operatorname{Per}(A) = \sum_{\sigma \in S_m} \prod_{i=1}^{m} a_{i,\sigma(i)},</span> 这里 <span class="tex-math">A = (a_{i,j})_{i,j=1}^{m}</span> 为 <span class="tex-math">m</span> 阶方阵而 <span class="tex-math">S_m</span> 为置换群。设 <span class="tex-math">\{a_{i,j}^{(k)} : 1 \le i,j \le m,\, k \ge 1\}</span> 相互独立且均服从取值 <span class="tex-math">\pm 1</span> 的对称 <span class="tex-math">\mathrm{Bernoulli}</span> 分布，定义 <span class="tex-math">m</span> 阶矩阵列 <span class="tex-math">A_k = \bigl(a_{i,j}^{(k)}\bigr)</span>。对固定 <span class="tex-math">m</span>，试选择适当数列 <span class="tex-math">b_n, c_n</span> 来验证 <span class="tex-math">(T_n - c_n)/b_n</span> 服从中心极限定理，这里 <span class="tex-math tex-display">T_n = \sum_{k=1}^{n} \operatorname{Per}(A_k).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(20分)</strong> 当 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 为独立同且服从均值为 <span class="tex-math">0</span> 方差为 <span class="tex-math">1/2</span> 的正态分布时，称 <span class="tex-math">Z = X + iY</span> 为标准复高斯随机变量. 回答：(i) 对非负整数 <span class="tex-math">j, k</span>，验证 <span class="tex-math">\mathbb{E}(Z^j \bar{Z}^k) = k!\delta_{jk}</span>；(ii) 若 <span class="tex-math">Z_1</span> 与 <span class="tex-math">Z_2</span> 为独立的标准复高斯随机变量，对正整数 <span class="tex-math">m</span> 求期望 <span class="tex-math">\mathbb{E}(|Z_1 - Z_2|^{2m})</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(20分)</strong> (i) 若 <span class="tex-math">\phi(t)</span> 为特征函数，则 <span class="tex-math">\phi^2(t),\, |\phi(t)|^2</span> 亦如此；(ii) 求特征函数 <span class="tex-math">\cos^2 t</span> 对应的分布函数.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(15分)</strong> 设随机变量列 <span class="tex-math">\{X_k\}</span> 独立同分布，且均服从 <span class="tex-math">[0,a]</span> 上均匀分布，令 <span class="tex-math tex-display">M_n = \max\{X_1, \ldots, X_n\}</span> 试回答 (i) 证明 <span class="tex-math">M_n \xrightarrow{\mathrm{P}} a</span>；(ii) <span class="tex-math">M_n \xrightarrow{\mathrm{a.s.}} a</span> 是否成立？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(15分)</strong> <span class="tex-math">A = (a_{i,j})_{i,j=1}^{m}</span> 为一实对称随机矩阵，矩阵元 <span class="tex-math">\{a_{i,j} : 1 \le i \le j \le m\}</span> 为相互独立的零均值高斯随机变量列. 若 <span class="tex-math">\{a_{i,i} : 1 \le i \le m\}</span> 方差均为 <span class="tex-math">2</span>，<span class="tex-math">\{a_{i,j} : 1 \le i &lt; j \le m\}</span> 方差均为 <span class="tex-math">1</span>，试证明：任给正交矩阵 <span class="tex-math">Q</span>，<span class="tex-math">QAQ^{-1}</span> 与 <span class="tex-math">A</span> 同分布.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(15分)</strong> 设零均值随机变量列 <span class="tex-math">\{X_k\}</span> 两两不相关，且对所有 <span class="tex-math">k</span> 均有 <span class="tex-math">\operatorname{Var}(X_k) \le C</span>，这里 <span class="tex-math">C</span> 为正常数. 记 <span class="tex-math tex-display">S_n = X_1 + X_2 + \cdots + X_n, \qquad D_n = \max_{n^2 \le k &lt; (n+1)^2} |S_k - S_{n^2}|.</span> 证明 (i) <span class="tex-math">D_n/n^2 \xrightarrow{\mathrm{a.s.}} 0</span>；(ii) <span class="tex-math">S_n/n \xrightarrow{\mathrm{a.s.}} 0</span>.</p>
</dd>
</dl>
</div>
