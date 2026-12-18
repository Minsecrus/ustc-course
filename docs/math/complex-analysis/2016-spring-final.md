---
title: "2016 年春季学期复分析期末试卷"
---

# 2016 年春季学期复分析期末试卷

<div class="exam-links">

[下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2016-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2016-spring-final/2016-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}</span> 表示实数全体，<span class="tex-math">\mathbb{C}</span> 表示复数全体，<span class="tex-math">i</span> 表示虚数单位。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">z = x + iy</span> 表示复数，其中 <span class="tex-math">x, y</span> 分别是 <span class="tex-math">z</span> 的实部与虚部；<span class="tex-math">\bar{z} = x - iy</span> 表示 <span class="tex-math">z</span> 的共轭。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>除第一题之外，所有问题的解答要有详细过程，直接写出答案者不得分。</p>
</dd>
</dl>
</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p>判断下列命题的对错，请直接将答案写在命题左侧的下划线上，不要解答过程.</p>
<dl class="exam-list">
<dt><span>1A.</span></dt>
<dd>
<p><span class="blank"></span> <span class="tex-math">\mathbb{C}</span> 中区域上的调和函数一定有共轭调和函数.</p>
</dd>
<dt><span>1B.</span></dt>
<dd>
<p><span class="blank"></span> 若函数 <span class="tex-math">f(z)</span> 在 <span class="tex-math">\mathbb{C}</span> 中的区域 <span class="tex-math">\Omega</span> 上全纯，在 <span class="tex-math">\Omega</span> 的闭包上连续，则对任何 <span class="tex-math">z \in \Omega</span> 有 <span class="tex-math tex-display">\lvert f(z) \rvert \le \sup_{w \in \partial\Omega} \lvert f(w) \rvert.</span></p>
</dd>
<dt><span>1C.</span></dt>
<dd>
<p><span class="blank"></span> 设 <span class="tex-math">f</span> 为有理函数，且 <span class="tex-math">\infty</span> 是 <span class="tex-math">f</span> 的一阶零点. 那么 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{C}</span> 上的所有留数之和等于零.</p>
</dd>
<dt><span>1D.</span></dt>
<dd>
<p><span class="blank"></span> 设幂级数 <span class="tex-math">\sum_{n=0}^{\infty} a_n z^n</span> 的收敛半径等于 <span class="tex-math">1</span>，在单位圆盘 <span class="tex-math">\{z \in \mathbb{C} : \lvert z \rvert &lt; 1\}</span> 内定义出解析函数 <span class="tex-math">f(z)</span>. 那么必有 <span class="tex-math">z_0</span>，使得 <span class="tex-math">\lvert z_0 \rvert = 1</span>，并且 <span class="tex-math">f(z)</span> 不能解析延拓到 <span class="tex-math">z_0</span> 的任何邻域上.</p>
</dd>
<dt><span>1E.</span></dt>
<dd>
<p><span class="blank"></span> 存在从上半平面 <span class="tex-math">\{z \in \mathbb{C} : \operatorname{Im} z &gt; 0\}</span> 到 <span class="tex-math">\mathbb{C}</span> 的共形一一对应.</p>
</dd>
</dl>
</div>

## 二、（24 分）

<div class="exam-body" v-pre>
<p>计算题，要求有详细解答过程，直接给出答案者不得分.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求留数 <span class="tex-math">\operatorname{Res}\!\left(e^{\frac{1}{z}} \cdot z^5,\, 0\right)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用留数定理计算积分 <span class="tex-math">\int_{0}^{\infty} \frac{x^2}{x^4 + 3x^2 + 2}\,dx</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">f(z) = \frac{1}{z(z-1)}</span> 在 <span class="tex-math">0 &lt; \lvert z \rvert &lt; 1</span> 和 <span class="tex-math">1 &lt; \lvert z \rvert &lt; +\infty</span> 的 Laurent 展开。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\gamma</span> 为闭曲线 <span class="tex-math">z(t) = 4e^{it}</span>，<span class="tex-math">t \in [0, 2\pi]</span>. 计算积分 <span class="tex-math">\int_{\gamma} \frac{z^9}{z^{10}-1}\,dz</span>.</p>
</dd>
</dl>
</div>

## 三、（6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(z)</span> 为 <span class="tex-math">\mathbb{C}</span> 中的区域 <span class="tex-math">\Omega</span> 上的解析函数，且恒不为零. 证明：实值函数 <span class="tex-math">\log \lvert f(z) \rvert</span> 为 <span class="tex-math">\Omega</span> 上的调和函数.</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>方程 <span class="tex-math">z^7 - 2z^5 + 2016z^3 - z + 1 = 0</span> 在单位开圆盘 <span class="tex-math">\{z \in \mathbb{C} : \lvert z \rvert &lt; 1\}</span> 内有多少个根？要求详细说明理由，直接写出得数者不得分.</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>证明 Weierstrass 定理：设解析函数列 <span class="tex-math">\{f_n\}</span> 在区域 <span class="tex-math">\Omega \subset \mathbb{C}</span> 上内闭一致收敛，设 <span class="tex-math">k</span> 为任意正整数，那么相应的 <span class="tex-math">k</span> 阶导函数列 <span class="tex-math">\{f_n^{(k)}(z)\}</span> 也在 <span class="tex-math">\Omega</span> 上内闭一致收敛.</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>求从区域 <span class="tex-math">\Omega = \{z \in \mathbb{C} : z \neq 0,\; 0 &lt; \arg z &lt; \pi/2\}</span> 到单位圆盘 <span class="tex-math">\{w \in \mathbb{C} : \lvert w \rvert &lt; 1\}</span> 的共形一一对应 <span class="tex-math">w = f(z)</span>，使得 <span class="tex-math">f(e^{\pi i/4}) = 0</span> 且 <span class="tex-math">f'(e^{\pi i/4}) &gt; 0</span>. 要求有详细解答过程，直接写出答案者不得分.</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(z)</span> 为单位开圆盘 <span class="tex-math">\mathbb{D} = \{z \in \mathbb{C} : \lvert z \rvert &lt; 1\}</span> 上的解析函数，<span class="tex-math">\lvert f(z) \rvert \le 1</span>，且 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{D}</span> 内有两个不动点，i.e. 存在 <span class="tex-math">z_1 \neq z_2 \in \mathbb{D}</span>，使得 <span class="tex-math">f(z_1) = z_1</span>，<span class="tex-math">f(z_2) = z_2</span>. 利用 Schwarz 引理证明：在 <span class="tex-math">\mathbb{D}</span> 内 <span class="tex-math">f(z) \equiv z</span>.</p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(z)</span> 为上半平面 <span class="tex-math">\mathbb{H} = \{z \in \mathbb{C} : \operatorname{Im} z &gt; 0\}</span> 上恒不为零的解析函数，并且当 <span class="tex-math">z \in \mathbb{H}</span> 趋于实轴 <span class="tex-math">\mathbb{R}</span> 上的点时，<span class="tex-math">\lvert f(z) \rvert \to 1</span>.</p>
<dl class="exam-list">
<dt><span>8A.</span></dt>
<dd>
<p>证明 <span class="tex-math">f(z)</span> 可以延拓为整函数，仍然记作 <span class="tex-math">f(z)</span>.</p>
</dd>
<dt><span>8B.</span></dt>
<dd>
<p>在 8A 的条件下，假设 <span class="tex-math">\infty</span> 不是 <span class="tex-math">f(z)</span> 的本性奇点. 证明 <span class="tex-math">f(z)</span> 为常值函数.</p>
</dd>
</dl>
</div>

## 九、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Omega = \{0 &lt; \lvert z \rvert &lt; 1\}</span>. 设 <span class="tex-math">f</span> 在 <span class="tex-math">\Omega</span> 上全纯，且 <span class="tex-math tex-display">\iint_{\Omega} \lvert f(z) \rvert^2\,dxdy &lt; +\infty.</span> 证明：<span class="tex-math">z = 0</span> 是 <span class="tex-math">f(z)</span> 的可去奇点.</p>
</div>
