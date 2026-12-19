---
title: "2018 年秋季学期计算机系统概论期中试卷"
---

# 2018 年秋季学期计算机系统概论期中试卷

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/intro-computer-systems/pdf/2018-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/intro-computer-systems/latex/2018-fall-midterm/2018-fall-midterm.tex)

</div>

## PART A: Short answers (28 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>A1</span></dt>
<dd>
<p><strong>(3 points)</strong> Add the two hexadecimal 2’s complement integers below:</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: right;">x90A</td>
</tr>
<tr>
<td style="text-align: right;"><u><span class="tex-math">+</span>x2018</u></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>A2</span></dt>
<dd>
<p><strong>(3 points)</strong> The IR (Instruction Register) holds the instruction that is to be executed. Given that the instruction bits can be hold in the MDR, why is IR necessary?</p>
</dd>
<dt><span>A3</span></dt>
<dd>
<p><strong>(3 points)</strong> Perform the following logical representations. Express your answers in hexadecimal notation.</p>
<div class="center">
<p>x1958 AND (x1958 OR x2015) AND (x2018 OR (x1958 AND x2018))</p>
</div>
</dd>
<dt><span>A4</span></dt>
<dd>
<p><strong>(3 points)</strong> About IEEE. <span class="exam-note">（注：原卷此题仅有这一句，未给出具体题目。）</span></p>
</dd>
<dt><span>A5</span></dt>
<dd>
<p><strong>(4 points)</strong> Given two 6-bit inputs A and B, where A=x30 and B=x12. If C is a 6-bit output from an adder, where C=A+B, answer the following questions:</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(2 points) Assuming that A, B, and C are treated as unsigned numbers, is C a valid result? If not, explain why not. If yes, write the values of C in decimal.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(2 points) Assuming that A, B, and C are treated as 2’s complement numbers, is C a valid result? If not, explain why not. If yes, write the value of C in decimal.</p>
</dd>
</dl>
</dd>
<dt><span>A6</span></dt>
<dd>
<p><strong>(4 points)</strong> Is the pair of functions <span class="tex-math">f_1</span>, <span class="tex-math">f_2</span> together logically complete? Prove that your answer is correct. Hint: prove that the two functions can construct the AND, OR and NOT functions.</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: center;">B</td>
<td style="text-align: center;"><span class="tex-math">f_1</span></td>
<td style="text-align: center;"><span class="tex-math">f_2</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>A7</span></dt>
<dd>
<p><strong>(4 points)</strong> Consider the following LC-3 instruction (x3500 is the address at which the instruction is located):</p>
<div class="center">
<p>x3500LD R5, <span class="blank"></span> ; we want to put the value x2333 in register R5.</p>
</div>
<p>Given the above instruction, what is the range of memory addresses at which the value x2BFF can be stored such that the above instruction can be executed successfully?</p>
</dd>
<dt><span>A8</span></dt>
<dd>
<p><strong>(4 points)</strong> The current LC-3 memory contains a total of 1 Megabit. If we were to extend it to be byte-addressable as well as DWORD-addressable (a DWORD is 32 bits) without changing its size, and without changing the size of the instructions (16 bits), how many bits would be necessary in the following registers? <span class="exam-note">（注：原卷此处未列出具体寄存器。）</span></p>
</dd>
</dl>
</div>

## PART B: Digital Logic Structure (35 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>B1</span></dt>
<dd>
<p><strong>(7 points)</strong> Using only one decoder, three 2-input AND and three NOT gates, implement a circuit that takes 3-bit a2a1a0 and two position bits p1p0 as input, a 3-bit b2b1b0 as output. The circuit needs to reset (sets to 0) the value of the bit at the position p1p0 in input a2a1a0. E.g., for input a2a1a0=111 and p1p0=01, output b2b1b0=101. For p1p0=11, no bits should be cleared.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>B2</span></dt>
<dd>
<p><strong>(10 points)</strong></p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>(5 points) The input “0101110101” is fed into the FSM shown below serially, one bit at a time, starting with the most left bit. If the machine is initially in state S1S0=00, what series of state transitions does the state machine go through upon receiving the input? Note: in the table below, at time <span class="tex-math">n</span>, the state (S1S0) represents the transformation state after input at time <span class="tex-math">n-1</span>.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">Time</th>
<th style="text-align: center;">State (S1S0)</th>
<th style="text-align: center;">Input (A)</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">00</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">5</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">6</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">7</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">8</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">9</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">1</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>(5 points) The FSM from part (i) represents a sequence recognizer which outputs 1 (Z=1) when it decode the sequence 101. The output Z is a function of the current state (S1S0) only. Draw the output logic for this sequence recognizer. You can use no more than 3 gates.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>B3</span></dt>
<dd>
<p><strong>(8 points)</strong> Describe what the following sequential circuit does in a sentence. Assume that the output Q3Q2Q1Q0 is initially 0000.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>B4</span></dt>
<dd>
<p><strong>(10 points)</strong> An 8-to-1 mux (shown below) outputs one of the eight sources, A, B, C, D, E, F, G, H, depending on S[2:0], as shown. Note the value of S[2:0] corresponding to each source is shown just below the input to the mux. For example, when S[2:0]=001, B is provided to the output.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>We can implement an 8-to-1 mux with a logic circuit of 2-to-1 muxes, as shown below. In this case, the 0 and 1 below the two inputs to each mux correspond to the value of the select line that will cause that input to be provided to the output of that MUX.</p>
<p>Note that only two of the sources are shown. Note also that none of the select bits are labeled.</p>
<p><strong>Your task: complete the 8-to-1 mux.</strong></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## PART C: The Von Neumann Model (20 points)

<div class="exam-body" v-pre>
<p>For the following question, refer to the LC-3 Von Neumann Model below. The current PC and register file is provided, and the LC-3 computer is about to perform a FETCH.</p>
<dl class="exam-list">
<dt><span>C1</span></dt>
<dd>
<p><strong>(4 points)</strong> The data in memory locations x3080, x3081 and x3082 are indicated in hexadecimal on the diagram. For each data word shown in memory, translate them into LC-3 assembly language.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">Address</th>
<th style="text-align: left;">LC-3</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">x3080</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;">x3081</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;">x3082</td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>C2</span></dt>
<dd>
<p><strong>(16 points)</strong> In the diagram below, the LC-3 is about to start the instruction cycle for the instruction at x3080. Update the diagram to reflect the state of the machine after the execution of three full instruction cycles (before fetch the forth instruction). Clearly write the final values in the following components within the diagram below.</p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>(4 points) Register File</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>(4 points) IR and PC</p>
</dd>
<dt><span>iii)</span></dt>
<dd>
<p>(4 points) MAR and MDR</p>
</dd>
<dt><span>iv)</span></dt>
<dd>
<p>(4 points) Memory</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2018-fall-midterm-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## PART D: LC-3 Programming (16 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>D1</span></dt>
<dd>
<p><strong>(10 points)</strong> The code below is an incomplete program to multiply two positive integers in R1 and R2 respectively. The result is written into R0. This code is missing the very first instruction in x3000 and part of the instruction in x3004. Provide these missing parts.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">x3000</th>
<th style="text-align: left;"><span class="blank"></span></th>
<th style="text-align: left;"><span class="blank"></span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">x3001</td>
<td style="text-align: left;">0001 0010 0111 1111</td>
<td style="text-align: left;">ADD R1,R1,#-1</td>
</tr>
<tr>
<td style="text-align: left;">x3002</td>
<td style="text-align: left;">0000 1000 0000 0010</td>
<td style="text-align: left;">BRn x3005</td>
</tr>
<tr>
<td style="text-align: left;">x3003</td>
<td style="text-align: left;">0001 0000 1000 0000</td>
<td style="text-align: left;">ADD R0,R2,R0</td>
</tr>
<tr>
<td style="text-align: left;">x3004</td>
<td style="text-align: left;">0000 <span class="blank"></span> <span class="blank"></span>1 1111</td>
<td style="text-align: left;">BR<span class="blank"></span> x3001</td>
</tr>
<tr>
<td style="text-align: left;">x3005</td>
<td style="text-align: left;">1111 0000 0010 0101</td>
<td style="text-align: left;">HALT</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>D2</span></dt>
<dd>
<p><strong>(6 points)</strong> Assuming the code above is completed to correctly calculate R1*R2, what function would be calculated if the instruction in x3003 were replaced with the following. Phrase your answer in terms of R1 and R2.</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>ADD R0,R0,#-1</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>ADD R0,R0,R1</p>
</dd>
</dl>
</dd>
</dl>
</div>
