---
pageClass: material-page
title: "数理逻辑复习整理"
---

# 数理逻辑复习整理

<div class="exam-links">

[全部资料](/materials/) · [数理逻辑](/cs/mathematical-logic/) · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/cs-review/pdf/mathematical-logic-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/cs-review/mathematical-logic-review.tex)

</div>

> **复习提纲**　串联命题演算与一阶逻辑的可靠性、完全性、形式算术、递归函数和不完全性定理。 据童世炜《数理逻辑整理》（2015 年 6 月 18 日）节选改写，补充例子和适用条件。

<div class="exam-body" v-pre>
<p>据童世炜《数理逻辑整理》（2015 年 6 月 18 日）节选改写。保留命题演算、一阶逻辑、形式算术与递归函数三条主线，补充演算例子及定理条件。读公式时先分清讨论的是语法推导 <span class="tex-math">\vdash</span>，还是语义后承 <span class="tex-math">\models</span>。</p>
</div>

## 一、从命题公理到推导

<div class="exam-body" v-pre>
<p>取否定与蕴涵为基本联结词。设 <span class="tex-math">A,B,C</span> 为任意公式。命题系统 <span class="tex-math">L</span> 采用公理模式 <span class="tex-math tex-display">\begin{aligned}
 L1&amp;\quad A\to(B\to A),\\
 L2&amp;\quad (A\to(B\to C))\to((A\to B)\to(A\to C)),\\
 L3&amp;\quad (\neg A\to\neg B)\to(B\to A).
\end{aligned}</span> MP 规则允许由 <span class="tex-math">A</span> 和 <span class="tex-math">A\to B</span> 推出 <span class="tex-math">B</span>。模式中字母的一次替换必须在整条公式中保持一致。</p>
</div>

### 例一　五行推出同一律

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">p\to((p\to p)\to p)</span>，由 <span class="tex-math">L1</span> 取 <span class="tex-math">A=p,B=(p\to p)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">(p\to((p\to p)\to p))\to((p\to(p\to p))\to(p\to p))</span>，由 <span class="tex-math">L2</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">(p\to(p\to p))\to(p\to p)</span>，对第 1、2 行用 MP。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">p\to(p\to p)</span>，由 <span class="tex-math">L1</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">p\to p</span>，对第 4、3 行用 MP。</p>
</dd>
</dl>
<p>写直接证明时，要能指出每一行的依据。若允许使用演绎定理，则从假设 <span class="tex-math">p</span> 立即得到 <span class="tex-math">p</span>，再解除假设便可得到同一律。两种书写对“步数”的计数规则不同。</p>
</div>

### 例二　用演绎定理证明假言三段论

<div class="exam-body" v-pre>
<p>演绎定理给出 <span class="tex-math">\Gamma\cup\{A\}\vdash B</span> 当且仅当 <span class="tex-math">\Gamma\vdash A\to B</span>。临时加入 <span class="tex-math">p\to q,q\to r,p</span>。用 MP 先得 <span class="tex-math">q</span> 再得 <span class="tex-math">r</span>，按相反顺序解除三个假设，得到 <span class="tex-math tex-display">\vdash(p\to q)\to((q\to r)\to(p\to r)).</span> 若要用反证法证 <span class="tex-math">\Gamma\vdash p</span>，可在 <span class="tex-math">\Gamma\cup\{\neg p\}</span> 下推出某个 <span class="tex-math">q</span> 和 <span class="tex-math">\neg q</span>，再用经典逻辑的反证律。若在 <span class="tex-math">\Gamma\cup\{p\}</span> 下推出矛盾，得到的是 <span class="tex-math">\Gamma\vdash\neg p</span>。</p>
</div>

### 从证明的形状读出三个性质

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>单调性。</strong> 若 <span class="tex-math">\Gamma\vdash A</span> 且 <span class="tex-math">\Gamma\subseteq\Delta</span>，同一推导也是从 <span class="tex-math">\Delta</span> 出发的推导。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>有限性。</strong> 每个证明只有有限多行。即使 <span class="tex-math">\Gamma</span> 无限，若 <span class="tex-math">\Gamma\vdash A</span>，仍存在有限 <span class="tex-math">\Gamma_0\subseteq\Gamma</span> 使 <span class="tex-math">\Gamma_0\vdash A</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>不一致的后果。</strong> 若 <span class="tex-math">\Gamma</span> 同时推出 <span class="tex-math">B</span> 与 <span class="tex-math">\neg B</span>，由经典重言式 <span class="tex-math">B\to(\neg B\to A)</span> 和两次 MP 可推出任意 <span class="tex-math">A</span>。</p>
</dd>
</dl>
</div>

### 判定后承时找什么

<div class="exam-body" v-pre>
<p>可靠性指 <span class="tex-math">\Gamma\vdash A</span> 蕴含 <span class="tex-math">\Gamma\models A</span>。完全性指反向蕴含。由这两条和证明的有限性可得语义紧致性。若 <span class="tex-math">\Gamma\models A</span>，某个有限子集已经语义蕴含 <span class="tex-math">A</span>。等价地，若每个有限子集均可满足，则整个集合可满足。</p>
<p>对有限命题前提，可检验 <span class="tex-math">\Gamma\cup\{\neg A\}</span> 是否有满足指派。若有，它便反驳后承。若没有，后承成立。例如 <span class="tex-math">p\to q,q</span> 无法推出 <span class="tex-math">p</span>，反例是 <span class="tex-math">p</span> 假、<span class="tex-math">q</span> 真。双重否定律则给出 <span class="tex-math">\neg\neg p</span> 和 <span class="tex-math">p</span> 在每个指派下等值，但它们的语法树不同，形式推导中消去双重否定仍需给出依据。</p>
</div>

## 二、一阶逻辑中的变元与量词

### 结构、指派和量词的作用

<div class="exam-body" v-pre>
<p>结构 <span class="tex-math">M</span> 给出非空论域 <span class="tex-math">D</span>，把常元解释为域中元素，把 <span class="tex-math">n</span> 元函数符号解释为从 <span class="tex-math">D^n</span> 到 <span class="tex-math">D</span> 的函数，把 <span class="tex-math">n</span> 元关系符号解释为 <span class="tex-math">D^n</span> 的子集。指派 <span class="tex-math">s</span> 给每个个体变元指定一个域中元素。项求值得到元素，原子公式判断关系是否成立。</p>
<p>写 <span class="tex-math">s[x\mapsto d]</span> 表示只把 <span class="tex-math">x</span> 的值改成 <span class="tex-math">d</span>。全称量词要求对每个 <span class="tex-math">d\in D</span> 都有 <span class="tex-math">M,s[x\mapsto d]\models A</span>，存在量词则只要求至少有一个这样的 <span class="tex-math">d</span>。例如在自然数通常次序中，<span class="tex-math">\forall x\exists y\,(x&lt;y)</span> 为真，因为可按 <span class="tex-math">x</span> 选 <span class="tex-math">y=x+1</span>。交换量词得到 <span class="tex-math">\exists y\forall x\,(x&lt;y)</span>，取 <span class="tex-math">x=y</span> 即见其假。</p>
<p>若所有指派都满足 <span class="tex-math">A</span>，记 <span class="tex-math">M\models A</span>。将 <span class="tex-math">A</span> 的自由变元全部用全称量词封闭得到 <span class="tex-math">\widehat A</span>，则 <span class="tex-math">M\models A</span> 当且仅当 <span class="tex-math">M\models\widehat A</span>。讨论带前提的一阶逻辑时，本节沿用课程的全局后承约定，要求每个满足全部前提的结构也满足结论。</p>
</div>

### 检查两条量词公理和全称推广

<div class="exam-body" v-pre>
<p>命题公理模式在一阶系统 <span class="tex-math">K</span> 中仍然适用，另有 <span class="tex-math tex-display">K4\quad \forall x\,A\to A[t/x],\qquad
 K5\quad \forall x(A\to B)\to(A\to\forall x\,B).</span> <span class="tex-math">K4</span> 要求 <span class="tex-math">t</span> 对 <span class="tex-math">A</span> 中的 <span class="tex-math">x</span> 可自由代入。<span class="tex-math">K5</span> 要求 <span class="tex-math">x</span> 在 <span class="tex-math">A</span> 中不自由出现。例如将 <span class="tex-math">y</span> 代入 <span class="tex-math">\exists y\,R(x,y)</span> 中的 <span class="tex-math">x</span> 前，先将约束变元改为未出现过的 <span class="tex-math">z</span>，再代入得到 <span class="tex-math">\exists z\,R(y,z)</span>。</p>
<p>全称推广规则从 <span class="tex-math">A</span> 得 <span class="tex-math">\forall x\,A</span>。按全局后承理解，若固定结构使 <span class="tex-math">A</span> 对所有指派真，推广后仍对所有指派真。若把一个临时假设 <span class="tex-math">H</span> 移到蕴涵前件，则要检查推导中推广的变元是否在 <span class="tex-math">H</span> 中自由出现。一个常用的充分条件是所有推广变元均不在 <span class="tex-math">H</span> 中自由出现。特别地，若 <span class="tex-math">H</span> 是句子，该条件自动成立。</p>
<p><strong>为什么需要条件？</strong> 从假设 <span class="tex-math">P(x)</span> 作全称推广可以得到 <span class="tex-math">\forall xP(x)</span>。若不加限制地解除该假设，就会断言 <span class="tex-math">\vdash P(x)\to\forall xP(x)</span>。取论域 <span class="tex-math">\{0,1\}</span> 且 <span class="tex-math">P</span> 只在 <span class="tex-math">0</span> 处成立，指派 <span class="tex-math">x=0</span> 就推翻了这个断言。</p>
</div>

### 量词变换与可判定性

<div class="exam-body" v-pre>
<p>经典逻辑中 <span class="tex-math">\neg\forall x\,A</span> 等值于 <span class="tex-math">\exists x\,\neg A</span>，<span class="tex-math">\neg\exists x\,A</span> 等值于 <span class="tex-math">\forall x\,\neg A</span>。改名必须避免捕获其他自由变元。若已知 <span class="tex-math">\forall x(P(x)\to Q(x))</span> 与 <span class="tex-math">\exists xP(x)</span>，在任意模型里选出满足 <span class="tex-math">P</span> 的一个见证。由全称条件，该见证也满足 <span class="tex-math">Q</span>，因此 <span class="tex-math">\exists xQ(x)</span> 为真。整个论证没有指定该见证必须是某个预先给出的常元。</p>
<p>一阶逻辑的可靠性、完全性仍连接推导和语义。对给定的有限形式证明，可逐行检查公理与规则。对一般一阶公式，是否逻辑有效却不可判定。在通常有效给出的语言中可以枚举证明，若公式有效，最终能找到证明。公式无效时，这样的搜索可能永不停止。</p>
</div>

## 三、等词、形式算术与归纳

<div class="exam-body" v-pre>
<p>在带标准等号的一阶逻辑中，相等的对象代入同一函数得到相等的结果，代入同一关系的对应位置保持真值。若从普通二元谓词出发形式化等词，需要写出自反性及函数、关系的替换条件。公式中涉及约束变元的替换仍要避免捕获。</p>
<p>用 <span class="tex-math">0</span> 和后继 <span class="tex-math">S</span> 表示数码，<span class="tex-math">\overline n=S^n(0)</span>。算术公理要求 <span class="tex-math">Sx\ne0</span>，且 <span class="tex-math">Sx=Sy</span> 蕴含 <span class="tex-math">x=y</span>。加法与乘法按第二个参数递归， <span class="tex-math tex-display">\begin{aligned}
 x+0&amp;=x,&amp;x+S(y)&amp;=S(x+y),\\
 x\cdot0&amp;=0,&amp;x\cdot S(y)&amp;=x\cdot y+x.
\end{aligned}</span> 每个允许的公式 <span class="tex-math">A(x)</span> 都给出一个归纳实例 <span class="tex-math tex-display">\bigl(A(0)\land\forall x(A(x)\to A(Sx))\bigr)\to\forall xA(x).</span> 如果 <span class="tex-math">A</span> 还含其他自由参数，可将该实例对这些参数全称封闭。</p>
<p><strong>例。</strong> <span class="tex-math">x+0=x</span> 已由定义给出。证明另一个方向 <span class="tex-math">0+x=x</span> 时，取 <span class="tex-math">A(x)</span> 为此等式。基步 <span class="tex-math">0+0=0</span>，归纳步由 <span class="tex-math">0+x=x</span> 得 <span class="tex-math">0+S(x)=S(0+x)=S(x)</span>。由归纳模式得到 <span class="tex-math">\forall x(0+x=x)</span>。这个例子说明递归方程对两个参数的处理并不对称。</p>
</div>

## 四、递归函数与不完全性

<div class="exam-body" v-pre>
<p>常零函数、后继函数和投影函数经有限次复合与原始递归生成原始递归函数。一种递归形式是 <span class="tex-math tex-display">f(\mathbf x,0)=g(\mathbf x),\qquad
 f(\mathbf x,n+1)=h(\mathbf x,n,f(\mathbf x,n)).</span> 如果给定的 <span class="tex-math">g,h</span> 都是全函数，此处只需做有限轮更新。再允许无界极小化，寻找首个使条件成立的数，若搜索永不结束，就得到未定义的输入。</p>
<p><strong>可表示性。</strong> 对一个数论关系 <span class="tex-math">R</span>，可考察是否存在公式 <span class="tex-math">\rho</span>，使每组具体数码代入后，关系成立时理论能证明 <span class="tex-math">\rho</span>，关系不成立时能证明 <span class="tex-math">\neg\rho</span>。对函数还需表达给定输入的输出存在且唯一。例如后继函数可用 <span class="tex-math">y=S(x)</span> 表示。逐个标准数码可证与一个统一的全称断言可证是两种要求。</p>
<p><strong>第一不完全性定理。</strong> 按常用的 Rosser 加强形式，一致、可有效公理化且包含足够初等算术的理论存在一个句子 <span class="tex-math">G</span>，使理论既不能证明 <span class="tex-math">G</span>，也不能证明 <span class="tex-math">\neg G</span>。直观上，数码可以编码有限公式与推导，算术因而能够表达关于证明的某些陈述。精确证明还需要对角化等步骤。</p>
<p><strong>第二不完全性定理。</strong> 对满足通常可导性条件的足够强的一致算术理论 <span class="tex-math">T</span>，用标准方式在 <span class="tex-math">T</span> 中表达“<span class="tex-math">T</span> 没有矛盾证明”得到的句子 <span class="tex-math">\mathrm{Con}(T)</span>，不能由 <span class="tex-math">T</span> 自身证明。</p>
<p><strong>自检。</strong> 为什么这与一阶逻辑完全性相容？逻辑完全性说，所有模型中都成立的后承可以形式推出。理论完备性问的是对每个句子，理论能否决定它或它的否定。若 <span class="tex-math">G</span> 独立于 <span class="tex-math">T</span>，由一阶逻辑完全性，<span class="tex-math">T</span> 有使 <span class="tex-math">G</span> 真的模型，也有使它假的模型。因此两条定理可以同时成立。</p>
</div>
