---
title: "2023 年秋季学期拓扑学（H）期末试卷（A 卷）及参考解答"
---

# 2023 年秋季学期拓扑学（H）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2023-fall-final-h) / [答案](/math/topology/2023-fall-final-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2023-fall-final-h-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2023-fall-final-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2023-fall-final-h/2023-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2023-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每题 4 分）请判断下列陈述是否正确：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设 <span class="tex-math">U</span> 是 <span class="tex-math">p</span> 在 <span class="tex-math">X</span> 中的邻域，<span class="tex-math">U\subset V\subset X</span>，那么 <span class="tex-math">V</span> 一定是 <span class="tex-math">p</span> 在 <span class="tex-math">X</span> 中的邻域；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据 Tietze 延拓定理，度量空间 <span class="tex-math">X</span> 的稠密子集 <span class="tex-math">Y</span> 上定义的所有连续实值函数都可以被延拓成为 <span class="tex-math">X</span> 上的连续函数；</p>
<p><strong>【解答】</strong> 错（不是稠密是闭）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>紧空间的闭子集一定是紧子集；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>道路连通空间的商空间一定是连通的；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">SO(3)</span> 和 <span class="tex-math">\mathbb{RP}^3</span> 同胚；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^2\setminus\{0\}</span> 和 Mobius 带同伦；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>如果 <span class="tex-math">X</span> 和标准的 7 维球面同胚，那么 <span class="tex-math">X</span> 一定是单连通的；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>如果 <span class="tex-math">\gamma</span> 是从 <span class="tex-math">S^1</span> 到 <span class="tex-math">\mathbb{R}^2</span> 的连续映射，那么 <span class="tex-math">\mathbb{R}^2</span> 去掉 <span class="tex-math">\gamma</span> 的像一定不连通；</p>
<p><strong>【解答】</strong> 错，常值映射。</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>如果 <span class="tex-math">\pi: X\to Y</span> 是复叠映射(covering map)，那么 <span class="tex-math">\pi_*:\pi_1(X,p)\to\pi_1(Y,\pi(p))</span> 一定是单射；</p>
<p><strong>【解答】</strong> 对。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>环面(torus)和 Klein 瓶的连通和同胚于两个环面的连通和。</p>
<p><strong>【解答】</strong> 错。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">X</span> 是拓扑空间，<span class="tex-math">K_1</span> 和 <span class="tex-math">K_2</span> 为 <span class="tex-math">X</span> 的紧子集。证明 <span class="tex-math">K_1\cup K_2</span> 也是 <span class="tex-math">X</span> 的紧子集。</p>
<p><strong>【解答】</strong> （证明题判分标准：完整答案 100%，有微小的错误 80%，有重大步骤缺失 60%，没做出来但完成了部分重大步骤 40%，说了与题目相关的正确的定义 20%，完全无关或白卷 0%。）</p>
<p>假设 <span class="tex-math">U_i,\ i\in I</span> 是 <span class="tex-math">K_1\cup K_2</span> 的开覆盖。那么它们也是 <span class="tex-math">K_1</span> 和 <span class="tex-math">K_2</span> 的开覆盖，从而存在有限子覆盖 <span class="tex-math">J_1\subset I</span> 和 <span class="tex-math">J_2\subset I</span>。那么 <span class="tex-math">U_i,\ i\in J_1\cup J_2</span> 就是 <span class="tex-math">K_1\cup K_2</span> 的有限子覆盖。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">X</span> 是不紧致的 Hausdorff 空间。定义 <span class="tex-math">Y=X\cup\{\infty\}</span> 为 <span class="tex-math">X</span> 的单点紧化(compactification)。定义 <span class="tex-math">Y</span> 的子集 <span class="tex-math">O</span> 为开集当且仅当 <span class="tex-math">O</span> 为 <span class="tex-math">X</span> 中的开集，或者 <span class="tex-math">O=(X\setminus K)\cup\{\infty\}</span>，其中 <span class="tex-math">K</span> 为紧集。证明 <span class="tex-math">Y</span> 是拓扑空间。</p>
<p><strong>【解答】</strong> 首先 <span class="tex-math">\emptyset</span> 和 <span class="tex-math">Y</span> 都是开集。接下来证有限交为开集。将相交的开集写成两部分。第一部分为 <span class="tex-math">U=\cap_{i=1}^m U_i</span>，其中 <span class="tex-math">U_i</span> 为 <span class="tex-math">X</span> 中开集。此时 <span class="tex-math">U</span> 也是 <span class="tex-math">X</span> 中开集，从而是 <span class="tex-math">Y</span> 中开集；第二部分为 <span class="tex-math">V=\cap_{i=1}^n(X\setminus K_i)\cup\{\infty\}</span>，其中 <span class="tex-math">K_i</span> 为 <span class="tex-math">X</span> 中紧集。那么 <span class="tex-math">V=(X\setminus\cup_{i=1}^n K_i)\cup\{\infty\}</span>。由第一小问加归纳法知，<span class="tex-math">K=\cup_{i=1}^n K_i</span> 也为紧集。因此 <span class="tex-math">V</span> 也是 <span class="tex-math">Y</span> 中开集。如果相交的里面全是第一部分或者全是第二部分，那么由于 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 均为 <span class="tex-math">Y</span> 中开集，我们得到开集。如果两部分都有，那么 <span class="tex-math">U\cap V=U\cap(X\setminus K)</span>。由于 <span class="tex-math">K</span> 为紧集，在 Hausdorff 空间中为闭集，所以 <span class="tex-math">X\setminus K</span> 为开集，从而 <span class="tex-math">U\cap V</span> 也为 <span class="tex-math">Y</span> 中开集。</p>
<p>最后证明 <span class="tex-math">Y</span> 中开集的任意并也是开集。将取并的开集写成两部分。第一部分为 <span class="tex-math">U=\cup_{i\in I}U_i</span>，其中 <span class="tex-math">U_i</span> 为 <span class="tex-math">X</span> 中开集。此时 <span class="tex-math">U</span> 也是 <span class="tex-math">X</span> 中开集，从而是 <span class="tex-math">Y</span> 中开集；第二部分为 <span class="tex-math">V=\cup_{i\in J}((X\setminus K_i)\cup\{\infty\})=(X\setminus\cap_{i\in J}K_i)\cup\{\infty\}</span>。由于 Hausdorff 空间中的紧集为闭集，<span class="tex-math">K_i</span> 均为 <span class="tex-math">X</span> 中闭集，所以 <span class="tex-math">K=\cap_{i\in J}K_i</span> 也是 <span class="tex-math">X</span> 中闭集。从而它也是紧集的闭子集，所以也是紧集。从而 <span class="tex-math">V</span> 也是 <span class="tex-math">Y</span> 中开集。如果取并的里面全是第一部分或者全是第二部分，那么由于 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 均为 <span class="tex-math">Y</span> 中开集，我们得到开集。如果两部分都有，那么 <span class="tex-math">U\cup V=(X\setminus(K\cap(X\setminus U))\cup\{\infty\}</span>。由于 <span class="tex-math">X\setminus U</span> 为闭集，<span class="tex-math">K\cap(X\setminus U)</span> 为紧集的闭子集，也是紧集。从而 <span class="tex-math">U\cap V</span> 也为 <span class="tex-math">Y</span> 中开集。</p>
<p>（注：若未说 <span class="tex-math">U</span> 或 <span class="tex-math">V</span> 为 <span class="tex-math">Y</span> 中开集，视为本题有微小的错误，若只证两个开集的交，必须分三种情况讨论，缺任何一种情况均视为有重大步骤缺失）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>定义 <span class="tex-math">S^1</span> 为模长为 1 的复数的集合。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）写出 <span class="tex-math">T^2=S^1\times S^1</span> 的基本群、万有覆叠空间(universal cover)和从万有覆叠空间到 <span class="tex-math">T^2</span> 的覆叠映射。本小题无需证明。</p>
<p><strong>【解答】</strong> 基本群为 <span class="tex-math">\mathbb{Z}\oplus\mathbb{Z}</span>（2 分），万有覆叠空间为 <span class="tex-math">\mathbb{R}^2</span>（2 分），映射为 <span class="tex-math">\pi(x,y)=(e^{2\pi ix},e^{2\pi iy})</span>。（1 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）我们将 <span class="tex-math">T^2</span> 上的点 <span class="tex-math">(1,1)</span> 称为 <span class="tex-math">p</span>。假设 <span class="tex-math">f</span> 是从 <span class="tex-math">T^2</span> 到 <span class="tex-math">T^2</span> 的连续映射。如果 <span class="tex-math">f</span> 诱导的映射 <span class="tex-math">f_*:\pi_1(p,T^2)\to\pi_1(f(p),T^2)</span> 和常值映射(constant map)诱导的映射相同，证明 <span class="tex-math">f</span> 同伦于常值映射。</p>
<p><strong>【解答】</strong> 由映射提升引理，存在 <span class="tex-math">F:T^2\to\mathbb{R}^2</span> 使得 <span class="tex-math">f=\pi\circ F</span>。那么 <span class="tex-math">\pi(t\cdot F)</span> 给出了一个从 <span class="tex-math">T^2\times[0,1]</span> 到 <span class="tex-math">T^2</span> 的连续映射。当 <span class="tex-math">t=0</span> 时，该映射为常值映射，当 <span class="tex-math">t=1</span> 时，该映射为 <span class="tex-math">f</span>。</p>
<p>（注：若未答该小题，直接引用第四小题，算作第四小题一半的分数。提到映射提升引理但未完成视为由重大步骤缺失，将条件和结论均正确写为同伦条件但未做出来视为完成部分重大步骤，基本群，同伦的定义视为与本题相关的定义）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）<span class="tex-math">T^2</span> 是不是拓扑群？本小题只需回答是或不是，无需证明。</p>
<p><strong>【解答】</strong> 是（5 分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">f</span> 和 <span class="tex-math">g</span> 都是从 <span class="tex-math">T^2</span> 到 <span class="tex-math">T^2</span> 的连续映射，而且 <span class="tex-math">f(p)=g(p)</span>。如果 <span class="tex-math">f</span> 诱导的映射 <span class="tex-math">f_*:\pi_1(p,T^2)\to\pi_1(f(p),T^2)</span> 等于 <span class="tex-math">g</span> 诱导的映射 <span class="tex-math">g_*:\pi_1(p,T^2)\to\pi_1(g(p),T^2)</span>，证明 <span class="tex-math">f</span> 和 <span class="tex-math">g</span> 同伦。</p>
<p><strong>【解答】</strong> 假设 <span class="tex-math">n:T^2\to T^2</span> 为拓扑群中的逆映射，<span class="tex-math">m:T^2\times T^2\to T^2</span> 为拓扑群中的乘法映射。定义 <span class="tex-math">h:T^2\to T^2</span> 为 <span class="tex-math">h(x)=m(i(f(x)),g(x))</span>。那么 <span class="tex-math">h</span> 为连续映射。现在假设 <span class="tex-math">\gamma:[0,1]\to T^2</span> 为以 <span class="tex-math">x</span> 为起点和终点的圈，那么 <span class="tex-math">f\circ\gamma</span> 和 <span class="tex-math">g\circ\gamma</span> 定端同伦。假设 <span class="tex-math">F:[0,1]\times[0,1]</span> 为 <span class="tex-math">f\circ\gamma</span> 和 <span class="tex-math">g\circ\gamma</span> 之间的定端同伦映射。定义 <span class="tex-math">H:[0,1]\times[0,1]</span> 为 <span class="tex-math">H(x,t)=m(i(f(\gamma(x))),F(x,t))</span>。那么 <span class="tex-math">H</span> 是连续的，<span class="tex-math">H(x,0)</span> 为常值映射，<span class="tex-math">H(x,1)</span> 为 <span class="tex-math">h\circ\gamma</span>。而且 <span class="tex-math">H(0,t)=H(1,t)=e</span>。所以 <span class="tex-math">h\circ\gamma</span> 定端同伦到常值映射。根据 (2)，<span class="tex-math">h</span> 同伦到常值映射。假设 <span class="tex-math">G(x,t)</span> 为 <span class="tex-math">h</span> 和常值映射之间的同伦，那么 <span class="tex-math">m(f(x),G(x,t))</span> 给出了 <span class="tex-math">g</span> 和 <span class="tex-math">f</span> 之间的同伦。</p>
<p>（提到映射提升引理或用拓扑群转化为第二小问但未完成视为由重大步骤缺失，将条件和结论均正确写为同伦条件但未做出来视为完成部分重大步骤，拓扑群，基本群，同伦的定义视为与本题相关的定义）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（5 分）假设 <span class="tex-math">f</span> 是从 <span class="tex-math">T^2</span> 到 <span class="tex-math">T^2</span> 的连续映射，而且 <span class="tex-math">f(p)=p</span>。定义 <span class="tex-math">M_f</span> 为 <span class="tex-math">[0,1]\times T^2</span> 商掉额外的等价关系 <span class="tex-math">(0,x)\sim(1,f(x)),\ \forall x\in T^2</span>。证明存在从 <span class="tex-math">S^1</span> 到 <span class="tex-math">M_f</span> 的连续映射 <span class="tex-math">i</span> 和从 <span class="tex-math">M_f</span> 到 <span class="tex-math">S^1</span> 的连续映射 <span class="tex-math">j</span> 使得 <span class="tex-math">j\circ i</span> 等于恒等映射(identity map)。</p>
<p><strong>【解答】</strong> 定义 <span class="tex-math">\Pi</span> 为从 <span class="tex-math">[0,1]\times T^2</span> 到 <span class="tex-math">M_f</span> 的商映射。定义 <span class="tex-math">J:[0,1]\times T^2\to S^1</span> 为 <span class="tex-math">J(t,x)=e^{2\pi it}</span>。那么当 <span class="tex-math">(0,x)\sim(1,f(x))</span> 时，<span class="tex-math">J(0,x)=J(1,f(x))</span>。所以 <span class="tex-math">J</span> 可以自然分解成为 <span class="tex-math">J=j\circ\Pi</span>。由商映射性质知，<span class="tex-math">j</span> 为连续映射。而从 <span class="tex-math">[0,1]</span> 到 <span class="tex-math">T^2</span> 的映射可以定义为 <span class="tex-math">I(t)=\Pi(t,e)</span>。由于 <span class="tex-math">f(e)=e</span>，我们知道 <span class="tex-math">I(0)=I(1)</span>。所以 <span class="tex-math">I</span> 诱导了 <span class="tex-math">i:S^1\to M_f</span> 的连续映射 <span class="tex-math">i</span>。显然，<span class="tex-math">j\circ i</span> 为恒等映射。</p>
<p>（商映射视为与题目相关的定义）</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>（10 分）证明两个 <span class="tex-math">M_f</span> 的连通和不是单连通的。</p>
<p><strong>【解答】</strong> 首先证明 <span class="tex-math">M_f</span> 不是单连通的。如果是，那么 <span class="tex-math">j_*\circ i_*</span> 等于 0，但它也是恒等映射。矛盾。然后利用 Van Kampen 定理，<span class="tex-math">U</span> 和 <span class="tex-math">M_f</span> 同伦，<span class="tex-math">V</span> 也和 <span class="tex-math">M_f</span> 同伦。<span class="tex-math">U\cap V</span> 同胚于 <span class="tex-math">(-1,1)\times S^2</span>。它是单连通的。所以 Van Kampen 定理里面没有商掉任何东西，从而保持了非平凡的基本群。</p>
<p>（注：使用 Van-Kampen 定理，以及 <span class="tex-math">S^2</span> 单连通来证明只需证明 <span class="tex-math">M_f</span> 单连通视为有重大步骤缺失，仅提到只需证 <span class="tex-math">M_f</span> 单连通视为完成部分重大步骤，单连通、Van-Kampen 定理视为与题目相关的定义）</p>
</dd>
</dl>
</dd>
</dl>
</div>
