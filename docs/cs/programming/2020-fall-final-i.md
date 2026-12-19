---
title: "2020 年秋季学期程序设计 I 期末试卷"
---

# 2020 年秋季学期程序设计 I 期末试卷

<div class="exam-links">

[下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2020-fall-final-i.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2020-fall-final-i/2020-fall-final-i.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一选择题2-分-times-10">一、选择题（2 分 <span class="tex-math">\times</span> 10）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>关于主函数 main，下述哪种定义方式是不符合 C89 或 C99 标准的（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <code>int main( )</code></td>
<td style="text-align: left;">(B) <code>int main(void)</code></td>
</tr>
<tr>
<td style="text-align: left;">(C) <code>int main(int argc,char *argv[])</code></td>
<td style="text-align: left;">(D) <code>void main( )</code></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若变量 x,y 已正确定义并赋值，以下符合 C 语言语法的表达式是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <code>x+1=y</code></td>
<td style="text-align: left;">(B) <code>++x，y=x--</code></td>
</tr>
<tr>
<td style="text-align: left;">(C) <code>x=z+10=z+y</code></td>
<td style="text-align: left;">(D) <code>double(x)/10</code></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下叙述不正确的是（）。</p>
<p>(A) 逗号运算符的运算级最低。</p>
<p>(B) ABC 和 abc 是两个不同的变量。</p>
<p>(C) 若 a 和 b 类型相同，在执行 a=b 后，b 的自身值不变。</p>
<p>(D) <code>'a'</code> 和 <code>"a"</code> 是完全等价的常量。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>有以下一段代码，执行后输出结果是（）。</p>
<pre><code>int a=5; /*将5赋值给整型变量a
a++,a+=3; 将变量a自增后加3后赋值给变量a*/
printf(&quot;%d\n&quot;,a);</code></pre>
<p>(A) 5(B) 6(C) 8(D) 9</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下列叙述中正确的是（）。</p>
<p>(A) 在 switch 语句中，不一定使用 break 语句。</p>
<p>(B) 在 switch 语句中必须使用 default。</p>
<p>(C) break 语句必须与 switch 语句中的 case 配对使用。</p>
<p>(D) break 语句只能用于 switch 语句。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>下能对一维数组 a 进行初始化的语句是（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <code>int a[5]=(0,1,2,3,4)</code></td>
<td style="text-align: left;">(B) <code>int a(5)={}</code></td>
</tr>
<tr>
<td style="text-align: left;">(C) <code>int a[3]={0,1,2}</code></td>
<td style="text-align: left;">(D) <code>int a{5}={10*1}</code></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>以下叙述中不正确的是（）。</p>
<p>(A) 在不同的函数中可以使用相同名字的变量。</p>
<p>(B) 程序中有调用关系的函数必须放在同一个源文件中。</p>
<p>(C) 在一个函数内定义的变量，其变量名只在本函数范围内有效。</p>
<p>(D) 函数中的形式参数是局部变量。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>有以下一段代码，执行后输出结果是（）。</p>
<pre><code>char *s[]={&quot;one&quot;,&quot;two&quot;,&quot;three&quot;},*p;
p=s[1];
printf(&quot;%c,%s\n&quot;,*(p+1),s[0]);</code></pre>
<p>(A) n,two(B) t,one(C) w,one(D) o,two</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设有以下说明语句：</p>
<pre><code>typedef struct stu
{ int a;
  float b;
} stutype;</code></pre>
<p>则下面叙述中错误的是（）。</p>
<p>(A) struct 是结构类型的关键字</p>
<p>(B) struct stu 是用户定义的结构类型</p>
<p>(C) a 和 b 都是结构成员名</p>
<p>(D) stutype 是用户定义的结构体变量名</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>若 fp 是指向某文件的指针，且已读到文件末尾，则库函数 feof(fp) 的返回值（）</p>
<p>(A) EOF(B) <span class="tex-math">-1</span>(C) 非零值(D) NULL</p>
</dd>
</dl>
</div>

## 二、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="blank"></span>是 C 语言的主要组成部分，程序总是从 <span class="blank"></span>开始执行的。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>算法有五大特性，包括确定性、有零个或多个输入、有一个或多个输出、<span class="blank"></span>、<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若有定义语句 <code>int b=2;</code> 则表达式 <code>(b&lt;&lt;2)/(3||b)</code> 的值是 <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C 语言中的标识符的第一个字符必须是 <span class="blank"></span>或 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若有说明：<code>int a[][4]={{4,1,2,3},{4,5,6},{6,7}};</code> 则数组 a 的第一维的大小为 <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>在 C 语言中，数组名表示数组在内存中的 <span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C 语言中的变量按存储类型可以分为四种，其相应的关键字分别是：<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>多数运算符结合性是从左到右，只有三个优先级是从右至左结合的，它们是 <span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <code>int a=1,b=2;</code> 经表达式 <code>a=a^b,b=a^b,a=a^b</code>，运算后 a 的值是 <span class="blank"></span>，b 的值是 <span class="blank"></span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>对于 <code>char *pa[4];</code> 和 <code>char (*pa)[4];</code> 这两种定义方式的区别在于：</p>
<p>前者是 <span class="blank"></span>，后者是 <span class="blank"></span>。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>设 <code>int a[3][2]={2,4,6,8,10};</code> 则 <code>*(a[1]+1)</code> 的值是 <span class="blank"></span>。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>有函数 <code>fun ( float x ) { float y; y= 3*x-4; return y; }</code>，如果调用函数 fun(1.5)，则其返回值是 <span class="blank"></span>。</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>有函数声明为 <code>fun((exp1,exp2),(exp3,exp4,exp5));</code> 该函数调用语句含有 <span class="blank"></span>个实参。</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>文件数据格式分为文本文件（又称 <span class="blank"></span>）和二进制文件；按读/写方式分为顺序文件和 <span class="blank"></span>。</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>用 typedef 定义一个 10 个元素的整型数组类型 ARR，再用 ARR 定义一个 10 个元素的整型数组 <span class="blank"></span>。（2 分）</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>对于关系运算符、算术运算符、赋值运算符，将它们按优先级从高到低进行排列 <span class="blank"></span>。（3 分）</p>
</dd>
</dl>
<h2 class="unnumbered" id="三读程序4-分-times-5">三、读程序（4 分 <span class="tex-math">\times</span> 5）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如下代码：</p>
<pre><code>void f( int y,int *x)
{y=y+*x; *x=*x+y;}
​
int main( )
{  int x=3,y=5;
   f(y,&amp;x);
   printf(&quot;%d,%d\n&quot;,x,y);
}</code></pre>
<p>执行后输出的结果是 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如下代码：</p>
<pre><code>int main()
{
  char a,b;
  a=&#39;A&#39;+&#39;6&#39;-&#39;3&#39;; b=a+&#39;5&#39;-&#39;3&#39;;
  printf(&quot;%d,%c\n&quot;,a,b);
}</code></pre>
<p>执行后输出的结果是 <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如下代码：</p>
<pre><code>#include &lt;stdio.h&gt;
int main()
{
    int k=1,n=263,r=1;
    do{
            k*= n%10 ; n/=10 ;
            r+= n;
    } while (n) ;
    printf(&quot;%d,%d\n&quot;,k,r);
}</code></pre>
<p>执行后输出的结果是 <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在一个中文字符等于 3 个英文字符的编译环境运行如下代码：</p>
<pre><code>int  main()
{ int i;
  char name[4][6]=
 {&quot;一二&quot;, &quot;三&quot;, &quot;abcdef&quot;, &quot;12345&quot;};
​
  for(i=0;i&lt;4;i++)
     printf(&quot;\n%s &quot;,name[i]);
}</code></pre>
<p>执行后输出的结果是 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下面程序的功能是：将 n 个无序整数从小到大排序；判断下面程序的正误，如果错误请改正过来：</p>
<pre><code>#include &lt;stdio.h&gt;
int  main()
{
  int a[100], i, j, p, t, n=20 ;
  for ( j = 0; j&lt;n ; j++ )  scanf(&quot;%d&quot;, &amp;a[j]),
  for ( j = 0; j&lt;n-1 ; j++ )
  {
    p = j;
    for ( i=j+1; i&lt;n-1 ; i++ )
        if ( a[p]&gt;a[i] )  t=i;
    if ( p!=i )
    {   t = a[j]; a[j] = a[p]; a[p] = t; }
  }
  for ( j = 0; j&lt;n ; j++ )  printf(&quot;%d&quot;, a[j]);
}</code></pre>
</dd>
</dl>
<h2 class="unnumbered" id="四程序设计10-分-times-3">四、程序设计（10 分 <span class="tex-math">\times</span> 3）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>输入某年某月某日（Date），判断这一天是这一年的第几天？使用如下定义的结构体来表示日期。</p>
<pre><code>typedef struct{
    int year;
    int month;
    int day;
}Date;</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定 n 对括号，求使括号正确配对的字符串种类数。例如 1 对括号：<code>()</code> 1 种可能，2 对括号：<code>()()</code>、<code>(())</code> 2 种可能，3 对括号：<code>((()))</code>、<code>()(())</code>、<code>()()()</code>、<code>(())()</code>、<code>(()())</code> 5 种可能。该类问题的解满足计算机数学（又称组合数学）领域一个经典数列：卡特兰数（catalan number），它经常出现在各种计数问题中。令 <code>c(0)=1,c(1)=1</code>，catalan 数满足递推式：</p>
<div class="center">
<p><code>c(n)= c(0)*c(n-1)+c(1)*c(n-2) + ... + c(n-1)c(0)  (n&gt;=2)</code>。</p>
</div>
<p>对于一个给定的整数 n，请使用<strong>递归的方式</strong>计算卡特兰数列的第 n 项。注意，n 从 0 开始计数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>给定两个线性链表，实现函数 merge()，对其进行合并，并使其中成员变量 score 保持升序排列。如果其中一个链表的 score 是 <code>1-&gt;3-&gt;5</code>，另一个链表中的 score 是 <code>2-&gt;4-&gt;6</code>。则合并后的链表中的 score 是 <code>1-&gt;2-&gt;3-&gt;4-&gt;5-&gt;6</code>。最后实现函数 save() 对链表中的 score 部分输出保存到文件 score.data 中。</p>
<pre><code>struct  Grade_Info
{
  int  score;
  struct  Grade_Info  *next;
};
typedef  struct  Grade_Info  NODE;
NODE *Create_LinkList( ); //已经定义和实现好，可以直接调用</code></pre>
</dd>
</dl>
</div>
