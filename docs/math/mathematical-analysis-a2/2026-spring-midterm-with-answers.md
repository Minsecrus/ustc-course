---
title: "2026 年春季学期数学分析 A2 期中试卷及参考解答"
---

# 2026 年春季学期数学分析 A2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2026-spring-midterm) / [答案](/math/mathematical-analysis-a2/2026-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2026-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt></dt>
<dd>
<p>（10<span class="tex-math">\times</span>2）（原文如此；实有 3 小题，每题 10 分）计算题。给出必要的计算步骤：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">e^z-xyz=0</span> 确定 <span class="tex-math">z=z(x,y)</span>，求 <span class="tex-math">\dfrac{\partial z}{\partial x},\dfrac{\partial^2z}{\partial x^2},\dfrac{\partial^2z}{\partial x\partial y}</span>。</p>
<p><strong>【解答】</strong> 以下在可微的局部隐函数分支（<span class="tex-math">z\ne1</span>）上计算。对方程 <span class="tex-math">e^z-xyz=0</span> 关于 <span class="tex-math">x</span> 求导：<span class="tex-math">e^zz_x-yz-xyz_x=0</span>。解得 <span class="tex-math tex-display">z_x=\frac{yz}{e^z-xy}=\frac z{x(z-1)}.\qquad\text{（4分）}</span> 对 <span class="tex-math">z_x</span> 关于 <span class="tex-math">x</span> 再次求导： <span class="tex-math tex-display">\frac{\partial^2z}{\partial x^2}=\frac\partial{\partial x}\left(\frac{\partial z}{\partial x}\right)=-\frac{z(z^2-2z+2)}{x^2(z-1)^3}.\qquad\text{（3分）}</span> 同理求得 <span class="tex-math">z_y=\dfrac z{y(z-1)}=\dfrac{xz}{e^z-xy}</span>。由隐函数求导法则 <span class="tex-math">F_x+F_zz_x=0</span> 对 <span class="tex-math">y</span> 求导： <span class="tex-math tex-display">\frac{\partial^2z}{\partial x\partial y}=-\frac z{xy(z-1)^3}.\qquad\text{（3分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">f(x,y)=(e^x\cos y,e^x\sin y)</span>，求 <span class="tex-math">Jf,J(f^{-1})</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f(x,y)=(u,v)</span>，则： <span class="tex-math tex-display">J=\frac{\partial(u,v)}{\partial(x,y)}=\begin{bmatrix}u_x&amp;u_y\\v_x&amp;v_y\end{bmatrix}
=\begin{bmatrix}e^x\cos y&amp;-e^x\sin y\\e^x\sin y&amp;e^x\cos y\end{bmatrix}.\qquad\text{（5分）}</span> 计算雅可比行列式 <span class="tex-math">|Jf|=e^{2x}</span>。在局部可逆分支上，根据反函数求导定理： <span class="tex-math tex-display">J(f^{-1})=(Jf)^{-1}=\frac1{e^x}\begin{bmatrix}\cos y&amp;\sin y\\-\sin y&amp;\cos y\end{bmatrix}.\qquad\text{（5分）}</span> 注意：若用 <span class="tex-math">(u,v)</span> 表示，则结果为： <span class="tex-math tex-display">J(f^{-1})(u,v)=\frac1{u^2+v^2}\begin{bmatrix}u&amp;v\\-v&amp;u\end{bmatrix}.</span> 本题按局部逆映射理解，<span class="tex-math">f</span> 不存在全平面上的全局逆。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">\cos^2(x^2+y^2)</span> 在 <span class="tex-math">(0,0)</span> 处的 Taylor 展开式（Peano 余项）。</p>
<p><strong>【解答】</strong> 利用三角恒等式：<span class="tex-math">\cos^2t=\dfrac{1+\cos2t}2</span>。（3分）已知 <span class="tex-math">\cos t</span> 的 Taylor 级数展开为： <span class="tex-math tex-display">\cos t=\sum_{n=0}^m\frac{(-1)^n}{(2n)!}t^{2n}+o(t^{2m})\quad(t\to0).\qquad\text{（3分）}</span> 令 <span class="tex-math">t=x^2+y^2</span>，代入 <span class="tex-math">\dfrac{1+\cos2t}2</span> 可得： <span class="tex-math tex-display">z=1+\sum_{n=1}^m\frac{(-1)^n}{(2n)!}2^{2n-1}(x^2+y^2)^{2n}+o((x^2+y^2)^{2m})\quad((x,y)\to(0,0)).\qquad\text{（4分）}</span></p>
<p><strong>评论：</strong>没什么好说的。</p>
</dd>
</dl>
</dd>
<dt></dt>
<dd>
<p>（15分）设 <span class="tex-math">f(x,y)=|x-y|\varphi(x,y)</span>，<span class="tex-math">\varphi(x,y)</span> 在 <span class="tex-math">(0,0)</span> 的某个邻域内连续。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当且仅当 <span class="tex-math">\varphi</span> 满足什么条件时，<span class="tex-math">f_x'(0,0)</span> 和 <span class="tex-math">f_y'(0,0)</span> 存在？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当且仅当 <span class="tex-math">\varphi</span> 满足什么条件时，<span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处可微。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 首先 <span class="tex-math">f(0,0)=|0-0|\varphi(0,0)=0</span>。按定义计算偏导数： <span class="tex-math tex-display">f_x'(0,0)=\lim_{h\to0}\frac{f(h,0)-f(0,0)}h=\lim_{h\to0}\frac{|h|\varphi(h,0)}h.</span> 由于 <span class="tex-math">\varphi</span> 在 <span class="tex-math">(0,0)</span> 连续，则 <span class="tex-math">\lim_{h\to0}\varphi(h,0)=\varphi(0,0)</span>。考察左、右极限：当 <span class="tex-math">h\to0^+</span> 时，极限为 <span class="tex-math">\varphi(0,0)</span>；当 <span class="tex-math">h\to0^-</span> 时，极限为 <span class="tex-math">-\varphi(0,0)</span>。故 <span class="tex-math">f_x'(0,0)</span> 存在的充要条件是 <span class="tex-math">\varphi(0,0)=-\varphi(0,0)\Rightarrow\varphi(0,0)=0</span>。（4分）</p>
<p>同理对于 <span class="tex-math">f_y'(0,0)</span>： <span class="tex-math tex-display">f_y'(0,0)=\lim_{h\to0}\frac{f(0,h)-f(0,0)}h=\lim_{h\to0}\frac{|-h|\varphi(0,h)}h=\lim_{h\to0}\frac{|h|\varphi(0,h)}h.</span> 右极限为 <span class="tex-math">\varphi(0,0)</span>，左极限为 <span class="tex-math">-\varphi(0,0)</span>。故 <span class="tex-math">f_y'(0,0)</span> 存在的充要条件同样是 <span class="tex-math">\varphi(0,0)=0</span>。（4分）</p>
<p>(2) 由(1)知 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 可微的必要条件是 <span class="tex-math">\varphi(0,0)=0</span>。下证该条件也是充分的：由于 <span class="tex-math">\varphi(x,y)</span> 在 <span class="tex-math">(0,0)</span> 连续且 <span class="tex-math">\varphi(0,0)=0</span>，则当 <span class="tex-math">(x,y)\to(0,0)</span> 时，<span class="tex-math">\varphi(x,y)\to0</span>。利用不等式 <span class="tex-math">|x-y|\le|x|+|y|\le\sqrt2\sqrt{x^2+y^2}</span>，有： <span class="tex-math tex-display">|f(x,y)|=|x-y||\varphi(x,y)|\le\sqrt2\sqrt{x^2+y^2}|\varphi(x,y)|.\qquad\text{（3分）}</span> 考察可微性定义的极限： <span class="tex-math tex-display">\frac{|f(x,y)-f(0,0)-f_x'(0,0)x-f_y'(0,0)y|}{\sqrt{x^2+y^2}}
=\frac{|f(x,y)|}{\sqrt{x^2+y^2}}\le\sqrt2|\varphi(x,y)|.\qquad\text{（3分）}</span> 在 <span class="tex-math">(x,y)\to(0,0)</span> 时，<span class="tex-math">\sqrt2|\varphi(x,y)|\to0</span>。由此得 <span class="tex-math">f(x,y)=o(\sqrt{x^2+y^2})</span>。（1分）故 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处可微的充要条件是 <span class="tex-math">\varphi(0,0)=0</span>。<span class="tex-math">\square</span></p>
<p><strong>评论：</strong>习题课讲义原题。甚至也是小测原题。出过不知道多少遍了。</p>
</dd>
<dt></dt>
<dd>
<p>（15分）设 <span class="tex-math">u=f(x,y)</span> 有二阶偏导，且 <span class="tex-math">\dfrac{\partial^2u}{\partial x^2}+\dfrac{\partial^2u}{\partial y^2}=0</span>，证明 <span class="tex-math">v=f(x^2-y^2,2xy)</span> 满足 <span class="tex-math">\dfrac{\partial^2v}{\partial x^2}+\dfrac{\partial^2v}{\partial y^2}=0</span>。</p>
<p><strong>【解答】</strong> （题设按 <span class="tex-math">f</span> 有二阶连续偏导数理解。）令 <span class="tex-math">X=x^2-y^2,Y=2xy</span>，则 <span class="tex-math">v=f(X,Y)</span>。由 <span class="tex-math">f\in C^2</span>，可对复合函数使用二阶链式法则，且 <span class="tex-math">f_{12}=f_{21}</span>。下文中 <span class="tex-math">f</span> 的各阶偏导均在 <span class="tex-math">(X,Y)</span> 处取值。记 <span class="tex-math">f_1=\dfrac{\partial f}{\partial X},f_2=\dfrac{\partial f}{\partial Y}</span>，<span class="tex-math">f_{11}=\dfrac{\partial^2f}{\partial X^2},f_{22}=\dfrac{\partial^2f}{\partial Y^2},f_{12}=\dfrac{\partial^2f}{\partial X\partial Y}</span>。由题设知 <span class="tex-math">f_{11}+f_{22}=0</span>。（4分）</p>
<p>计算各部分偏导数：<span class="tex-math">X_x=2x,Y_x=2y</span>。依据链式法则求 <span class="tex-math">v</span> 对 <span class="tex-math">x</span> 的二阶偏导： <span class="tex-math tex-display">v_{xx}=2f_1+4x^2f_{11}+8xyf_{12}+4y^2f_{22}.\qquad\text{（5分）}</span> 依据链式法则求 <span class="tex-math">v</span> 对 <span class="tex-math">y</span> 的二阶偏导： <span class="tex-math tex-display">v_{yy}=-2f_1+4y^2f_{11}-8xyf_{12}+4x^2f_{22}.\qquad\text{（5分）}</span> 将上述两式相加：<span class="tex-math">v_{xx}+v_{yy}=4(x^2+y^2)(f_{11}+f_{22})=0</span>。（1分）证毕。<span class="tex-math">\square</span></p>
<p><strong>评论：</strong>PPT原题、课后原题。</p>
</dd>
<dt></dt>
<dd>
<p>（10分）设 <span class="tex-math">F(x,y,z)</span>、<span class="tex-math">G(x,y,z)</span> 有连续偏导，且 <span class="tex-math">\dfrac{\partial(F,G)}{\partial(x,z)}\ne0</span>，曲线 <span class="tex-math">\Gamma:\begin{cases}F(x,y,z)=0,\\G(x,y,z)=0\end{cases}</span> 过点 <span class="tex-math">(x_0,y_0,z_0)</span>，记其在 <span class="tex-math">xy</span> 平面上的投影曲线为 <span class="tex-math">L</span>，求 <span class="tex-math">L</span> 过点 <span class="tex-math">(x_0,y_0)</span> 的切线方程。</p>
<p><strong>【解答】</strong> 由已知条件，雅可比行列式 <span class="tex-math">\dfrac{\partial(F,G)}{\partial(x,z)}=\begin{vmatrix}F_x&amp;F_z\\G_x&amp;G_z\end{vmatrix}\ne0</span>。根据隐函数存在定理，方程组可以在点 <span class="tex-math">(x_0,y_0,z_0)</span> 附近确定 <span class="tex-math">x,z</span> 为 <span class="tex-math">y</span> 的函数：<span class="tex-math">x=x(y),z=z(y)</span>。代入方程组有： <span class="tex-math tex-display">F(x(y),y,z(y))=0,\qquad G(x(y),y,z(y))=0.</span> 关于 <span class="tex-math">y</span> 求导得：<span class="tex-math">\begin{cases}F_xx'+F_zz'=-F_y,\\G_xx'+G_zz'=-G_y.\end{cases}</span>（3分）解得： <span class="tex-math tex-display">x'=\frac{\begin{vmatrix}-F_y&amp;F_z\\-G_y&amp;G_z\end{vmatrix}}{\begin{vmatrix}F_x&amp;F_z\\G_x&amp;G_z\end{vmatrix}}.\qquad\text{（3分）}</span> 在点 <span class="tex-math">P_0(x_0,y_0,z_0)</span> 处，投影曲线 <span class="tex-math">L</span> 的切向斜率（以 <span class="tex-math">x</span> 为因变量，<span class="tex-math">y</span> 为自变量）为： <span class="tex-math tex-display">\frac{\,\mathrm{d}x}{\,\mathrm{d}y}\bigg|_{P_0}=\frac{F_zG_y-F_yG_z}{F_xG_z-F_zG_x}\bigg|_{P_0}.\qquad\text{（2分）}</span> 故 <span class="tex-math">L</span> 过点 <span class="tex-math">(x_0,y_0)</span> 的切线方程为：<span class="tex-math">x-x_0=\dfrac{\,\mathrm{d}x}{\,\mathrm{d}y}\big|_{P_0}(y-y_0)</span>。（2分）<span class="tex-math">\square</span></p>
<p><strong>评论：</strong>本题也可以如此考虑：曲线 <span class="tex-math">\Gamma</span> 的切向量同时垂直于 <span class="tex-math">F(x,y,z)=0</span> 和 <span class="tex-math">G(x,y,z)=0</span> 的法向量，而投影曲线 <span class="tex-math">L</span> 的切向量即由 <span class="tex-math">\Gamma</span> 的“切向量”抹去 <span class="tex-math">z</span> 分量得到。于是： <span class="tex-math tex-display">\gamma'(x_0,y_0,z_0)=\nabla F(x_0,y_0,z_0)\times\nabla G(x_0,y_0,z_0),</span> 从而 <span class="tex-math">l'(x_0,y_0)=(F_2G_3-F_3G_2,F_3G_1-F_1G_3,0)(x_0,y_0,z_0)</span>。从而切线方程为 <span class="tex-math tex-display">(F_3G_1-F_1G_3)(x-x_0)-(F_2G_3-F_3G_2)(y-y_0)=0,\qquad(x,y)\in\mathbb R^2.</span></p>
<p><strong>评论：</strong>若将题目未提示非零的项置于分母，或隐映射定理用错则扣3分。</p>
</dd>
<dt></dt>
<dd>
<p>（10分）求 <span class="tex-math">2x^2+2y^2+z^2=1</span> 上一点，使 <span class="tex-math">F(x,y,z)=x^2+y^2+z^2</span> 在方向 <span class="tex-math">l=\dfrac{\sqrt2}2\boldsymbol i-\dfrac{\sqrt2}2\boldsymbol j</span> 上的方向导数最大。</p>
<p><strong>【解答】</strong> <span class="tex-math">F=x^2+y^2+z^2</span> 沿单位方向 <span class="tex-math">\boldsymbol l=(1/\sqrt2,-1/\sqrt2,0)</span> 的方向导数为 <span class="tex-math">\nabla F\cdot\boldsymbol l=\sqrt2(x-y)</span>。约束等价于 <span class="tex-math tex-display">(x-y)^2+(x+y)^2+z^2=1.</span> 故 <span class="tex-math">x-y\le1</span>，且 <span class="tex-math">x-y=1</span> 当且仅当 <span class="tex-math">x+y=z=0</span>。唯一最大点是 <span class="tex-math">(1/2,-1/2,0)</span>，最大方向导数为 <span class="tex-math">\sqrt2</span>。</p>
<p><strong>关于求极值的方法。</strong>“验证二阶矩阵是必要的”这一命题为假。上述全局上界及唯一可达的等号条件已经证明全局最大值。二阶矩阵可以作为局部分类的方法之一，本题无须使用。</p>
<p><strong>评分标准。</strong>按 Lagrange 乘数法，求方向导数 2 分，列驻点方程 5 分，确定并论证所求极值 3 分。正确的不等式证明也得满分。方向导数有误但乘数法列式正确者得 5 分。</p>
</dd>
<dt></dt>
<dd>
<p>（10分）记 <span class="tex-math">\rho(A,B)=\inf\{|p-q|\mid p\in A,q\in B\}</span>。若 <span class="tex-math">A</span> 为紧集，<span class="tex-math">B</span> 为闭集，<span class="tex-math">A\cap B=\varnothing</span>，证明 <span class="tex-math">\rho(A,B)&gt;0</span>。</p>
<p><strong>【解答】</strong> （集合距离按非空集合，或按扩展实数 <span class="tex-math">\inf\varnothing=+\infty</span> 的惯例理解。）反证法。据定义，若 <span class="tex-math">\rho(A,B)=0</span>，则存在点列 <span class="tex-math">\{p_i\}_{i\in\mathbb N}\subseteq A,\{q_i\}_{i\in\mathbb N}\subseteq B</span>，使得 <span class="tex-math">\lVert p_i-q_i\rVert\le1/i</span>。据 <span class="tex-math">A</span> 的紧性，存在 <span class="tex-math">\{p_i\}_{i\in\mathbb N}</span> 的子列 <span class="tex-math">\{p_{k_i}\}_{i\in\mathbb N}</span> 收敛于 <span class="tex-math">p\in A</span>。从而 <span class="tex-math">q_{k_i}=(q_{k_i}-p_{k_i})+p_{k_i}</span> 也收敛于 <span class="tex-math">p\in A</span>。但 <span class="tex-math">\{q_{k_i}\}_{i\in\mathbb N}</span> 是闭集 <span class="tex-math">B</span> 中的收敛点列，据 <span class="tex-math">B'\subseteq B</span> 有 <span class="tex-math">p\in B</span>，这就找到了 <span class="tex-math">p\in A\cap B\ne\varnothing</span>，与题目矛盾！<span class="tex-math">\square</span></p>
<p><strong>评论：</strong>课后习题原题。也有同学用紧性论证，得满分。本题仅设三个得分档：严格的论证得满分，有瑕疵的论述得4分，数学语言错误的不得分。</p>
</dd>
<dt></dt>
<dd>
<p>（10分）<span class="tex-math">D\subset\mathbb R^n</span>，<span class="tex-math">D</span> 为有界闭集，映射 <span class="tex-math">f:D\to D</span> 满足对于任意 <span class="tex-math">x\ne y\in D</span>，有 <span class="tex-math">|f(x)-f(y)|&lt;|x-y|</span>，证明存在 <span class="tex-math">x_0\in D</span>，<span class="tex-math">f(x_0)=x_0</span>。</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">x_0\in D</span>，构造迭代数列 <span class="tex-math">x_{n+1}=f(x_n)</span>。令 <span class="tex-math">a_n=\lVert x_{n+1}-x_n\rVert=\lVert f(x_n)-x_n\rVert</span>。若存在某个 <span class="tex-math">a_n=0</span>，则 <span class="tex-math">x_{n+1}=x_n</span>，即 <span class="tex-math">f(x_n)=x_n</span>，定理证毕。否则，假设所有 <span class="tex-math">a_n&gt;0</span>。根据 <span class="tex-math">f</span> 的性质： <span class="tex-math tex-display">a_{n+1}=\lVert x_{n+2}-x_{n+1}\rVert=\lVert f(x_{n+1})-f(x_n)\rVert&lt;\lVert x_{n+1}-x_n\rVert=a_n.</span> 由此得数列 <span class="tex-math">\{a_n\}</span> 严格单调递减且有下界0，故存在极限 <span class="tex-math">\lim_{n\to\infty}a_n=L\ge0</span>。（4分）</p>
<p>由于 <span class="tex-math">D</span> 为有界闭集（紧集），数列 <span class="tex-math">\{x_n\}\subset D</span> 必有收敛子列。设子列 <span class="tex-math">\{x_{n_k}\}\to p\in D</span>。由于 <span class="tex-math">\lVert f(x)-f(y)\rVert\le\lVert x-y\rVert</span>，显然 <span class="tex-math">f</span> 在 <span class="tex-math">D</span> 上连续。（3分）</p>
<p>利用连续性：<span class="tex-math">x_{n_k+1}=f(x_{n_k})\to f(p)</span>，<span class="tex-math">x_{n_k+2}=f(x_{n_k+1})\to f(f(p))</span>。对应距离的极限：<span class="tex-math">a_{n_k}=\lVert x_{n_k+1}-x_{n_k}\rVert\to\lVert f(p)-p\rVert</span>。由于 <span class="tex-math">a_n\to L</span>，故 <span class="tex-math">\lVert f(p)-p\rVert=L</span>。同理，<span class="tex-math">a_{n_k+1}=\lVert x_{n_k+2}-x_{n_k+1}\rVert\to\lVert f(f(p))-f(p)\rVert=L</span>。（3分）</p>
<p>若 <span class="tex-math">f(p)\ne p</span>，由题设条件有 <span class="tex-math">\lVert f(f(p))-f(p)\rVert&lt;\lVert f(p)-p\rVert</span>，即 <span class="tex-math">L&lt;L</span>，这产生矛盾。故必有 <span class="tex-math">f(p)=p</span>。取 <span class="tex-math">x_0=p</span> 即可。<span class="tex-math">\square</span></p>
<p><strong>另证。</strong>令 <span class="tex-math">D_0=D</span>，<span class="tex-math">D_{n+1}=f(D_n)</span>。由 <span class="tex-math">f(D)\subseteq D</span>， 归纳可知 <span class="tex-math">D_{n+1}\subseteq D_n</span>。各 <span class="tex-math">D_n</span> 都是非空紧集，因此 <span class="tex-math">K=\bigcap_{n=0}^\infty D_n</span> 是非空紧集，且 <span class="tex-math">f(K)\subseteq K</span>。 反过来，若 <span class="tex-math">w\in K</span>，则 <span class="tex-math">w\in D_{n+1}=f(D_n)</span> 对所有 <span class="tex-math">n</span> 成立。 于是各 <span class="tex-math">D_n\cap f^{-1}(\{w\})</span> 构成递降的非空紧集列，故存在 <span class="tex-math">x\in\bigcap_{n=0}^\infty(D_n\cap f^{-1}(\{w\}))</span>。此时 <span class="tex-math">x\in K</span> 且 <span class="tex-math">f(x)=w</span>，从而 <span class="tex-math">f(K)=K</span>。</p>
<p>若 <span class="tex-math">K</span> 含有两个不同的点，则可在 <span class="tex-math">K</span> 内取到一对距离等于 <span class="tex-math">\operatorname{diam}(K)&gt;0</span> 的点。 由 <span class="tex-math">f(K)=K</span>，这两个点可写成 <span class="tex-math">f(x),f(y)</span>，其中 <span class="tex-math">x,y\in K</span> 且 <span class="tex-math">x\ne y</span>。 但 <span class="tex-math tex-display">\operatorname{diam}(K)=\lVert f(x)-f(y)\rVert
&lt;\lVert x-y\rVert\le\operatorname{diam}(K),</span> 矛盾。因此 <span class="tex-math">K</span> 是单点集，其唯一元素为 <span class="tex-math">f</span> 的不动点。（以上均默认 <span class="tex-math">D</span> 非空。）</p>
</dd>
</dl>
</div>
