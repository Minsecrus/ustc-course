---
title: "2025 年秋季学期拓扑学（H）期末试卷（A 卷）及参考解答"
---

# 2025 年秋季学期拓扑学（H）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2025-fall-final-h) / [答案](/math/topology/2025-fall-final-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2025-fall-final-h-with-answers.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2025-fall-final-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2025-fall-final-h/2025-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2025-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（4 points each）Which of the following statements are correct? It is enough to answer “True” or “False”. You don’t need to prove it.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>An arbitrary union of neighborhoods of <span class="tex-math">x</span> is also a neighborhood of <span class="tex-math">x</span>.</p>
<p><strong>【解答】</strong> True</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>If <span class="tex-math">Y \subset X</span>, then <span class="tex-math">A \subset Y</span> being closed in the subspace topology on <span class="tex-math">Y</span> implies that <span class="tex-math">A</span> is closed in the topology on <span class="tex-math">X</span>.</p>
<p><strong>【解答】</strong> False</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>The continuous image of an open set is open.</p>
<p><strong>【解答】</strong> False</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Any bounded closed subset of a metric space is compact.</p>
<p><strong>【解答】</strong> False</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>Let <span class="tex-math">G</span> be a connected topological group acting on <span class="tex-math">X</span>. Then <span class="tex-math">X</span> is connected if and only if <span class="tex-math">X/G</span> is connected.</p>
<p><strong>【解答】</strong> True</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>The lens space is simply connected.</p>
<p><strong>【解答】</strong> False</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>If <span class="tex-math">A \subset \mathbb{R}^2</span> is homeomorphic to an interval, then <span class="tex-math">\mathbb{R}^2 \setminus A</span> is connected.</p>
<p><strong>【解答】</strong> True</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>There is no continuous surjective map from the disc to its boundary.</p>
<p><strong>【解答】</strong> False</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>The connected sum of <span class="tex-math">T^2</span> with <span class="tex-math">\mathbb{RP}^2</span> is homeomorphic to the connected sum of three copies of <span class="tex-math">\mathbb{RP}^2</span>.</p>
<p><strong>【解答】</strong> True</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>The Möbius band is triangulable.</p>
<p><strong>【解答】</strong> True</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(20 points) Let <span class="tex-math">X = \{(x_1, \dots, x_n) \mid x_i \ge 0, \sum_{i=1}^n x_i = 1\}</span> be a simplex. Prove that any complex-valued continuous function defined on the boundary of <span class="tex-math">X</span> can be extended continuously to <span class="tex-math">X</span>.</p>
<p><strong>【解答】</strong> (Method 1) By Tietze extension theorem, any real-valued function on a closed subset and be extended to a metric space. Now the boundary <span class="tex-math">\partial X = \{(x_1, \dots, x_n) \mid x_i \ge 0, \sum_{i=1}^n x_i = 1, \exists i, \text{ s.t. } x_i = 0\}</span> is a closed subset of the metric space <span class="tex-math">X</span>. If <span class="tex-math">f = u + iv</span> is the continous complex-valued function on <span class="tex-math">\partial X</span>, then both <span class="tex-math">u</span> and <span class="tex-math">v</span> are continous. Let <span class="tex-math">\bar{u}, \bar{v}</span> be the extension, then <span class="tex-math">\bar{f} = \bar{u} + i\bar{v}</span> is the extension to <span class="tex-math">X</span>.</p>
<p>(Method 2) Choose a point <span class="tex-math">x_0 \in X</span>. Then we define <span class="tex-math">f : X \setminus \{x_0\} \to \partial X</span> be the intersection of the ray from <span class="tex-math">x_0</span> to <span class="tex-math">x</span> with <span class="tex-math">\partial X</span>. Let <span class="tex-math">g : \partial X \to \mathbb{C}</span> be the function. Then <span class="tex-math">h(x) = \frac{|x - x_0|}{|f(x) - x_0|} g(f(x))</span> is continous outside <span class="tex-math">x_0</span>. When <span class="tex-math">x_i \to x_0</span>, then <span class="tex-math">\frac{|x_i - x_0|}{|f(x_i) - x_0|} \to 0</span>, and <span class="tex-math">|g(f(x))|</span> is bounded because <span class="tex-math">\partial X</span> is compact. So <span class="tex-math">h(x_i)</span> converges to <span class="tex-math">x_0</span>.</p>
<p>(Method 3) Let <span class="tex-math">\partial_i X = \{(x_1, \dots, x_n) \mid x_k \ge 0, \sum_{k=1}^n x_k = 1, x_i = 0\}</span>. Let <span class="tex-math">d_i(x)</span> be the distance to <span class="tex-math">\partial_i X</span>, and <span class="tex-math">f_i(x)</span> be the point on <span class="tex-math">\partial_i X</span> which is closest to <span class="tex-math">x</span>. Let <span class="tex-math">g : \partial X \to \mathbb{C}</span> be the function. Then <span class="tex-math">h(x) = \dfrac{\sum_{i=1}^n g(f_i(x))/d_i(x)}{\sum_{i=1}^n 1/d_i(x)}</span> is continuous on <span class="tex-math">X</span>.</p>
<p>(-5 points for minor issues such as missing the part from real to complex, or a wrong explanation of the continuity of <span class="tex-math">h</span>, -10 points for major issues such as a wrong usage of Tietze extension theorem)</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>(5 points) Prove that for any three distinct points <span class="tex-math">p_1, p_2, p_3</span> on the standard sphere <span class="tex-math">S^2</span>, the space <span class="tex-math">S^2 \setminus \{p_1, p_2, p_3\}</span> is homeomorphic to <span class="tex-math">\mathbb{R}^2 \setminus \{(0, 1), (0, -1)\}</span>.</p>
<p><strong>【解答】</strong> By the stereographic projection, <span class="tex-math">S^2 \setminus \{p_1, p_2, p_3\}</span> is homeomorphic to <span class="tex-math">\mathbb{R}^2 \setminus \{p_4, p_5\}</span>. Then the linear map provides a homeomorphism between <span class="tex-math">\mathbb{R}^2 \setminus \{p_4, p_5\}</span> and <span class="tex-math">\mathbb{R}^2 \setminus \{(0, 1), (0, -1)\}</span>. (-1 point if neither “stereographic projection” nor “linear” appear)</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>(5 points) For three distinct points <span class="tex-math">p_1, p_2, p_3</span> on the standard torus <span class="tex-math">T^2</span>, is the space <span class="tex-math">T^2 \setminus \{p_1, p_2, p_3\}</span> homeomorphic to <span class="tex-math">\mathbb{R}^2 \setminus \{(0, 1), (0, -1)\}</span>? A yes or no answer is sufficient; no proof or explanation is required.</p>
<p><strong>【解答】</strong> No.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>(5 points) Define <span class="tex-math">U = (\mathbb{R}\times (-1, \infty)) \setminus \{(0, 1)\}</span>, and <span class="tex-math">V = (\mathbb{R}\times (-\infty, 1)) \setminus \{(0, -1)\}</span>. Prove that there exists a topological group <span class="tex-math">X</span> such that <span class="tex-math">U</span> is homotopy equivalent to <span class="tex-math">X</span>.</p>
<p><strong>【解答】</strong> (Method 1) <span class="tex-math">\mathbb{R}\times (-1, \infty)</span> is homeomorphic to <span class="tex-math">\mathbb{C}</span> using the map <span class="tex-math">(x, y) \to x + (\log(y + 1))i</span>. So <span class="tex-math">U</span> is homeomorphic to <span class="tex-math">\mathbb{C}^*</span>. It is easy to see that the product on <span class="tex-math">\mathbb{C}^*</span> makes it a topological group.</p>
<p>(Method 2.1) Choose <span class="tex-math">S^1</span> be the circle with center <span class="tex-math">(0, 1)</span> and radius <span class="tex-math">1</span>. For any point <span class="tex-math">x \in U</span>, the line segment between <span class="tex-math">x</span> to <span class="tex-math">(0, 1)</span> intersects <span class="tex-math">S^1</span> at a unique point <span class="tex-math">f(x)</span>. Then <span class="tex-math">f : U \to S^1</span> and the inclusion map <span class="tex-math">i : S^1 \to U</span> satisfies <span class="tex-math">f \circ i = Id</span>, and <span class="tex-math">F(x, t) = tx + (1 - t)f(x)</span> provides a homotopy between the identity map and the map <span class="tex-math">i \circ f</span>. It is easy to see that the product on <span class="tex-math">S^1 \subset \mathbb{C}^*</span> makes it a topological group.</p>
<p>(Method 2.2) Choose <span class="tex-math">S^1</span> be the circle with center <span class="tex-math">(0, 1)</span> and radius <span class="tex-math">1</span>. For any point <span class="tex-math">x \in U</span>, the line segment between <span class="tex-math">x</span> to <span class="tex-math">(0, 1)</span> intersects <span class="tex-math">S^1</span> at a unique point <span class="tex-math">f(x)</span>. Define <span class="tex-math">F(x, t) = tx + (1 - t)f(x)</span>, then <span class="tex-math">F(x, 0) \in S^1</span>, <span class="tex-math">F(x, 1) = x</span>, and <span class="tex-math">F(x, t) = x</span> for all <span class="tex-math">x \in A</span>. So <span class="tex-math">F</span> is a deformation retraction from <span class="tex-math">U</span> to <span class="tex-math">S^1</span>. It is easy to see that the product on <span class="tex-math">S^1 \subset \mathbb{C}^*</span> makes it a topological group. (-1 point for minor issues such as missing “<span class="tex-math">F(x, t) = x</span> for all <span class="tex-math">x \in A</span>”, -2 points for answers like “It is obvious that <span class="tex-math">U</span> is homotopic to <span class="tex-math">\mathbb{R}^2 \setminus \{0\}</span>, and the latter deformatin retracts to <span class="tex-math">S^1</span> without explanations”.)</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>(5 points) Specify all covering spaces of <span class="tex-math">X</span> and their covering maps, where <span class="tex-math">X</span> is the topological group from part (3). You don’t need to prove it.</p>
<p><strong>【解答】</strong> (Method 1) The universal cover <span class="tex-math">\exp : \mathbb{C}\to \mathbb{C}^*</span>, (3 points) and other covers <span class="tex-math">f_n : \mathbb{C}^* \to \mathbb{C}^*</span> defined by <span class="tex-math">f_n(z) = z^n</span> for all <span class="tex-math">n</span>. (2 points)</p>
<p>(Method 2) The universal cover <span class="tex-math">f : \mathbb{R}\to S^1</span> defined by <span class="tex-math">f(x) = e^{ix}</span>, (3 points) and other covers <span class="tex-math">f_n : S^1 \to S^1</span> defined by <span class="tex-math">f_n(z) = z^n</span> for all <span class="tex-math">n</span>. (2 points)</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>(10 points) Compute the fundamental group of <span class="tex-math">S^2 \setminus \{p_1, p_2, p_3\}</span>.</p>
<p><strong>【解答】</strong> (Method 1) By (3), <span class="tex-math">U</span>, and <span class="tex-math">V</span> are homotopic to <span class="tex-math">S^1</span>. So their fundamental group are all isomorphic to <span class="tex-math">\mathbb{Z}</span>. Since <span class="tex-math">U \cap V</span> is simply-connected, by van-Kampen’s theorem, <span class="tex-math">\pi_1(U \cup V, p) = \mathbb{Z}* \mathbb{Z}</span>.</p>
<p>(Method 2) There is a homotopic map between <span class="tex-math">S^2 \setminus \{p_1, p_2, p_3\}</span> and the one-point union of <span class="tex-math">S^1</span> with <span class="tex-math">S^1</span>. So the fundamental group is <span class="tex-math">\mathbb{Z}* \mathbb{Z}</span>.</p>
<p>(-2 points for minor issues such as writing the free product as a product.)</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>(10 points) There are two ways from China to Europe. The silk road economic belt is a land route by train, and the 21-st century maritime silk road is a sea route. There are currently three military conflict zones. Show that even if the starting point is allowed to vary within China and the destination within Europe, the land route and the sea route remain non-homotopic. Mathematically, let <span class="tex-math">A</span> and <span class="tex-math">B</span> be disjoint discs in <span class="tex-math">S^2 \setminus \{p_1, p_2, p_3\}</span>. Let <span class="tex-math">\gamma_1</span>, <span class="tex-math">\gamma_2</span> be two paths from <span class="tex-math">p \in A</span> to <span class="tex-math">q \in B</span> such that <span class="tex-math">\gamma_1 \cdot \gamma_2^{-1}</span> is non-trivial in the fundamental group. Prove that there is no continuous function <span class="tex-math">F : [0, 1] \times [0, 1] \to S^2 \setminus \{p_1, p_2, p_3\}</span> such that <span class="tex-math">F(0, t) \in A</span>, <span class="tex-math">F(1, t) \in B</span>, <span class="tex-math">F(s, 0) = \gamma_1(s)</span>, and <span class="tex-math">F(s, 1) = \gamma_2(s)</span>.</p>
<p><strong>【解答】</strong> (Method 1) By our assumption, there exist homeomorphisms <span class="tex-math">\varphi_A : A \to D</span>, <span class="tex-math">\varphi_B : B \to D</span>, where <span class="tex-math">D</span> is the standard disc. Define <span class="tex-math">G(s, t) = \varphi_A^{-1}((1 - 3s)\varphi_A(p) + 3s\varphi_A(F(0, t)))</span>, <span class="tex-math">s \in [0, 1/3]</span>, <span class="tex-math">G(s, t) = F(3s - 1, t)</span>, <span class="tex-math">s \in [1/3, 2/3]</span>, <span class="tex-math">G(s, t) = \varphi_B^{-1}((3s - 2)\varphi_B(q) + (3 - 3s)\varphi_B(F(1, t)))</span>, <span class="tex-math">s \in [2/3, 1]</span>, then <span class="tex-math">G</span> is continous, and it provides a homotopy between <span class="tex-math">e_p.\gamma_1.e_q</span> with <span class="tex-math">e_p.\gamma_2.e_q</span> rel <span class="tex-math">\{0, 1\}</span>. We than multiply them with <span class="tex-math">\gamma_2^{-1}</span> to get a contradiction.</p>
<p>(Method 2) There exists a continous map <span class="tex-math">f, g : S^2 \setminus \{p_1, p_2, p_3\} \to S^2 \setminus \{p_1, p_2, p_3\}</span>, such that <span class="tex-math">f</span> maps <span class="tex-math">A</span> to a point, and <span class="tex-math">B</span> to another point, and both <span class="tex-math">f \circ g</span> and <span class="tex-math">g \circ f</span> are homotopic to the identity map. Then <span class="tex-math">f \circ F</span> implies that <span class="tex-math">f_*(\gamma_1 \cdot \gamma_2^{-1})</span> is trivial in the fundamental group. This is a contradiction because <span class="tex-math">f_*</span> is an isomorphism.</p>
<p>(No points with wrong method, such as a method which also works for <span class="tex-math">A = B = S^2 \setminus \{p_1, p_2, p_3\}</span>, -5 points for major mistakes, -2 for minor mistakes.)</p>
</dd>
</dl>
</dd>
</dl>
</div>
