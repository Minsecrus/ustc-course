---
title: "2021 年秋季学期计算机程序设计小测及参考解答"
---

# 2021 年秋季学期计算机程序设计小测及参考解答

<div class="exam-links">

[试题](/cs/programming/2021-fall-quiz) / [答案](/cs/programming/2021-fall-quiz-answers) / **试题+答案** · [下载 PDF（127 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-fall-quiz-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-fall-quiz/2021-fall-quiz.tex)

</div>

## 一、选择题（1.5 × 10 + 2 × 10 = 35 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下是正确的 C 语言标识符是<span class="blank"></span>。</p>
<p>A．<code>_1958ustc_</code>B．<code>ustc.1958</code>C．<code>long</code>D．<code>3dmax</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以下叙述不正确的是<span class="blank"></span>。</p>
<p>A) 逗号运算符的运算级最低。</p>
<p>B) USTC 和 ustc 是两个不同的变量。</p>
<p>C) 初始化时可以跳过前面的数组元素给后面的元素赋初值。</p>
<p>D) 构成 C 程序的三种基本结构是选择结构、循环结构、递归结构</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下说法中正确的是<span class="blank"></span>。</p>
<p>A) C 语言程序总是从第一个定义的函数开始执行</p>
<p>B) 在 C 语言程序中，要调用的函数必须在 main 函数中定义</p>
<p>C) C 语言程序总是从 main 函数开始执行</p>
<p>D) C 语言程序中的 main 函数必须放在程序的开始部分</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>表达式 <code>sizeof( "m\x43\\\np\182q" )</code> 的值为<span class="blank"></span>。</p>
<p>A) 16B) 15C) 10D) 8</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知：<code>char a; long b; float c; double d;</code> 执行语句 <code>a=a+b+c+d;</code> 后，变量 <code>a</code> 的数据类型是<span class="blank"></span>。</p>
<p>A) charB) floatC) doubleD) 以上都不是</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>如果 <code>int a=1,b=2,c=3,d=4;</code> 则条件表达式 <code>a&lt;b&lt;c? a: b&lt;c&gt;d?c:d</code> 的值是<span class="blank"></span>。</p>
<p>A) 1B) 2C) 3D) 以上都不是</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>为判断字符变量 <code>c</code> 的值不是数字也不是字母时，下述表达式有几个正确<span class="blank"></span>。</p>
<pre><code>1) c&lt;&#39;0&#39;||c&gt;&#39;9&#39;&amp;&amp;c&lt;&#39;A&#39;||c&gt;&#39;Z&#39;&amp;&amp;c&lt;&#39;a&#39;||c&gt;&#39;z&#39;
2) !(c&lt;=&#39;0&#39;||c&gt;=&#39;9&#39;&amp;&amp;c&lt;=&#39;A&#39;||c&gt;=&#39;Z&#39;&amp;&amp;c&lt;=&#39;a&#39;||c&gt;=&#39;z&#39;)
3) c&gt;=&#39;0&#39;&amp;&amp;c&lt;=&#39;9&#39;||c&gt;=&#39;A&#39;&amp;&amp;c&lt;=&#39;Z&#39;||c&gt;=&#39;a&#39;&amp;&amp;c&lt;=&#39;z&#39;
4) !(c&gt;=&#39;0&#39;&amp;&amp;c&lt;=&#39;9&#39;||c&gt;=&#39;A&#39;&amp;&amp;c&lt;=&#39;Z&#39;||c&gt;=&#39;a&#39;&amp;&amp;c&lt;=&#39;z&#39;)</code></pre>
<p>A) 0B) 1C) 2D) 3</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>表达式 <code>a+=a-=a=9</code> 的值是<span class="blank"></span>。</p>
<p>A) 18B) <span class="tex-math">-9</span>C) 0D) 9</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>有程序段如下，下面描述中正确的是<span class="blank"></span>。</p>
<pre><code>int k=10;
while(k=0)
    k=k-1;</code></pre>
<p>A) while 循环体执行 10 次</p>
<p>B) 循环是无限循环</p>
<p>C) 循环体语句一次也不执行</p>
<p>D) 循环体语句执行 1 次</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><code>x</code>、<code>i</code>、<code>j</code>、<code>k</code> 都是 int 型变量，执行表达式 <code>x=(i=31, j=25, k=16)</code> 后 <code>x</code> 的值是<span class="blank"></span>。</p>
<p>A) 0B) 31C) 25D) 16</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>若有 <code>int a=100,b;</code> 则关于循环语句</p>
<pre><code>for(b=100;a!=b;++a,++b)    printf (&quot;***&quot;);</code></pre>
<p>的正确说法是<span class="blank"></span>。</p>
<p>A) 循环体只执行一次</p>
<p>B) 死循环</p>
<p>C) 循环体一次也不执行</p>
<p>D) 输出 <code>***</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>运行以下程序，while 循环的执行次数是<span class="blank"></span>。</p>
<pre><code>#include &lt;stdio.h&gt;
int  main( )
{int i = 0;
while(i&lt;10)
{ if (i&lt;1)  continue;
if (i==5)  break;
i++;
}
return 0;
}</code></pre>
<p>A) 1B) 无限循环C) 6D) 10</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>以下叙述中错误的是<span class="blank"></span>。</p>
<p>A) 同一个数组中所有元素的类型相同</p>
<p>B) 初始化时不可以跳过前面的数组元素给后面的元素赋初值</p>
<p>C) 定义语句 <code>int a[10]={0};</code> 给 <code>a</code> 数组中所有元素赋初值 0</p>
<p>D) 若有定义语句 <code>int a[4]={1,2,3,4,5};</code> 编译时将忽略多余的初值</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>对二维数组的说明，正确的有几个<span class="blank"></span>。</p>
<pre><code>1) int a[][]={{1,2,3}, {4,5,6}};     2) int a[2][]={1,2,3,4,5,6};
3) int a[][3]={1,2,3,4,5,6};         4) int a[2][3]={1,2,3,4,5,6};</code></pre>
<p>A) 0B) 1C) 2D) 3</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>对字符数组 <code>str</code> 赋初值，<code>str</code> 能作为字符串使用的有几个<span class="blank"></span>。</p>
<pre><code>1) char str[]=&quot;&quot;;
2) char str[]={&quot;&quot;};
3) char str[9]={&#39;s&#39;,&#39;h&#39;,&#39;a&#39;,&#39;n&#39;,&#39;g&#39;,&#39;h&#39;,&#39;a&#39;,&#39;i&#39;};
4) char str[8]={&#39;s&#39;,&#39;h&#39;,&#39;a&#39;,&#39;n&#39;,&#39;g&#39;,&#39;h&#39;,&#39;a&#39;,&#39;i&#39;};</code></pre>
<p>A) 0B) 1C) 2D) 3</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>下列叙述中正确的是<span class="blank"></span>。</p>
<p>A) 在 switch 语句中必须使用 default。</p>
<p>B) break 语句必须与 switch 语句中的 case 配对使用。</p>
<p>C) break 语句只能用于 switch 语句。</p>
<p>D) 以上都不对</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>如下代码：</p>
<pre><code>void f( int y, int *x)
{
    y=y+*x; *x = *x+y;
}
​
int main( )
{
    int x=3, y=5;
    f(y,&amp;x);
    printf(&quot;%d,%d\n&quot;,x,y);
}</code></pre>
<p>执行后输出的结果是<span class="blank"></span>。</p>
<p>A) 8,5B) 11,5C) 3,5D) 以上都不是</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>已知：<code>char s[10], *p=s;</code> 则在下列语句中，错误的语句是<span class="blank"></span>。</p>
<p>A) <code>p=s+5;</code>B) <code>s=p+s;</code>C) <code>s[2]=p[4];</code>D) <code>*p=s[0];</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>设 <code>int year=2021,*p=&amp;year;</code> 以下语句中不能使变量 <code>year</code> 的值增至 2022 的语句是<span class="blank"></span>。</p>
<p>A) <code>(*p)++;</code>B) <code>*p++;</code>C) <code>++(*p);</code>D) <code>*p+=1;</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>设有 <code>char s[5],c;</code> 则调用 scanf 能正确读入数据的是<span class="blank"></span>。</p>
<p>A) <code>scanf("  B) \lstinline</code>scanf("</p>
<p>C) <code>scanf("  D) \lstinline</code>scanf("</p>
<p><strong>【解答】</strong> D</p>
</dd>
</dl>
</div>

## 二、单项填空题（2 × 5 = 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若有定义 <code>int a=7; float x=2.5, y=4.7;</code> 则表达式 <code>x+a    \textbf{【解答】}\  2.5     \item[{2.}]  如下代码： \begin{lstlisting} #include &lt;stdio.h&gt; int main() {     int k=1,n=1958,r=1;     do{         k*= n%10 ; n/=10 ;         r+= n;     } while (n) ;     printf("%d,%d\n",k,r); } \end{lstlisting} 执行后输出的结果是\underline{\hspace{2cm}}。    \textbf{【解答】}\  \texttt{360,216}     \item[{3.}]  已知：\lstinline</code>int a[]=<span>2,0,2,1</span>, y, *p=a;! 则执行语句 <code>y = (*++p)--;</code> 之后，数组 <code>a</code> 各元素的值变为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <code>{2,-1,2,1}</code></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如下代码：</p>
<pre><code>int  main()
{
    char  a,b;
    a=&#39;a&#39;+&#39;6&#39;-&#39;3&#39;; b=a+&#39;25&#39;-&#39;13&#39;;
    printf(&quot;%d,%c\n&quot;,a,b);
}</code></pre>
<p>执行后输出的结果是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <code>100,f</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>如果一个变量在整个程序运行期间都存在，但是仅在说明它的函数内是可见的，这个变量的存储类型是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 静态局部变量</p>
</dd>
</dl>
</div>

## 三、程序填空题（第 4 题 4 分，2 × 13 + 4 = 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下列函数 <code>findx()</code> 的功能是在已知大小为 10 的数组 <code>a</code> 中顺序查找 <code>x</code>，若 <code>x</code> 存在，则立即返回所发现的 <code>x</code> 元素下标；若不存在，则返回 <span class="tex-math">-1</span>。</p>
<pre><code>int findx(int a[], int x)
{
    int i;
    for(i=0;i&lt;10;i++)
        if(&lt;@\cn{1}@&gt;)return (&lt;@\cn{2}@&gt;);
    return (&lt;@\cn{3}@&gt;);
}</code></pre>
<p><strong>【解答】</strong> ① <code>x==a[i]</code>② <code>i</code>③ <code>-1</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>下面的程序的功能是求一维数组中的最大元素。</p>
<pre><code>void findmax(int *s, int t, int *k)
{
    int p;
    for(p=0, *k=p; p&lt;t; p++)
        &lt;@\cn{1}@&gt;;
}
​
int main()
{
    int a[10], i, *k=&amp;i;
    for(i=0; i&lt;10; i++)
        scanf(&quot;%d&quot;, &amp;a[i]);
    findmax(a, 10, k);
    printf(&quot;%d, %d\n&quot;,*k, a[*k]);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> ① <code>if(s[*k] &lt; s[p]) *k = p</code></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下面程序的功能是使用冒泡法对输入的 100 个浮点数从小到大进行排序。排好序的 100 个数分两行输出。程序如下：</p>
<pre><code>#include &lt;stdio.h&gt;
int main()
{
    float a[100];
    int i, j;
    printf(&quot;Input numbers please\n&quot;);
    for(i=0; &lt;@\cn{1}@&gt;; i++ )
        scanf(&quot;%f&quot;, &amp;a[i]);
    printf(&quot;\n&quot;);
    for(i=1; &lt;@\cn{2}@&gt;; i++ )
    for(j=0; &lt;@\cn{3}@&gt;; j++ )
    if(&lt;@\cn{4}@&gt;)
    {
        a[j]= &lt;@\cn{5}@&gt;;
        a[j+1]= &lt;@\cn{6}@&gt;;
        a[j]= &lt;@\cn{7}@&gt;;
    }
    printf(&quot;The sorted numbers; \n&quot;);
    for(i=0; i&lt;100; i++ )
    {
        if( &lt;@\cn{8}@&gt; )
            printf(&quot;\n&quot;);
        printf(&quot;%f\t&quot;,a[i]);
    }
    printf(&quot;\n&quot;);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> ① <code>i&lt;100</code>② <code>i&lt;100</code>③ <code>j&lt;100-i</code>④ <code>a[j]&gt;a[j+1]</code></p>
<p>⑤ <code>a[j]+a[j+1]</code>⑥ <code>a[j]-a[j+1]</code>⑦ <code>a[j]-a[j+1]</code>⑧ <code>i     \item[{4.}]  下面程序的功能是将字符串 \texttt{s} 中所有的字符 \lstinline</code>’c’! 替换成空格。</p>
<pre><code>#include&lt;stdio.h&gt;
main( )
{
    char s[80];
    int i,j;
    gets(s);
    for(i=j=0; s[i]!= &#39;\0&#39;; i++ )
        &lt;@\cn{1}@&gt;
    s[j]= &#39;\0&#39;;
    puts(s);
}</code></pre>
<p><strong>【解答】</strong> ① <code>s[j++]=(s[i]=='c')? ' ':s[i];</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下面程序的功能是：从键盘上输入一行字符，存入一个字符数组中，然后输出该字符串。</p>
<pre><code>#include &lt;stdio.h&gt;
int main ( )
{
    char str[81], *sptr;
    int i;
    for(i=0; i&lt;80; i++ )
    {
        str[i]=getchar( );
        if(str[i]== &#39;\n&#39;) break;
    }
    str[i]=&#39;\0&#39;;
    sptr=str;
    while( *sptr )
        putchar( &lt;@\cn{1}@&gt; );
}</code></pre>
<p><strong>【解答】</strong> ① <code>*sptr++</code></p>
</dd>
</dl>
</div>

## 四、程序设计题（5 + 10 + 10 = 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出 2 到 2021 之间所有的合数，每行写 5 个合数。</p>
<p><strong>【解答】</strong> </p>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;math.h&gt;
void main()
{
    int n, sqrt_of_n, i;
    int m=0; //计数器，打印换行用
    for (n=2;n&lt;2021;n=n+1)
    {
        sqrt_of_n=sqrt(n);
        for (i=2; i&lt;=sqrt_of_n; i++)//嵌套循环
            if (n%i==0) break;//不是素数
​
        if (i&lt;sqrt_of_n+1)
        {//是合数
            m++;
            printf(&quot;%d&quot;,n);
            if (m%5==0) printf(&quot;\n&quot;);//每8个换行
        }
    }
}</code></pre>
<p><span class="exam-errata">（勘误：注释“每8个换行”与代码 <code>m%5==0</code> 不一致，按题意应为每 5 个换行）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>根据主函数的定义，编写以下两个函数：1）实现将数组 <code>a[5][5]</code> 的矩阵转置处理。注：矩阵转置在数学上的定义为：设 <span class="tex-math">A</span> 为 <span class="tex-math">m\times n</span> 阶矩阵（即 <span class="tex-math">m</span> 行 <span class="tex-math">n</span> 列的矩阵），其第 <span class="tex-math">i</span> 行第 <span class="tex-math">j</span> 列的元素是 <span class="tex-math">a(i,j)</span>，即：<span class="tex-math">A=a(i,j)_{m\times n}</span>。定义 <span class="tex-math">A</span> 的转置为这样一个 <span class="tex-math">n\times m</span> 阶矩阵 <span class="tex-math">B</span>，满足：<span class="tex-math">B=a(j,i)_{m\times n}</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">B=a(j,i)_{n\times m}</span>）</span>，即 <span class="tex-math">b(i,j)=a(j,i)</span>（<span class="tex-math">B</span> 的第 <span class="tex-math">i</span> 行第 <span class="tex-math">j</span> 列元素是 <span class="tex-math">A</span> 的第 <span class="tex-math">j</span> 行第 <span class="tex-math">i</span> 列元素）。2）实现将数组 <code>a[5][5]</code> 所对应的矩阵与其转置矩阵相乘。</p>
<p><strong>【解答】</strong> </p>
<pre><code>void transpose(int a[5][5])
{   int b[5][5];
    for(i=0; i&lt;5; i++)      //矩阵转置
        for(j=0; j&lt;5; j++)
            b[i][j]=a[j][i];
    for(i=0; i&lt;5; i++)      //矩阵复制
        for(j=0; j&lt;5; j++)
            a[i][j]=b[i][j];
    return;
}
​
void multiply(int a[5][5])
{
    int b[5][5];
    for(i=0; i&lt;5; i++)      //矩阵转置
        for(j=0; j&lt;5; j++)
            b[i][j]=a[j][i];
​
    int c[5][5]={0},i,j,k,s; //矩阵相乘
    for(i=0; i&lt;5; i++)  //A 矩阵的行
        for(j=0; j&lt;5; j++) { //B 矩阵的列
            for(k=s=0; k&lt;5; k++) c[i][j]+=a[i][k]*b[k][j];
​
    for(i=0; i&lt;5; i++)      //矩阵复制
        for(j=0; j&lt;5; j++)
            a[i][j]=c[i][j];
    return;
}</code></pre>
<p><span class="exam-note">（注：参考代码照原卷录入：<code>transpose</code> 中 <code>i</code>、<code>j</code> 未声明，<code>multiply</code> 中 <code>i</code>、<code>j</code> 先使用后声明，且“B 矩阵的列”处的 <code>{</code> 未配对闭合）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用指针的方式从大到小<strong>插入排序</strong>输入的 1958 个数字。</p>
<p><strong>【解答】</strong> </p>
<pre><code>#include&lt;stdio.h&gt;
int main(void)
{   int a[1958];
    int *p=a;
    for(int i=1; i&lt;1958; i++)
        scanf(&quot;%d&quot;, p+i);
​
    for(int i=1; i&lt;n; i++)
    {
        int j=0;
        while( (*(p+j)&gt;*(p+i)) &amp;&amp; (j&lt;i))//查询a[i]所插入的位置
            j++;
        if(i != j)  //a[i]可以往前移动到a[j]的位置
        {   int temp = *(p+i); //先暂时保存a[i]的值
            for(int k = i; k &gt; j; k--)
                *(p+k) = *(p+k-1);
            *(p+j) = temp; //将保存的a[i]的值赋值给a[j]
        }
    }
    return 0;
}</code></pre>
<p><span class="exam-note">（注：参考代码照原卷录入：其中 <code>n</code> 未定义（应为 1958），输入从 <code>a[1]</code> 开始读入）</span></p>
</dd>
</dl>
</div>
