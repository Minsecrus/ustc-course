---
title: "2025 年春季学期运筹学基础期末试卷"
---

# 2025 年春季学期运筹学基础期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/operations-research/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/operations-research/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/operations-research/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/operations-research/raw/2025-spring-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/operations-research/raw/2025-spring-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/operations-research/raw/2025-spring-final-3.jpg)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：所有题必须给出具体的求解过程，且采用题目里要求的方法进行求解，否则即使答案正确也只能得到不高于 60% 的分数。</strong></p>
</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>已知线性规划问题 <span class="tex-math tex-display">\min z=ax_1+2x_2-4x_3</span> <span class="tex-math tex-display">\begin{cases}
x_1+x_2-bx_3\ge 2\\
-x_1+cx_2-x_3\le 1\\
x_1,x_2,x_3\ge 0
\end{cases}</span> 化为标准形式后，约束条件为 <span class="tex-math tex-display">\begin{cases}
x_1+x_2-bx_3-x_4+x_6=2\\
-x_1+cx_2-x_3+x_5=1\\
x_i\ge 0,\ i=1,2,\ldots,6
\end{cases}</span> 用大 M 法求解得到最优单纯形表如下所示：</p>
<div class="center">
<table>
<thead>
<tr>
<th colspan="3" style="text-align: center;"><span class="tex-math">c_j</span></th>
<th style="text-align: center;"><span class="tex-math">a</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">-4</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">M</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">C_B</span></td>
<td style="text-align: center;"><span class="tex-math">X_B</span></td>
<td style="text-align: center;"><span class="tex-math">b</span></td>
<td style="text-align: center;"><span class="tex-math">x_1</span></td>
<td style="text-align: center;"><span class="tex-math">x_2</span></td>
<td style="text-align: center;"><span class="tex-math">x_3</span></td>
<td style="text-align: center;"><span class="tex-math">x_4</span></td>
<td style="text-align: center;"><span class="tex-math">x_5</span></td>
<td style="text-align: center;"><span class="tex-math">x_6</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">a</span></td>
<td style="text-align: center;"><span class="tex-math">x_1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">-1/3</span></td>
<td style="text-align: center;"><span class="tex-math">-2/3</span></td>
<td style="text-align: center;"><span class="tex-math">d</span></td>
<td style="text-align: center;"><span class="tex-math">2/3</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">x_2</span></td>
<td style="text-align: center;"><span class="tex-math">f</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">-2/3</span></td>
<td style="text-align: center;"><span class="tex-math">-1/3</span></td>
<td style="text-align: center;"><span class="tex-math">1/3</span></td>
<td style="text-align: center;"><span class="tex-math">1/3</span></td>
</tr>
<tr>
<td colspan="3" style="text-align: center;"><span class="tex-math">c_j-z_j</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">e</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">M-6</span></td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出此表中的 <span class="tex-math">a,b,c,d,e,f,g</span>（原文如此）的值；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出最优解、最优值；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>判断该线性规划是否有唯一最优解，并说明理由。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>某公司有甲、乙、丙 3 个分厂分别生产了同一种产品 350 件、250 件、500 件。在公司生产前已有 A、B、C、D 4 个客户分别订货 150 件、200 件、300 件、350 件。客户 A、B 在了解到公司完成订货任务后，产品有 100 件剩余，因此都想增加订货购买剩余的 100 件产品。公司卖给客户的产品利润如下表所示。</p>
<div class="center">
<table>
<tbody>
<tr>
<td rowspan="2" style="text-align: center;">产地</td>
<td colspan="4" style="text-align: center;">利润（元/件）</td>
</tr>
<tr>
<td style="text-align: left;">A</td>
<td style="text-align: left;">B</td>
<td style="text-align: left;">C</td>
<td style="text-align: left;">D</td>
</tr>
<tr>
<td style="text-align: center;">甲</td>
<td style="text-align: left;">10</td>
<td style="text-align: left;">5</td>
<td style="text-align: left;">6</td>
<td style="text-align: left;">7</td>
</tr>
<tr>
<td style="text-align: center;">乙</td>
<td style="text-align: left;">8</td>
<td style="text-align: left;">2</td>
<td style="text-align: left;">7</td>
<td style="text-align: left;">6</td>
</tr>
<tr>
<td style="text-align: center;">丙</td>
<td style="text-align: left;">9</td>
<td style="text-align: left;">3</td>
<td style="text-align: left;">4</td>
<td style="text-align: left;">8</td>
</tr>
</tbody>
</table>
</div>
<p>试以<strong>伏格尔法</strong>求得的解为初始解，问公司如何安排供应才能使总利润最大。</p>
</div>

## 三、（18 分）

<div class="exam-body" v-pre>
<p>考虑线性规划模型 <span class="tex-math tex-display">\max z=3x_1+4x_2+6x_3-\lambda</span> <span class="tex-math tex-display">\begin{cases}
x_1+3x_2+x_3\le 10\\
2x_1+2x_2+4x_3\le 12+\lambda\\
x_1,x_2,x_3\ge 0
\end{cases}</span> （1）当 <span class="tex-math">\lambda=0</span>，求模型的最优解和最优值；</p>
<p>（2）写出 <span class="tex-math">\lambda=0</span> 时线性规划的对偶模型，并对该模型求解；</p>
<p>（3）判断 <span class="tex-math">\lambda&gt;0</span> 时，是否对目标函数值有所改变，说明理由。</p>
<p>（4）如果 <span class="tex-math">\lambda&gt;0</span> 时对模型目标函数值有所改善，那么确定一个最恰当的 <span class="tex-math">\lambda</span> 值。</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>某计算机制造厂生产 A、B、C 三种型号的计算机，装配工作在同一生产线上完成。三种产品的工时消耗分别为 5 小时、8 小时和 12 小时。生产线每月正常运转时间为 170 小时；三种产品的利润分别为每台 1000 元、1440 元和 2520 元。该厂经营目标如下（<span class="tex-math">P_i</span> 为优先级因子，表示目标为第 <span class="tex-math">i</span> 优先级）：</p>
<p><span class="tex-math">P_1</span>：充分利用现有工时，必要时可以加班；</p>
<p><span class="tex-math">P_2</span>：A、B、C 的最低产量尽可能保持为 5 台、5 台、8 台，并依单位工时的利润比例确定权系数；</p>
<p><span class="tex-math">P_3</span>：加班时间每月尽量不超过 20 小时；</p>
<p><span class="tex-math">P_4</span>：A、B、C 的月销售最低指标尽可能保持在 10 台、12 台、10 台，并依单位工时的利润比例确定权系数。</p>
<p>试建立其目标规划模型（不用求解）。</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>分配甲、乙、丙、丁 4 个人去完成 A、B、C、D、E 共 5 项任务，每人完成各项任务的时间如下表所示。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">A</th>
<th style="text-align: center;">B</th>
<th style="text-align: center;">C</th>
<th style="text-align: center;">D</th>
<th style="text-align: center;">E</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">甲</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">31</td>
<td style="text-align: center;">42</td>
<td style="text-align: center;">37</td>
</tr>
<tr>
<td style="text-align: center;">乙</td>
<td style="text-align: center;">39</td>
<td style="text-align: center;">38</td>
<td style="text-align: center;">26</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">33</td>
</tr>
<tr>
<td style="text-align: center;">丙</td>
<td style="text-align: center;">34</td>
<td style="text-align: center;">27</td>
<td style="text-align: center;">28</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">32</td>
</tr>
<tr>
<td style="text-align: center;">丁</td>
<td style="text-align: center;">24</td>
<td style="text-align: center;">42</td>
<td style="text-align: center;">36</td>
<td style="text-align: center;">23</td>
<td style="text-align: center;">45</td>
</tr>
</tbody>
</table>
</div>
<p>要求任务 E 必须完成，其他 4 项任务可选 3 项完成。试用<strong>匈牙利法</strong>确定最优分配方案，使完成任务的总时间最少。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>某场篮球比赛前来到体育馆某售票口买票的观众按泊松分布到达，平均 1 人/分。设该售票速度服从负指数分布，平均售每张票时间为 20 秒，试回答：</p>
<p>（1）如有一个球迷于比赛前 2 分钟到达售票口，并设买到票后需 1.5 分钟才能找到座位坐下，求该球迷在比赛开始前找到座位坐下的概率；</p>
<p>（2）如该球迷希望有 99% 的把握在比赛开始前找到座位坐下，则他最迟应提前多少分钟到达售票口？</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>某公司在生产过程中需用一种紧缺化学原料 K，该原料每公斤价格为 500 元，若在生产过程中该原料变质，而公司又无备用原料 K，则将造成 20000 元的损失。因此，需要考虑购买备用原料 K 的问题。每公斤原料 K 在生产期内的存储费不论存储时间长短均为 100 元。已知在生产期内所需该备用材料 K 的数量服从下表的概率分布。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">需求数量 <span class="tex-math">x</span>（公斤）</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;"><span class="tex-math">\ge 4</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">概率 <span class="tex-math">P(x)</span></td>
<td style="text-align: center;">0.9</td>
<td style="text-align: center;">0.06</td>
<td style="text-align: center;">0.03</td>
<td style="text-align: center;">0.01</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<p>问：公司应订购多少公斤该备用材料 K，才能使总费用最低？</p>
</div>

## 八、（12 分）

<div class="exam-body" v-pre>
<p>每行与每列均包含有整数 <span class="tex-math">1,\ldots,m</span> 的 <span class="tex-math">m\times m</span> 矩阵称为拉丁方。例如，一个 <span class="tex-math">4\times 4</span> 的拉丁方为： <span class="tex-math tex-display">\begin{bmatrix}
1&amp;3&amp;2&amp;4\\
2&amp;4&amp;1&amp;3\\
3&amp;2&amp;4&amp;1\\
4&amp;1&amp;3&amp;2
\end{bmatrix}</span> 试证明对策矩阵为拉丁方的 <span class="tex-math">m\times m</span> 矩阵对策的值为 <span class="tex-math">(m+1)/2</span>。</p>
</div>
