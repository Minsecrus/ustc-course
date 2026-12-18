---
title: "2015 年春季学期热学第三次测验试卷及参考解答"
---

# 2015 年春季学期热学第三次测验试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermal-physics/2015-spring-test3) / [答案](/physics/thermal-physics/2015-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/pdf/2015-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2015-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2015-spring-test3/2015-spring-test3.tex) · [🗂️ 原合集（第 41-44 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/raw/thermal-physics-past-exams-collection-2004-2015.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题 1</span></dt>
<dd>
<p>本题共有如下 10 道小题，均为选择题，每小题 2.5 分。请在每一小题各选项前的()中填上你认为正确的选项。</p>
<p><span style="color: red">[原卷仅收录参考解答，缺少 10 道选择题题干]</span></p>
<p><strong>【解答】</strong> 答案依次为：DCDCB CCDDC。</p>
</dd>
<dt><span>题 2</span></dt>
<dd>
<p>一根长为 <span class="tex-math">2.0\,\mathrm{m}</span>，横截面积为 <span class="tex-math">1.0\times10^{-4}\,\mathrm{m^2}</span> 的管子里储有标准状态的 <span class="tex-math">\mathrm{CO_2}</span> 气体，其中一半 <span class="tex-math">\mathrm{CO_2}</span> 气体的碳原子是放射性同位素 <span class="tex-math">^{14}\mathrm{C}</span>。在初始时刻 <span class="tex-math">t=0</span> 时，放射性 <span class="tex-math">\mathrm{CO_2}</span> 分子密集在管的左侧，普通的 <span class="tex-math">\mathrm{CO_2}</span> 分子则密集在管的右侧，各自分子数密度沿管的方向均匀减小至零。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">t=0</span> 时，管中放射性分子的密度梯度大小为多少？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">t=0</span> 时，每秒有多少个放射性分子通过管子中点的横截面从左侧迁移到右侧？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">t=0</span> 时，每秒通过管子横截面扩散的放射性气体质量是多少？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>此后，气体分子的扩散将持续进行，直到系统达到平衡。请问在后续的扩散中，放射性气体的扩散可视为纯扩散吗？为什么？</p>
</dd>
</dl>
<p>本题要用到 <span class="tex-math">\mathrm{CO_2}</span> 分子尺度的大小，可取为 <span class="tex-math">d=3.67\,\text{\AA}=3.67\times10^{-10}\,\mathrm{m}</span>。</p>
<p><strong>【解答】</strong> (1) 取 <span class="tex-math">x</span> 轴沿管子轴线右边方向，左端为原点。放射性分子总数占全部 <span class="tex-math">\mathrm{CO_2}</span> 分子数一半为 <span class="tex-math tex-display">\begin{equation*}
N_R=\frac12 n_0SL \tag{1}
\end{equation*}</span> 其中 <span class="tex-math">n_0=2.686\,7805(24)\times10^{25}\,\mathrm{m^{-3}}</span>，为理想气体标准状态下分子数密度，为 Loschmidt 数。按题设分子数密度沿管的方向均匀减小至零，则其分子数密度可表示为 <span class="tex-math tex-display">\begin{equation*}
n(x)=\lambda(L-x) \tag{2}
\end{equation*}</span> 其中 <span class="tex-math">-\lambda=\dfrac{\mathrm{d}n}{\mathrm{d}x}</span> 为放射性分子的密度梯度。这样 <span class="tex-math tex-display">\begin{equation*}
N_R=S\int_0^L n(x)\,\mathrm{d}x=\frac12\lambda SL^2 \tag{3}
\end{equation*}</span> 上式与式 (1) 比较即得 <span class="tex-math">t=0</span> 时管中放射性分子数的密度梯度大小为 <span class="tex-math tex-display">\begin{equation*}
\lambda=\frac{n_0}{L}=1.3\times10^{25}\,\mathrm{m^{-4}} \tag{4}
\end{equation*}</span></p>
<p>(2) 由扩散的 Fick 定律，单位时间通过通过（原文如此）管子中点的横截面从左侧迁移到右侧放射性分子数为 <span class="tex-math tex-display">\begin{equation*}
\Delta N=-D\frac{\mathrm{d}n}{\mathrm{d}x}S \tag{5}
\end{equation*}</span> 其中 <span class="tex-math">D</span> 为扩散系数。采用局域平衡近似。利用平衡态理想气体公式可知 <span class="tex-math tex-display">\begin{equation*}
D=\frac13\bar{v}\bar{\lambda}=\frac23\frac{1}{\pi d^2n_0}\sqrt{\frac{kT}{\pi m}} \tag{6}
\end{equation*}</span> 这样 <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
\Delta N&amp;=\frac{n_0}{L}\frac23\frac{1}{\pi d^2n_0}\sqrt{\frac{kT}{\pi m}}\,S=\frac23\frac{1}{\pi d^2L}\sqrt{\frac{RT}{\pi\mu}}\,S\\
&amp;=\frac23\frac{1}{\pi^{3/2}(3.67\times10^{-10})^2\times2.0}\sqrt{\frac{8.31\times273.15}{46\times10^{-3}}}\times1.0\times10^{-4}\,\mathrm{m^2}=9.9\times10^{15}
\end{aligned} \tag{7}
\end{equation*}</span></p>
<p>(3) <span class="tex-math">t=0</span> 时，每秒通过管子横截面扩散的放射性气体质量 <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
\Delta M&amp;=\Delta N m=\frac{\Delta N}{N_A}\mu\\
&amp;=\frac{9.9\times10^{15}}{6.022\times10^{23}}\times46\,\mathrm{g}=7.5\times10^{-7}\,\mathrm{g}
\end{aligned} \tag{8}
\end{equation*}</span></p>
<p>(4) 由式 (6)，扩散系数 <span class="tex-math">D</span> 与分子质量有关，故放射性分子与普通 <span class="tex-math">\mathrm{CO_2}</span> 分子扩散系数不同。这导致在后续的扩散中，放射性分子与普通 <span class="tex-math">\mathrm{CO_2}</span> 分子扩散速度不同，使得管中总分子数密度不再与 <span class="tex-math">t=0</span> 时一样是均匀的，从而压强不再均匀，管中存在压强差，这导致后续的扩散不可视为纯扩散。</p>
</dd>
<dt><span>题 3</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请你简要叙述单元系复相平衡条件。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>物质从液相变为气相是否一定会体积增大并且吸收热量？若是则请简要说明理由，若否则请举出反例。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>关于相平衡曲线斜率的 Clapeyron-Clausius 方程具有广泛应用，请你导出该方程。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 单元系复相平衡条件：热平衡、力学平衡条件、相平衡。</p>
<p>(2) 物质从液相变为气相不一定会体积增大并且吸收热量。反例：气液相变临界点处的相变是连续相变，没有体积的变化，没有吸热、放热。</p>
<p>(3) 在相图的相平衡曲线上取两个相邻的点 <span class="tex-math">(T,p)</span> 和 <span class="tex-math">(T+\mathrm{d}T,p+\mathrm{d}p)</span>，这两点上化学势都相等， <span class="tex-math tex-display">\begin{gather*}
\mu_1(T,p)=\mu_2(T,p)\\
\mu_1(T+\mathrm{d}T,p+\mathrm{d}p)=\mu_2(T+\mathrm{d}T,p+\mathrm{d}p)
\end{gather*}</span> 两式相减得 <span class="tex-math tex-display">\begin{equation*}
\mathrm{d}\mu_1=\mathrm{d}\mu_2 \tag{1}
\end{equation*}</span> 由化学势的定义 <span class="tex-math tex-display">\begin{equation*}
\mu=u-Ts+pv \tag{2}
\end{equation*}</span> 可知其全微分为 <span class="tex-math tex-display">\begin{equation*}
\mathrm{d}\mu=\mathrm{d}u-T\mathrm{d}s-s\mathrm{d}T+p\mathrm{d}v+v\mathrm{d}p \tag{3}
\end{equation*}</span> 将热力学基本方程 <span class="tex-math">T\mathrm{d}s=\mathrm{d}u+p\mathrm{d}v</span> 代入得 <span class="tex-math tex-display">\begin{equation*}
\mathrm{d}\mu=-s\mathrm{d}T+v\mathrm{d}p \tag{4}
\end{equation*}</span> 因而式 (1) 为 <span class="tex-math tex-display">\begin{equation*}
-s_1\mathrm{d}T_1+v_1\mathrm{d}p_1=-s_2\mathrm{d}T_2+v_2\mathrm{d}p_2
\end{equation*}</span> 由此即得 <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}p}{\mathrm{d}T}=\frac{s_2-s_1}{v_2-v_1} \tag{5}
\end{equation*}</span> 这表示相图上相平衡曲线的斜率等于一级相变中摩尔熵和摩尔体积突变量的比率。以 <span class="tex-math">L</span> 表示 <span class="tex-math">1\,\mathrm{mol}</span> 物质相变潜热，则 <span class="tex-math">L=T(s_2-s_1)</span> <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}p}{\mathrm{d}T}=\frac{L}{T(v_2-v_1)} \tag{6}
\end{equation*}</span> 此方程称为 Clapeyron-Clausius 方程。</p>
<p>[Clapeyron-Clausius 方程另一种推导方法] (利用 Carrot（原文如此）定理) 设想某一物质的 1 相在 1、2 两相共存区内经历一可逆 Carrot 微循环，如图所示。<span class="tex-math">\nu\,\mathrm{mol}</span> 某种液体从温度为 <span class="tex-math">T+\mathrm{d}T</span>、压强为 <span class="tex-math">p+\mathrm{d}p</span>，且全部处于 1 相的 A 点出发，先后经过如下四个过程：(1) A <span class="tex-math">\to</span> B，等温加热使之全部变为 2 相；(2) B <span class="tex-math">\to</span> C，绝热微小膨胀，使温度降为 <span class="tex-math">T</span>，压强降为 <span class="tex-math">p</span>；(3) C <span class="tex-math">\to</span> D，在温度 <span class="tex-math">T</span>、压强 <span class="tex-math">p</span> 下等温压缩；(4) D <span class="tex-math">\to</span> A，绝热压缩回到初态 A。由于在绝热膨胀及绝热压缩过程中温度、压强变化 <span class="tex-math">\mathrm{d}T</span>、<span class="tex-math">\mathrm{d}p</span> 均很小，在 <span class="tex-math">p</span>-<span class="tex-math">V</span> 图上可近似以两相共存区中的梯形来表示这一循环。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/2015-spring-test3-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>第 1 图：物质经历相变的卡诺循环</p>
</div>
<p>系统从高温热源吸收汽化热 <span class="tex-math">\nu L</span>，对外做功 <span class="tex-math">\nu(v_2-v_1)\mathrm{d}p</span>，其效率应等于卡诺热机效率，即 <span class="tex-math tex-display">\begin{equation*}
\eta=\frac{\mathrm{d}T}{T}=\frac{\nu(v_2-v_1)\mathrm{d}p}{\nu L} \tag{7}
\end{equation*}</span> 这同样给出 Clapeyron-Clausius 方程式 (3)。</p>
</dd>
<dt><span>题 4</span></dt>
<dd>
<p>有位沿海城市高校的物理专业大学生计划假期去青藏高原旅行，他还是位美食家，平常也关心食物的烹调，自然他这次也就很关心高原地区水的沸点。已知水在 <span class="tex-math">100\,{}^\circ\mathrm{C}</span> 时单位质量的汽化热为 <span class="tex-math">2.26\times10^6\,\mathrm{J\cdot kg^{-1}}</span>，且在一定温度范围内基本不变。(1) 试计算从海平面上升 <span class="tex-math">4.0\,\mathrm{km}</span>，其沸点变为多少？作初步估算，设大气温度恒定为 <span class="tex-math">300\,\mathrm{K}</span>；(2) 该同学又想起，大气温度随高度变化，在人所处的对流层内（大约 <span class="tex-math">10\,\mathrm{km}</span>）每升高 <span class="tex-math">1.0\,\mathrm{km}</span>，气温下降 <span class="tex-math">6.0\,\mathrm{K}</span>。忽略大气温度经度、纬度的变化，大气温度随高度按线性变化计，再请估算对第 (1) 小题结果的修正量。</p>
<p><strong>【解答】</strong> (1) 液体沸腾的条件是其饱和蒸汽压等于液体上方的气体压强，即大气压强。这样 <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}p}{\mathrm{d}T}=\frac{\mathrm{d}p}{\mathrm{d}z}\frac{\mathrm{d}z}{\mathrm{d}T}=-\rho g\frac{\mathrm{d}z}{\mathrm{d}T} \tag{1}
\end{equation*}</span> 大气温度为 <span class="tex-math">T_0=300\,\mathrm{K}</span>，大气摩尔质量为 <span class="tex-math">\mu_a</span>，由理想气体状态方程可得 <span class="tex-math tex-display">\begin{equation*}
\rho=\frac{\mu_a p}{RT_0} \tag{2}
\end{equation*}</span> 由 Clapeyron-Clausius 方程， <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}p}{\mathrm{d}T}=\frac{L}{T(v_2-v_1)} \tag{3}
\end{equation*}</span> 其中 <span class="tex-math">L</span> 为摩尔相变潜热，而 <span class="tex-math">v_1</span> 为液相摩尔体积，<span class="tex-math">v_2</span> 为气相摩尔体积，则有 <span class="tex-math">v_1\ll v_2</span>。可把气相看作理想气体，因而 <span class="tex-math">pv_2=RT</span>。这样上面式 (3) 给出 <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}p}{\mathrm{d}T}\approx\frac{L}{Tv_2}=\frac{Lp}{RT^2} \tag{4}
\end{equation*}</span> 上面式 (1,2,4) 联立得 <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}T}{\mathrm{d}z}=-\frac{\mu_aT^2g}{LT_0}=-\frac{\mu_aT^2g}{\mu_v lT_0} \tag{5}
\end{equation*}</span> 其中 <span class="tex-math">l</span> 为题给水的单位质量的汽化热，<span class="tex-math">\mu_v</span> 为水蒸汽的摩尔质量。或者 <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}T}{T^2}=-\frac{\mu_a g}{\mu_v lT_0}\mathrm{d}z \tag{6}
\end{equation*}</span> 设 <span class="tex-math">l</span>、<span class="tex-math">T_0</span> 为常量，两边积分得 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{T(z)}-\frac{1}{T(0)}=\frac{\mu_a g}{\mu_v lT_0}z \tag{7}
\end{equation*}</span> 其中 <span class="tex-math">T(0)</span> 为海平面水的沸点，而 <span class="tex-math">T_0</span> 为大气温度。这样 <span class="tex-math">z=4.0\,\mathrm{km}</span> 处水的沸点 <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
T(z)&amp;=\frac{1}{\dfrac{1}{T(0)}+\dfrac{\mu_a g}{\mu_v lT_0}z}=\frac{1}{\dfrac{1}{373}+\dfrac{1}{300}\times\dfrac{29}{18}\times\dfrac{9.81\times4000}{2.26\times10^6}}\\
&amp;=360.5\,\mathrm{K}=87.4\,{}^\circ\mathrm{C}
\end{aligned} \tag{8}
\end{equation*}</span> 与海平面水沸点相比下降了 <span class="tex-math">12.5\,\mathrm{K}</span>。</p>
<p>(2) 大气温度随高度按线性变化，则式 (6) 中 <span class="tex-math tex-display">\begin{equation*}
T_0\to T_0(1-\lambda z)
\end{equation*}</span> 变为 <span class="tex-math tex-display">\begin{equation*}
\frac{\mathrm{d}T}{T^2}=-\frac{\mu_a g}{\mu_v lT_0(1-\lambda z)}\mathrm{d}z \tag{9}
\end{equation*}</span> 这使沸点随高度减小更快。上式两边积分得 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{T(z)}-\frac{1}{T(0)}=-\frac{\mu_a g}{\mu_v\lambda lT_0}\ln(1-\lambda z) \tag{10}
\end{equation*}</span> 按题给条件 <span class="tex-math">\lambda\approx1/50000</span>，这样 <span class="tex-math">z=4.0\,\mathrm{km}</span> 处水的沸点 <span class="tex-math tex-display">\begin{equation*}
\begin{aligned}
T(z)&amp;=\frac{1}{\dfrac{1}{T(0)}-\dfrac{\mu_a gz}{\mu_v\lambda z lT_0}\ln(1-\lambda z)}\\
&amp;=\frac{1}{\dfrac{1}{373}-\dfrac{1}{300}\times\dfrac{29}{18}\times\dfrac{9.81\times4000}{2.26\times10^6}\times\dfrac{\ln(1-0.08)}{0.08}}\\
&amp;=360.0\,\mathrm{K}=86.8\,{}^\circ\mathrm{C}
\end{aligned} \tag{11}
\end{equation*}</span></p>
<p>观察式 (5)，大气温度随高度按线性减小，使得沸点随高度减小更快<sup>①</sup>。将第 (2) 小题与第 (1) 小题比较可见，大气温度随高度按线性变化对于水沸点计算的影响并不太大，在 <span class="tex-math">4.0\,\mathrm{km}</span> 高处，修正量只有 <span class="tex-math">0.6\,\mathrm{K}</span>。</p>
<p>[说明] 式 (8) 中看出，从海平面到 <span class="tex-math">z=4.0\,\mathrm{km}</span>，沸点改变量为 <span class="tex-math">12.5\,\mathrm{K}</span>，以式 (5) 中出现的绝对温标算，改变量约 <span class="tex-math">3.3\%</span>。因此若在式 (5) 中的右边取 <span class="tex-math">T=373\,\mathrm{K}</span>，不会对总计大约为 <span class="tex-math">12.5\,\mathrm{K}</span> 改变量有可观的影响，因此若简单起见，可将式 (5) 中的右边取 <span class="tex-math">T=373\,\mathrm{K}</span>，则可以较大简化计算。</p>
<p>① 若是冬天，大气温度降低，则同样从式 (5) 可看出，这也会使沸点随高度减小更快。</p>
</dd>
</dl>
</div>
