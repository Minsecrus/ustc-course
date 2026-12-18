---
title: "2016 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答"
---

# 2016 年秋季学期线性电子线路（B）期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2016-fall-final-b) / **答案** / [试题+答案](/cs/analog-electronics/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2016-fall-final-b-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2016-fall-final-b-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 9-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（原卷手写）增加；基本不变。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（原卷手写）反向截止、反向击穿；反向击穿。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（原卷手写）共基；共基。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">C_e</span>；增加。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">R_1 \parallel R_2</span> 或 <span class="tex-math">5\,\mathrm{k} \parallel 20\,\mathrm{k}</span> 或 <span class="tex-math">4\,\mathrm{k}</span>；消除运放输入偏置电流产生的误差。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（原卷手写）<span class="tex-math">V_o = 5(V_{i2} - V_{i1})</span>；<span class="tex-math">\mathrm{CM1} + 1</span>。</p>
</dd>
</dl>
</div>

## 二、分析与计算

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>原卷仅有手写批注（非完整解答）：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{A}</span> 点上方手写“<span class="tex-math">9\,\mathrm{V}</span>”（其旁另有潦草小字）；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>图右侧手写计算：<span class="tex-math">9 \times \dfrac{2}{2.5} = 9 \times \dfrac{8}{10}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>图下方手写草图：两个 <span class="tex-math">3\,\mathrm{V}</span> 绕组与 <span class="tex-math">\mathrm{D2}</span>、<span class="tex-math">\mathrm{D3}</span> 构成全波整流，<span class="tex-math">\mathrm{B}</span> 点波形为负极性的全波整流脉冲。</p>
</dd>
</dl>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>（原卷手写解答）</p>
<p>1）原卷在图旁手写：<span class="tex-math">-V_{GS} + I_D R = 3\,\mathrm{V}</span>，即 <span class="tex-math">V_{GS} = -3\,\mathrm{V} + I_D R</span>；并画出 <span class="tex-math">I_D</span>–<span class="tex-math">V_{GS}</span> 图解（负载线过 <span class="tex-math">(-3\,\mathrm{V},\,0)</span> 与 <span class="tex-math">(0,\,3/R)</span>，与过 <span class="tex-math">-0.7\,\mathrm{V}</span> 的转移特性曲线相交于工作点；横轴下方另有两段带箭头的区间标注，似为 <span class="tex-math">V_{GS}</span>、<span class="tex-math">V_{GD}</span>，字迹潦草）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>2）由回路方程与饱和区电流公式（<span class="tex-math">I_D = I_R = 0.1\,\mathrm{mA}</span>）： <span class="tex-math tex-display">\begin{cases}
    V_{GS} = -3\,\mathrm{V} + I_D R \\
    I_D = 1 \cdot (V_{GS} + 0.7)^2
  \end{cases}
  \implies \pm\sqrt{0.1} = V_{GS} + 0.7 \implies V_{GS} \approx -1\,\mathrm{V}</span> 代入得 <span class="tex-math">-1\,\mathrm{V} = -3\,\mathrm{V} + 0.1 \cdot R</span>，故 <span class="tex-math tex-display">R \approx \frac{2}{0.1\,\mathrm{mA}} = 20\,\mathrm{k}\Omega</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>原卷仅有手写批注：在图中 <span class="tex-math">\mathrm{T2}</span> 旁标“CC”，<span class="tex-math">\mathrm{T1}</span> 旁标“CE”（字迹潦草）。第 (2) 问原卷无解答。</p>
<p>（整理者注：原卷批注如此；按电路结构，<span class="tex-math">\mathrm{T2}</span> 基极经 <span class="tex-math">C_1</span> 交流接地、信号由发射极输入、集电极输出，似应为共基（CB）组态。）</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（原卷手写标注与解答；第 1）问原卷无解答）</p>
<p>2）原卷在图中标注瞬时极性：<span class="tex-math">\mathrm{T1}</span> 基极 <span class="tex-math">(+)</span>，<span class="tex-math">\mathrm{T1}</span> 集电极（即 <span class="tex-math">\mathrm{T4}</span> 基极）<span class="tex-math">(-)</span>，<span class="tex-math">\mathrm{T4}</span> 发射极旁 <span class="tex-math">(-)</span>，<span class="tex-math">\mathrm{T4}</span> 集电极（即 <span class="tex-math">\mathrm{T5}</span> 基极）<span class="tex-math">(+)</span>，<span class="tex-math">\mathrm{T5}</span> 集电极 <span class="tex-math">(-)</span>；级间反馈支路为 <span class="tex-math">\mathrm{T5}</span> 集电极经 <span class="tex-math">R_f</span>（<span class="tex-math">3\,\mathrm{k}\Omega</span>）至 <span class="tex-math">\mathrm{T1}</span> 基极，反馈线旁标注反馈量 <span class="tex-math">I_f</span>。</p>
<p>3）手写反馈网络草图：<span class="tex-math">I_f</span> 流经 <span class="tex-math">3\,\mathrm{k}</span> 电阻，与 <span class="tex-math">4\,\mathrm{k}</span> 电阻（<span class="tex-math">R_{c5}</span>）并联分流输出电流 <span class="tex-math">I_o</span>；信号源 <span class="tex-math">V_s</span> 串联 <span class="tex-math">1\,\mathrm{k}</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\begin{align*}
  F_I &amp;= \frac{I_f}{I_o} = \frac{4}{7} \\
  A_{If} &amp;= \frac{I_o}{I_i} = \frac{7}{4} \\
  A_{vsf} &amp;= \frac{V_o}{V_s} = \frac{I_o \cdot (6\,\mathrm{k} \parallel 6\,\mathrm{k})}{I_i \cdot 1\,\mathrm{k}\Omega} = \frac{21}{4}
\end{align*}</span></p>
</dd>
</dl>
</div>
