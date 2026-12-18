---
title: "2025 年春季学期热力学与统计物理（A）期中试卷"
---

# 2025 年春季学期热力学与统计物理（A）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2025-spring-midterm-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2025-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2025-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>天然橡胶是一种高分子材料，其力学性质主要由熵改变驱动的。实验上发现在保持拉力 <span class="tex-math">f</span> 不变时，橡胶棒长度 <span class="tex-math">L</span> 随温度 <span class="tex-math">T</span> 增加而减小，这种现象被称为 Gough-Joule 效应 [提示：系统对外做的元功表达式为 <span class="tex-math">dW=-fdL</span>。]</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用热力学系统的稳定性条件，证明达到热力学平衡态后 <span class="tex-math">\left(\frac{\partial S}{\partial T}\right)_L&gt;0</span> 以及 <span class="tex-math">\left(\frac{\partial f}{\partial L}\right)_T&gt;0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用 Gough-Joule 效应判断保持温度不变时，橡胶棒的熵是棒长 <span class="tex-math">L</span> 增函数还是减函数？熵和拉力 <span class="tex-math">f</span> 的关系呢？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用 Gough-Joule 效应解释快速（即绝热）拉伸橡胶棒时温度升高这个现象。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>假设橡胶棒的拉力和长度的关系可以近似为 <span class="tex-math">f=AT\left(\frac{L}{L_0}-\frac{L_0^2}{L^2}\right)</span>，其中 <span class="tex-math">A&gt;0</span> 为常数，<span class="tex-math">L_0=L_0(T)</span> 是外力为零时的自然长度，并且拉力为零时的热容为 <span class="tex-math">C(T)</span>，求熵的表达式 <span class="tex-math">S(T,L)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>Grüneisen 常数，也被称为 Grüneisen 参数、Grüneisen 比例等，是德国物理学家 Eduard Grüneisen 为了描述声子对晶格热膨胀系数的贡献而引入的一个无量纲参数，其原始定义是 <span class="tex-math">\Gamma=V\left(\frac{\partial p}{\partial U}\right)_V</span>。其后在包括流体、高压系统和宇宙学等众多不同领域都有应用。为了适应不同情况，科学家引入了很多号称是互相等价的表达式。下面是从各种文献中摘抄出来的几个表达式，请验证这些表达式是否都和原始表达式等价。如果有不等价的，请列出不等价式子的标号。</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">① <span class="tex-math">\dfrac{\alpha V}{\kappa_TC_V}</span></td>
<td style="text-align: left;">② <span class="tex-math">\dfrac{1}{\kappa_ST}\Big(\dfrac{\partial T}{\partial p}\Big)_S</span></td>
</tr>
<tr>
<td style="text-align: left;">③ <span class="tex-math">V\Big(\dfrac{\partial S}{\partial V}\Big)_T\Big/\Big(\dfrac{\partial S}{\partial T}\Big)_V</span></td>
<td style="text-align: left;">④ <span class="tex-math">\dfrac{\alpha}{C_p}</span></td>
</tr>
</tbody>
</table>
</div>
<p>其中 <span class="tex-math">\alpha=\frac1V\left(\frac{\partial V}{\partial T}\right)_p</span>，<span class="tex-math">\kappa_T=-\frac1V\left(\frac{\partial V}{\partial p}\right)_T</span> 和 <span class="tex-math">\kappa_S=-\frac1V\left(\frac{\partial V}{\partial p}\right)_S</span> 分别是膨胀系数，等温压缩系数和绝热压缩系数。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>在 <span class="tex-math">T</span>-<span class="tex-math">p</span> 相图上，气液相变的边界线终止于临界点 <span class="tex-math">T_c,p_c</span>。临界点之外的区间（<span class="tex-math">T&gt;T_c</span>，<span class="tex-math">p&gt;p_c</span>）称为超临界区，通常认为在超临界区气体和液体不可区分，统称为超临界流体。最近有物理学家提出在超临界区还可以进一步分为类气体和类液体区间，二者的边界被称为 Widom 线，由等压热容的极大值决定。利用 van der Waals（vdW）流体来研究 Widom 线。假设一摩尔 vdW 流体的状态方程为 <span class="tex-math tex-display">\Big(p+\frac{a}{V^2}\Big)(V-b)=RT</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用 <span class="tex-math">a,b</span> 表示临界点位置 <span class="tex-math">T_c</span>，<span class="tex-math">p_c</span> 和 <span class="tex-math">V_c</span>，并证明以 <span class="tex-math">p_c</span>、<span class="tex-math">V_c</span> 和 <span class="tex-math">T_c</span> 为压强、体积和温度单位时，vdW 状态方程可以统一写成如下无量纲形式 <span class="tex-math tex-display">\Big(p+\frac{3}{V^2}\Big)\Big(V-\frac13\Big)=\frac{8T}{3}</span> 以下计算均在无量纲形式下进行。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当压强趋于零时，流体等容热容为常数 <span class="tex-math">C</span>。求在超临界区等压热容的表达式。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>保持温度 <span class="tex-math">T</span> 不变，在超临界区求 <span class="tex-math">C_p</span> 极大时的压强值，由此得到 Widom 线的表达式。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在非常靠近临界点时，可以用热力学方法求出 vdW 流体的气液边界线的斜率为 4。利用上小题结果，是否可以把 Widom 线看成是气液边界线的延续？</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>二氧化碳分子可以溶于水中形成溶液。当溶液中二氧化碳的浓度为 <span class="tex-math">x</span> 时，其化学势为 <span class="tex-math">\mu^s(T,p,x)=\mu^c(T,p)+RT\ln x</span>，其中 <span class="tex-math">\mu^c(T,p)</span> 为温度为 <span class="tex-math">T</span>，压强为 <span class="tex-math">p</span> 时的溶液中二氧化碳的标准化学势。<span class="tex-math">\mu^c</span> 随压强变动比较小。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算气体状态下二氧化碳的化学势随压强的变化，假设气体状态的二氧化碳可以当作理想气体。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求二氧化碳的溶解度（即二氧化碳气体和溶液共存时的溶液浓度）和压强的关系。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用这个结果解释打开一个密封的汽水瓶时会有气泡从汽水中冒出来这个现象。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>考虑磁场对水的相变温度的影响。外加磁场后，Gibbs 自由能改变量为 <span class="tex-math">dG=-SdT+Vdp-\mu_0VMdH</span>，其中 <span class="tex-math">S</span> 为熵，<span class="tex-math">T</span> 为温度，<span class="tex-math">p</span> 为压强，<span class="tex-math">H</span> 为外加磁场强度，<span class="tex-math">M</span> 为磁矩密度，<span class="tex-math">V</span> 为系统体积。在标准条件（温度约为零摄氏度、压强约为标准大气压）附近，水为具有抗磁性，<span class="tex-math">M=\chi H</span>。固、液和气相时磁化率 <span class="tex-math">\chi</span> 分别为 <span class="tex-math">\chi_i</span>，<span class="tex-math">i=S,L,G</span>。<span class="tex-math">\chi_i</span> 可近似看成常数，并且 <span class="tex-math">\chi_i&lt;0</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设冰和水的摩尔体积 <span class="tex-math">V_S</span> 和 <span class="tex-math">V_L</span>，以及熔化潜热 <span class="tex-math">L_{SL}</span> 为常数。保持压强不变时，求冰的熔点改变量 <span class="tex-math">\Delta T</span> 和磁场 <span class="tex-math">H</span> 的关系，准确到 <span class="tex-math">H</span> 的最低阶非零项。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>假设水蒸汽可以看成为理想气体，并且相变潜热均可视为常数。求水三相点的温度改变量 <span class="tex-math">\Delta T</span> 和磁场的关系，同样准确到 <span class="tex-math">H</span> 的最低阶非零项。</p>
</dd>
</dl>
</dd>
</dl>
</div>
