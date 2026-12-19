---
title: "2021 年秋季学期计算机程序设计（A）期中样卷"
---

# 2021 年秋季学期计算机程序设计（A）期中样卷

<div class="exam-links">

[下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-fall-sample-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-fall-sample-midterm/2021-fall-sample-midterm.tex)

</div>

## 一、选择题（1.5 × 10 + 2 × 10 = 35 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下是正确的 C 语言标识符是<span class="blank"></span>。</p>
<p>A) <code>#define</code>B) <code>_123</code>C) <code>   \item[{2.}]  下列不属于 C 语言关键字的是\underline{\hspace{2cm}}。  A) \texttt{default}\qquad B) \texttt{register}\qquad C) \texttt{enum}\qquad D) \texttt{external}   \item[{3.}]  C 语言程序从 \texttt{main()} 函数开始执行，所以这个函数要写在\underline{\hspace{2cm}}。  A) 程序文件的开始  B) 程序文件的最后  C) 它所调用的函数的前面  D) 程序文件的任何位置   \item[{4.}]  字符串 \lstinline</code>""! 的长度是<span class="blank"></span>。</p>
<p>A) 0B) 1C) 2D) 非法字符串</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知：<code>char a; int b; float c; double d;</code> 执行语句 <code>c=a+b+c+d;</code> 后，变量 <code>c</code> 的数据类型是<span class="blank"></span>。</p>
<p>A) intB) charC) floatD) double</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>如果 <code>int a=1,b=2,c=3,d=4;</code> 则条件表达式 <code>a&lt;b?a:c&lt;d?c:d</code> 的值是<span class="blank"></span>。</p>
<p>A) 1B) 2C) 3D) 4</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>为判断字符变量 <code>c</code> 的值不是数字也不是字母时，应采用下述表达式<span class="blank"></span>。</p>
<pre><code>A) c&lt;=48||c&gt;=57&amp;&amp;c&lt;=65||c&gt;=90&amp;&amp;c&lt;=97||c&gt;=122
B) !(c&lt;=48||c&gt;=57&amp;&amp;c&lt;=65||c&gt;=90&amp;&amp;c&lt;=97||c&gt;=122)
C) c&gt;=48&amp;&amp;c&lt;=57||c&gt;=65&amp;&amp;c&lt;=90||c&gt;=97&amp;&amp;c&lt;=122
D) !(c&gt;=48&amp;&amp;c&lt;=57||c&gt;=65&amp;&amp;c&lt;=90||c&gt;=97&amp;&amp;c&lt;=122)</code></pre>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <code>int x=5,y=5,z=5;</code> 执行语句 <code>x  A) 0\qquad B) 1\qquad C) 5\qquad D) 6   \item[{9.}]  下列循环语句中有语法错误的是\underline{\hspace{2cm}}。  A) \lstinline</code>while(x=y) 5;!</p>
<p>B) <code>while(0);</code></p>
<p>C) <code>do 2; while(x==b);</code></p>
<p>D) <code>do x++ while(x==10);</code></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>已知 <code>int x=(1,2,3,4);</code> 变量 <code>x</code> 的值是<span class="blank"></span>。</p>
<p>A) 1B) 2C) 3D) 4</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>下面的 for 语句 <code>for(x=0,y=10; (y&gt;0)&amp;&amp;(x&lt;4); x++,y--);</code><span class="blank"></span>。</p>
<p>A) 是无限循环B) 循环次数不定</p>
<p>C) 循环执行 4 次D) 循环执行 3 次</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>已知 <code>int x=12,y=3;</code> 执行下述程序后，变量 <code>x</code> 的值是<span class="blank"></span>。</p>
<pre><code>do
{ x/=y--;
}while(x&gt;y);</code></pre>
<p>A) 1B) 2C) 3D) 程序运行有错误</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>已知 <code>char a[][20]={"Beijing","shanghai","tianjin","chongqing"};</code> 语句 <code>printf("  A) &lt;空格&gt;\qquad B) n\qquad C) 不定\qquad D) 数组定义有误   \item[{14.}]  对二维数组的正确说明是\underline{\hspace{2cm}}。  A) \lstinline</code>int a[][]=<span>1,2,3,4,5,6</span>;!B) <code>int a[2][]={1,2,3,4,5,6};</code></p>
<p>C) <code>int a[][3]={1,2,3,4,5,6};</code>D) <code>int a[2,3]={1,2,3,4,5,6};</code></p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>对字符数组 <code>str</code> 赋初值，<code>str</code> 不能作为字符串使用的一个是<span class="blank"></span>。</p>
<p>A) <code>char str[]="shanghai";</code></p>
<p>B) <code>char str[]={"shanghai"};</code></p>
<p>C) <code>char str[9]={'s','h','a','n','g','h','a','i'};</code></p>
<p>D) <code>char str[8]={'s','h','a','n','g','h','a','i'};</code></p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>对函数形参的说明有错误的是<span class="blank"></span>。</p>
<p>A) <code>int a(float x[],int n)</code>B) <code>int a(float *x,int n)</code></p>
<p>C) <code>int a(float x[10],int n)</code>D) <code>int a(float x,int n)</code></p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>已知如下定义的函数：</p>
<pre><code>fun1(a)
{ printf(&quot;\n%d&quot;,a);
}</code></pre>
<p>则该函数的数据类型是<span class="blank"></span>。</p>
<p>A) 与参数 <code>a</code> 的类型相同B) void 型</p>
<p>C) 没有返回值D) 无法确定</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>已知：<code>char s[10], *p=s;</code> 则在下列语句中，错误的语句是<span class="blank"></span>。</p>
<p>A) <code>p=s+5;</code>B) <code>s=p+s;</code>C) <code>s[2]=p[4];</code>D) <code>*p=s[0];</code></p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>已知：<code>int a[ ]={1,2,3,4,5,6,7,8,9,10,11,12}, *p=a;</code> 则值为 3 的表达式是<span class="blank"></span>。</p>
<p>A) <code>p+=2,*(p++)</code>B) <code>p+=2,*++p</code>C) <code>p+=2,*p++</code>D) <code>p+=2,++*p</code></p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>已知：<code>int a, *y=&amp;a;</code> 则下列函数调用中错误的是<span class="blank"></span>。</p>
<p>A) <code>scanf("  C) \lstinline</code>printf("</p>
</dd>
</dl>
</div>

## 二、单项填空题（5 × 2 = 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>逗号表达式 <code>(a=3*5,a*4),a+15</code> 的值是<span class="blank"></span>。为求出 <code>s=10!</code> 的值，则变量 <code>s</code> 的类型应当为<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>下面函数的功能是<span class="blank"></span>。</p>
<pre><code>a(s1,s2)
char s1[],s2[];
{ while(s2++=s1++);
}</code></pre>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知：<code>int a[]={1,2,3,4}, y, *p=a;</code> 则执行语句 <code>y = (*++p)--;</code> 之后，数组 <code>a</code> 各元素的值变为<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知宏定义</p>
<pre><code>#define N 3
#define Y(n) ((N+1)*n)</code></pre>
<p>执行语句 <code>z=2*(N+Y(5+1));</code> 后，变量 <code>z</code> 的值是<span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>表达式 <code>10!=9</code> 的值是<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 三、程序填空题（15 × 2 = 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下面程序的功能是不用第三个变量，实现两个数的对调操作。</p>
<pre><code>#include &lt;stdio.h&gt;
main()
{ int a,b;
  scanf(&quot;%d%d&quot;,&amp;a,&amp;b);
  printf(&quot;a=%d,b=%d\n&quot;,a,b);
  a= &lt;@\cn{1}@&gt;;
  b= &lt;@\cn{2}@&gt;;
  a= &lt;@\cn{3}@&gt;;
  printf(&quot;a=%d,b=%d\n&quot;,a,b);
}</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>下面的程序的功能是求一维数组中的最小元素。</p>
<pre><code>findmin(int *s,int t,int *k)
{ int p;
  for(p=0,*k=p; p&lt;t; p++)
    if(s[p]&lt;s[*k])
      &lt;@\cn{1}@&gt;;
}
main()
{ int a[10],i,*k=&amp;i;
  for(i=0; i&lt;10; i++)
    scanf(&quot;%d&quot;,&amp;a[i]);
  findmin(a,10,k);
  printf(&quot;%d,%d\n&quot;,*k,a[*k]);
}
}</code></pre>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下面程序的功能是使用冒泡法对输入的 10 个浮点数从小到大进行排序。排好序的 10 个数分两行输出。程序如下：</p>
<pre><code>#include &lt;stdio.h&gt;
main()
{ &lt;@\cn{1}@&gt;;
  int i,j;
  printf(&quot;Input 10 numbers please\n&quot;);
  for(i=0; &lt;@\cn{2}@&gt;; i++ )
    scanf(&quot;%f&quot;, &amp;a[i]);
  printf(&quot;\n&quot;);
  for(i=2; &lt;@\cn{3}@&gt;; i++ )
    for(j=0; &lt;@\cn{4}@&gt;; j++ )
      if( &lt;@\cn{5}@&gt; )
      { x=a[j];
        &lt;@\cn{6}@&gt;;
        a[j+1]=x;
      }
  printf(&quot;The sorted 10 numbers; \n&quot;);
  for(i=0; &lt;@\cn{7}@&gt;; i++ )
  { if( &lt;@\cn{8}@&gt; )
      printf(&quot;\n&quot;);
    printf(&quot;%f\t&quot;,a[i]);
  }
  printf(&quot;\n&quot;);
}</code></pre>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下面程序的功能是将字符串 <code>s</code> 中所有的字符 <code>'c'</code> 删除。请选择填空。</p>
<pre><code>#include&lt;stdio.h&gt;
main( )
{ char s[80];
  int i,j;
  gets(s);
  for(i=j=0; s[i]!= &#39;\0&#39;; i++ )
    if(s[i]!= &#39;c&#39;) &lt;@\cn{1}@&gt;;
  s[j]= &#39;\0&#39;;
  puts(s);
}</code></pre>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下面程序的功能是：从键盘上输入一行字符，存入一个字符数组中，然后输出该字符串。</p>
<pre><code>#include &lt;stdio.h&gt;
main ( )
{ char str[81], *sptr;
  int i;
  for(i=0; i&lt;80; i++ )
  { str[i]=getchar( );
    if(str[i]== &#39;\n&#39;) break;
  }
  str[i]= &lt;@\cn{1}@&gt;;
  sptr=str;
  while( *sptr )
    putchar( *sptr &lt;@\cn{2}@&gt; );
}</code></pre>
</dd>
</dl>
</div>

## 四、程序设计题（5 + 5 + 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写一个函数嵌套调用，输出 1 到 100 之间所有的素数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>根据主函数的定义，编写以下两个函数：1）求数组 <code>a[4][4]</code> 主对角线上元素的和；2）实现将数组 <code>a[4][4]</code> 的矩阵转置处理。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用指针的方式将输入的 10 个数字进行冒泡排序。</p>
</dd>
</dl>
</div>
