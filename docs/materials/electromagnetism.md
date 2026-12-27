---
pageClass: material-page
title: "电磁学 C 期中复习导读"
---

# 电磁学 C 期中复习导读

<div class="exam-links">

[全部资料](/materials/) · [电磁学（A/B/C/H）](/physics/electromagnetism/) · [下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/guides/pdf/electromagnetism.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/guides/electromagnetism.tex)

</div>

> **导读**　用 2021 年秋期中卷对照球对称性、导体空腔和电容器中介质的两种放法。 本站按历年试卷编写，题号对应文中链接的版本。

<div class="exam-body" v-pre>
<p>为什么有的空腔里电场处处相同，有的空腔却要先算内壁电荷？打开 <a href="../physics/electromagnetism/2021-fall-midterm-c">2021 年秋季电磁学 C 期中卷</a>，对照第二、四题，先圈出题干中的「均匀带电球体」和「导体」。材料决定了第一步怎么做。</p>
</div>

## 先看对称性，再选高斯面

<div class="exam-body" v-pre>
<p><strong>第六题先练球对称。</strong> 电荷密度 <span class="tex-math">\rho=Ar</span> 只随半径变化，球心相同的球面上场强大小相等，电场沿径向。取半径为 <span class="tex-math">r</span> 的高斯球面，在球内有</p>
<p><span class="tex-math tex-display">4\pi r^2 E_r
=\frac{1}{\varepsilon_0}\int_0^r As\cdot 4\pi s^2\,\mathrm{d}s
=\frac{\pi A r^4}{\varepsilon_0}.</span></p>
<p>到球外后，积分上限改为带电球半径 <span class="tex-math">R</span>，左边的 <span class="tex-math">r</span> 仍是观察点到球心的距离。检查两侧的结果在球面上能否接起来。</p>
<p><strong>第二题再看偏心空腔。</strong> 挖去小球后，整体的球对称性消失了。把空腔看成在完整大球上叠加一个密度为 <span class="tex-math">-\rho</span> 的小球。记 <span class="tex-math">\mathbf a</span> 从大球球心指向空腔中心，<span class="tex-math">\mathbf r</span> 从大球球心指向腔内任一点。两个均匀带电球的内部场相加，得到</p>
<p><span class="tex-math tex-display">\mathbf E
=\frac{\rho}{3\varepsilon_0}\left[\mathbf r-(\mathbf r-\mathbf a)\right]
=\frac{\rho\mathbf a}{3\varepsilon_0}.</span></p>
<p>结果与观察点无关。让两球同心，场强也应随之降为零。</p>
</div>

## 导体有空腔，先算每面带多少电

<div class="exam-body" v-pre>
<p><strong>第四题的关键是把高斯面画在金属内部。</strong> 静电平衡时，金属内部场强为零。分别包围两个空腔，内壁总电荷就分别是 <span class="tex-math">-q_1</span>、<span class="tex-math">-q_2</span>。导体整体中性，外表面共带 <span class="tex-math">q_1+q_2</span>。求远处电荷对导体的作用力时，再用题设的远距离条件做近似。</p>
<p>容易混淆的是零场区域。腔内有点电荷，金属内部的零场条件不能直接套到腔内。</p>
</div>

## 电容器加介质，先看开关

<div class="exam-body" v-pre>
<p>卷中两道题都标作「五」。忽略边缘效应，设 <span class="tex-math">\varepsilon</span> 为介质的绝对介电常数。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>第一道「五」给定极板自由电荷面密度。</strong> 均匀线性各向同性介质充满板间时，先由 <span class="tex-math">D=\sigma</span> 求出 <span class="tex-math">E=\sigma/\varepsilon</span>，再由 <span class="tex-math">P=D-\varepsilon_0 E</span> 求极化强度。靠近正极板的介质表面带负极化电荷。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>第二道「五」只填左半边。</strong> 左右两区跨接同一对极板，按并联处理。极板总面积为 <span class="tex-math">S</span>、间距为 <span class="tex-math">d</span> 时，<span class="tex-math">C=(\varepsilon+\varepsilon_0)S/(2d)</span>。接通理想电源时电压 <span class="tex-math">V</span> 固定，断开后极板总电荷量 <span class="tex-math">Q</span> 固定。分别用 <span class="tex-math">CV^2/2</span> 和 <span class="tex-math">Q^2/(2C)</span> 算储能。</p>
</dd>
</dl>
<p><strong>做完自查。</strong> 断开开关后插入介质，电容增大。两区的场强都等于当时的板间电压除以 <span class="tex-math">d</span>，都会变小。极板上的自由电荷仍可在左右两区间重新分布。</p>
<p>想再练一道带参考解答的题，可以做 <a href="../physics/electromagnetism/2023-fall-midterm">2023 年秋季期中卷第二题</a>。这份卷未注明班型。先画出同心导体球与球壳相连前后有电场的区域，再用 <a href="../physics/electromagnetism/2023-fall-midterm-with-answers">逐题解答</a> 核对储能的变化。</p>
</div>
