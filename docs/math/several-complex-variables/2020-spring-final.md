---
title: "2020 年春季学期多复变函数论期末试卷（A 卷）"
---

# 2020 年春季学期多复变函数论期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/several-complex-variables/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/several-complex-variables/raw/2020-spring-final.pdf)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>试证：<span class="tex-math">\mathbb{C}^2</span> 上的全纯函数没有孤立零点。（注：不能直接用 Hartogs 定理）</p>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">P = \frac{d}{dx} : L^2((0,1)) \to L^2((0,1))</span>。（这里 <span class="tex-math">P</span> 取分布意义下）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试证：<span class="tex-math">P</span> 是闭的稠定算子。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\mathrm{Dom}_{P^*}</span>。这里 <span class="tex-math">P^*</span> 是 Hilbert 伴随算子。（需要详细计算过程）</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">\Omega</span> 为 <span class="tex-math">\mathbb{C}</span> 中的任一区域。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定 <span class="tex-math">f</span>，存在解 <span class="tex-math">u</span> 满足 <span class="tex-math">\frac{\partial}{\partial \bar{z}} u = f</span> 且 <span class="tex-math tex-display">\int |u|^2 e^{-\phi} \le C,</span> 当且仅当对所有的 <span class="tex-math">\alpha \in C_0^2(\Omega)</span>, <span class="tex-math tex-display">\left| \int f \bar{\alpha} e^{-\phi} \right|^2 \le C \int |\bar{\partial}_{\phi}^{*} \alpha|^2 e^{-\phi}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对给定的函数 <span class="tex-math">\mu &gt; 0</span>，上式对所有满足 <span class="tex-math tex-display">\int \frac{|f|^2}{\mu} e^{-\phi} \le C</span> 的 <span class="tex-math">f</span> 成立当且仅当 <span class="tex-math tex-display">\int \mu |\alpha|^2 e^{-\phi} \le \int |\bar{\partial}_{\phi}^{*} \alpha|^2 e^{-\phi}</span> 对所有的 <span class="tex-math">\alpha \in C_0^2(\Omega)</span> 成立。</p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>叙述 <span class="tex-math">\mathbb{C}^n</span> 上拟凸域上的 <span class="tex-math">L^2</span> 存在性定理（Hormander 估计），并以此证明 <span class="tex-math">\mathbb{C}^n</span> 中的一个区域是全纯域如果它是拟凸域。</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述 Cartan A、B 定理。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用 Cartan B 定理证明 Cartan A 定理。</p>
</dd>
</dl>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>试证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">\mathcal{F}</span> 为拟凸域 <span class="tex-math">\Omega \subset \mathbb{C}^n</span> 上的解析凝聚层。假设存在有限个 <span class="tex-math">f_1, \dots, f_k \in \Gamma(\Omega, \mathcal{F})</span> 使得对任意的 <span class="tex-math">z \in \Omega</span>，<span class="tex-math">f_{1z}, \dots, f_{kz}</span> 生成 <span class="tex-math">\mathcal{F}_z</span>。那么对任意的 <span class="tex-math">g \in \Gamma(\Omega, \mathcal{F})</span>，存在 <span class="tex-math">g_1, \dots, g_k \in \Gamma(\Omega, \mathcal{O})</span> 使得 <span class="tex-math">g = f_1 g_1 + \cdots f_k g_k</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">f_1, \dots, f_k</span> 是拟凸域 <span class="tex-math">\Omega \subset \mathbb{C}^n</span> 上的全纯函数使得 <span class="tex-math">f_j</span> 没有公共零点，则存在 <span class="tex-math">\Omega</span> 上的全纯函数 <span class="tex-math">a_1, \dots, a_k</span> 使得 <span class="tex-math">\sum_{j=1}^{k} a_j f_j = 1</span> 成立。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">\Omega \subset \mathbb{C}^n</span> 为拟凸域，<span class="tex-math">0 \in \Omega</span>。令 <span class="tex-math">f : \Omega \to \mathbb{C}</span> 为全纯函数使得 <span class="tex-math">f(0) = 0</span>。那么存在 <span class="tex-math">\Omega</span> 上的全纯函数 <span class="tex-math">f_1, \dots, f_n</span> 使得 <span class="tex-math">z_1 f_1 + \cdots z_n f_n = f</span> 在 <span class="tex-math">\Omega</span> 上成立。</p>
</dd>
</dl>
</div>
