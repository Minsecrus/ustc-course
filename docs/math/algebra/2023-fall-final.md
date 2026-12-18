---
title: "2023 年秋季学期代数学期末试卷"
---

# 2023 年秋季学期代数学期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebra/pdf/2023-fall-final.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebra/pdf/2023-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebra/latex/2023-fall-final/2023-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（30分）令 <span class="tex-math">q</span> 为素数，<span class="tex-math">\xi_q=e^{\frac{2\pi i}{q}}</span>. 求证：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{Q}(\xi_q)/\mathbb{Q}</span> 为 Galois 扩张，且 Galois 群 <span class="tex-math">G</span> 同构于乘法群 <span class="tex-math">\mathbb{F}_q^*</span>（同构于 <span class="tex-math">\mathbb{Z}/(q-1)\mathbb{Z}</span>）.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>写出 <span class="tex-math">\xi_q</span> 的极小多项式（不需要过程）.</p>
</dd>
</dl>
<p>令 <span class="tex-math">\sigma</span> 为 <span class="tex-math">\mathrm{Gal}(\mathbb{Q}(\xi_q)/\mathbb{Q})</span> 的一个生成元，易知存在 <span class="tex-math">d\in\mathbb{F}_q^*</span> 使得 <span class="tex-math">\sigma(\xi_q)=\xi_q^d</span>（此时 <span class="tex-math">\langle d\rangle=\mathbb{F}_q^*</span>，<span class="tex-math">d</span> 称作 <span class="tex-math">q</span> 的一个<strong>原根</strong>）. 取正整数 <span class="tex-math">l\mid q-1</span>，令 <span class="tex-math">k=\frac{q-1}{l}</span>，<span class="tex-math">H=\langle\sigma^l\rangle\le G</span>，<span class="tex-math">L=\mathrm{Inv}(H)\subseteq\mathbb{Q}(\xi_q)</span> 为 <span class="tex-math">H</span> 的不动域.</p>
<dl class="exam-list">
<dt><span>(iii)</span></dt>
<dd>
<p>计算 <span class="tex-math">[L:\mathbb{Q}]</span> 以及 <span class="tex-math">\mathrm{Gal}(L/\mathbb{Q})</span>.</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>验证 <span class="tex-math">\mathbb{Q}\bigl(\sum_{j=0}^{k-1}\xi_q^{d^{lj}}\bigr)\subseteq L</span>.</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>证明：<span class="tex-math">L=\mathbb{Q}\bigl(\sum_{j=0}^{k-1}\xi_q^{d^{lj}}\bigr)</span>.（提示：验证 <span class="tex-math">\mathbb{Q}\bigl(\sum_{j=0}^{k-1}\xi_q^{d^{lj}}\bigr)</span> 的固定子群 <span class="tex-math">H'\le H</span>.）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（24分）设 <span class="tex-math">V</span> 是 <span class="tex-math">n</span> 维 <span class="tex-math">k</span>-线性空间，<span class="tex-math">T</span> 为 <span class="tex-math">V</span> 上的线性变换，记 <span class="tex-math">f(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_0</span> 为 <span class="tex-math">T</span> 的特征多项式. 令 <span class="tex-math">R=k[x]</span>，赋予 <span class="tex-math">V</span> 一个 <span class="tex-math">R</span>-模结构 <span class="tex-math tex-display">k[x]\times V\to V,\quad f(x)\cdot v:=f(T)v,</span> 这个模记作 <span class="tex-math">V^T</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>说明 <span class="tex-math">V^T</span> 是循环 <span class="tex-math">R</span>-模（存在 <span class="tex-math">v</span> 使得 <span class="tex-math">V^T=R\cdot v</span>）当且仅当存在 <span class="tex-math">v\in V</span> 使得 <span class="tex-math">v,Tv,\cdots,T^{n-1}v</span> 是 <span class="tex-math">V</span> 的一组基，此时写出线性变换 <span class="tex-math">T</span> 在这组基下对应的矩阵.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>利用主理想整环上模的分解定理说明：<span class="tex-math">V^T</span> 是循环模当且仅当 <span class="tex-math">V^T</span> 只有一个不变因子 <span class="tex-math">f(x)</span>（相伴意义下）.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=f_1(x)f_2(x)</span> 是在 <span class="tex-math">k[x]</span> 中的一个分解，假设 <span class="tex-math">f_1,f_2</span> 在 <span class="tex-math">k[x]</span> 中互素，则存在 <span class="tex-math">V^T</span> 的子模 <span class="tex-math">V_1^T,V_2^T</span> 使得 <span class="tex-math">V^T=V_1^T\oplus V_2^T</span> 而且 <span class="tex-math">f_i(x)V_i=0</span>，<span class="tex-math">i=1,2</span>.</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>类比结论 (ii)，请陈述条件“<span class="tex-math">V^T</span> 是半单模”对应于不变因子满足的条件（不需证明）.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">p</span> 是一个素数，<span class="tex-math">n</span> 是正整数. 证明 <span class="tex-math">\mathbb{Z}/(p^n)</span> 作为 <span class="tex-math">\mathbb{Z}/(p^n)</span>-模是内射模.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30分）设 <span class="tex-math">R</span> 是 Noether 环，<span class="tex-math">M,N</span> 是有限生成 <span class="tex-math">R</span>-模，<span class="tex-math">f:M\to N</span> 是 <span class="tex-math">R</span>-模同态.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明：如果对 <span class="tex-math">R</span> 的每个极大理想 <span class="tex-math">m</span>，局部化 <span class="tex-math">M_m=0</span>，那么 <span class="tex-math">M=0</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设 <span class="tex-math">(R,m)</span> 是局部环，记 <span class="tex-math">k(m)=R/m</span>. 证明：如果 <span class="tex-math">M\otimes_R k(m)=0</span>，那么 <span class="tex-math">M=0</span>.（提示：用 Nakayama 引理）</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>设 <span class="tex-math">(R,m)</span> 是局部环，证明：如果 <span class="tex-math">f</span> 诱导的同态 <span class="tex-math">\bar f:M\otimes_R k(m)\to N\otimes_R k(m)</span> 是满同态，那么 <span class="tex-math">f</span> 是满同态.</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>设 <span class="tex-math">(R,m)</span> 是局部环，<span class="tex-math">F</span> 是有限生成<strong>投射</strong> <span class="tex-math">R</span>-模. 视 <span class="tex-math">F\otimes_R k(m)</span> 为 <span class="tex-math">k(m)</span> 线性空间，取 <span class="tex-math">F\otimes_R k(m)</span> 的基 <span class="tex-math">\bar z_1,\cdots,\bar z_t</span>，设 <span class="tex-math">z_i</span> 为 <span class="tex-math">\bar z_i</span> 在 <span class="tex-math">F</span> 中的一个原像（关于自然同态：<span class="tex-math">F\to F\otimes_R k(m)</span>），证明 <span class="tex-math">F</span> 是自由 <span class="tex-math">R</span>-模，且 <span class="tex-math">z_1,\cdots,z_t</span> 是 <span class="tex-math">F</span> 的一组基.（提示：考虑由 <span class="tex-math">z_1,\cdots,z_t</span> 诱导的同态 <span class="tex-math">R^t\to F</span>）.</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 是有限生成<strong>投射</strong> <span class="tex-math">R</span>-模，证明：如果 <span class="tex-math">R</span> 是整环，那么对 <span class="tex-math">R</span> 的每个极大理想 <span class="tex-math">m</span>，<span class="tex-math">R_m</span>-自由模 <span class="tex-math">F_m</span> 的秩对所有的极大理想 <span class="tex-math">m</span> 都相等. 如果 <span class="tex-math">R</span> 不是整环，结论是否正确，如果不正确请举一个反例.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（30分）以下涉及的群表示均考虑复表示，可以用第 1 题的记号.</p>
<p>令 <span class="tex-math">p,q</span> 为素数，且满足 <span class="tex-math">p\mid(q-1)</span>. 令 <span class="tex-math">k=(q-1)/p</span>，<span class="tex-math">d</span> 为 <span class="tex-math">q</span> 的一个<strong>原根</strong>. 令群 <span class="tex-math">G=\langle a,b\mid a^p=b^q=1,\ a^{-1}ba=b^{d^k}\rangle</span>，也就是 <span class="tex-math">G</span> 为 <span class="tex-math">\mathbb{Z}/p\mathbb{Z}</span> 和 <span class="tex-math">\mathbb{Z}/q\mathbb{Z}</span> 的半直积.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明：<span class="tex-math">G</span> 的共轭类共有 <span class="tex-math">p+k</span> 个，代表元分别是 <span class="tex-math">1,b,b^d,\cdots,b^{d^{k-1}},a,\cdots,a^{p-1}</span>，并计算每个共轭类中元素个数.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>确定 <span class="tex-math">G</span> 的所有线性表示，并计算 <span class="tex-math">G</span> 的所有不可约非线性表示的个数和维数.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>令 <span class="tex-math">H:=\langle a\rangle</span>，<span class="tex-math">T:=\{H,bH,\cdots,b^{q-1}H\}</span> 为 <span class="tex-math">H</span> 在 <span class="tex-math">G</span> 中的 <span class="tex-math">q</span> 个左陪集. <span class="tex-math">G</span> 在 <span class="tex-math">T</span> 上的左乘作用诱导一个 <span class="tex-math">q</span> 维的置换表示. 计算该表示的特征标，并将其表示为 (ii) 中出现的不可约表示的直和.</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>令 <span class="tex-math">K:=\langle b\rangle</span>. 证明：<span class="tex-math">K</span> 的任一非平凡不可约表示 <span class="tex-math">(V,\rho)</span> 到 <span class="tex-math">G</span> 上的诱导表示 <span class="tex-math">\mathrm{Ind}_K^G V</span> 是不可约的.</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>计算 <span class="tex-math">G</span> 的任意不可约非线性表示的特征标（只需给出出在 <span class="tex-math">a,b</span> 的取值）（原文如此）.</p>
</dd>
</dl>
</dd>
</dl>
</div>
