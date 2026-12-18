---
title: "2023 年春季学期数值分析期末试卷（回忆版）参考解答"
---

# 2023 年春季学期数值分析期末试卷（回忆版）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-analysis/2023-spring-final) / **答案** / [试题+答案](/math/numerical-analysis/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2023-spring-final-answers.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2023-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>课本 ppt 都有。</p>
<p><strong>注记：</strong>正课的最后一节课会给出一些要求背诵的定理，从这题可以看出，除了背过程，还要背定理本身内容。</p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>注意到最大误差仅可能出现在 <span class="tex-math">-3, -2, 0</span> 这三个点，所以临界情况是这三个点误差相同，列方程就可以解出答案。</p>
<p><strong>注记：</strong>作业 ppt 课本里面都有影子，但是不明显，需要深入理解平时内容。</p>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>把 <span class="tex-math">f</span> 在 <span class="tex-math">2/3</span> 进行带二阶余项的泰勒展开就可以证明。</p>
<p><strong>注记：</strong>这题比较具有技巧，看个人数学分析学的怎么样吧。我反正是花了点时间瞪眼出来的。</p>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>左边视为 <span class="tex-math">F(1)</span>，其中 <span class="tex-math">F(x) = \int_0^x f(x)\,\mathrm{d}x</span>，然后在 <span class="tex-math">0</span> 处泰勒展开，右边每个 <span class="tex-math">f</span> 在 <span class="tex-math">0</span> 处泰勒展开，对比 <span class="tex-math">f^{(k)}(0)</span> 的系数。</p>
<p><strong>注记：</strong>ppt 有类似的影子，但是作业课本基本没涉及。</p>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>第一问考虑带余项的泰勒展开，取前 <span class="tex-math">k+1</span> 项作为 <span class="tex-math">v</span> 即可证明；第二问可以考虑用 <span class="tex-math">\phi - \phi_h</span> 代替 <span class="tex-math">\phi</span> 来证明，注意我这里的 <span class="tex-math">\phi_h</span> 就是所谓取带余项泰勒展开的前 <span class="tex-math">k + 1</span> 项。</p>
<p><strong>注记：</strong>这题纯纯泛函题。</p>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>前三问基本都是泰勒展开证明，记住欧拉格式的定义就可以了；第四问也比较简单，注意不要忘记初值；第五问比较开放，先用 Jordan 标准型考虑，然后自适应调整步长就好了。</p>
<p><strong>注记：</strong>要求理解 ODE 那一块的本质。</p>
</dd>
</dl>
</div>
