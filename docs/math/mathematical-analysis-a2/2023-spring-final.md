---
title: "2023 年春季学期数学分析 A2 期末试卷"
---

# 2023 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2023-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15 分） 设函数 <span class="tex-math">z=z(x,y)</span> 是由 <span class="tex-math">z=x+y\varphi(z)</span> 所确定的隐函数，<span class="tex-math">u=f(z)</span>，求 <span class="tex-math">\partial_x(\varphi^2(z)\partial_xu)</span>.</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（15 分） 求函数 <span class="tex-math">f(x,y)=x+y+xy</span> 在曲线 <span class="tex-math">x^2+xy+y^2=3</span> 上的最大方向导数。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（15 分） 令区域 <span class="tex-math">D=\left\{(x,y)\in\mathbb R^2:r^2\le\frac{x^2}{a^2}+\frac{y^2}{b^2}\le R^2,\ R&gt;r&gt;0\right\}</span>. 计算极限 <span class="tex-math tex-display">\lim_{r\to0_+,R\to+\infty}\iint_D\frac{e^{-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)}}{\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2}}}\,\,\mathrm{d}x\,\mathrm{d}y.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分） 设 <span class="tex-math">\Sigma_+</span> 是椭球面 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span> 的上半部分，即 <span class="tex-math">z\ge0,\ a,b,c&gt;0</span>，法向朝上，计算第二型曲面积分 <span class="tex-math tex-display">\iint_{\Sigma_+}\frac{zx}{a^2}\,\mathrm{d}y\,\mathrm{d}z+\frac{yz}{b^2}\,\mathrm{d}z\,\mathrm{d}x+\frac{z^2}{c^2}\,\mathrm{d}x\,\mathrm{d}y.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分） 圆盘 <span class="tex-math">D=(x,y)\in\mathbb R^2:(x-1)^2+(y-1)^2\le4</span>. 设二元函数 <span class="tex-math">f(x,y)\in C^2(D)</span> 满足 <span class="tex-math">f(1,1)=0</span>，<span class="tex-math">f</span> 在 <span class="tex-math">(1,1)</span> 处取到极值，以及存在常数 <span class="tex-math">M&gt;0</span> 使得对任意 <span class="tex-math">(x,y)\in D</span> 都有 <span class="tex-math">|\partial_x^2f(x,y)|\le M</span>，<span class="tex-math">|\partial_{xy}^2f(x,y)|\le M</span>，<span class="tex-math">|\partial_y^2f(x,y)|\le M</span>. 证明： <span class="tex-math tex-display">\iint_{[0,1]^2}f(x,y)\,\,\mathrm{d}x\,\mathrm{d}y\le\frac{7M}{12}.</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分） 证明二元函数泰勒公式的唯一性：若有 <span class="tex-math tex-display">\sum_{i+j=0}^{n}A_{ij}x^iy^j+o\left(\sqrt{x^2+y^2}^{\,n}\right)=0\quad((x,y)\to(0,0)).</span> 证明：<span class="tex-math">A_{ij}=0</span>，其中 <span class="tex-math">i,j</span> 是非负整数，<span class="tex-math">i+j=0,1,\cdots,n</span>.</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分） 证明：对任意实数 <span class="tex-math">x&gt;0,\ y\in\mathbb R</span>，都有 <span class="tex-math">xy\le x\log x-x+e^y</span>.</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分） 设函数 <span class="tex-math">f(x,y)\in C^2(R)</span> 且满足 <span class="tex-math">f(0,0)=0</span>，<span class="tex-math">\Delta f=x^2+y^2</span>. 设 <span class="tex-math">\Gamma:\{x^2+y^2=1\}</span> 为单位圆周。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\int_0^1 f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u)\,\,\mathrm{d}u=f(x(t),y(t))-f(x(0),y(0))</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算曲线积分 <span class="tex-math">\displaystyle\int_\Gamma f(x,y)\,\,\mathrm{d}\ell</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
