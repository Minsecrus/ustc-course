---
title: "2018 年秋季学期微机原理与系统（B）期末试卷（回忆版）及参考解答"
---

# 2018 年秋季学期微机原理与系统（B）期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/cs/microcomputer-embedded/2018-fall-final-b) / [答案](/cs/microcomputer-embedded/2018-fall-final-b-answers) / **试题+答案** · [下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/microcomputer-embedded/pdf/2018-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/microcomputer-embedded/latex/2018-fall-final-b/2018-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷由 Lyncien 回忆整理（2018.12.24），仅第三大题第 (1) 问附有答案。）</span></p>
<h2 class="unnumbered" id="一简答题106">一、简答题（10*6%）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>什么是单片机</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>什么是单板机</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>为什么说选择主板就是选择控制芯片电路</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以下两个段，偏移量为 100H 和 101H 的位置存储的数据分别是？</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">DSEG1 SEGMENT</td>
<td style="text-align: left;">DSEG2 SEGMENT</td>
</tr>
<tr>
<td style="text-align: left;">ORG 100H</td>
<td style="text-align: left;">ORG 100H</td>
</tr>
<tr>
<td style="text-align: left;">DATA1 DB  ‘AB’</td>
<td style="text-align: left;">DATA2 DW  ‘AB’</td>
</tr>
<tr>
<td style="text-align: left;">DSEG1 ENDS</td>
<td style="text-align: left;">DSEG2 ENDS</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><code>MOV AX,[BX]</code>，BX 的内容已知，需要几个总线周期？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>AX=5678H，BX=ADBCH，执行 <code>SUB AL,BL</code> 后，AX=？，标志位 O/S/C/Z 分别是？</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>把 EAX 清零，写出 3 种方法，哪种效率最高？</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>判断指令正误，指出错误原因</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><code>MOV AX,BL</code></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><code>XCHG [BX],[DI]</code></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><code>OUT 200H,AL</code></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>？<span class="exam-recall-note">（回忆版注：本题原回忆稿缺失，仅记为“？”。）</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>GDT 和 LDT 都是一个系统段，正确？不正确？原因</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>为了快速处理中断，IDTR 直接给出了 IDT 的地址，正确吗？不正确？原因</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>编写程序段，计算 Z=SIN（X+Y），X,Y,Z 为已定义的双精度浮点数变量</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>IEEE754 规定的规范的单精度和双精度浮点数都有一个隐藏位 1，为什么扩展精度的浮点数没有隐藏位？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>Pentium 处理器寄存器是 32 位的，数据总线是 64 位的，这样有什么好处？</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、编程题（10%+16%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>编写宏 <code>MEDIAN3 X,Y,Z,RESULT</code>。X,Y,Z,RESULT 为长度 16 位，计算 X,Y,Z 的中位数，存在 RESULT 中。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>定义字节变量 RESULT，数组 ARRAY，判断长度为 NUMBER 的数组中存储的字符串是否为回文数？例如，“12321”是回文数，“12345”不是。若是，RESULT=1，否则为 0。</p>
</dd>
</dl>
</div>

## 三、接口题（14%）

<div class="exam-body" v-pre>
<p><em>图片</em>（PA 端口接 8 个 LED0–7，PC_7 接开关，A1A2 接 82C55 的 A0A1，3-8 译码器的 Y4 接 82C55 的 CE#，A7 接 3-8 译码器 G1，A6A5 接或门再接 3-8 译码器 G2A#，A4A3A0 接 3-8 译码器的 CBA），</p>
<p>功能：开关闭合，LED0–3 亮，4–7 灭；开关断开，LED0–3 灭，4–7 亮。</p>
<p><span class="exam-recall-note">（回忆版注：原题附有接口电路图，回忆稿未提供图片，仅以上述文字描述连接关系。）</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出 PA，PC，控制端口的地址</p>
<p><strong>【解答】</strong> 90H，94H，96H</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>满足以上功能的 82C55 初始化代码</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>满足以上功能的代码</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>若上面 D0–D7 改为接至 8086 的 D8–D15，可以吗？为什么？</p>
</dd>
</dl>
</div>
