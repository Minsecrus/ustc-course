---
title: "2025 年新生入学考试（数学）试卷及参考解答"
---

# 2025 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2025-entrance) / [答案](/entrance/math-entrance/2025-entrance-answers) / **试题+答案** · [下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2025-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2025-entrance/2025-entrance.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p><span class="exam-note">（注：非官方解答）</span></p>
</div>
</div>

## 一、填空题（每题 5 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>函数 <span class="tex-math">f(x) = x^a \mathrm{e}^{-bx}</span>，<span class="tex-math">0 &lt; x &lt; 1</span> 图像如下，<span class="tex-math">a, b \in \{1, 2, \cdots, 9\}</span>，则 <span class="tex-math">a = \underline{\hspace{2cm}}</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/entrance/math-entrance/2025-entrance-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">2</span></p>
<p>解：求导得 <span class="tex-math">f'(x) = x^{a-1}\mathrm{e}^{-bx}(a - bx)</span>。故有唯一临界点 <span class="tex-math">x_0 = \frac{a}{b}</span>。代入函数得到极值为 <span class="tex-math">f(x_0) = \left(\frac{a}{b\mathrm{e}}\right)^a</span>。图像表明临界点 <span class="tex-math">x_0</span> 应该在 <span class="tex-math">0.3</span> 附近（可能略小一点），所以 <span class="tex-math">3a &lt; b</span>，<span class="tex-math">a</span> 至多只可能是 <span class="tex-math">1</span> 和 <span class="tex-math">2</span>。又因为 <span class="tex-math">\mathrm{e}\approx 2.71828\ldots</span>，所以 <span class="tex-math">a/b\mathrm{e}</span> 大约为 <span class="tex-math">0.1</span> 出头一点点，结合函数的极值约为 <span class="tex-math">0.011</span> 知，<span class="tex-math">a = 2, b = 7</span> 符合题意。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">x_1 = \sqrt{2}</span>，<span class="tex-math">x_2 = \pi^{1/\mathrm{e}}</span>，<span class="tex-math">x_3 = \mathrm{e}^{1/\pi}</span>，<span class="tex-math">x_4 = \mathrm{e}^{1/\mathrm{e}}</span>，则 <span class="tex-math">x_1, x_2, x_3, x_4</span> 从小到大排序为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">x_3 &lt; x_1 &lt; x_4 &lt; x_2</span></p>
<p>解：由于 <span class="tex-math">\pi &gt; 3 &gt; \mathrm{e}</span>，所以 <span class="tex-math">x_3 &lt; x_4 &lt; x_2</span> 是恒成立，所以只要看 <span class="tex-math">x_1 = \sqrt{2}</span> 在什么位置。先证明 <span class="tex-math">\sqrt{2} &gt; \mathrm{e}^{1/\pi}</span>。取对数后只要证明 <span class="tex-math">\frac{1}{2}\ln 2 &gt; 1/\pi</span>，左边大约是 <span class="tex-math">0.3465</span>，右边 <span class="tex-math">1/\pi &lt; 1/3 = 0.333\ldots</span>。然后再证明 <span class="tex-math">\sqrt{2} &lt; \mathrm{e}^{1/\mathrm{e}}</span>，取对数后只要证明 <span class="tex-math">\frac{1}{2}\ln 2 &lt; \frac{1}{\mathrm{e}}\ln \mathrm{e}</span>，而这可以通过考察 <span class="tex-math">f(x) = \frac{\ln x}{x}</span> 极值点看出来，可以证明 <span class="tex-math">x = \mathrm{e}</span> 是 <span class="tex-math">f(x)</span> 的唯一极大值点。所以这就证明了 <span class="tex-math">x_3 &lt; x_1 &lt; x_4 &lt; x_2</span>。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>若方程 <span class="tex-math">2\sin x = x + c</span> 在区间 <span class="tex-math">(0, 2\pi)</span> 内有唯一解，则实数 <span class="tex-math">c</span> 的取值范围为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-2\pi \le c \le 0</span> 或 <span class="tex-math">c = \sqrt{3} - \frac{\pi}{3}</span> 或 <span class="tex-math">c = -\sqrt{3} - \frac{5\pi}{3}</span></p>
<p>解：在开区间 <span class="tex-math">(0, 2\pi)</span> 作 <span class="tex-math">y = 2\sin x</span> 的图像。要使得直线 <span class="tex-math">y = x + c</span> 与 <span class="tex-math">y = 2\sin x</span> 的图像在 <span class="tex-math">(0, 2\pi)</span> 内有且仅有一个交点，则只有两种情况：(1) 该直线是正弦函数图像的切线；(2) 该直线只“穿越”一次正弦函数图像。对情况 (1)，就要求正弦函数导数为 <span class="tex-math">1</span>，解得 <span class="tex-math">x = \pi/3,\, 5\pi/3</span>，对应 <span class="tex-math">y = \sqrt{3},\, -\sqrt{3}</span>，于是 <span class="tex-math">c = y - x</span> 就对应答案里面两个离散取值。对情况 (2)，临界情况就是直线恰好穿过原点或者 <span class="tex-math">x = 2\pi,\, y = 0</span> 这一点，所以得到 <span class="tex-math">-2\pi \le c \le 0</span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>设复数 <span class="tex-math">z</span> 满足 <span class="tex-math">|z| = |z + 1 - \mathrm{i}|</span>，则 <span class="tex-math">z^2 = x + y\mathrm{i}</span> 的轨迹方程为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">y = \frac{x^2 - 1}{2}</span></p>
<p>解：由题意得 <span class="tex-math">z</span> 的轨迹为原点和复平面上 <span class="tex-math">(-1, 1)</span> 这一点连线的中垂线，这就得到 <span class="tex-math">z</span> 的参数方程为 <span class="tex-math">z = \left(-\frac{1}{2} + t\right) + \left(\frac{1}{2} + t\right)\mathrm{i}</span>，平方后可得 <span class="tex-math">z^2 = -2t + 2\left(t^2 - \frac{1}{4}\right)\mathrm{i}</span>，所以 <span class="tex-math">y = \frac{x^2}{2} - \frac{1}{2}</span>。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>平面直角坐标系中，椭圆 <span class="tex-math">x^2 + 2xy + 3y^2 = 4</span> 长轴的方程为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">y = (1 - \sqrt{2})x</span></p>
<p>解：从方程得知，椭圆长轴的两个端点关于原点对称，而椭圆方程可以写作 <span class="tex-math">(x + y)^2 + 2y^2 = 4</span>，所以利用参数方程不妨设长轴两端点为 <span class="tex-math">(2\cos\theta - \sqrt{2}\sin\theta,\, \sqrt{2}\sin\theta)</span> 和 <span class="tex-math">(-2\cos\theta + \sqrt{2}\sin\theta,\, -\sqrt{2}\sin\theta)</span>。他们之间距离的平方为 <span class="tex-math">d^2 = 4 - 2\sqrt{2}\sin 2\theta</span>。<span class="exam-errata">（勘误：此处实为半长轴平方 <span class="tex-math">(d/2)^2 = x^2 + y^2 = 4 - 2\sqrt{2}\sin 2\theta</span>，端点间距离平方为 <span class="tex-math">16 - 8\sqrt{2}\sin 2\theta</span>，不影响最大值点）</span>欲使距离达到最大，我们需要让 <span class="tex-math">\sin 2\theta = -1</span>，即 <span class="tex-math">\theta = -\frac{\pi}{4}</span>。这样的话得到长轴两端点为 <span class="tex-math">(\pm(\sqrt{2} + 1),\, \mp 1)</span>，于是长轴所在直线的方程为 <span class="tex-math">y = (1 - \sqrt{2})x</span>。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 是正整数，化简 <span class="tex-math">\sum_{k=1}^{n} k^5 = \underline{\hspace{2cm}}</span>。（可进一步因式分解）</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{1}{12}(2n^6 + 6n^5 + 5n^4 - n^2)</span></p>
<p>解：设和式为 <span class="tex-math">S_n = c_0 + c_1 n + \cdots + c_6 n^6</span>。于是我们有 <span class="tex-math tex-display">n^5 = S_n - S_{n-1} = \sum_{k=1}^{6} c_k \bigl(n^k - (n - 1)^k\bigr), \qquad c_0 = 0.</span> 依次比较 <span class="tex-math">n^5, n^4, \cdots, n</span> 的系数得到 <span class="tex-math">c_6 = \frac{1}{6}</span>，<span class="tex-math">c_5 = \frac{1}{2}</span>，<span class="tex-math">c_4 = \frac{5}{12}</span>，<span class="tex-math">c_3 = 0</span>，<span class="tex-math">c_2 = -\frac{1}{2}</span>，<span class="exam-errata">（勘误：应为 <span class="tex-math">c_2 = -\frac{1}{12}</span>）</span><span class="tex-math">c_1 = 0</span>。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>设无顶盖的长方体盒子（共 <span class="tex-math">5</span> 个面）的表面积是 <span class="tex-math">1</span>，则其容积最大值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac{\sqrt{3}}{18}</span></p>
<p>解：设长方体的长、宽、高为 <span class="tex-math">a, b, h &gt; 0</span>，由题意得 <span class="tex-math">ab + 2bh + 2ha = 1</span>。取 <span class="tex-math">c = 2h</span>，得到 <span class="tex-math">ab + bc + ca = 1</span>。由均值不等式得 <span class="tex-math tex-display">1 = ab + bc + ca \ge 3(a^2 b^2 c^2)^{\frac{1}{3}} \Rightarrow abc \le \frac{1}{3\sqrt{3}} \Rightarrow V = \frac{1}{2}abc \le \frac{1}{6\sqrt{3}}.</span></p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>数列 <span class="tex-math">F_1 = F_2 = 1</span>，<span class="tex-math">F_n = F_{n-1} + F_{n-2}</span>（<span class="tex-math">n \ge 3</span>）。前 <span class="tex-math">2025</span> 项中有 <span class="blank"></span> 项被 <span class="tex-math">9</span> 整除。</p>
<p><strong>【解答】</strong> <span class="tex-math">168</span></p>
<p>解：列举法可得 Fibonacci 数列模 <span class="tex-math">9</span> 的余数构成周期为 <span class="tex-math">24</span> 的数列，且第 <span class="tex-math">12, 24</span> 项模 <span class="tex-math">9</span> 余 <span class="tex-math">0</span>，具体为：<span class="tex-math">1, 1, 2, 3, 5, 8, 4, 3, 7, 1, 8, 0, 8, 8, 7, 6, 4, 1, 5, 6, 2, 8, 1, 0</span>。</p>
</dd>
</dl>
</div>

## 二、解答题（每题 15 分，共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>9、</span></dt>
<dd>
<p>给定 <span class="tex-math">\triangle ABC</span>，设三边长为 <span class="tex-math">a, b, c</span>。动点 <span class="tex-math">D, E, F</span> 分别在线段 <span class="tex-math">BC, CA, AB</span> 上，求 <span class="tex-math">p := |DE| + |EF| + |FD|</span> 的最小值（用 <span class="tex-math">a, b, c</span> 表示）。</p>
<p><strong>【解答】</strong> 证明：本题证明：锐角三角形的内接三角形周长最小值在垂足三角形的情况达到，直角、钝角三角形对应的 <span class="tex-math">p</span> 无法达到其下确界。</p>
<p>锐角三角形的情况。作 <span class="tex-math">D</span> 关于 <span class="tex-math">AB, AC</span> 的轴对称点 <span class="tex-math">D_1, D_2</span>，进而 <span class="tex-math">|AD_1| = |AD_2|</span>，<span class="tex-math">|D_1 F| = |DF|</span>，<span class="tex-math">|D_2 E| = |DE|</span>。可见折线 <span class="tex-math">D_1 F E D_2</span> 的长度是题设中的 <span class="tex-math">p</span>，而三角形 <span class="tex-math">ABC</span> 是固定的，一旦 <span class="tex-math">D</span> 给定，那么线段 <span class="tex-math">D_1 D_2</span> 的长度就唯一确定。这说明 <span class="tex-math">p</span> 达到最小时，折线 <span class="tex-math">D_1 F E D_2</span> 应当就是线段 <span class="tex-math">D_1 D_2</span>。</p>
<p>由于 <span class="tex-math">|AD| = |AD_1| = |AD_2|</span> 和 <span class="tex-math">\angle D_1 A D_2 = 2\angle A</span>，据余弦定理，<span class="tex-math">|D_1 D_2|^2 = 2|AD|^2(1 - \cos 2A)</span>。由于 <span class="tex-math">\angle A</span> 是给定的，所以要让上式最小，就只能让 <span class="tex-math">|AD|</span> 最小，这样的话就要求 <span class="tex-math">AD \perp BC</span>，进而可算得 <span class="tex-math">BE \perp AC</span>，<span class="tex-math">CF \perp AB</span>（这里 <span class="tex-math">E, F</span> 是 <span class="tex-math">D_1 D_2</span> 与 <span class="tex-math">CA, AB</span> 的交点，可以利用角平分线性质证明垂直关系）。</p>
<p>接下来计算这个最小值的表达式。直接计算可得 <span class="tex-math">|CE| = a\cos C</span>，而 <span class="tex-math">\angle ECF = 90^\circ - A</span>，<span class="tex-math">\angle EFC = 90^\circ - C</span>。据正弦定理可以算得 <span class="tex-math">|EF| = a\cos A</span>，进而同理得到 <span class="tex-math">p = a\cos A + b\cos B + c\cos C</span>，代入余弦定理 <span class="tex-math tex-display">p = \frac{(a^2 + b^2 + c^2)^2 - 2(a^4 + b^4 + c^4)}{2abc} = \frac{8s(s - a)(s - b)(s - c)}{abc}, \qquad s = \frac{a + b + c}{2}.</span></p>
<p>非锐角三角形的情况，可证明 <span class="tex-math">p</span> 的下确界为最长边的高的 <span class="tex-math">2</span> 倍，但不存在内接三角形达到这个值。</p>
<p>不妨设 <span class="tex-math">A</span> 为钝角，仍按上述方法作对称点 <span class="tex-math">D_1, D_2</span>。设 <span class="tex-math">E, F</span> 分别为线段 <span class="tex-math">CA, AB</span> 上的任意动点，<span class="tex-math">EF</span> 交 <span class="tex-math">AD</span> 于 <span class="tex-math">M</span>。则有 <span class="tex-math">|D_2 E| + |EM| \ge |D_2 M|</span>，<span class="tex-math">|D_1 F| + |FM| \ge |D_1 M|</span>。两个不等式相加，并利用 <span class="tex-math">|EM| + |FM| = |EF|</span> 得到 <span class="tex-math">|D_2 E| + |EF| + |FD_1| \ge |D_1 M| + |D_2 M|</span>。而 <span class="tex-math">|D_1 M| + |D_2 M| &gt; |D_1 A| + |D_2 A| = 2|AD|</span>，等号成立只能是 <span class="tex-math">M = A</span> 的时候，此时 <span class="tex-math">E, F</span> 也移动到 <span class="tex-math">A</span> 处，不构成三角形。</p>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>过空间四面体 <span class="tex-math">ABCD</span> 顶点分别作垂线 <span class="tex-math">\ell_A \perp</span> 平面 <span class="tex-math">BCD</span>，<span class="tex-math">\ell_B \perp</span> 平面 <span class="tex-math">ACD</span>，<span class="tex-math">\ell_C \perp</span> 平面 <span class="tex-math">ABD</span>，<span class="tex-math">\ell_D \perp</span> 平面 <span class="tex-math">ABC</span>。证明：若 <span class="tex-math">AB \perp CD</span>，<span class="tex-math">AC \perp BD</span>，则直线 <span class="tex-math">\ell_A, \ell_B, \ell_C, \ell_D</span> 交于一点。</p>
<p><strong>【解答】</strong> 证明：第一步：证明 <span class="tex-math">AD \perp BC</span>。设 <span class="tex-math">A</span> 在平面 <span class="tex-math">BCD</span> 上的射影为 <span class="tex-math">H_1</span>。由于 <span class="tex-math">AB \perp CD</span>，据三垂线定理的逆定理知道 <span class="tex-math">BH_1 \perp CD</span>，设垂足为 <span class="tex-math">B_1</span>。由于 <span class="tex-math">AC \perp BD</span>，再由三垂线定理的逆定理得知 <span class="tex-math">CH_1 \perp BD</span>，这说明 <span class="tex-math">H_1</span> 是三角形 <span class="tex-math">BCD</span> 的垂心，进而 <span class="tex-math">DH_1 \perp BC</span>，据三垂线定理得知 <span class="tex-math">AD \perp BC</span>。</p>
<p>第二步：找出所求的交点 <span class="tex-math">H</span>，先证明 <span class="tex-math">BH</span> 所在直线就是 <span class="tex-math">\ell_B</span>。在三角形 <span class="tex-math">ABB_1</span> 内，过 <span class="tex-math">B</span> 作 <span class="tex-math">AB_1</span> 的垂线，垂足记作 <span class="tex-math">H_2</span>，并记 <span class="tex-math">BH_2</span> 交 <span class="tex-math">AH_1</span> 于点 <span class="tex-math">H</span>。现有 <span class="tex-math">BH \perp AB_1</span>。另一方面，因为 <span class="tex-math">H</span> 在平面 <span class="tex-math">BCD</span> 内的射影为 <span class="tex-math">H_1</span>，<span class="tex-math">BH_1 \perp CD</span>，所以据三垂线定理的逆定理得知 <span class="tex-math">BH \perp CD</span>。因为 <span class="tex-math">AB_1, CD</span> 不平行，所以 <span class="tex-math">BH \perp</span> 平面 <span class="tex-math">ACD</span>，这说明 <span class="tex-math">BH</span> 所在直线就是 <span class="tex-math">\ell_B</span>。</p>
<p>第三步：证明 <span class="tex-math">CH</span> 所在直线就是 <span class="tex-math">\ell_C</span>。同样由三垂线定理的逆定理知道 <span class="tex-math">CH \perp BD</span>。接下来只要证明 <span class="tex-math">CH \perp AD</span> 即可。为此，我们计算内积 <span class="tex-math">\overrightarrow{CH} \cdot \overrightarrow{AD} = \overrightarrow{CB} \cdot \overrightarrow{AD} + \overrightarrow{BH} \cdot \overrightarrow{AD}</span>。由于 <span class="tex-math">AD \perp BC</span>，所以 <span class="tex-math">\overrightarrow{CB} \cdot \overrightarrow{AD} = 0</span>；又因为 <span class="tex-math">BH \perp</span> 平面 <span class="tex-math">ACD</span>，所以 <span class="tex-math">\overrightarrow{BH} \cdot \overrightarrow{AD} = 0</span>，这就证明了 <span class="tex-math">CH \perp AD</span>，进而 <span class="tex-math">CH \perp</span> 平面 <span class="tex-math">ABD</span>。</p>
<p>同理，可以证明 <span class="tex-math">DH \perp</span> 平面 <span class="tex-math">ABC</span>。这就说明 <span class="tex-math">\ell_A, \ell_B, \ell_C, \ell_D</span> 四线共点于 <span class="tex-math">H</span>。</p>
</dd>
<dt><span>11、</span></dt>
<dd>
<p>设 <span class="tex-math">A = \sum_{i=1}^{2025} a_i</span>，<span class="tex-math">B = \sum_{i=1}^{2025} b_i</span>（<span class="tex-math">a_i, b_i \in \mathbb{R}</span>）。证明：<span class="tex-math">\sum_{i=1}^{2025} \sqrt{a_i^2 + b_i^2} \ge \sqrt{A^2 + B^2}</span>。并给出等号成立的充要条件。</p>
<p><strong>【解答】</strong> 证明：设向量 <span class="tex-math">\vec{v}_i = (a_i, b_i)</span>，则不等式变为 <span class="tex-math">|\vec{v}_1| + \cdots + |\vec{v}_{2025}| \ge |\vec{v}_1 + \cdots + \vec{v}_{2025}|</span>。两边平方，则只要证明 <span class="tex-math tex-display">\sum_{i=1}^{2025} |\vec{v}_i|^2 + 2 \sum_{1 \le i &lt; j \le 2025} |\vec{v}_i||\vec{v}_j| \ge \left|\sum_{i=1}^{2025} \vec{v}_i\right|^2 = \sum_{i=1}^{2025} |\vec{v}_i|^2 + 2 \sum_{1 \le i &lt; j \le 2025} \vec{v}_i \cdot \vec{v}_j.</span> 而由 <span class="tex-math">|\vec{v}_i||\vec{v}_j| \ge \vec{v}_i \cdot \vec{v}_j</span> 知不等式显然成立。等号成立当且仅当所有 <span class="tex-math">\vec{v}_i</span> 共线且同向，即 <span class="tex-math">a_1/b_1 = \cdots = a_{2025}/b_{2025}</span>。（不妨设全体 <span class="tex-math">b_i \neq 0</span>，否则颠倒分子分母或者达不到等号。）<span class="exam-errata">（勘误：仅写 <span class="tex-math">a_1/b_1 = \cdots = a_{2025}/b_{2025}</span> 未排除反向共线及零向量情形；完整的充要条件为存在单位向量 <span class="tex-math">(u, v)</span> 与非负实数 <span class="tex-math">\lambda_1, \ldots, \lambda_{2025}</span> 使 <span class="tex-math">(a_i, b_i) = \lambda_i(u, v)</span>）</span></p>
</dd>
<dt><span>12、</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X, Y</span> 相互独立且具有相同分布列，问：<span class="tex-math">X + Y</span> 的分布列是否可能为 <span class="tex-math tex-display">\mathbb{P}(X + Y = k) = \frac{\min\{k,\, 14 - k\}}{47}, \qquad k = 2, 3, \cdots, 12\text{？}</span></p>
<p><strong>【解答】</strong> 证明：我们证明这不可能。首先据 <span class="tex-math">X, Y</span> 独立同分布知，<span class="tex-math">X</span> 可能的取值只有 <span class="tex-math">1, 2, 3, 4, 5, 6</span>，且由对称性知 <span class="tex-math">p_k := \mathbb{P}(X = k)</span> 满足 <span class="tex-math">p_k = p_{7-k}</span> <span class="exam-note">（注：可由两端依次比较 <span class="tex-math">p_1^2 = p_6^2</span>、<span class="tex-math">2p_1 p_2 = 2p_6 p_5</span>、<span class="tex-math">2p_1 p_3 + p_2^2 = 2p_6 p_4 + p_5^2</span> 严密推出 <span class="tex-math">p_k = p_{7-k}</span>）</span>。</p>
<p>由于 <span class="tex-math">X + Y = 2</span> 只可能是 <span class="tex-math">X = Y = 1</span>，所以 <span class="tex-math">p_1^2 = \frac{2}{47}</span>。</p>
<p>若 <span class="tex-math">X + Y = 3</span>，则只可能是 <span class="tex-math">X = 1, Y = 2</span> 或 <span class="tex-math">Y = 1, X = 2</span>，这说明 <span class="tex-math">2p_1 p_2 = \frac{3}{47}</span>，解得 <span class="tex-math">p_2 = \frac{3}{4} p_1</span>。</p>
<p>若 <span class="tex-math">X + Y = 4</span>，则只可能是 <span class="tex-math">X = 1, Y = 3</span> 或 <span class="tex-math">Y = 3, X = 1</span> 或 <span class="tex-math">X = Y = 2</span>，这说明 <span class="tex-math">2p_1 p_3 + p_2^2 = \frac{4}{47} = 2p_1^2</span>，解得 <span class="tex-math">p_3 = \frac{23}{32} p_1</span>。</p>
<p>另一方面 <span class="tex-math">p_1 + p_2 + p_3 = \frac{1}{2}</span>，所以 <span class="tex-math">\frac{79}{32} p_1 = \frac{1}{2}</span>，这和 <span class="tex-math">p_1^2 = \frac{2}{47}</span> 矛盾。</p>
</dd>
</dl>
</div>
