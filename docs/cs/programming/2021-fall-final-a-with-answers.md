---
title: "2021 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答"
---

# 2021 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/programming/2021-fall-final-a) / [答案](/cs/programming/2021-fall-final-a-answers) / **试题+答案** · [下载 PDF（144 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-fall-final-a/2021-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一单选题共-26-分1sim20-题每题-1-分21sim24-题每题-1.5-分">一、单选题（共 26 分，1<span class="tex-math">\sim</span>20 题每题 1 分，21<span class="tex-math">\sim</span>24 题每题 1.5 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下选项中，正确的标识符是（）。</p>
<div class="optsfour">
<p>A. <code>long</code> &amp; B. <code>_SUM</code> &amp; C. <code>f(x)</code> &amp; D. <code>2x</code></p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若变量 c 为 char 类型，能正确判断出 c 为小写字母的表达式是（）。</p>
<div class="optstwo">
<p>A. <code>'a'&lt;=c&lt;='z'</code> &amp; B. <code>(c&gt;='a')||(c&lt;='z')</code><br />
C. <code>('a'&lt;=c)and('z'&gt;=c)</code> &amp; D. <code>(c&gt;='a')&amp;&amp;(c&lt;='z')</code></p>
</div>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若有定义：<code>char str[]="ABCDEF";</code>，则 <code>sizeof(str)</code> 的值为（）。</p>
<div class="optsfour">
<p>A. 4 &amp; B. 5 &amp; C. 6 &amp; D. 7</p>
</div>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若球体半径定义为：<code>double r;</code>，则求该球体体积的正确表达式为（）。</p>
<div class="optstwo">
<p>A. <code>4/3.0*3.14159*(r^3)</code> &amp; B. <code>4*3.14159*r*r*r/3</code><br />
C. <code>4/3*3.14159*pow(r,3)</code> &amp; D. <code>4/3*3.14159*r*r*r</code></p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若有定义：<code>int a=3, b=2, c=1, z;</code>，则表达式 <code>z=a&gt;b&gt;c</code> 的值为（）。</p>
<div class="optsfour">
<p>A. 0 &amp; B. 1 &amp; C. 2 &amp; D. 3</p>
</div>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>下列关于 return 语句的表述中（）是正确的。</p>
<p>A. 在函数体内 return 语句至少要出现 1 次</p>
<p>B. 在函数体内 return 语句只能出现 1 次</p>
<p>C. 函数返回值的数据类型取决于 return 语句所带的表达式的数据类型</p>
<p>D. 在函数体内 return 语句可以出现 0 次或多次</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>若有定义 <code>int a[3][4];</code> 则对 a 数组元素不正确的引用是（）。</p>
<div class="optsfour">
<p>A. <code>a[0][2*1]</code> &amp; B. <code>a[1][3]</code> &amp; C. <code>a[0][4]</code> &amp; D. <code>a[4-2][0]</code></p>
</div>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>若有：<code>int x,y; scanf("x=%d,y=%d",&amp;x,&amp;y);</code>，则能够使得 x 和 y 的值分别为 3 和 4 的正确输入方式为（）。</p>
<div class="optsfour">
<p>A. <code>x=3 y=4</code> &amp; B. <code>x=3,y=4</code> &amp; C. <code>3,4</code> &amp; D. <code>3 4</code></p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>C 语言程序中使用条件分支语句 if<span class="tex-math">\sim</span>else 时，else 应与（）组成配对关系。</p>
<div class="optstwo">
<p>A. 同一复合语句内部的 if &amp; B. 在其之前任意的 if<br />
C. 在其之前未配对的最近的 if &amp; D. 首行位置相同的 if</p>
</div>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设有定义 <code>int k=0;</code> 则以下 k 值不是 1 的是（）。</p>
<div class="optsfour">
<p>A. <code>k++</code> &amp; B. <code>k+=1</code> &amp; C. <code>++k</code> &amp; D. <code>k+1</code></p>
</div>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>有数组定义和函数 fun 调用语句 <code>int a[3][4];  fun(a);</code>，则在函数 fun 定义时，对形参 array 的错误定义方式为（）。</p>
<div class="optstwo">
<p>A. <code>fun(int array[][4])</code> &amp; B. <code>fun(int array[3][4])</code><br />
C. <code>fun(int **array)</code> &amp; D. <code>fun(int (*array)[4])</code></p>
</div>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>以下选项中，操作数必须是整型或字符型的运算符是（）。</p>
<div class="optsfour">
<p>A. <code>++</code> &amp; B. <code>!</code> &amp; C. <code>%</code> &amp; D. <code>/</code></p>
</div>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>关于 C 语言程序，以下叙述中正确的是（）。</p>
<p>A. main 函数必须位于所有其他函数之前</p>
<p>B. 预处理命令属于一类特殊的 C 语言语句</p>
<p>C. 优先级高的运算符优先计算</p>
<p>D. C 语言的输入和输出功能只能通过函数调用才能实现</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>以下程序的运行结果是（）</p>
<pre><code>int a[2][3] = {0,1,2,3,4,5};
int *p = a[0];
printf(&quot;%d&quot;, p[3]);</code></pre>
<div class="optsfour">
<p>A. 2 &amp; B. 3 &amp; C. 4 &amp; D. 5</p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>若有定义：</p>
<pre><code>struct student {
    int    num;
    char   name[16];
}stu, *p=&amp;stu;</code></pre>
<p>则能够正确输入 stu 中 num 和 name 成员的语句是（）。</p>
<p>A. <code>scanf("%d%s", stu.num, &amp;stu.name);</code></p>
<p>B. <code>scanf("%d%s", &amp;stu.num, stu.name);</code></p>
<p>C. <code>scanf("%d%s", p-&gt;num, p-&gt;name);</code></p>
<p>D. <code>scanf("%d%s", &amp;p.num, &amp;p.name);</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>若有语句 <code>int *point,a=4; point=&amp;a;</code> 下面均代表地址的一组选项是（）。</p>
<div class="optstwo">
<p>A. <code>a, point,*&amp;a</code> &amp; B. <code>&amp;*a, &amp;a, *point</code><br />
C. <code>&amp;a, &amp;*point, &amp;point</code> &amp; D. <code>*&amp;point, *&amp;*point, &amp;a</code></p>
</div>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>关于 break 语句和 continue 语句，以下叙述中正确的是（）。</p>
<p>A. break 语句和 continue 语句仅可用于循环语句</p>
<p>B. break 语句可直接退出多层循环</p>
<p>C. continue 语句提前结束本次循环</p>
<p>D. break 语句在退出循环时可携带一个返回值</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>若有程序如下：</p>
<pre><code>#include &lt;stdio.h&gt;
void swap(int* x, int* y){
    int *t;
    t=x, x=y, y=t;
}
int main(){
    int a=3, b=4;
    swap(&amp;a, &amp;b);
    printf(&quot;%d,%d&quot;, a, b);
    return 0;
}</code></pre>
<p>则程序的输出为（）。</p>
<div class="optsfour">
<p>A. 3,3 &amp; B. 3,4 &amp; C. 4,4 &amp; D. 4,3</p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>若有定义：<code>char str[8]="Hello",*p=str;</code>，则 <code>strlen(p)</code> 的值是（）。</p>
<div class="optsfour">
<p>A. 5 &amp; B. 6 &amp; C. 8 &amp; D. 不确定</p>
</div>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>已知 ch 是字符型变量，下面不正确的赋值语句是（）。</p>
<div class="optsfour">
<p>A. <code>ch='a+b'</code> &amp; B. <code>ch='\0'</code> &amp; C. <code>ch='7'+'9'</code> &amp; D. <code>ch=5+9</code></p>
</div>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>以下程序的运行结果是（）。</p>
<pre><code>#include &lt;stdio.h&gt;
void fun(int *p, int n) {
    int i,t;
    for(i=0;i&lt;n/2;i++){
        t=*(p+i);
        p[i]=p[n-1-i];
        *(p+n-1-i)=t;}
}
int main() {
    int i,a[10]={9,8,7,6,5,4,3,2,1,0};
    fun(a,10);
    printf(&quot;%3d&quot;,a[5]);
}</code></pre>
<div class="optsfour">
<p>A. 5 &amp; B. 6 &amp; C. 4 &amp; D. 7</p>
</div>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>若有定义和初始化：<code>int a[4][5], *p=*a;</code>，则以下选项中可以表示 <code>a[0][3]</code> 的是（）。</p>
<div class="optsfour">
<p>A. <code>p[0][3]</code> &amp; B. <code>p[3]</code> &amp; C. <code>**(a+3)</code> &amp; D. <code>**a+3</code></p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>以下程序的运行结果是（）</p>
<pre><code>#include&lt;stdio.h&gt;
int  DigitSum(int n){
    if(n/10 == 0)
        return n;
    else
        return DigitSum(n/10)+n%10;
}
int main (){
    int number=1234;
    printf(&quot;%d&quot;,DigitSum(number));
    printf(&quot;\n&quot;);
    return 0;
}</code></pre>
<div class="optsfour">
<p>A. 1234 &amp; B. 4321 &amp; C. 10 &amp; D. 24</p>
</div>
<p><strong>【解答】</strong> D <span class="exam-errata">（勘误：按程序计算 <code>DigitSum(1234)</code><span class="tex-math">=1+2+3+4=10</span>，疑应为 C）</span></p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>若有程序片段如下：</p>
<pre><code>int **p, i, j;
p = (int **)malloc(10*sizeof(int **));
for (i=0; i&lt;10; i++) {
    *(p+i) = (int *)malloc(5*sizeof(int));
    for (j=0; j&lt;5; j++)
        *(*(p+i)+j) = i*10+j;
}</code></pre>
<p>则上述程序片段执行结束后，<code>(*(p[4]+2))/(*(p[2]+4))</code> 的值是（）。</p>
<div class="optsfour">
<p>A. 0 &amp; B. 1 &amp; C. 2 &amp; D. 3</p>
</div>
<p><strong>【解答】</strong> B</p>
</dd>
</dl>
</div>

## 二、不定项多选题（共 9 分，每题 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果打开文件时选用的文件操作方式为 <code>"wb+"</code>，以下说法正确的是（）。</p>
<p>A. 要打开的文件是二进制文件。</p>
<p>B. 要打开的文件必须存在。</p>
<p>C. 要打开的文件可以不存在。</p>
<p>D. 打开文件后可以读取数据。</p>
<p><strong>【解答】</strong> ACD</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>关于函数的定义，以下选项中正确的有（）。</p>
<p>A. 函数定义具有原型声明的作用。</p>
<p>B. 函数定义时，若未指定返回值类型，则缺省为 int 类型。</p>
<p>C. 函数定义时，若返回值类型为 void 类型，则表示没有返回值。</p>
<p>D. 函数定义时，若函数名后的圆括号中写作 void，则表示没有参数。</p>
<p><strong>【解答】</strong> ABCD</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下选项中，当指针 p 为空指针时，其值为真的表达式有（）。</p>
<div class="optsfour">
<p>A. <code>p</code> &amp; B. <code>!p</code> &amp; C. <code>p==NULL</code> &amp; D. <code>p=='\0'</code></p>
</div>
<p><strong>【解答】</strong> BCD</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下说法正确的是（）。</p>
<p>A. 函数中的每个自动变量只在函数被调用时存在，在函数执行完毕退出时消失。</p>
<p>B. 外部变量必须定义在所有函数之外，且只能定义一次。</p>
<p>C. 函数的形参通常不需要单独分配内存。</p>
<p>D. 不同函数中具有相同名字的局部变量之间没有关联。</p>
<p><strong>【解答】</strong> ABD</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下列关于结构体类型和结构体变量的说法中，正确的是（）。</p>
<p>A. “结构体”可将不同数据类型、但相互关联的一组数据，组合成一个有机整体使用。</p>
<p>B. 结构体类型中成员名，不可以与程序中的变量同名。</p>
<p>C. “结构体类型名”和“数据项”的命名规则，与变量名相同。</p>
<p>D. 相同类型的结构体变量间可以相互赋值。</p>
<p><strong>【解答】</strong> ACD</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>关于 C 语言中的 switch 语句，以下选项中正确的有（）。</p>
<p>A. switch 语句是一种多分支语句。</p>
<p>B. switch 语句中可以没有 default 分支。</p>
<p>C. 程序执行到下一个 case 时，跳出 switch 语句。</p>
<p>D. switch 后的表达式可以是整型、字符型或浮点型。</p>
<p><strong>【解答】</strong> AB</p>
</dd>
</dl>
</div>

## 三、填空（共 10 分，每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>定义 <code>int a=0, b=0, c=0;</code> 语句 <code>c=2&gt;1?(a=1):(b=2);</code> 执行后，表达式 <code>a+b+c</code> 的值是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> (1) 2</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有 100 个数字从小到大排列，若使用二分法进行查找，则最多需要比较 <span class="blank"></span> 次。</p>
<p><strong>【解答】</strong> (2) 7</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 a 是一个 double 型的正数，写出一个赋值表达式，在它执行后 a 四舍五入保留两位小数 <span class="blank"></span>。（比如 a 的值原本是 12.666666，执行完该表达式后 a 的值变为 12.670000）</p>
<p><strong>【解答】</strong> (3) <code>a=(int)(a*100+0.5)/100.0</code></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>定义 <code>char a[]="abcdef";</code> 则语句 <code>printf("%s",a+2);</code> 的结果是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> (4) cdef</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若希望一个函数返回多个不同类型的数值，可以将返回值定义为 <span class="blank"></span> 类型。</p>
<p><strong>【解答】</strong> (5) 结构体（或结构）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>程序段：</p>
<pre><code>unsigned char x=100, y=200;
do { x = x+y, y = x-y, x = x-y; } while (0);
printf (&quot;%d %d\n&quot;, x, y);</code></pre>
<p>运行后，输出结果应为：<span class="blank"></span>。</p>
<p><strong>【解答】</strong> (6) 200(7) 100</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>程序段：<code>int i,s=0; for (i=1; i&lt;=100; i++) s+=i;</code> 运行后，s 的值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> (8) 5050</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设：<code>int a[2][3] = { {1, 2, 3}, {4, 5, 6} }</code>，则：<code>*(*(&amp;a[0] + 1))</code> 的值为 <span class="blank"></span>，<code>*(&amp;a[0][0] + 3)</code> 的值为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> (9) 4(10) 4</p>
</dd>
</dl>
</div>

## 四、程序填空题（共 30 分，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在一组有序的数据中查找数据，若找到则输出数据在数组中，否则插入该元素。</p>
<pre><code>#include &lt;stdio.h&gt;
#define N 10
void insert(int a[],int n, int m, int x) {
    int j;  //该函数将x插入在a[m]，n为数组大小
    for(&lt;@\blank{1}@&gt;; j&gt;=m ;j--)  a[j+1]=a[j];
    &lt;@\blank{2}@&gt;;
}
int main()  {
    int a[N+1]={有序数列初始化值},i,x,flag=0;
    scanf(&quot;%d&quot;,&amp;x); //输入待查找的数x
    for(i=0; i&lt;N ; i++) {
        if(a[i]==x) {
            &lt;@\blank{3}@&gt;; break;
        }
        else if(&lt;@\blank{4}@&gt;)
            break;
        if(flag==1)  printf(&quot;x is in array.\n&quot;);
        else if(i&lt;=n)
            &lt;@\blank{5}@&gt;;
    }
    return 0;
}</code></pre>
<p><strong>【解答】</strong> (1) <code>(fp= fopen("d:\\prime.txt","w"))</code></p>
<p>(2) <code>j&lt;=k</code></p>
<p>(3) <code>i  (4) \lstinline</code>fp,"</p>
<p>(5) <code>fprintf(fp,"\n")</code></p>
<p><span class="exam-note">（注：参考答案中本题 (1)–(5) 的答案与本卷题目（有序数组查找与插入）不对应，疑为另一题的答案，此处照录）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>完成程序，填上适当的语句，实现功能：将输入的大写字母转换为小写字母、小写字母转换为大写字母、其它字符不变，并最后输出。每空仅写一个表达式或语句。</p>
<pre><code>#include &lt;stdio.h&gt;
int main() {
    char c;
    c=getchar();
    switch((c&gt;=&#39;A&#39;) + (c&gt;&#39;Z&#39;) + (c&gt;=&#39;a&#39;) + (c&gt;&#39;z&#39;)) {
        case 1:   &lt;@\blank{6}@&gt;;       break;
        case 3:   &lt;@\blank{7}@&gt;;       break;
    }
    printf(&quot;%c&quot;,c);
}</code></pre>
<p><strong>【解答】</strong> (6) <code>c=c-'A'+'a'</code> 或 <code>c=c+32</code></p>
<p>(7) <code>c=c-'a'+'A'</code> 或 <code>c=c-32</code></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有如下结构体类型，完成函数，实现用冒泡法按 score 降序对结构体数组 r 的元素进行排序。</p>
<pre><code>struct student {
    char name[20];
    double score;
};
void BubbleSort(struct student r[],int n) { //冒泡法排序
    int i,j;
    &lt;@\blank{8}@&gt;;
    for(i=0;i&lt;n-1;i++)
        for (&lt;@\blank{9}@&gt;; j++)
            if(&lt;@\blank{10}@&gt;) {  //比较成绩
                &lt;@\blank{11}@&gt;
            }
}</code></pre>
<p><strong>【解答】</strong> (8) <code>s&lt;t</code></p>
<p>(9) <code>s++</code> 或 <code>++s</code> 或 <code>s=s+1</code> 或 <code>s+=1</code></p>
<p>(10) <code>t--</code> 或 <code>--t</code> 或 <code>t=t-1</code> 或 <code>t-=1</code></p>
<p>(11) <code>a, n-1</code> 或 <code>a, 9</code></p>
<p><span class="exam-note">（注：参考答案中本题 (8)–(11) 的答案与本卷题目（结构体数组冒泡排序）不对应，疑为另一题的答案，此处照录）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>完成程序，填上适当的语句，实现功能：输入整数 n 的值，逆序输出 n 的各位数字。例如：输入 3210，输出：0123。每空仅写一个表达式或语句。</p>
<pre><code>#include &lt;stdio.h&gt;
int main()
{
    int n ;
    scanf(&quot;%d&quot;, &amp;n );
    do  {
        printf(&quot;%d&quot;, &lt;@\blank{12}@&gt; );
    }while ( &lt;@\blank{13}@&gt; );
    return 0;
}</code></pre>
<p><strong>【解答】</strong> (12) <code>n  (13) \lstinline</code>n /= 10! 或 <code>(n= n/10)!=0</code> 或 <code>n=n / 10</code> 或 <code>(n /= 10)!=0</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>完成程序，填上适当的语句，实现功能：将一组字符串从小到大排序后输出。</p>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
void sortstring( &lt;@\blank{14}@&gt; )  {
    int i,  j,  k;
    for (i = 0; i &lt; n-1; i++)    {
        for (k = &lt;@\blank{15}@&gt; , j = &lt;@\blank{16}@&gt; ;  j &lt; n;  j++)
            if (  strcmp(p[j], p[k]) &lt; 0   )      k = j;
        if (k != i)   {
            char *t;
            t = p[i];     p[i] = p[k];     p[k] = t;
        }
    }
}
int main() {
    char *name[5] = {&quot;Li Bai&quot;, &quot;Du Fu&quot;, &quot;Bai Juyi&quot;, &quot;Du Mu&quot;, &quot;Lu You&quot;};
    int i;
    sortstring(name, 5);
    for (i = 0; i &lt; 5; i++)
        printf(&quot;%s\n&quot;, &lt;@\blank{17}@&gt; );
    return 0;
}</code></pre>
<p><strong>【解答】</strong> (14) <code>char **p,  int n</code> 或 <code>char *p[5], int n</code></p>
<p>(15) <code>i</code></p>
<p>(16) <code>i+1</code></p>
<p>(17) <code>name[i]</code> 或 <code>*(name+i)</code></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以下函数的功能是计算 GPA 并返回。其中输入 n 是课程数，数组 <code>gp[]</code> 是每门课程的绩点，数组 credit 是相应课程的学分。但程序中有三处错误。请写出错误语句的行号，并改正。</p>
<pre><code>(1)  void GPA(double gp[], int credit[], int n)  {
(2)       double s;
(3)       int i=0, c=0;
(4)       while (i&lt;n)  {
(5)           s+=gp[i]*credit[i];
(6)           c+=credit[++i];
(7)       }
(8)       return(s/c);
(9)  }</code></pre>
<p><span class="blank"></span></p>
<p><strong>【解答】</strong> (18) (1)：<code>void</code> 替换为 <code>double</code></p>
<p>(19) (2)：<code>double s=0;</code></p>
<p>(20) (6)：<code>c+=credit[i++];</code></p>
</dd>
</dl>
</div>

## 五、编程题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（5 分）已知现有 1 元、5 元、20 元、50 元面值的人民币的张数分别为 3、3、5、4。请补充代码，完成如下功能：</p>
<p>（1）从键盘输入商品价格（假设输入是 0<span class="tex-math">\sim</span>300 的整数）；</p>
<p>（2）若能用现有的人民币付款，打印最少需要多少张纸币，以及各个面值的纸币张数。若最少纸币的支付方案有重复，仅给出一种即可；</p>
<p>（3）若不能用现有的人民币付款，仅打印“无法支付!”。</p>
<p>例如输入 70 元，打印“最少需要 2 张，其中 50 元 1 张，20 元 1 张，5 元 0 张，1 元 0 张”。若输入 84 元，则打印“无法支付!”。</p>
<pre><code>#include &lt;stdio.h&gt;
#define N1    3
#define N5    3
#define N20   5
#define N50   4
int main()    {
    int price; //存放商品价格的变量
​
​
​
    return 0;
}</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分）以下函数功能为：用给定的子串 sub，从前向后替换字符串 src 中的所有子串 word，并将结果字符串存放到字符数组 dest 中。为简化问题，假定：</p>
<p>（1）sub 的长度 <code>&lt;=</code> word 的长度 <code>&lt;=</code> 10，且两个子串没有相同的字符；</p>
<p>（2）src 的长度 <code>&lt;=</code> dest 的长度；</p>
<p>（3）允许使用字符串库函数，如 <code>strcmp()</code>、<code>strcpy()</code>、<code>strlen()</code>、<code>strncpy()</code> 等。</p>
<p>比如在 <code>"fireworks workman work hard"</code> 中用 <code>"fun"</code> 替换 <code>"work"</code> 后得到 <code>"firefuns funman fun hard"</code>。</p>
<p>请补充以下函数的代码。</p>
<pre><code>void replace(char *src, char dest[], char *sub, char *word)
{
​
​
​
}</code></pre>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（14 分）学生信息管理系统如下，请按功能要求补充完整函数。</p>
<pre><code>#include&lt;stdio.h&gt;
#include&lt;stdlib.h&gt;
struct student   {   //学生信息
    int Num;         //学号
    float score;     //成绩
    struct student *next;
};
struct student *create();
float  average(struct student *head);
struct student *excellent(struct student *head, float ave);
int  main()  {
    struct student *head, *excellent_head;
    head=create();
    excellent_head=excellent(head, average(head));
    return 0;
}
struct student *create()  {
//实现功能：从键盘输入20个学生的信息，用尾插法创建链表并返回链表头。
​
​
}
float  average(struct student *head)  {
    //head为链表头，该链表由create函数建立
    //实现功能：计算链表中所有学生的平均成绩并返回该成绩。
​
​
}
struct student *excellent(struct student *head, float ave)  {
    //head为链表头，ave为学生平均成绩
    //实现功能：从该链表中找出所有超过平均成绩的优秀学生，按成绩从高到低的顺序创建一个新链表，链表头指向成绩最高的学生，并返回新链表头。
​
​
}</code></pre>
</dd>
</dl>
</div>
