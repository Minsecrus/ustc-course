---
pageClass: material-page
title: "数理逻辑思考题补充"
---

# 数理逻辑思考题补充

<div class="exam-links">

[全部资料](/materials/) · [数理逻辑](/cs/mathematical-logic/) · [下载 PDF（140 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/cs-review/pdf/mathematical-logic-discussions.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/cs-review/mathematical-logic-discussions.tex)

</div>

> **专题练习**　沿第零章至第三章的 24 个问题，辨析证明、语义后承、量词规则、自然数模型和递归。 根据数理逻辑课程思考题与助教讨论改写，保留题号，另写提示与论证。未见个人署名。

<div class="exam-body" v-pre>
<p>根据课程思考题和助教讨论改写。保留第零章至第三章的 24 个题号，题目下附独立整理的提示或论证。开放题给出一种分析办法。形式题采用经典逻辑，涉及开放公式时专门说明语义约定。</p>
</div>

## 第零章　证明、计算与经验

<div class="exam-body" v-pre>
<p><strong>0.1　怎样辨认一个证明？</strong></p>
<p>先写出前提、允许的推理规则和结论。形式证明是一列有限公式，每行来自公理、前提或从较早的行按规则推出。讨论“是否已经证明”时，还要明确允许引用哪些既有定理。无前提的推导给出该系统的定理。</p>
<p><strong>0.2　怎样描述一次计算？</strong></p>
<p>给出输入的编码、初始状态、允许的状态变化和输出条件。例如求非负整数 <span class="tex-math">a,b</span> 的最大公因数时，在 <span class="tex-math">b&gt;0</span> 的情况下把 <span class="tex-math">(a,b)</span> 更新为 <span class="tex-math">(b,a\bmod b)</span>。第二分量严格下降，故最终停止。当初始两数不全为零时，终止状态的第一分量即所求。</p>
<p><strong>0.3　一次计算能充当证明吗？</strong></p>
<p>验证一个候选解时，逐步算出的等式可成为证据。要从单个输入推广到所有输入，还要证明算法的不变式与终止性。上题的关键等式是 <span class="tex-math">\gcd(a,b)=\gcd(b,a\bmod b)</span>。反过来，若给定形式系统的公理和规则均可有效识别，检查一段证明本身就是一个计算任务。</p>
<p><strong>0.4　天文观测能判定经典力学和狭义相对论的真假吗？</strong></p>
<p>把题设的两套预测抽象为 <span class="tex-math">C\cup A\vdash\neg p</span> 和 <span class="tex-math">R\cup A\vdash p</span>，<span class="tex-math">A</span> 表示初值、仪器和实验条件等辅助假设。接受观测 <span class="tex-math">p</span> 后，第一组前提不能同时为真。第二组预测与这次观测相符，但由 <span class="tex-math">R\cup A</span> 推出 <span class="tex-math">p</span> 再从 <span class="tex-math">p</span> 反推整套理论为真，会犯肯定后件的错误。</p>
<p><strong>0.5　若还有一个经观测为真的命题 <span class="tex-math">q</span>，结论怎样改变？</strong></p>
<p>题干中关于 <span class="tex-math">q</span> 的两项推导条件不完整。可先分情况讨论。若两套理论连同辅助假设都推出 <span class="tex-math">\neg q</span>，两组前提都与观测冲突。若都推出 <span class="tex-math">q</span>，这次观测就无法区分二者。若预测相反，仍需说明哪一组与观察冲突及其适用范围。</p>
<p><strong>0.6　物理理论中说的“证明”和“真”各指什么？</strong></p>
<p>从方程与初始条件推出预测，可以核查演绎过程。判断预测是否符合现实，还需给出测量精度与误差容限。例如一个近似公式可能在某个速度区间满足误差要求。要把“符合实验”改写成可检验的说法，应给出这个区间与容许误差。</p>
<p><strong>0.7　如何比较穷举与训练得到的方法？</strong></p>
<p>先固定输入范围、任务目标和资源预算。有限空间中的完整穷举配合正确判据可保证找到所有合格解。训练方法还应报告未参与训练的数据上的错误率、所用时间以及罕见情形的表现。若必须保证每个返回结果正确，可以让训练方法提候选，再用独立判据验证，并单独考虑遗漏的代价。</p>
<p><strong>0.8　机器能使用常识吗？</strong></p>
<p>试把“鸟通常会飞”写成 <span class="tex-math">\forall x(B(x)\to F(x))</span>，再加入一只不会飞的企鹅，观察是否产生矛盾。绝对规则与允许例外、可被新信息撤回的默认判断需要不同处理。讨论机器能否运用常识时，可以分别考查知识表示、推理与修正三件事。</p>
</div>

## 第一章　命题演算

<div class="exam-body" v-pre>
<p>这里 <span class="tex-math">L</span> 采用三条公理模式，<span class="tex-math">A,B,C</span> 可用任意公式一致替换， <span class="tex-math tex-display">\begin{aligned}
 L1&amp;\quad A\to(B\to A),\\
 L2&amp;\quad (A\to(B\to C))\to((A\to B)\to(A\to C)),\\
 L3&amp;\quad (\neg A\to\neg B)\to(B\to A).
\end{aligned}</span> 分离规则 MP 从 <span class="tex-math">A</span> 与 <span class="tex-math">A\to B</span> 得到 <span class="tex-math">B</span>。</p>
<p><strong>1.1　如何把“如果 <span class="tex-math">p</span>，那么 <span class="tex-math">q</span>”写成复合命题？</strong></p>
<p>若只表达排除“<span class="tex-math">p</span> 真而 <span class="tex-math">q</span> 假”这一种组合，可写成 <span class="tex-math">p\to q</span>，与 <span class="tex-math">\neg p\lor q</span> 等值。自然语言中的因果、先后或反事实含义需另行说明。</p>
<p><strong>1.2　同一律 <span class="tex-math">p\to p</span> 的证明必须用到 <span class="tex-math">L1</span> 吗？</strong></p>
<p>在上述系统中必须用到。为考察删去 <span class="tex-math">L1</span> 后哪些公式仍可推导，构造一个取值为 <span class="tex-math">0,1,2</span> 的辅助解释，只把 <span class="tex-math">2</span> 作为指定值。否定取 <span class="tex-math">2-a</span>，蕴涵取 <span class="tex-math tex-display">F(a,b)=
 \begin{cases}
 2,&amp;a=0\text{ 或 }b=2,\\
 0,&amp;\text{其余情形}.
 \end{cases}</span> 若 <span class="tex-math">a=2</span> 且 <span class="tex-math">F(a,b)=2</span>，则 <span class="tex-math">b=2</span>，所以 MP 保持指定值。检验 <span class="tex-math">L2</span> 时，若右侧 <span class="tex-math">(A\to B)\to(A\to C)</span> 取 <span class="tex-math">0</span>，必有 <span class="tex-math">a\ne0,c\ne2</span> 且 <span class="tex-math">b=2</span>，从而左侧 <span class="tex-math">A\to(B\to C)</span> 取 <span class="tex-math">0</span>，整式取 <span class="tex-math">2</span>。右侧取 <span class="tex-math">2</span> 时整式也取 <span class="tex-math">2</span>。同理，若 <span class="tex-math">B\to A</span> 取 <span class="tex-math">0</span>，则 <span class="tex-math">b\ne0,a\ne2</span>，故 <span class="tex-math">\neg A\to\neg B</span> 取 <span class="tex-math">0</span>，所以 <span class="tex-math">L3</span> 总取 <span class="tex-math">2</span>。然而 <span class="tex-math">p</span> 取 <span class="tex-math">1</span> 时 <span class="tex-math">F(1,1)=0</span>，因此只用 <span class="tex-math">L2,L3</span> 和 MP 无法导出同一律。</p>
<p><strong>1.3　熟悉的严格证明与形式证明有什么区别？</strong></p>
<p>自然语言证明可以省略读者能恢复的步骤。形式推导要求每一步均可依据明确的规则检查。把证明写成有限对象后，才容易精确讨论证明长度、公理独立性和可判定性。</p>
<p><strong>1.4　演绎定理允许怎样改写目标？</strong></p>
<p>在命题演算中，<span class="tex-math">\Gamma\cup\{A\}\vdash B</span> 当且仅当 <span class="tex-math">\Gamma\vdash A\to B</span>。例如从 <span class="tex-math">p\to q,q\to r,p</span> 连用两次 MP 可得 <span class="tex-math">r</span>，解除最后一个假设便得 <span class="tex-math">\{p\to q,q\to r\}\vdash p\to r</span>。这里的等价连接了前提集的改变与公式内部的蕴涵。</p>
<p><strong>1.5　直接证明 <span class="tex-math">(\neg p\to p)\to p</span> 需要多少步？</strong></p>
<p>把一条公理实例或一次 MP 各计一行。下面给出一个能展开为 19 行的构造，说明所需行数至多为 19。要断言最少，还需排除所有更短的推导。</p>
<p>令 <span class="tex-math">H=(\neg p\to p)</span>，<span class="tex-math">B=(p\to H)</span>，<span class="tex-math">C=(\neg\neg B\to\neg p)</span>。先记一个五行写法。若 <span class="tex-math">Y\to Z</span> 本身是公理实例，先写它，用 <span class="tex-math">L1</span> 和 MP 得 <span class="tex-math">X\to(Y\to Z)</span>，再用 <span class="tex-math">L2</span> 和 MP 得 <span class="tex-math">(X\to Y)\to(X\to Z)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>第 1 至 5 行对 <span class="tex-math">L3</span> 实例 <span class="tex-math">C\to(p\to\neg B)</span> 使用五行写法，取 <span class="tex-math">X=\neg p</span>，得到 <span class="tex-math">(\neg p\to C)\to(\neg p\to(p\to\neg B))</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>第 6 至 9 行写出 <span class="tex-math">L1</span> 实例 <span class="tex-math">\neg p\to C</span>，用 MP 得 <span class="tex-math">\neg p\to(p\to\neg B)</span>。再写 <span class="tex-math">L2</span> 实例并用 MP 得 <span class="tex-math">H\to(\neg p\to\neg B)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>第 10 至 14 行对 <span class="tex-math">L3</span> 实例 <span class="tex-math">(\neg p\to\neg B)\to(B\to p)</span> 使用五行写法，取 <span class="tex-math">X=H</span>，得到 <span class="tex-math">(H\to(\neg p\to\neg B))\to(H\to(B\to p))</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>第 15 至 19 行用 MP 得 <span class="tex-math">H\to(B\to p)</span>，再用 <span class="tex-math">L2</span> 和 MP 得 <span class="tex-math">(H\to B)\to(H\to p)</span>。最后写 <span class="tex-math">L1</span> 实例 <span class="tex-math">H\to B</span> 并用 MP 得 <span class="tex-math">H\to p</span>。</p>
</dd>
</dl>
<p><strong>1.6　怎样实现一个形式推导检查程序？</strong></p>
<p>先将公式解析为语法树。对每行依次检查三种来源。前提行检查成员资格，公理行用模式匹配并保证同一模式变量的所有出现对应相同子树，MP 行检查两条引用行都早于当前行，且恰有 <span class="tex-math">A,A\to B</span> 的形状，当前行等于 <span class="tex-math">B</span>。最后一行还须等于目标。可用仅含 <span class="tex-math">p,p\to q,q</span> 的合法推导做正例，再把最后一行改成 <span class="tex-math">r</span> 作反例。</p>
<p><strong>1.7　语义后承能归结为重言式吗？</strong></p>
<p>有限前提 <span class="tex-math">\Gamma=\{p_1,\ldots,p_n\}</span> 时，<span class="tex-math">\Gamma\models p</span> 等价于 <span class="tex-math">\models p_1\to(\cdots\to(p_n\to p))</span>。空前提直接检验 <span class="tex-math">p</span>。无限前提时，由紧致性，后承成立当且仅当存在一个有限子集已经推出 <span class="tex-math">p</span>。因此成立时可用该子集构造重言式，若不成立，<span class="tex-math">p</span> 本身便不是重言式。这里得到的是存在性，未提供对任意无限前提都能终止的选取算法。</p>
<p><strong>1.8　能同时有 <span class="tex-math">\Gamma\vdash p</span> 和 <span class="tex-math">\Gamma\vdash\neg p</span> 吗？</strong></p>
<p>取 <span class="tex-math">\Gamma=\{p,\neg p\}</span> 即可。这样的前提集不一致，在经典逻辑中可推出任意公式。若另外要求前提集有模型，可靠性就排除了这种情况。</p>
<p><strong>1.9　判定 <span class="tex-math">\Gamma\vdash p</span> 的程序总会结束吗？</strong></p>
<p>对有限命题前提，枚举前提和目标中共 <span class="tex-math">n</span> 个原子的 <span class="tex-math">2^n</span> 种指派，寻找使前提全真且目标为假的反例即可。对可有效枚举的无限前提，可依次对已经枚举出的有限前提做检查。若可证，某个有限阶段会确认。若不可证，该程序可能一直运行。任意无限集合还需先说明怎样把它提供给程序。</p>
</div>

## 第二章　一阶逻辑

<div class="exam-body" v-pre>
<p><strong>2.1　为什么 <span class="tex-math">K4,K5</span> 中的变量条件不能删？</strong></p>
<p><span class="tex-math">K4</span> 为 <span class="tex-math">\forall x\,A\to A[t/x]</span>，要求代入项 <span class="tex-math">t</span> 中的变元不会被捕获。整数上 <span class="tex-math">\forall x\exists y\,(x&lt;y)</span> 为真，若直接用 <span class="tex-math">y</span> 代入 <span class="tex-math">x</span> 得到 <span class="tex-math">\exists y\,(y&lt;y)</span> 就错了。先把受约束的 <span class="tex-math">y</span> 改名为 <span class="tex-math">z</span>，即可合法得到 <span class="tex-math">\exists z\,(y&lt;z)</span>。</p>
<p><span class="tex-math">K5</span> 为 <span class="tex-math">\forall x(A\to B)\to(A\to\forall x B)</span>，要求 <span class="tex-math">x</span> 不在 <span class="tex-math">A</span> 中自由出现。令 <span class="tex-math">A=B=P(x)</span>，在论域 <span class="tex-math">\{0,1\}</span> 中只有 <span class="tex-math">0</span> 满足 <span class="tex-math">P</span>。取 <span class="tex-math">x=0</span> 时，前件为真，后件为假，说明不能任意移出 <span class="tex-math">A</span>。</p>
<p><strong>2.2　若 <span class="tex-math">\Gamma\models p</span>，任一使前提全真的解释都使 <span class="tex-math">p</span> 真吗？</strong></p>
<p>先辨清“解释”是结构还是结构连同一次指派。若按课程约定把 <span class="tex-math">\Gamma\models p</span> 解释成每个使前提在所有指派下都真的结构，也使 <span class="tex-math">p</span> 在所有指派下都真，则题述对单次指派未必成立。例如 <span class="tex-math">\{P(x)\}\models\forall xP(x)</span> 在此约定下成立，但上题中取 <span class="tex-math">x=0</span> 时，<span class="tex-math">P(x)</span> 真且全称句假。若改用逐指派定义的局部后承，题述恰好就是定义。对闭句两种约定一致。</p>
<p><strong>2.3　一阶逻辑中的真有几个层次？</strong></p>
<p>固定结构 <span class="tex-math">M</span>，存在指派使公式真，称在 <span class="tex-math">M</span> 中可满足。对任意指派都真，写作 <span class="tex-math">M\models A</span>。若每个结构都满足它，则 <span class="tex-math">\models A</span>，称逻辑有效。对于不含自由变元的句子，固定结构后改变指派不影响真值。</p>
</div>

## 第三章　算术、解释和递归

<div class="exam-body" v-pre>
<p><strong>3.1　把 Peano 条件写成一阶公理就能唯一确定自然数吗？</strong></p>
<p>若等号仅作为普通二元谓词，还需明确它的解释与替换规则。即使采用标准等号语义和完整的一阶归纳模式，也仍有非标准模型。给算术语言加一个常元 <span class="tex-math">c</span> 和所有句子 <span class="tex-math">c&gt;\overline n</span>。任意有限部分都能在自然数中把 <span class="tex-math">c</span> 解释得足够大。由紧致性，整个集合有模型，其中 <span class="tex-math">c</span> 大于每个标准数码所指的元素。</p>
<p><strong>3.2　<span class="tex-math">L</span> 是否决定了蕴涵的真值表？</strong></p>
<p>限于二值、真值函数式解释，要求所有公理实例恒真且 MP 保真。记蕴涵运算为 <span class="tex-math">F</span>。MP 排除 <span class="tex-math">F(1,0)=1</span>。在 <span class="tex-math">L1</span> 中令 <span class="tex-math">A</span> 真，再用 MP，得到对任意 <span class="tex-math">b</span> 有 <span class="tex-math">F(b,1)=1</span>。若 <span class="tex-math">F(0,0)=0</span>，令 <span class="tex-math">L2</span> 中三个变元都假，则每层蕴涵都假，矛盾。故 <span class="tex-math">F(0,0)=1</span>，四项正是实质蕴涵。这个论证依赖二值和保真要求。</p>
<p><strong>3.3　Frege 组合原则怎样体现在一阶语义中？</strong></p>
<p>在整数结构中把 <span class="tex-math">f</span> 解释为加一，把 <span class="tex-math">P</span> 解释为偶数集合。给 <span class="tex-math">x</span> 指派 <span class="tex-math">3</span>，先求项 <span class="tex-math">f(x)</span> 的值 <span class="tex-math">4</span>，再判断 <span class="tex-math">4</span> 是否属于偶数集合，得 <span class="tex-math">P(f(x))</span> 真。若加上全称量词，就需让 <span class="tex-math">x</span> 依次取遍论域来判断子公式。复合式的意义由子式及其组合方式决定。</p>
<p><strong>3.4　递归函数与程序设计有哪些对应？</strong></p>
<p>初始函数类似常量、后继和参数读取，复合对应把一个调用的结果交给另一个调用。原始递归 <span class="tex-math">f(0)=1,\ f(n+1)=(n+1)f(n)</span> 可用从 <span class="tex-math">1</span> 到 <span class="tex-math">n</span> 的有界循环求阶乘。无界极小化则像不断增加候选值直到条件满足的循环。若找不到见证，计算可能永不停止，因而得到部分函数。</p>
</div>
