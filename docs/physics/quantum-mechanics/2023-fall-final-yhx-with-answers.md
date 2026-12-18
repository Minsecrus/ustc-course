---
title: "2023 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答"
---

# 2023 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2023-fall-final-yhx) / [答案](/physics/quantum-mechanics/2023-fall-final-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-yhx-with-answers.pdf) · [⬇️ 下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-final-yhx/2023-fall-final-yhx.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-yhx-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-yhx-2.pdf)

</div>

1. 考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为

   $$
   H=\begin{pmatrix} E_1+\epsilon & \epsilon\\ \epsilon & E_2+\epsilon\end{pmatrix}\tag{1}
   $$

   式中约定 $E_1$，$E_2$ 与 $\epsilon$ 皆为实常数，它们的取值满足不等式 $E_2>E_1\gg\epsilon>0$. (a) 请精确求解体系的能量本征值谱和能量本征矢量系(10分). (b) 请使用微扰论计算能量本征态和本征值的近似表达式，要求能量本征态与能量本征值的精度分别保持在参数 $\epsilon$ 的线性和二次幂(10分).

   **【解答】** (a) 设能量本征值方程为 $H|\lambda\rangle=\lambda|\lambda\rangle$，试把 $|\lambda\rangle$ 表为：

   $$
   |\lambda\rangle=\begin{pmatrix}a_\lambda\\ b_\lambda\end{pmatrix}\tag{2}
   $$

   则决定能量本征值 $\lambda$ 的方程是：

   $$
   \begin{vmatrix}E_1+\epsilon-\lambda & \epsilon\\ \epsilon & E_2+\epsilon-\lambda\end{vmatrix}=0\tag{3}
   $$

   即：

   $$
   \lambda^2-(E_1+E_2+2\epsilon)\lambda+\big[E_1E_2+(E_1+E_2)\epsilon\big]=0\tag{4}
   $$

   体系的能量本征值谱是正确写出(5)式得5分：

   $$
   \lambda_\pm=\frac12\left[(E_1+E_2+2\epsilon)\pm\sqrt{(E_2-E_1)^2+4\epsilon^2}\,\right]\tag{5}
   $$

   将上式做泰勒展开并把精度保持到 $\epsilon^2$，则体系能量本征值的近似值是没有写出(5)式，但直接正确写出了(6)式，得2分. 这是因为本小题明确要求写出精确解.：

   $$
   \lambda_\pm\approx\frac12\Big[(E_1+E_2)\pm(E_2-E_1)\Big]+\epsilon\pm\frac{\epsilon^2}{E_2-E_1}\tag{6}
   $$

   换言之，

   $$
   \lambda_+\approx E_2+\epsilon+\frac{\epsilon^2}{E_2-E_1},\qquad \lambda_-\approx E_1+\epsilon-\frac{\epsilon^2}{E_2-E_1}\tag{7}
   $$

   归一化能量本征矢量的二分量 $(a_\lambda,\ b_\lambda)$ 决定于方程组：

   $$
   (E_1+\epsilon-\lambda)a_\lambda+\epsilon b_\lambda=0,\qquad |a_\lambda|^2+|b_\lambda|^2=1\tag{8}
   $$

   它的解可取为：

   $$
   a_\lambda=\frac{\epsilon}{\sqrt{(E_1+\epsilon-\lambda)^2+\epsilon^2} },\qquad b_\lambda=-\frac{E_1+\epsilon-\lambda}{\sqrt{(E_1+\epsilon-\lambda)^2+\epsilon^2} }\tag{9}
   $$

   所以，$H$ 属于本征值 $\lambda_\pm$ 的本征矢量是正确写出了(10)式或者(8)式，得5分；缺失归一化条件，或者未对本征矢量进行归一化，或者归一化出错，扣3分：

   $$
   |\lambda_\pm\rangle=\frac{1}{\sqrt{(E_1+\epsilon-\lambda_\pm)^2+\epsilon^2} }\begin{bmatrix}\epsilon\\ -(E_1+\epsilon-\lambda_\pm)\end{bmatrix}\tag{10}
   $$

   将上式按小量 $\epsilon$ 做泰勒展开并精确到 $\epsilon$ 的一次幂，我们有：

   $$
   |\lambda_+\rangle\approx\begin{bmatrix}\epsilon/(E_2-E_1)\\ 1\end{bmatrix},\qquad |\lambda_-\rangle\approx\begin{bmatrix}1\\ -\epsilon/(E_2-E_1)\end{bmatrix}\tag{11}
   $$

   (b) 现在把哈密顿算符重新表为 $H=H_0+H'$,

   $$
   H_0=\begin{pmatrix}E_1&0\\ 0&E_2\end{pmatrix},\qquad H'=\begin{pmatrix}\epsilon&\epsilon\\ \epsilon&\epsilon\end{pmatrix}\tag{12}
   $$

   视 $H_0$ 为 $H$ 的主体，$H'$ 为微扰. $H_0$ 与 $H'$ 均为厄米矩阵，$E_1$ 和 $E_2$ 是 $H_0$ 的两个本征值. $H_0$ 属于这两个本征值的本征矢量分别为 $|1\rangle=\begin{pmatrix}1\\0\end{pmatrix}$ 和 $|2\rangle=\begin{pmatrix}0\\1\end{pmatrix}$，$H'$ 在其中的矩阵元求得为：

   $$
   \langle i|H'|j\rangle=\epsilon\,;\qquad i,\ j=1,\ 2\tag{13}
   $$

   所以按非简并态微扰论，$H$ 的基态能量与能量本征矢量分别为：

   $$
   \begin{aligned}
   \lambda_-&=E_1+\langle1|H'|1\rangle+\frac{|\langle2|H'|1\rangle|^2}{E_1-E_2}\\
   &=E_1+\epsilon-\frac{\epsilon^2}{E_2-E_1}
   \end{aligned}\tag{14}
   $$

   $$
   \begin{aligned}
   |\lambda_-\rangle&=|1\rangle+\frac{\langle2|H'|1\rangle}{E_1-E_2}|2\rangle\\
   &=|1\rangle+\frac{\epsilon}{E_1-E_2}|2\rangle\\
   &=\begin{bmatrix}1\\ -\epsilon/(E_2-E_1)\end{bmatrix}
   \end{aligned}\tag{15}
   $$

   $H$ 的第一激发态能量与能量本征矢量分别为：

   $$
   \begin{aligned}
   \lambda_+&=E_2+\langle2|H'|2\rangle+\frac{|\langle1|H'|2\rangle|^2}{E_2-E_1}\\
   &=E_2+\epsilon+\frac{\epsilon^2}{E_2-E_1}
   \end{aligned}\tag{16}
   $$

   $$
   \begin{aligned}
   |\lambda_+\rangle&=|2\rangle+\frac{\langle1|H'|2\rangle}{E_2-E_1}|1\rangle\\
   &=|2\rangle+\frac{\epsilon}{E_2-E_1}|1\rangle\\
   &=\begin{bmatrix}\epsilon/(E_2-E_1)\\ 1\end{bmatrix}
   \end{aligned}\tag{17}
   $$

   显然，两种计算给出的结果是一致的正确写出了(14)-(17)式，得10分. 漏算了能级的一级修正，扣3分. 因为 $|\lambda_\pm\rangle$ 在微扰论意义下已经归一化，倘若对本征态矢量再多做一次物理上无法理解的归一化，扣2分.

2. 考虑一个在中心力场 $V(r)$ 中运动的零自旋粒子，设其处在由如下波函数描写的量子态：

   $$
   \psi(r,\theta,\phi)=\frac{1}{\sqrt3}R(r)\Theta(\theta)\cos(3\phi)\tag{18}
   $$

   式中因子波函数 $R(r)$ 与 $\Theta(\theta)$ 的函数形式均未知. (a) 倘若在此态下对体系的轨道角动量 $z$-分量 $L_3$ 做一次测量，请问可能的测量值有哪些(10分)? (b) 倘若接下来测量体系的轨道角动量平方 $\bm{L}^2$，请问有哪些可能的测量值(10分)?

   **【解答】** (a) 注意到 $\hat{L}_3=-i\hbar\frac{\partial}{\partial\phi}$，且

   $$
   \cos(3\phi)=\frac12\left[e^{3i\phi}+e^{-3i\phi}\right]\tag{19}
   $$

   我们看到：

   $$
   \hat{L}_3\psi(r,\theta,\phi)\propto\hat{L}_3\cos(3\phi)=\frac12\left[(3\hbar)e^{3i\phi}+(-3\hbar)e^{-3i\phi}\right]\tag{20}
   $$

   所以，在所给的 $\psi(r,\theta,\phi)$ 态下测量 $L_3$，可能的测量值只有 $\pm3\hbar$正确写出 $\pm3\hbar$ 或者(20)式，得10分. 可能的测量值每缺少一个扣5分. 没有明确写出 $L_3$ 的可能测量值但写出了(19)式，得3分.

   (b) 轨道角动量平方 $\bm{L}^2$ 的测量值是它的本征值，即 $l(l+1)\hbar^2$. 角量子数 $l$ 是磁量子数 $m$ 的最大取值. 在所指定的量子态 $\psi(r,\theta,\phi)$ 下 $m$ 的可能取值只有 $m=\pm3$，它意味着 $l\geq3$. 所以，倘若在题目所给的 $\psi(r,\theta,\phi)$ 态下测量 $\bm{L}^2$，可能的测量值有写出 $l(l+1)\hbar^2$，得5分，答案中未写出 $\hbar$ 与 $\hbar^2$，扣3分. 正确写出 $l$ 的取值范围，得5分. 仅指出 $l\geq3$ 但未指明 $l$ 取值正整数，不得分(即扣5分)：

   $$
   l(l+1)\hbar^2\,;\qquad l=3,\ 4,\ 5,\ \cdots\tag{21}
   $$

3. 考虑由全同粒子构成的二粒子体系. 设粒子质量为 $\mu$，自旋为 $s=1/2$. 不计二粒子之间可能存在的相互作用，体系的哈密顿算符可表为 $\hat{H}=\hat{H}_1+\hat{H}_2$，式中

   $$
   \hat{H}_j=-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x_j^2}+\frac12\mu\omega^2x_j^2,\qquad\qquad (j=1,\ 2)\tag{22}
   $$

   计及粒子自旋，请分别确定出体系前2个最低能级的：(a)能量本征值(5分)；(b)归一化能量本征函数(10分)；(c)各个能级的简并度(5分).

   **Hint:**

   $\hat{H}_j$ 本征值方程 $\hat{H}_j\psi_{n_j}(x_j)=\varepsilon_{n_j}\psi_{n_j}(x_j)$ 的解是：

   $$
   \varepsilon_{n_j}=\left(n_j+\frac12\right)\hbar\omega,\qquad \psi_{n_j}(x_j)=\sqrt{\frac{\alpha}{\sqrt{\pi}\,2^{n_j}n_j!} }\,H_{n_j}(\alpha x_j)e^{-\alpha^2x_j^2/2},\qquad n_j=0,\ 1,\ 2,\ \cdots\tag{23}
   $$

   式中 $\alpha=\sqrt{\mu\omega/\hbar}$，$H_{n_j}(\alpha x_j)$ 是 $n_j$ 阶的厄米多项式. 几个低阶厄米多项式的显示表达式是：$H_0(\alpha x_j)=1$，$H_1(\alpha x_j)=2\alpha x_j$，$H_2(\alpha x_j)=4\alpha^2x_j^2-2$.

   **【解答】** (a) 体系基态的能量本征值为 $E_1=\hbar\omega$，第一激发态的能量本征值为 $E_2=2\hbar\omega$结论正确得5分. 结论错误不得分.

   (b) 全同费米子体系的波函数须关于粒子交换具有反对称性. 因此，体系归一化的基态波函数是：

   $$
   \Psi_1(1,2)=\psi_0(x_1)\psi_0(x_2)\cdot\frac{1}{\sqrt2}\left[\spinup_1\spindn_2-\spindn_1\spinup_2\right]\tag{24}
   $$

   而归一化的第一激发态波函数是：

   $$
   \Psi_2(1,2)=\frac{1}{\sqrt2}\Big[\psi_0(x_1)\psi_1(x_2)-\psi_1(x_1)\psi_0(x_2)\Big]\chi_{1,m_s}\tag{25}
   $$

   和

   $$
   \Psi_2'(1,2)=\frac12\Big[\psi_0(x_1)\psi_1(x_2)+\psi_1(x_1)\psi_0(x_2)\Big]\left[\spinup_1\spindn_2-\spindn_1\spinup_2\right]\tag{26}
   $$

   其中 $\chi_{1,m_s}$ 是自旋三重态波函数，它有 3 种候选形式：

   $$
   \begin{aligned}
   \chi_{11}&=\spinup_1\spinup_2\\
   \chi_{10}&=\frac{1}{\sqrt2}\left[\spinup_1\spindn_2+\spindn_1\spinup_2\right]\\
   \chi_{1,-1}&=\spindn_1\spindn_2
   \end{aligned}\tag{27}
   $$

   评分标准：

   - red!75!black{三个波函数全写对得10分，写出一个得3分，写出两个得6分.}
   - red!75!black{没有写出自旋态波函数 $\chi$ 显示形式的，扣2分.}
   - red!75!black{把体系误当玻色子系统处理的，视严重程度扣5-10分.}
   - red!75!black{因本题相似于作业原题再考虑到考试采取的是开卷形式，凡波函数不归一化或者仅写出波函数的大致形式，不得分.}

   (c) 体系的基态不简并，$f_1=1$. 第一激发态是4重简并的，$f_2=4$结论正确得5分. 结论错误不得分.

4. 氢原子起初($t\leq0$)处在基态 $\psi_{100}(\bm{r})$. 从 $t=0$ 时刻起将其置于时变的均匀外电场 $\bm{E}(t)=\mathscr{E}_0e^{-t/\tau}\bm{e}_3$ 中，式中 $\tau$ 为一正的实参数，$\bm{e}_3$ 是笛卡尔坐标系第3轴方向的单位基矢. 使用含时微扰论至一级近似，计算：在足够长的时间之后(即 $t\to\infty$)，氢原子被发现处在第一激发态[即氢原子主量子数 $n=2$ 的能量本征态 $\psi_{21m}(\bm{r})$]的概率(20分). 计算过程中请忽略电子的自旋.

   **【解答】** 氢原子中的电子与时变外电场之间存在电偶极相互作用，

   $$
   \hat{V}(t)=-\bm{p}\cdot\bm{E}(t)=e\mathscr{E}_0x_3e^{-t/\tau}=e\mathscr{E}_0r\cos\theta e^{-t/\tau}\tag{28}
   $$

   $\hat{V}(t)$ 引起的电子跃迁矩阵元是 $\langle f|x_3|i\rangle$，其中 $|i\rangle=|100\rangle$，$|f\rangle=|21m\rangle$，磁量子数 $m$ 的可能取值是0和 $\pm1$. 注意到 $\bm{r}=x_i\bm{e}_i$ 是矢量算符，$\big[\hat{L}_3,x_j\big]=i\hbar\epsilon_{3jk}x_k$，且 $|i\rangle$ 和 $|f\rangle$ 均是 $\hat{L}_3$ 的本征态，我们有：

   $$
   i\hbar\epsilon_{3jk}\langle21m|x_k|100\rangle=\langle21m|\big[\hat{L}_3,x_j\big]|100\rangle=m\hbar\langle21m|x_j|100\rangle\tag{29}
   $$

   由此知：$m\langle21m|x_3|100\rangle=0$. 所以，

   $$
   \langle21,\pm1|x_3|100\rangle=0\tag{30}
   $$

   唯一可能非零的跃迁矩阵元是 $\langle210|x_3|100\rangle$. 位置表象中氢原子前两个最低的能量本征函数是：

   $$
   \begin{aligned}
   \psi_{100}(r,\theta,\phi)&=\frac{1}{\sqrt{\pi a^3} }e^{-r/a}\\
   \psi_{210}(r,\theta,\phi)&=\frac{r}{4\sqrt{2\pi}\,a^{5/2} }e^{-r/2a}\cos\theta
   \end{aligned}\tag{31}
   $$

   式中 $a$ 是电子的玻尔半径，

   $$
   a=\frac{\hbar^2}{\mu e^2}\tag{32}
   $$

   所以，

   $$
   \begin{aligned}
   \langle210|x_3|100\rangle&=\int\mathrm{d}^3x\ \psi^*_{210}(\bm{r})x_3\psi_{100}(\bm{r})\\
   &=\frac{1}{2\sqrt2\,a^4}\int_0^\infty r^4e^{-3r/2a}\mathrm{d}r\int_0^\pi\cos^2\theta\sin\theta\mathrm{d}\theta\\
   &=\frac{1}{2\sqrt2\,a^4}\cdot\frac{256a^5}{81}\cdot\frac23\\
   &=\frac{256}{243\sqrt2}a\\
   &=\frac{2^8}{3^5\sqrt2}a
   \end{aligned}\tag{33}
   $$

   电子跃迁初末态之间的能级差可通过

   $$
   \omega_{fi}=\frac{E_2-E_1}{\hbar}=-\frac{e^2}{2a\hbar}\left(\frac{1}{2^2}-1\right)=\frac{3e^2}{8a\hbar}\tag{34}
   $$

   描写. 所以，时变外电场引起的氢原子中电子从基态 $|100\rangle$ 跃迁到第一激发态 $|210\rangle$ 的概率幅是：

   $$
   \begin{aligned}
   a_f^{(1)}(t)&=\frac{1}{i\hbar}\int_0^t\langle f|\hat{V}(t')|i\rangle e^{i\omega_{fi}t'}\mathrm{d}t'\\
   &=\frac{e\mathscr{E}_0}{i\hbar}\langle210|x_3|100\rangle\int_0^t\exp[-(\frac{1}{\tau}-i\omega_{fi})t']\mathrm{d}t'\\
   &=\frac{e\mathscr{E}_0}{i\hbar}\cdot\frac{2^8a}{3^5\sqrt2}\cdot\frac{\tau}{1-i\omega_{fi}\tau}\left[1-e^{-(1-i\omega_{fi}\tau)t/\tau}\right]
   \end{aligned}\tag{35}
   $$

   当 $t\to\infty$，

   $$
   a_f^{(1)}(\infty)\approx\frac{e\mathscr{E}_0}{i\hbar}\cdot\frac{2^8a}{3^5\sqrt2}\cdot\frac{\tau}{1-i\omega_{fi}\tau}\tag{36}
   $$

   跃迁概率为：

   $$
   \mathcal{P}_{fi}(\infty)=\left|a_f^{(1)}(\infty)\right|^2=\frac{2^{15}a^2e^2\mathscr{E}_0^2}{3^{10}\hbar^2}\frac{\tau^2}{1+(\omega_{fi}\tau)^2}\tag{37}
   $$

   电子跃迁到第一激发态 $|211\rangle$ 和 $|21,-1\rangle$ 的概率均为零.

   评分标准：

   - red!75!black{写出 $\langle21m|x_i|100\rangle=\begin{cases}0, & m=\pm1\\ \text{nonzero} & m=0\end{cases}$ 或者计算出矩阵元 $\langle210|x_3|100\rangle$ 正确表达式的，得5分.}
   - red!75!black{正确求出 $a_f^{(1)}(t)$ 表达式，得5分. 计算结果错误但出发点正确，得1分.}
   - red!75!black{求出跃迁概率得5分. 跃迁概率表达式基本正确，仅漏写了一两个常数如 $e$ 和 $\mathscr{E}_0$, 关键性的含时因子正确，得3分. 关键性因子错了，不得分(即扣5分).}
   - red!75!black{明确写出跃迁到 $|211\rangle$ 和 $|21,-1\rangle$ 概率为零的结论，得5分. 写错或者漏写不得分.}

5. 一个质量为 $\mu$、能量为 $E=\hbar^2k^2/2\mu$ 的自由粒子进入到中心力场 $V(r)=V_0e^{-r^2/a^2}$ 并发生了弹性散射，约定常参数 $V_0$ 与 $a$ 均大于零，它们分别描写相互作用有效势能的峰值和力程. (a) 使用一级波恩近似计算粒子的微分散射截面(10分)；(b) 求出总散射截面(7分)；(c)倘若 $E\approx V_0=\gamma\hbar^2/2\mu a^2$ 且无量纲参数 $\gamma\gg5$，请写出总散射截面的近似表达式(3分).

   **Hint:**

   $$
   \int_0^\infty e^{-\alpha x^2}\sin(\beta x)x\,\mathrm{d}x=\frac{\sqrt{\pi}\,\beta}{4\alpha^{3/2} }\,e^{-\frac{\beta^2}{4\alpha} }\,;\qquad\forall\ \alpha>0,\ \ \beta>0\tag{38}
   $$

   **【解答】** (a) 根据弹性散射的一级波恩近似，散射振幅由下式决定求出(39)式得6分. $f(\theta)$ 缺少负号，扣2分. 计算 $f(\theta)$ 的中间步骤部分正确但结果错误，视过程完整度给2-5分. 计算过程与结果均错误，但出发点正确，给1分(考虑到考试采取的是开卷形式，写出正确公式并无难度)：

   $$
   \begin{aligned}
   f(\theta)&=-\frac{2\mu}{\hbar^2q}\int_0^\infty V(r)\sin(qr)r\mathrm{d}r=-\frac{2\mu V_0}{\hbar^2q}\int_0^\infty e^{-r^2/a^2}\sin(qr)r\mathrm{d}r\\
   &=-\frac{\sqrt{\pi}\mu V_0a^3}{2\hbar^2}\exp\left(-a^2q^2/4\right)
   \end{aligned}\tag{39}
   $$

   式中 $q=2k\sin(\theta/2)$ 散射前后粒子的动量转移，$\theta$ 为散射角，$k=\sqrt{2\mu E}/\hbar$. 微分散射截面为求出(40)式得4分. 仅仅写出 $\sigma(\theta)=|f(\theta)|^2$ 但没有写出(40)式的最终表式，给1分：

   $$
   \sigma(\theta)=\left|f(\theta)\right|^2=\frac{\pi\mu^2V_0^2a^6}{4\hbar^4}\exp\left(-a^2q^2/2\right)\tag{40}
   $$

   (b) 总散射截面是正确求出(41)式或者(42)式得7分. 计算结果中缺少一部分参数，如 $\hbar$, $\mu$ 或写错了参数的幂次，扣4分. 差一个负号扣2分. 计算中若出现多处纰漏，则不得分：

   $$
   \sigma_T=2\pi\int_0^\pi\sigma(\theta)\sin\theta\mathrm{d}\theta=\frac{\pi^2\mu^2V_0^2a^4}{2k^2\hbar^4}\left[1-e^{-2a^2k^2}\right]\tag{41}
   $$

   或者等价地，

   $$
   \sigma_T=\frac{\pi^2\mu(V_0a^2)^2}{4\hbar^2E}\left[1-e^{-4\mu a^2E/\hbar^2}\right]\tag{42}
   $$

   (c) 倘若 $E\approx V_0=\gamma\hbar^2/2\mu a^2$ 且 $\gamma\gg5$，注意到 $e^{-10}\approx4.5\times10^{-5}$，我们有正确写出(43)式得3分. 若保留了项 $e^{-2\gamma}$，扣1分：

   $$
   \sigma_T\approx\frac18\gamma\pi^2a^2\tag{43}
   $$
