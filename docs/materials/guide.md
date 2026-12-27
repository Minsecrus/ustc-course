---
pageClass: material-page
title: "代数学基础专题练习导读"
---

# 代数学基础专题练习导读

<div class="exam-links">

[全部资料](/materials/) · [代数学基础](/math/basic-algebra/) · [下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/guides/pdf/guide.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/guides/guide.tex)

</div>

> **导读**　用历年试题串起初等数论、原根与二次剩余、多项式、环与域四个专题。 本站按历年试卷编写，题号对应文中链接的版本。

<div class="exam-body" v-pre>
<p>想先找出自己卡在哪一步，可以从 <a href="../math/basic-algebra/2025-fall-final">2025 年秋季期末 A 卷</a> 选做第一题、第二题第 2 问、第四题第 2 和第 3 问。它们分别考查整数解、原根、多项式约化和有限域。做完再看<a href="../math/basic-algebra/2025-fall-final-answers">参考解答</a>，选下面相应的专题补练。</p>
<p>这份导读沿用 2025 年秋季《代数学基础》往年题精选（纯试题版）的四个专题。那一版按调整后的 2 学分课程选题，略去了循环群和对称群。下列练习由本站从历年试卷中另行选取，复习范围请以当学期课程要求为准。</p>
</div>

## 一、初等数论

<div class="exam-body" v-pre>
<p><strong>从找到一组解到写出全部解。</strong> 先做 <a href="../math/basic-algebra/2021-fall-final">2021 年秋季期末回忆版第 1 题第 1 问</a>，用辗转相除法求最大公因子，再逐行回代。接着做 <a href="../math/basic-algebra/2024-fall-midterm-1">2024 年秋季期中第一套第 1 题</a>，练习如何从一组整数解得到所有正整数解。</p>
<p><strong>自测</strong>　把你写出的通解代回方程，含参数的两项能否抵消？再取任意两组解作差，试着说明为什么参数每次增加 1 就能走到下一组解。最后用两个正数条件分别限制参数，核对端点是否应该取到。</p>
<p><a href="../math/basic-algebra/2024-fall-midterm-1-answers">核对 2024 年期中解答</a></p>
</div>

## 二、原根与二次剩余

<div class="exam-body" v-pre>
<p><strong>先看模数，再选判据。</strong> <a href="../math/basic-algebra/2024-fall-final">2024 年秋季期末第 7 题第 1、2 问</a> 把勒让德符号和原根放在了一起。做完计算后，把 <span class="tex-math">257-1</span> 分解成素数幂，再解释为什么在这里判断二次非剩余就能判断原根。</p>
<p><strong>自测</strong>　把模数换成 7。列出模 7 的非零平方，再逐个检查剩下的数的乘法阶。你能找到一个二次非剩余，它的阶却小于 6 吗？回到上一题，指出证明在哪一步用到了 <span class="tex-math">256=2^8</span>。</p>
<p>想继续比较素数与合数模数，可以做 <a href="../math/basic-algebra/2025-fall-final">2025 年秋季期末 A 卷第 7 题前 3 问</a>。尝试解释两个勒让德符号的乘积为什么会丢失信息，再<a href="../math/basic-algebra/2025-fall-final-answers">核对解答</a>。</p>
</div>

## 三、多项式理论

<div class="exam-body" v-pre>
<p><strong>先问系数在哪个域里。</strong> 并排做 <a href="../math/basic-algebra/2022-fall-final">2022 年秋季期末第 5 题 (c)</a> 与 <a href="../math/basic-algebra/2025-fall-final">2025 年秋季期末 A 卷第 4 题第 2 问</a>。前一道把三次多项式模 2 约化，后一道把四次多项式模 3 约化。两道题都可以从代入域中所有元素开始。</p>
<p><strong>自测</strong>　代入后都找不到根，哪一题已经可以收笔？另一题还要排除哪种次数搭配的因子？试着在 <span class="tex-math">\mathbb{F}_3[x]</span> 中写出一个没有根却可约的四次多项式，再回头检查你的论证。</p>
<p>继续做 <a href="../math/basic-algebra/2021-fall-final">2021 年秋季期末回忆版第 6 题</a>，比较同一个多项式在整数环和各个素域上的分解情况。</p>
</div>

## 四、环与域

<div class="exam-body" v-pre>
<p><strong>把不可约性用在构造上。</strong> 接着做 <a href="../math/basic-algebra/2022-fall-final">2022 年秋季期末第 5 题 (d)</a> 与 <a href="../math/basic-algebra/2025-fall-final">2025 年秋季期末 A 卷第 4 题第 3 问</a>。利用上一步得到的不可约多项式构造商环，分别尝试得到 8 个和 81 个元素。</p>
<p><strong>自测</strong>　设 <span class="tex-math">g</span> 是 <span class="tex-math">\mathbb{F}_p[x]</span> 中的 <span class="tex-math">d</span> 次不可约多项式。先用带余除法说明商环里每个元素都有唯一的次数小于 <span class="tex-math">d</span> 的代表元（包括零多项式），再数出代表元的个数。最后任选一个非零剩余类，用第一节的回代方法求逆。哪一步需要 <span class="tex-math">g</span> 不可约？</p>
<p><a href="../math/basic-algebra/2025-fall-final-answers">核对 2025 年第 4 题解答</a> · <a href="../math/basic-algebra/">查看代数学基础全部试卷</a></p>
</div>
