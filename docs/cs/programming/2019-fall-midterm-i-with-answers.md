---
title: "2019 年秋季学期程序设计 I 期中试卷及参考解答"
---

# 2019 年秋季学期程序设计 I 期中试卷及参考解答

<div class="exam-links">

[试题](/cs/programming/2019-fall-midterm-i) / [答案](/cs/programming/2019-fall-midterm-i-answers) / **试题+答案** · [下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2019-fall-midterm-i-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2019-fall-midterm-i/2019-fall-midterm-i.tex)

</div>

## 一、选择题（每题 2 分，30 题，共计 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C 语言程序从（）开始执行。</p>
<p>A) 程序中第一条可执行语句B) 程序中第一个函数</p>
<p>C) 程序中的 main 函数D) 包含文件中的第一个函数</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>下面是合法标识符的是（）。</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>表达式 <code>10!=9</code> 的值是（）。</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><code>int a=2;</code> 下列等式，浮点型变量 b 的结果不为 0.5 的是（）。</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在 C 语言中，以<span class="blank"></span>作为字符串结束标志（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <code>'\n'</code></td>
<td style="text-align: left;">B) <code>' '</code></td>
<td style="text-align: left;">C) <code>'0'</code></td>
<td style="text-align: left;">D) <code>'\0'</code></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C 语言中的简单数据类型包括（）。</p>
<p>A) 整型、实型、逻辑型B) 整型、实型、逻辑型、字符型</p>
<p>C) 整型、字符型、逻辑型D) 整型、实型、字符型</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 a 为 int 型变量，执行下列赋值语句后，a 的取值分别是（）。</p>
<p><code>a=125.534;    a=(int)125.521  \opt{A) 125,31,1}\opt{B) 125,1,20}\opt{C) 125,31,20}\opt{D) 125.534,2,20}    \textbf{【解答】}\  B    \item[{8.}]  设有如下程序段，下面描述中正确是（\qquad）。  \qquad\lstinline</code>int k=10; while(k=0) k=k-1;@</p>
<p>A) 循环执行一次B) 循环是无限循环</p>
<p>C) 循环体语句一次也不执行D) 循环体语句执行一次</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>以下程序的输出结果为（）。</p>
<pre><code>int i;
void prt( )
{ for(i=5;i&lt;8;i++)    printf(&quot;%c&quot;,&#39;*&#39;);
  printf(&quot;\t&quot;);
}
main( )
{  for(i=5;i&lt;=8;i++)  prt( );
}</code></pre>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <code>***</code></td>
<td style="text-align: left;">B) <code>***    ***    ***    ***</code></td>
</tr>
<tr>
<td style="text-align: left;">C) <code>***      ***</code></td>
<td style="text-align: left;">D) <code>*    *    *</code></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>C 语言中 while 和 do-while 循环的主要区别是（）。</p>
<p>A) do-while 的循环体至少无条件执行一次</p>
<p>B) while 的循环控制条件比 do-while 的循环控制条件严格</p>
<p>C) do-while 允许从外部转到循环体内</p>
<p>D) do-while 的循环体不能是复合语句</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>若 x 为 int 型变量，则执行以下语句后，x 的值为（）。</p>
<p><code>x=6; x+=x-=x*x;</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>已知字母 A 的 ASCII 码为十进制数 65，且 c2 为字符型，则执行语句 <code>c2='A'+'6'-'3'</code> 后，c2 为（）。</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>设 C 语言中，一个 int 型数据在内存中占 2 个字节，则 unsigned int 型数据的取值范围为（）。</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>设有说明：<code>char w; int x; float y; double z;</code> 则表达式 <code>w*x+z-y</code> 值的数据类型为（）。</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>执行语句 <code>for(i=1;i++&lt;4; );</code> 后变量 i 的值是（）。</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>有以下程序片段：</p>
<pre><code>Int k =0;
While(k=1){k++}</code></pre>
<p>则此片段执行的次数为（）。</p>
<p><strong>【解答】</strong> B, C</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>有以下程序片段</p>
<pre><code>#include &lt;stdio.h&gt;
main(){
    int x=011;
    printf(&quot;%d\n&quot;,++x);
}</code></pre>
<p>程序运行后的输出结果是（）。</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>下面不正确的字符常量是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <code>"c"</code></td>
<td style="text-align: left;">B)</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">”@</td>
<td style="text-align: left;">C) <code>''</code></td>
<td style="text-align: left;">D) <code>'K'</code></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A, B, C</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>已知 <code>int x=10,y=20,z=30;</code> 以下语句执行后 x, y, z 的值是（）。</p>
<p><code>if(x&gt;y) z=x; x=y; y=z;</code></p>
<p>A) x=10, y=20, z=30B) x=20, y=30, z=30</p>
<p>C) x=20, y=30, z=10D) x=20, y=30, z=20</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
main()
{int a=1,b=0;
 if(!a) b++;
 else if(a==0)  if(a) b+=2;
 else b+=3;
 printf(&quot;%d\n&quot;,b);
}</code></pre>
<p>程序运行后的输出结果是（）。</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>有以下程序</p>
<pre><code>#include &lt;stdio.h&gt;
main()
{int c=0,k;
 for(k=1;k&lt;3;k++)
 switch(k)
 {default:c+=k;
  case 2:c++;break;
  case 4:c+=2;break;
 }
 printf(&quot;%d\n&quot;,c);
}</code></pre>
<p>程序运行后的输出结果是（）。</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>若有如下语句</p>
<pre><code>int x=3;
do{printf(&quot;%d\n&quot;,x-=2);}     while(!(--x));</code></pre>
<p>则上面程序段（）。</p>
<p>A) 输出的是 1B) 输出的是 1 和 <span class="tex-math">-2</span></p>
<p>C) 输出的是 3 和 0D) 是死循环</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>在 C 语言中，char 型数据在内存中的存储形式是（）。</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>设 x、y 和 z 是 int 型变量，且 x=3，y=4，z=5，则下面表达式中值为 0 是（）。</p>
<p>A) <code>'x'&amp;&amp;'y'</code></p>
<p>B) <code>x&lt;=y</code></p>
<p>C) <code>x||y+z&amp;&amp;y-z</code></p>
<p>D) <code>!((x&lt;y)&amp;&amp;!z||1)</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>设整型变量 i 值为 2，表达式 <code>i+(++i)</code> 的结果是（）。</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>26.</span></dt>
<dd>
<p>设整型变量 m, n, a, b, c, d 均为 1，执行 <code>(m=a&gt;b)&amp;&amp;(n=c&gt;d)</code> 后，m, n 的值是（）。</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>27.</span></dt>
<dd>
<p>以下选项中，（）是不正确的 C 语言字符型常量。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <code>'a'</code></td>
<td style="text-align: left;">B) <code>'\x41'</code></td>
<td style="text-align: left;">C) <code>'\101'</code></td>
<td style="text-align: left;">D) <code>"a"</code></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>28.</span></dt>
<dd>
<p>下列关于 C 语言的说法错误的是（）。</p>
<p>A) C 程序的工作过程是编辑、编译、连接、运行</p>
<p>B) C 语言不区分大小写。</p>
<p>C) C 程序的三种基本结构是顺序、选择、循环</p>
<p>D) C 程序从 main 函数开始执行</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>29.</span></dt>
<dd>
<p>（）不是构成 C 语言的基本数据类型。</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>30.</span></dt>
<dd>
<p><span class="tex-math">-1</span> 的补码为（）。</p>
<p><strong>【解答】</strong> C</p>
</dd>
</dl>
</div>

## 二、程序题（3 题，共计 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>有一个分数序列：2/1，3/2，5/3，8/5，13/8，……编程求这个序列的前 20 项之和。（10分）</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原卷仅给出评分细节，无参考程序）</span></p>
<p>评分细节：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>类型为 double。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>编写程序，用来判断一个整数是否为素数。（10分）</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原卷仅给出评分细节，无参考程序）</span></p>
<p>评分细节：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果范围是 1 到 n，扣 2 分；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>表达出思想即可，细节酌情扣分。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将三个数排序并按升序输出，写出你想到的最优解法。（10+10分）</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原卷仅给出评分细节，无参考程序）</span></p>
<p>评分细节：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>不使用任何算法，满分 10 分；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>使用冒泡排序，满分 15 分；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>使用快速排序，满分 20 分；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>细节酌情扣分，使用其他排序算法，酌情加分，鼓励课外学习。</p>
</dd>
</dl>
</dd>
</dl>
</div>
