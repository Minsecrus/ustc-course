---
title: "2019 年春季学期线性电子线路期末试卷（回忆版）"
---

# 2019 年春季学期线性电子线路期末试卷（回忆版）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2019-spring-final-lin.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2019-spring-final-lin.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2019-spring-final-lin/2019-spring-final-lin.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2019-spring-final-lin.pdf)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>N 型半导体的多数载流子为<span class="blank"></span>，其中空穴浓度随温度升高而<span class="blank"></span>。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>某放大器的电压增益函数为 <span class="tex-math">A_V(S) = \dfrac{5\times 10^5}{(s+5)^2(S+100)}</span>，则增益为<span class="blank"></span>，上截止频率为<span class="blank"></span>，下截止频率为<span class="blank"></span>。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>室温下，在二极管两端加反向电压 0.5 V 时，测得流过二极管的电流为 <span class="tex-math">10\,\mathrm{pA}</span>。若在二极管上加正向电压 <span class="tex-math">0.65\,\mathrm{V}</span>，则流过二极管的电流大小为<span class="blank"></span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>两个放大电路都是由单极三级管基本组态构成。已知它们的电压增益分别为 20 倍和 0.95 倍，则可知它们的接发分别是<span class="blank"></span>，<span class="blank"></span>。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>放大器由性能完全相同的三级组成，各单极电压增压的下截止频率为 <span class="tex-math">100\,\mathrm{Hz}</span>，上截止频率为 <span class="tex-math">20\,\mathrm{kHz}</span>，则放大器总电压增益的下截止频率为<span class="blank"></span>，上截止频率为<span class="blank"></span>。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>理想运放的输入失调电流 <span class="tex-math">\mathrm{I_{os}}</span> 为<span class="blank"></span>，输入阻抗 <span class="tex-math">\mathrm{R_i}</span> 为<span class="blank"></span>。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>某放大电路负载开路时，测得期输出电压为 <span class="tex-math">4\,\mathrm{V}</span>，接上 <span class="tex-math">2\,\mathrm{k}\Omega</span> 负载后，输出电压为 <span class="tex-math">2\,\mathrm{V}</span>，则该放大电路的输出电阻为<span class="blank"></span>。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>已知 BJT 的 <span class="tex-math">\beta = 80, \mathrm{V_{BE}} = 0.7\,\mathrm{V}</span>，饱和时 <span class="tex-math">\mathrm{V_{BC}} = 0.4\,\mathrm{V}</span>。试分析当开关 S 分别置于 1，2，3 个位置时，BJT 工作在哪个区域，并求出集电极电流 <span class="tex-math">\mathrm{I_C}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>J-FET 构成的共栅组态放大电路如图。<span class="tex-math">g_m = 2\,\mathrm{mA/V}, \mathrm{r_{ds}} = 20\,\mathrm{k}\Omega</span>，电路中 <span class="tex-math">\mathrm{R_D} = 2\,\mathrm{k}\Omega, \mathrm{R_S} = 500\,\Omega, \mathrm{R_L} = 2\,\mathrm{k}\Omega</span>。求电压增益、输入阻抗和输出阻抗。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>差分放大电路如图。所有 BJT 参数相同 <span class="tex-math">\mathrm{V_{BE}} = 0.7\,\mathrm{V}, \beta = 50, \mathrm{h_{ie}} = 800\,\Omega, \mathrm{r_c'} = \infty</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求各管集电极电流；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若 <span class="tex-math">V_i = 20\,\mathrm{mV}</span>，求输出电压 <span class="tex-math">V_o</span></p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><span>（图中右下方晶体管原卷标为 <span class="tex-math">T_1</span>，原文如此。）</span></p>
</div>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>右图所示电路所有 BJT 均工作在线性区，放大器满足深度负反馈条件，判断反馈类型并求出闭环增益。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>已知理想运放工作与线性区，求出图 (a)，图 (b) 中 <span class="tex-math">A_V = \dfrac{V_o}{V_i}</span> 的表达式</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2019-spring-final-lin-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>已知运放内部电路共有三个极点，第一个极点的转角频率为 <span class="tex-math">\omega_1 = 10^6\,\mathrm{rad/s}</span>，第二、第三个极点转角频率相同为 <span class="tex-math">\omega_2 = 10^8\,\mathrm{rad/s}</span>，运放的中频开环电压增益为 <span class="tex-math">80\,\mathrm{dB}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出该运放的电压传递函数 <span class="tex-math">A_V(S)</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>运放加纯电阻负反馈网络，求运放电路稳定工作时最大的反馈系数 <span class="tex-math">\mathrm{F_{0max}}</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>运放加纯电阻负反馈网络，要求电路由 <span class="tex-math">45^\circ</span> 的相位裕量，求此时的反馈系数 <span class="tex-math">\mathrm{F_0}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
