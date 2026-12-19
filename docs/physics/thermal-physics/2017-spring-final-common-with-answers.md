---
title: "2017 年春季学期热学期末考试公共试题及参考解答"
---

# 2017 年春季学期热学期末考试公共试题及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2017-spring-final-common) / [答案](/physics/thermal-physics/2017-spring-final-common-answers) / **试题+答案** · [下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2017-spring-final-common-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2017-spring-final-common/2017-spring-final-common.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>三维平衡态理想气体的速度分布函数满足麦克斯韦速度分布： <span class="tex-math">f(v_x,v_y,v_z)=\left(\dfrac{m}{2\pi kT}\right)^{\frac32}\mathrm{e}^{\frac{-m}{2kT}(v_x^2+v_y^2+v_z^2)}</span>。 若表面活性物质的分子在液面上作二维自由运动，可以看作处于平衡态的二维气体，其温度为 <span class="tex-math">T</span>，分子质量为 <span class="tex-math">m</span>。试写出二维气体中分子的速度分布和速率分布，并求平均速率 <span class="tex-math">\overline{v}</span>，最概然速率 <span class="tex-math">v_m</span> 和方均根速率 <span class="tex-math">v_s</span>。（15 分）</p>
<p><strong>【解答】</strong> 温度为 <span class="tex-math">T</span> 的二维气体处于平衡态，故满足麦克斯韦速度分布，分子速度分布为 <span class="tex-math tex-display">f(v_x,v_y)\,\mathrm{d}v_x\,\mathrm{d}v_y=\frac{m}{2\pi kT}\mathrm{e}^{-\frac{m}{2kT}(v_x^2+v_y^2)}\,\mathrm{d}v_x\,\mathrm{d}v_y \quad\text{……（4）}</span> 速率分布为 <span class="tex-math tex-display">F(v)\,\mathrm{d}v=\int_0^{2\pi}\frac{m}{2\pi kT}\mathrm{e}^{-\frac{mv^2}{2kT}}v\,\mathrm{d}v\,\mathrm{d}\theta=\frac{m}{kT}\mathrm{e}^{-\frac{mv^2}{2kT}}v\,\mathrm{d}v \quad\text{……（4）}</span> 平均速率为 <span class="tex-math tex-display">\overline{v}=\frac{m}{kT}\int_0^{\infty}\mathrm{e}^{-\frac{mv^2}{2kT}}v^2\,\mathrm{d}v=\sqrt{\frac{\pi kT}{2m}} \quad\text{……（2）}</span> 速率平方的平均值为 <span class="tex-math tex-display">\overline{v^2}=\frac{m}{kT}\int_0^{\infty}\mathrm{e}^{-\frac{mv^2}{2kT}}v^3\,\mathrm{d}v=\frac{2kT}{m} \quad\text{（2）}</span> 因此方均根速率为 <span class="tex-math tex-display">v_s=\sqrt{\overline{v^2}}=\sqrt{\frac{2kT}{m}} \quad\text{……（1）}</span> 最概然速率 <span class="tex-math">v_m</span> 由条件 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}v}\left(\mathrm{e}^{-\frac{mv^2}{2kT}}v\right)=0</span> 确定。由此可得 <span class="tex-math tex-display">v_m=\sqrt{\frac{kT}{m}} \quad\text{……（2）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某人吹出的肥皂泡初始时半径为 <span class="tex-math">R_1</span>，肥皂水的厚度为 <span class="tex-math">d</span>（<span class="tex-math">d\ll R_1</span>），肥皂泡内是温度为 <span class="tex-math">T_1</span> 的理想气体，定容热容量为常数 <span class="tex-math">C_v</span>，而环境温度为 <span class="tex-math">T_0</span>（<span class="tex-math">T_0&lt;T_1</span>），压强为 <span class="tex-math">p_0</span>。已知肥皂水的表面张力系数为 <span class="tex-math">\alpha</span>，传热系数为 <span class="tex-math">\kappa</span>，计算时忽略肥皂水的热容量和厚度的变化，并认为肥皂泡为球形，且传热过程缓慢，系统处于准静态变化过程。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求肥皂泡内的温度与其半径的关系。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求肥皂泡初始时半径减小的速度。</p>
</dd>
</dl>
<p>（10 分）</p>
<p><strong>【解答】</strong> （1）由曲面的压强关系和理想气体方程，有 <span class="tex-math tex-display">p=p_0+\frac{4\alpha}{r}=\frac{\nu RT}{V}</span> 摩尔数 <span class="tex-math">\nu</span> 由初始条件定出： <span class="tex-math tex-display">\nu=\left(p_0+\frac{4\alpha}{R_1}\right)\frac{4\pi R_1^3}{3RT_1}</span> 因而可得温度 <span class="tex-math">T</span> 与半径 <span class="tex-math">r</span> 的关系 <span class="tex-math tex-display">T=C(p_0r^3+4\alpha r^2),\qquad C=\frac{T_1}{p_0R_1^3+4\alpha R_1^2}</span> （2）由傅里叶关系及热力学第一定律 <span class="tex-math tex-display">\frac{\mathrm{d}Q}{\mathrm{d}t}=-\kappa\frac{\mathrm{d}T}{\mathrm{d}x}A=-\kappa\frac{T-T_0}{d}4\pi r^2,\qquad \mathrm{d}Q=C_v\,\mathrm{d}T+p\,\mathrm{d}V</span> 消去 <span class="tex-math">\mathrm{d}Q</span>，代入 <span class="tex-math">T(r)</span>、<span class="tex-math">p(r)</span> 关系，并应用初始条件，有 <span class="tex-math tex-display">C_vC(3p_0R_1^2+8\alpha R_1)\frac{\mathrm{d}r}{\mathrm{d}t}+\left(p_0+\frac{4\alpha}{R_1}\right)4\pi R_1^2\frac{\mathrm{d}r}{\mathrm{d}t}=-\kappa\frac{T_1-T_0}{d}4\pi R_1^2</span> 则 <span class="tex-math tex-display">\frac{\mathrm{d}r}{\mathrm{d}t}=-\kappa\frac{T_1-T_0}{Dd}4\pi R_1^2,\qquad D=C_vC(3p_0R_1^2+8\alpha R_1)+4\pi R_1(p_0R_1+4\alpha)</span> （完整的结果为：） <span class="tex-math tex-display">\frac{\mathrm{d}r}{\mathrm{d}t}=-\frac{4\pi\kappa R_1^3}{d}\,\frac{(T_1-T_0)(p_0R_1+4\alpha)}{C_vT_1(3p_0R_1+8\alpha)+4\pi R_1^2(p_0R_1+4\alpha)^2}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在绝热容器中有 A, B 两种气体，分别占据容器的左、右两边，其定容热容量分别为 <span class="tex-math">C_A</span> 和 <span class="tex-math">C_B</span>；中间由刚性的、可以交换热量的板隔开，开始时 A 和 B 的初始温度分别为 <span class="tex-math">T_A</span> 和 <span class="tex-math">T_B</span>：</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>求系统达到平衡状态时的温度 <span class="tex-math">T_f</span> 和前后的熵变 <span class="tex-math">\Delta S</span>；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>如果将利用某种热机，使得上述的过程成为一个可逆过程，讨论在这种情形下系统达到平衡时的温度 <span class="tex-math">T_f'</span> 和前后的熵变 <span class="tex-math">\Delta S'</span>。</p>
</dd>
</dl>
<p>（15 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/2017-spring-final-common-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> a) 对于整个系统而言显然有 <span class="tex-math tex-display">\Delta Q=\Delta Q_A+\Delta Q_B=0 \quad\text{（1）}</span> 其中 <span class="tex-math tex-display">\Delta Q_A=C_A(T_f-T_A) \quad\text{（2）}\qquad
\Delta Q_B=C_B(T_f-T_B) \quad\text{（3）}</span> 将（2）和（3）代入到（1）式得到 <span class="tex-math tex-display">\Delta Q_A+\Delta Q_B=C_A(T_f-T_A)+C_B(T_f-T_B)=0 \quad\text{（4）}</span> 解得 <span class="tex-math tex-display">T_f=\frac{C_AT_A+C_BT_B}{C_A+C_B} \quad\text{（5）}</span> 熵是广延量，其变化满足 <span class="tex-math tex-display">\Delta S=\Delta S_A+\Delta S_B \quad\text{（6）}</span> 其中 <span class="tex-math tex-display">\Delta S_A=\int\frac{\text{\dj}Q_A}{T}=\int_{T_A}^{T_f}C_A\frac{\mathrm{d}T}{T}=C_A\ln\frac{T_f}{T_A} \quad\text{（7）}</span> <span class="tex-math tex-display">\Delta S_B=\int\frac{\text{\dj}Q_B}{T}=\int_{T_B}^{T_f}C_B\frac{\mathrm{d}T}{T}=C_B\ln\frac{T_f}{T_B} \quad\text{（8）}</span> 将（7）和（8）代入（6）得到 <span class="tex-math tex-display">\Delta S=\Delta S_A+\Delta S_B=C_A\ln\frac{C_AT_A+C_BT_B}{T_A(C_A+C_B)}+C_B\ln\frac{C_AT_A+C_BT_B}{T_B(C_A+C_B)} \quad\text{（9）}</span> b) 若整个系统经历绝热可逆过程，则总熵保持不变，即 <span class="tex-math tex-display">\Delta S=\Delta S_A+\Delta S_B=0 \quad\text{（1）}</span> 在（a）中已经求得 <span class="tex-math tex-display">\Delta S_A=C_A\ln\frac{T_f}{T_A} \quad\text{（2）}\qquad
\Delta S_B=C_B\ln\frac{T_f}{T_B} \quad\text{（3）}</span> 将（2）和（3）代入（1）得 <span class="tex-math tex-display">\Delta S=\Delta S_A+\Delta S_B=C_A\ln\frac{T_f}{T_A}+C_B\ln\frac{T_f}{T_B}=0 \quad\text{（4）}</span> 计算整理后得到 <span class="tex-math tex-display">\left(\frac{T_f}{T_A}\right)^{C_A}\left(\frac{T_f}{T_B}\right)^{C_B}=1 \quad\text{（5）}</span> 得到 <span class="tex-math tex-display">T_f=T_A^{\frac{C_A}{C_A+C_B}}\,T_B^{\frac{C_B}{C_A+C_B}} \quad\text{（6）}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 0℃时的水银的饱和蒸气压为 <span class="tex-math">2.1\times10^{-2}\,\mathrm{Pa}</span>，在 0～15℃范围内水银的汽化热为 <span class="tex-math">3.16\times10^{5}\,\mathrm{J/kg}</span>。水银扩散泵的冷却水温度为 15℃，若此扩散泵不另设水银冷凝陷阱，问此泵所能达到的极限真空度（饱和蒸气压）是多少？如果汽化热数据不变，请问在 <span class="tex-math">-15</span>℃时的极限真空度（饱和蒸气压）是多少？（水银的摩尔质量 200.6 g/mol）</p>
<p>（建议 10 分）</p>
<p><strong>【解答】</strong> 水银扩散泵所能达到的极限真空就是水银蒸气的饱和蒸气压。由克拉柏龙方程有 <span class="tex-math tex-display">\frac{\mathrm{d}p}{\mathrm{d}T}=\frac{L_{V,m}}{T(V_g-V_l)}\approx\frac{L_{V,m}}{TV_g}=\frac{pL_{V,m}}{RT^2}</span> 积分得 <span class="tex-math tex-display">p=p_0\mathrm{e}^{\frac{L_{V,m}}{RT_0}-\frac{L_{V,m}}{RT}}</span> 摩尔汽化热 <span class="tex-math tex-display">L_{V,m}=3.16\times10^5\times200.6\times10^{-3}\,\mathrm{J/mol}=6.34\times10^4\,\mathrm{J/mol}</span> 15℃时极限真空度为 <span class="tex-math">p=9.0\times10^{-2}\,\mathrm{Pa}</span>。</p>
<p><span class="tex-math">-15</span>℃时极限真空度为 <span class="tex-math">p=4.1\times10^{-3}\,\mathrm{Pa}</span>。</p>
</dd>
</dl>
</div>
