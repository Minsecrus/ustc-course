---
pageClass: material-page
title: "小阶群的分类"
---

# 小阶群的分类

<div class="exam-links">

[全部资料](/materials/) · [近世代数（含 H）](/math/abstract-algebra/) · [下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/math-topics/pdf/small-group-classification.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/math-topics/small-group-classification.tex)

</div>

> **课程笔记**　用 Sylow 定理和半直积分解分类 8、12、18、20、24、28、30、40、42、44、45、50 阶群，并讨论素数幂和两素数之积。 据匿名同学英文笔记译写，合并相似阶数的讨论，补充构造、同构类判别和勘误。

<div class="exam-body" v-pre>
<p>据匿名同学英文笔记整理。保留原笔记讨论的各个阶数，把相同的论证并在一起，并补充半直积的存在性和若干区分同构类的细节。下表仅列原笔记逐阶讨论的部分，通用结论另列于正文。</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">阶数</td>
<td style="text-align: right;">8</td>
<td style="text-align: right;">12</td>
<td style="text-align: right;">18</td>
<td style="text-align: right;">20</td>
<td style="text-align: right;">24</td>
<td style="text-align: right;">28</td>
<td style="text-align: right;">30</td>
<td style="text-align: right;">40</td>
<td style="text-align: right;">42</td>
<td style="text-align: right;">44</td>
<td style="text-align: right;">45</td>
<td style="text-align: right;">50</td>
</tr>
<tr>
<td style="text-align: left;">同构类数</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">15</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">14</td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">5</td>
</tr>
</tbody>
</table>
</div>
</div>

## 分类的基本工具

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">C_n</span> 为 <span class="tex-math">n</span> 阶循环群，<span class="tex-math">V=C_2^2</span> 为 Klein 四元群，<span class="tex-math">D_n</span> 为 <span class="tex-math">2n</span> 阶二面体群。记 <span class="tex-math">n_p</span> 为 Sylow <span class="tex-math">p</span> 子群个数。先用 <span class="tex-math tex-display">n_p\mid [G:P],\qquad n_p\equiv1\pmod p</span> 判断 Sylow <span class="tex-math">p</span> 子群 <span class="tex-math">P</span> 是否正规。若 <span class="tex-math">N\trianglelefteq G</span>，<span class="tex-math">H\le G</span>，<span class="tex-math">N\cap H=1</span> 且 <span class="tex-math">|N||H|=|G|</span>，则 <span class="tex-math">G=N\rtimes_\varphi H</span>，其中 <span class="tex-math">\varphi(h)(x)=hxh^{-1}</span>。反过来，每个同态 <span class="tex-math">\varphi:H\to\operatorname{Aut}(N)</span> 都给出实际的群，乘法为 <span class="tex-math tex-display">(x,h)(y,k)=(x\varphi(h)(y),hk).</span> 更换 <span class="tex-math">H</span> 的生成元或把作用经 <span class="tex-math">N</span> 的自同构共轭，得到同构的群。下文 <span class="tex-math">C_m\rtimes_r C_n</span> 表示生成元 <span class="tex-math">x,y</span> 满足 <span class="tex-math">yxy^{-1}=x^r</span>，即 <span class="tex-math">r^n\equiv1\pmod m</span>。平凡作用给出直积。</p>
</div>

## 素数阶、素数平方阶与两个不同素数之积

<div class="exam-body" v-pre>
<h3 class="unnumbered" id="阶为-p-或-p2">阶为 <span class="tex-math">p</span> 或 <span class="tex-math">p^2</span></h3>
<p><span class="tex-math">p</span> 为任意素数。<span class="tex-math">p</span> 阶群中任一非单位元都生成全群。<span class="tex-math">p^2</span> 阶群有非平凡中心，若商去中心得到循环群，取商群的一个生成元的提升，连同中心即可生成全群，故全群交换。因此只有 <span class="tex-math">C_{p^2}</span> 与 <span class="tex-math">C_p^2</span> 两类。这也涵盖 <span class="tex-math">4,9,25,49</span> 阶的情形。</p>
<h3 class="unnumbered" id="阶为-pq其中-pq-为素数">阶为 <span class="tex-math">pq</span>，其中 <span class="tex-math">p&lt;q</span> 为素数</h3>
<p><span class="tex-math">n_q=1</span>，于是 <span class="tex-math">G=C_q\rtimes C_p</span>。因 <span class="tex-math">\operatorname{Aut}(C_q)\cong C_{q-1}</span>，平凡作用给出 <span class="tex-math">C_{pq}</span>。当且仅当 <span class="tex-math">p\mid q-1</span> 时还有一个非交换群 <span class="tex-math tex-display">\langle a,b\mid a^q=b^p=1,\ bab^{-1}=a^r\rangle,\qquad
\operatorname{ord}_{q}(r)=p .</span> 模 <span class="tex-math">q</span> 单位群中只有一个 <span class="tex-math">p</span> 阶子群，改选 <span class="tex-math">b</span> 的生成元可把各个 <span class="tex-math">r</span> 互相换到。按关系把词写成 <span class="tex-math">a^i b^j</span> 可知所表示的群至多有 <span class="tex-math">pq</span> 个元素，前述半直积实现了这个上界。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">p=2</span> 时，非平凡的作用是取逆，故 <span class="tex-math">2q</span> 阶群为 <span class="tex-math">C_{2q}</span> 或 <span class="tex-math">D_q</span>。这涵盖 <span class="tex-math">6,10,14,22,26,34,38,46</span> 阶。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">15,33,35</span> 阶只有循环群。<span class="tex-math">21,39</span> 阶各有两个群，非交换群分别可取 <span class="tex-math">C_7\rtimes_2 C_3</span> 和 <span class="tex-math">C_{13}\rtimes_3 C_3</span>。</p>
</dd>
</dl>
</div>

## 8 阶群与奇素数的立方阶群

### 8 阶

<div class="exam-body" v-pre>
<p>交换群为 <span class="tex-math">C_8,C_4\times C_2,C_2^3</span>。非交换群必有四阶元 <span class="tex-math">a</span>，否则若无八阶元，所有元素均满足 <span class="tex-math">x^2=1</span>，会推出 <span class="tex-math">xy=(xy)^{-1}=yx</span>。于是 <span class="tex-math">\langle a\rangle</span> 的指数为二。取 <span class="tex-math">b\notin\langle a\rangle</span>，有 <span class="tex-math">bab^{-1}=a^{-1}</span>，且 <span class="tex-math">b^2\in\langle a\rangle</span> 被取逆固定，故 <span class="tex-math">b^2=1</span> 或 <span class="tex-math">a^2</span>。分别得到 <span class="tex-math">D_4</span> 和 <span class="tex-math">Q_8</span>。 <span class="tex-math tex-display">Q_8=\langle a,b\mid a^4=1,\ b^2=a^2,\ bab^{-1}=a^{-1}\rangle .</span> <span class="exam-errata">（勘误：原笔记有一处只写了 <span class="tex-math">b^4=1</span>。为确定四元数群，还须写出 <span class="tex-math">b^2=a^2</span>。）</span></p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">元素</th>
<th style="text-align: right;"><span class="tex-math">1</span></th>
<th style="text-align: right;"><span class="tex-math">a</span></th>
<th style="text-align: right;"><span class="tex-math">a^2</span></th>
<th style="text-align: right;"><span class="tex-math">a^3</span></th>
<th style="text-align: right;"><span class="tex-math">b</span></th>
<th style="text-align: right;"><span class="tex-math">ab</span></th>
<th style="text-align: right;"><span class="tex-math">a^2b</span></th>
<th style="text-align: right;"><span class="tex-math">a^3b</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">在 <span class="tex-math">D_4</span> 中的阶</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">2</td>
</tr>
<tr>
<td style="text-align: left;">在 <span class="tex-math">Q_8</span> 中的阶</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">4</td>
</tr>
</tbody>
</table>
</div>
<p>具体地，取 <span class="tex-math">a=\operatorname{diag}(\mathrm{i},-\mathrm{i})</span> 和 <span class="tex-math">b=\left(\begin{smallmatrix}0&amp;-1\\1&amp;0\end{smallmatrix}\right)</span> 即得 <span class="tex-math">Q_8</span> 的矩阵模型。</p>
<h3 class="unnumbered" id="阶为-p3其中-p-为奇素数">阶为 <span class="tex-math">p^3</span>，其中 <span class="tex-math">p</span> 为奇素数</h3>
<p>交换群有 <span class="tex-math">C_{p^3},C_{p^2}\times C_p,C_p^3</span> 三类。若 <span class="tex-math">G</span> 非交换，则 <span class="tex-math">|Z(G)|=p</span> 且 <span class="tex-math">G/Z(G)\cong C_p^2</span>。下面两个情形各给出一个群。</p>
<p><strong>无 <span class="tex-math">p^2</span> 阶元。</strong> 取商群一组基的提升 <span class="tex-math">a,b</span>，令 <span class="tex-math">c=a^{-1}b^{-1}ab</span>。若 <span class="tex-math">c=1</span> 则 <span class="tex-math">G</span> 交换，故 <span class="tex-math">c</span> 生成中心。有 <span class="tex-math tex-display">a^p=b^p=c^p=1,\qquad ac=ca,\quad bc=cb,\quad ab=bac .</span> 每个词都能化为 <span class="tex-math">a^i b^j c^k</span>。在 <span class="tex-math">\mathbb F_p</span> 上取三阶上三角幺幂矩阵群，用 <span class="tex-math">I+E_{12},I+E_{23},I+E_{13}</span> 依次实现 <span class="tex-math">a,b,c</span>。此群有 <span class="tex-math">p^3</span> 个元素，由 <span class="tex-math">(I+N)^p=I+N^p=I</span> 知每个非单位元的阶均为 <span class="tex-math">p</span>。</p>
<p><strong>有 <span class="tex-math">p^2</span> 阶元。</strong> 取 <span class="tex-math">|a|=p^2</span>，则 <span class="tex-math">\langle a\rangle</span> 正规。取 <span class="tex-math">b</span> 的像生成商群，写 <span class="tex-math">b^{-1}ab=a^r</span>，则 <span class="tex-math">r^p\equiv1\pmod {p^2}</span> 且 <span class="tex-math">r\not\equiv1\pmod{p^2}</span>。先模 <span class="tex-math">p</span> 得 <span class="tex-math">r\equiv1</span>，再写 <span class="tex-math">r=1+tp</span>，把 <span class="tex-math">b</span> 换成 <span class="tex-math">b^j</span>，其中 <span class="tex-math">jt\equiv1\pmod p</span>，可设 <span class="tex-math">r=1+p</span>。由 <span class="tex-math">b^p=a^{pu}</span> 和 <span class="tex-math tex-display">\sum_{k=0}^{p-1}(1+p)^k\equiv p+p\binom p2\equiv p\pmod {p^2}</span> 可知 <span class="tex-math">d=ba^{-u}</span> 满足 <span class="tex-math">d^p=1</span>。故群为 <span class="tex-math">\langle a,d\mid a^{p^2}=d^p=1,\ d^{-1}ad=a^{1+p}\rangle</span>，由半直积实现。 <span class="exam-errata">（勘误：原笔记本节开头把“有”和“无”两个条件写反了，以上按后面的证明整理。）</span> 取 <span class="tex-math">p=3</span> 即得全部五个 <span class="tex-math">27</span> 阶群。</p>
</div>

## 12、20、28、44 阶群

<div class="exam-body" v-pre>
<p>先看 <span class="tex-math">4q</span> 阶且 <span class="tex-math">q=3,5,7,11</span>。若 <span class="tex-math">n_q=1</span>，写成 <span class="tex-math">C_q\rtimes H</span>，<span class="tex-math">|H|=4</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">H=C_4</span> 时，可取平凡作用、取逆作用。若 <span class="tex-math">4\mid q-1</span>，还可取像为四阶群的作用，此时 <span class="tex-math">q=5</span>，取 <span class="tex-math">r=2</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">H=V</span> 时，非平凡像只能是二阶群，改选基可令一个基向量取逆，另一个恒等。结果为 <span class="tex-math">D_q\times C_2\cong D_{2q}</span>。</p>
</dd>
</dl>
<p>这四种共同的结果为 <span class="tex-math">C_{4q},C_q\rtimes_{-1}C_4,C_2\times C_{2q},D_{2q}</span>。<span class="tex-math">20</span> 阶再加 <span class="tex-math">C_5\rtimes_2 C_4</span>。两个非平凡的 <span class="tex-math">C_4</span> 作用可用作用核的大小区分。</p>
<p>仅 <span class="tex-math">q=3</span> 时还可能有 <span class="tex-math">n_3=4</span>。取三阶子群 <span class="tex-math">P</span>，<span class="tex-math">G</span> 在四个左陪集 <span class="tex-math">G/P</span> 上的作用核为各共轭子群之交，因 <span class="tex-math">P</span> 不正规而平凡。于是 <span class="tex-math">G</span> 同构于 <span class="tex-math">S_4</span> 的指数二子群 <span class="tex-math">A_4</span>。也可看成 <span class="tex-math">V\rtimes C_3</span>，其中三阶元轮换 <span class="tex-math">V</span> 的三个非单位元。 <span class="exam-errata">（勘误：原笔记开头的 Sylow 计数漏列了 <span class="tex-math">n_2=n_3=1</span>，直积情形也要计入。）</span></p>
</div>

## 18、45、50 阶群

### 18 与 50 阶

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">|G|=2p^2</span>，<span class="tex-math">p=3</span> 或 <span class="tex-math">5</span>。<span class="tex-math">n_p=1</span>，故 <span class="tex-math">G=P\rtimes C_2</span>。当 <span class="tex-math">P=C_{p^2}</span> 时，<span class="tex-math">r^2\equiv1\pmod{p^2}</span> 只有 <span class="tex-math">\pm1</span> 两解，给出 <span class="tex-math">C_{2p^2},D_{p^2}</span>。当 <span class="tex-math">P=C_p^2</span> 时，作用矩阵 <span class="tex-math">T</span> 满足 <span class="tex-math">T^2=I</span>。由于 <span class="tex-math">p</span> 为奇数，<span class="tex-math">t^2-1</span> 分解成互异的一次因子，<span class="tex-math">T</span> 可对角化。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">作用矩阵</th>
<th style="text-align: left;">所得群</th>
<th style="text-align: left;">二阶元个数</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">I</span></td>
<td style="text-align: left;"><span class="tex-math">C_p\times C_{2p}</span></td>
<td style="text-align: left;"><span class="tex-math">1</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">\operatorname{diag}(1,-1)</span></td>
<td style="text-align: left;"><span class="tex-math">C_p\times D_p</span></td>
<td style="text-align: left;"><span class="tex-math">p</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">-I</span></td>
<td style="text-align: left;"><span class="tex-math">C_p^2\rtimes_{-I}C_2</span></td>
<td style="text-align: left;"><span class="tex-math">p^2</span></td>
</tr>
</tbody>
</table>
</div>
<p>表中计数来自 <span class="tex-math">(v,1)^2=(v+Tv,0)</span>，其中第二坐标用加法记。两个阶数各得五类。</p>
</div>

### 45 阶

<div class="exam-body" v-pre>
<p><span class="tex-math">n_3\mid5</span> 且 <span class="tex-math">n_3\equiv1\pmod3</span>，同样 <span class="tex-math">n_5\mid9</span> 且 <span class="tex-math">n_5\equiv1\pmod5</span>。两者均为一。两个正规子群的交换子属于交，故它们逐元交换，只得 <span class="tex-math">C_{45},C_3\times C_{15}</span>。</p>
</div>

## 24 阶群

<div class="exam-body" v-pre>
<p>按 Sylow 子群的正规性分为三种互不重叠的情形。</p>
<h3 class="unnumbered" id="第一种n_21">第一种，<span class="tex-math">n_2=1</span></h3>
<p>写 <span class="tex-math">G=N\rtimes C_3</span>。五个八阶群各给出一个直积 <span class="tex-math">N\times C_3</span>。对于 <span class="tex-math">C_8,C_2\times C_4,D_4</span>，自同构群的阶分别为 <span class="tex-math">4,8,8</span>，没有非平凡三阶作用。另有以下两类。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">N=C_2^3</span>。因 <span class="tex-math">t^3-1=(t-1)(t^2+t+1)</span>，非平凡三阶变换分解为一维恒等块和一个二维不可约块。于是 <span class="tex-math">G\cong C_2\times A_4</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">N=Q_8</span>。<span class="tex-math">\operatorname{Aut}(Q_8)\cong S_4</span> 中三阶子群共轭。取 <span class="tex-math">i\mapsto j\mapsto k\mapsto i</span> 得唯一非平凡半直积，同构于 <span class="tex-math">\operatorname{SL}_2(\mathbb F_3)</span>。</p>
</dd>
</dl>
<p>后一同构可直接验证。在 <span class="tex-math">\mathbb F_3</span> 上令 <span class="tex-math tex-display">A=\begin{pmatrix}0&amp;1\\2&amp;0\end{pmatrix},\quad
B=\begin{pmatrix}2&amp;2\\2&amp;1\end{pmatrix},\quad
U=\begin{pmatrix}1&amp;1\\0&amp;1\end{pmatrix}.</span> 有 <span class="tex-math">A^2=B^2=-I,\ AB=-BA</span>。<span class="tex-math">U</span> 的阶为三，共轭保持 <span class="tex-math">\{\pm I,\pm A,\pm B,\pm AB\}</span> 且作用非平凡。生成的群有 <span class="tex-math">24</span> 个元素，而 <span class="tex-math">\operatorname{SL}_2(\mathbb F_3)</span> 的阶为 <span class="tex-math">(9-1)(9-3)/2=24</span>。</p>
<h3 class="unnumbered" id="第二种n_31-且-n_21">第二种，<span class="tex-math">n_3=1</span> 且 <span class="tex-math">n_2&gt;1</span></h3>
<p>写 <span class="tex-math">G=C_3\rtimes H</span>。<span class="tex-math">H</span> 对 <span class="tex-math">C_3</span> 的作用满射到 <span class="tex-math">C_2</span>，由指数二的核 <span class="tex-math">K</span> 决定。下表每行代表一个群。表中 <span class="tex-math">D_4=\langle r,s\mid r^4=s^2=1,\ srs=r^{-1}\rangle</span>，<span class="tex-math">C_2\times C_4</span> 的生成元依次为 <span class="tex-math">u,v</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"><span class="tex-math">H</span></th>
<th style="text-align: left;"><span class="tex-math">K</span></th>
<th style="text-align: left;">描述</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">C_8</span></td>
<td style="text-align: left;"><span class="tex-math">C_4</span></td>
<td style="text-align: left;"><span class="tex-math">C_3\rtimes_{-1}C_8</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2\times C_4</span></td>
<td style="text-align: left;"><span class="tex-math">\langle v\rangle</span></td>
<td style="text-align: left;"><span class="tex-math">S_3\times C_4</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2\times C_4</span></td>
<td style="text-align: left;"><span class="tex-math">\langle u,v^2\rangle</span></td>
<td style="text-align: left;"><span class="tex-math">(C_3\rtimes_{-1}C_4)\times C_2</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">D_4</span></td>
<td style="text-align: left;"><span class="tex-math">\langle r\rangle</span></td>
<td style="text-align: left;"><span class="tex-math">D_{12}</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">D_4</span></td>
<td style="text-align: left;"><span class="tex-math">\langle r^2,s\rangle</span></td>
<td style="text-align: left;"><span class="tex-math">r</span> 取逆，<span class="tex-math">s</span> 恒等</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2^3</span></td>
<td style="text-align: left;"><span class="tex-math">V</span></td>
<td style="text-align: left;"><span class="tex-math">S_3\times V</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">Q_8</span></td>
<td style="text-align: left;"><span class="tex-math">\langle i\rangle</span></td>
<td style="text-align: left;"><span class="tex-math">i</span> 恒等，<span class="tex-math">j</span> 取逆</td>
</tr>
</tbody>
</table>
</div>
<p>对于 <span class="tex-math">C_2\times C_4</span>，两个循环核可由 <span class="tex-math">v\mapsto uv</span> 互换。对于 <span class="tex-math">D_4</span>，两个非循环核由 <span class="tex-math">s\mapsto rs</span> 互换。<span class="tex-math">Q_8</span> 的三个循环核在自同构下等价。不同列法可由 Sylow 子群的类型和 <span class="tex-math">K=C_H(C_3)</span> 的类型区别。最后一行也可写成 <span class="tex-math tex-display">\langle w,z\mid w^{12}=1,\ z^2=w^6,\ zwz^{-1}=w^{-1}\rangle .</span></p>
<h3 class="unnumbered" id="第三种n_23-且-n_34">第三种，<span class="tex-math">n_2=3</span> 且 <span class="tex-math">n_3=4</span></h3>
<p>共轭置换四个 Sylow <span class="tex-math">3</span> 子群得到 <span class="tex-math">\varphi:G\to S_4</span>，核包含在六阶正规化子中。核的阶若被三整除，则其中的三阶子群在核中唯一，从而在 <span class="tex-math">G</span> 中正规，矛盾。若核为二阶，像为 <span class="tex-math">A_4</span>，其中正规四元子群的原像是正规八阶子群，也矛盾。故 <span class="tex-math">\varphi</span> 单射，<span class="tex-math">G\cong S_4</span>。三个情形共 <span class="tex-math">7+7+1=15</span> 类。</p>
</div>

## 40 阶群

<div class="exam-body" v-pre>
<p><span class="tex-math">n_5=1</span>，故 <span class="tex-math">G=C_5\rtimes H</span>，<span class="tex-math">|H|=8</span>。作用像为 <span class="tex-math">\operatorname{Aut}(C_5)\cong C_4</span> 的子群。沿用上节的 <span class="tex-math">H</span> 和生成元，下表列出各个像对应的核。每个核给出一类，横线表示不存在。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"><span class="tex-math">H</span></th>
<th style="text-align: left;">平凡像</th>
<th style="text-align: left;">二阶像</th>
<th style="text-align: left;">四阶像</th>
<th style="text-align: right;">类数</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">C_8</span></td>
<td style="text-align: left;"><span class="tex-math">H</span></td>
<td style="text-align: left;"><span class="tex-math">C_4</span></td>
<td style="text-align: left;"><span class="tex-math">C_2</span></td>
<td style="text-align: right;">3</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2\times C_4</span></td>
<td style="text-align: left;"><span class="tex-math">H</span></td>
<td style="text-align: left;"><span class="tex-math">\langle v\rangle,\ \langle u,v^2\rangle</span></td>
<td style="text-align: left;"><span class="tex-math">\langle u\rangle</span></td>
<td style="text-align: right;">4</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">C_2^3</span></td>
<td style="text-align: left;"><span class="tex-math">H</span></td>
<td style="text-align: left;"><span class="tex-math">V</span></td>
<td style="text-align: left;">—</td>
<td style="text-align: right;">2</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">D_4</span></td>
<td style="text-align: left;"><span class="tex-math">H</span></td>
<td style="text-align: left;"><span class="tex-math">\langle r\rangle,\ \langle r^2,s\rangle</span></td>
<td style="text-align: left;">—</td>
<td style="text-align: right;">3</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">Q_8</span></td>
<td style="text-align: left;"><span class="tex-math">H</span></td>
<td style="text-align: left;"><span class="tex-math">\langle i\rangle</span></td>
<td style="text-align: left;">—</td>
<td style="text-align: right;">2</td>
</tr>
</tbody>
</table>
</div>
<p>平凡像列全是直积。二阶像列令核外各元对 <span class="tex-math">C_5</span> 取逆，论证与 <span class="tex-math">24</span> 阶的第二种相同。四阶像列令 <span class="tex-math">C_8</span> 的生成元或 <span class="tex-math">v</span> 作用为 <span class="tex-math">x\mapsto x^2</span>，另一种生成方式由生成元取逆得到。若 <span class="tex-math">u</span> 也作用为取逆，可换成 <span class="tex-math">uv^2</span> 使其作用平凡。其他三个 <span class="tex-math">H</span> 的交换化的指数为二，无法满射到 <span class="tex-math">C_4</span>。共 <span class="tex-math">5+7+2=14</span> 类。 <span class="exam-errata">（勘误：原笔记把八阶补群误写为 Sylow <span class="tex-math">5</span> 子群，应为 Sylow <span class="tex-math">2</span> 子群。）</span></p>
</div>

## 30 与 42 阶群

### 30 阶

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">n_3=10,n_5=6</span> 同时成立，三阶元和五阶元已有 <span class="tex-math">20+24</span> 个，不可能。至少一个 Sylow 子群正规，故可与另一个生成十五阶子群。这是指数二的正规循环群。<span class="tex-math">C_2</span> 对两个特征因子 <span class="tex-math">C_3,C_5</span> 分别可作恒等或取逆，得到 <span class="tex-math tex-display">C_{30},\qquad S_3\times C_5,\qquad D_5\times C_3,\qquad D_{15}.</span></p>
</div>

### 42 阶

<div class="exam-body" v-pre>
<p><span class="tex-math">n_7=1</span>，<span class="tex-math">n_3=1</span> 或 <span class="tex-math">7</span>。前者有正规 <span class="tex-math">C_{21}</span>，如上得到 <span class="tex-math tex-display">C_{42},\qquad S_3\times C_7,\qquad D_7\times C_3,\qquad D_{21}.</span> 后者取三阶子群 <span class="tex-math">P</span>，则 <span class="tex-math">H=N_G(P)</span> 的阶为六，<span class="tex-math">G=C_7\rtimes H</span>。<span class="tex-math">P</span> 对 <span class="tex-math">C_7</span> 的作用非平凡，否则 <span class="tex-math">C_7</span> 也正规化 <span class="tex-math">P</span>。作用的目标群为循环群 <span class="tex-math">C_6</span>，而 <span class="tex-math">S_3</span> 的交换化只有二阶，故 <span class="tex-math">H=C_6</span>。作用像可为三阶或六阶，得到 <span class="tex-math tex-display">C_7\rtimes_2 C_6\cong(C_7\rtimes_2 C_3)\times C_2,\qquad
C_7\rtimes_3 C_6 .</span> <span class="exam-errata">（勘误：原笔记称后一群有六个二阶元。设 <span class="tex-math">x,y</span> 的阶分别是七、六，任一二阶元在商群中的像必为 <span class="tex-math">y^3</span> 的像。后一群的 <span class="tex-math">y^3</span> 对 <span class="tex-math">x</span> 取逆，故七个 <span class="tex-math">x^iy^3</span> 都是二阶元。前一群只有一个二阶元。）</span></p>
</div>
