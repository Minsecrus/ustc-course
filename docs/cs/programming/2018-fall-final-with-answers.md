---
title: "2018 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答"
---

# 2018 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/programming/2018-fall-final) / [答案](/cs/programming/2018-fall-final-answers) / **试题+答案** · [下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2018-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2018-fall-final/2018-fall-final.tex)

</div>

## 一、选择（共 20 分，每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C 语言运算操作数必须是整型的运算符是（）</p>
<p>A) <code>&amp;&amp;</code>B) <code>&gt;</code>C) <code>%</code>D) <code>+</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>定义 <code>int a=20</code>，则表达式 <code>a++*1/3</code> 的值是（）</p>
<p>A) 0B) 6C) 7D) 8</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下列用户自定义标识符正确的（）</p>
<p>A) <code>_xyz</code>B) <code>u#stc</code>C) <code>2no</code>D) <code>k*bu</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下面叙述正确的是（）。</p>
<p>A) 一个函数由函数的声明部分和执行部分组成。</p>
<p>B) 字符串常量表达式的值是地址。</p>
<p>C) 在 C 语言的编译过程中可以发现注释中的拼写错误。</p>
<p>D) 编辑程序的功能是调试程序。</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>有两个 <code>float</code> 型变量 <code>x</code> 和 <code>y</code>，则表达式 <code>"x=3/2,y=x+5.0/2"</code> 值是（）</p>
<p>A) 3.0B) 4.0C) 3.5D) 2.5</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>字符串常量 <code>“a\\student\125ustc\n ”</code> 含有的字符个数是（）</p>
<p>A) 15B) 16C) 17D) 18</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>下面定义二维数组不正确的选项是（）</p>
<p>A) <code>int b[2][ ]={{4,6},[5,7]};</code></p>
<p>B) <code>int b[ ][2]={5,6,2,3};</code></p>
<p>C) <code>int b[2][2]={{4},{6}};</code></p>
<p>D) <code>int b[2][2]={{4},5,6};</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>定义 <code>char a=127, b;</code> 计算 <code>b=a++;</code> 后，<code>a</code>、<code>b</code> 的值分别为（）</p>
<p>A) <code>a=127; b=127;</code>B) <code>a=128; b=128;</code></p>
<p>C) <code>a=-127; b=128;</code>D) <code>int b[2][2]={{4},5,6};</code><span class="exam-errata">（勘误：选项内容明显串题）</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>变量的有效范围与其定义位置有关，（），其作用域在整个源程序文件中都有效。</p>
<p>A) 在第一个函数中定义的变量</p>
<p>B) 在定义第一个函数之前所定义的变量</p>
<p>C) 在主函数中定义的变量</p>
<p>D) 在函数中定义的静态变量</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>当 <code>c</code> 的值不为 0 时，下列选项中能将 <code>c</code> 的值赋给变量 <code>a</code>、<code>b</code> 的是（）</p>
<p>A) <code>c=b=a;</code>B) <code>(a=c)||(b=c);</code></p>
<p>C) <code>(a=c)&amp;&amp;(b=c);</code>D) <code>a=c=b;</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>以下定义中，<code>p</code> 不是指针变量的是（）。</p>
<p>A) <code>int *p;</code>B) <code>int (*p)[2];</code>C) <code>int **p;</code>D) <code>int *p[2]</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>已知 <code>char b[5], *p=b;</code> 则正确的赋值语句是（）。</p>
<p>A) <code>b=“abcd”;</code>B) <code>*b=“abcd”;</code></p>
<p>C) <code>p=“abcd”;</code>D) <code>*p=“abcd”;</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>以下程序（）。</p>
<pre><code>int x =-1;
do{
    x = x*x;
}while(!x);</code></pre>
<p>A) 是死循环B) 循环执行 2 次</p>
<p>C) 循环执行 1 次D) 循环执行 0 次</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>以下不同进制数中值最大的是（）。</p>
<p>A) <span class="tex-math">(1101111)_{2}</span>B) <span class="tex-math">(65)_{8}</span>C) <span class="tex-math">(54)_{10}</span>D) <span class="tex-math">(43)_{16}</span></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>C 语言程序从（）开始执行。</p>
<p>A) 程序中第一条可执行语句B) 程序中第一个函数</p>
<p>C) 程序中的 <code>main</code> 函数D) 包含文件中的第一个函数</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>若在定义函数时未说明函数的类型，则缺省的函数类型是（）</p>
<p>A) <code>char</code>B) <code>int</code>C) <code>void</code>D) <code>double</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>以下运算符是按优先级从高到低排列的是（）。</p>
<p>A) <code>+ &amp;&amp; &lt;=</code>B) <code>&lt;= + &amp;&amp;</code>C) <code>+&lt;= &amp;&amp;</code>D) <code>&lt;= &amp;&amp; +</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>若有定义 <code>int a[3][4];</code> 则对 <code>a</code> 数组元素不正确的引用是（）。</p>
<p>A) <code>a[0][2*1]</code>B) <code>a[1][3]</code>C) <code>a[0][4]</code>D) <code>a[4-2][0]</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>下列关于 <code>return</code> 语句的表述中（）是正确的。</p>
<p>A) 在函数体内 <code>return</code> 语句至少要出现 1 次</p>
<p>B) 在函数体内 <code>return</code> 语句只能出现 1 次</p>
<p>C) 函数返回值的数据类型取决于 <code>return</code> 语句所带的表达式的数据类型</p>
<p>D) 在函数体内 <code>return</code> 语句可以出现 0 次或多次。</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>定义 <code>FILE *fp;</code> 下列语句中打开文件后不能修改其中内容的是（）。</p>
<p>A) <code>fp=fopen(“myfile”, “w”);</code></p>
<p>B) <code>fp=fopen(“myfile”, “rb”);</code></p>
<p>C) <code>fp=fopen(“myfile”, “ab”);</code></p>
<p>D) <code>fp=fopen(“myfile”, “r+”);</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
</dl>
</div>

## 二、填空（共 20 分，每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>定义 <code>char a='B';</code> 语句 <code>printf{" c", a-'A'+'a');</code><span class="exam-errata">（勘误：疑为 <code>printf("%c", a-’A’+’a’);</code>）</span>的执行结果是<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设有定义：<code>int a[2][3]={1,2,3,4,5,6},(*p)[3]=a;</code> 则 <code>*(*a+1)</code> 的值为<span class="blank"></span>，<code>*(*(a+1))</code> 的值为<span class="blank"></span>，<code>*p[1]</code> 的值为<span class="blank"></span>，<code>(*p)[1]</code> 值为<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下程序在降序数组中进行二分查找，请补充完成该程序。</p>
<pre><code>#include&lt;stdio.h&gt;
int binarysearch(______________________________){
    int low=________________, mid, high=______________;
    while(low&gt;=high){
        mid=(low+high)/2;
        if(key&lt;r[mid]) high=mid+1;
        else if(key==r[mid]) return(mid);
            else______________;
    }
    ______________;
}
main(){
    int a[11]={92,88,80,75,64,56,37,21,19,13,5};
    int i, k;
    scanf(&quot;%d&quot;, &amp;k);
    i=binarysearch(a,11,k);
    if(i!=-1) printf(&quot;a[%d]=%d\n&quot;, i, a[i])
    else printf(&quot;not found! \n&quot;);
}</code></pre>
<p><span class="exam-errata">（勘误：<code>if(i!=-1) printf(...)</code> 一行末尾缺分号）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下程序中，主函数接受一个字符串到数组 <code>s</code>，调用函数 <code>reverse</code> 将数组中的字符串逆序存放，再输出。请补充完成该程序。</p>
<pre><code>#include &lt;stdio.h&gt;
void reverse(________________str) {
    Int len, j;
    char c;
    for (len=0; ________________; len++);
    for (j=0; j&lt;________________; j++) {
        c = str[j];
        str[j] = str{len-1-j] = c;
    }
}
int main() {
    char s[256];
    scanf(________________, s);
    reverse(________________);
    puts(s);
    return O;
}</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>Int</code>、<code>str{len-1-j] = c;</code>、<code>return O;</code> 均按原卷照录）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下程序中，主函数循环输入数值 <code>n</code>（直至 <span class="tex-math">\texttt{n}\le 0</span> 结束），调用函数 <code>printstar</code> 打印 <code>n</code> 次 <code>*</code>，在函数里计数并显示这是第几次打印。请补充完成该程序。</p>
<pre><code>#include &lt;stdio.h&gt;
void________________________________
int main() {
    Int n=1;
    do {
        printfstar(n);
        scanf(&quot;%d&quot;, ______________);
    }________________________
}
void printfstar(int a) {
    ________________________
    int i;
    printf(&quot;这是第%2d 次打印：&quot;, n++);
    for (i=0; ______________i++) printf(&quot;*&quot;);
    printf(&quot;\n&quot;);
}</code></pre>
<p><span class="exam-errata">（勘误：题干函数名为 <code>printstar</code>，程序中为 <code>printfstar</code>；<code>Int</code> 亦按原卷照录）</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="三据上下文补阅读程序写出程序运行结果共-25-分每题-5-分">三<span style="color: red">[据上下文补]</span>、阅读程序，写出程序运行结果（共 25 分，每题 5 分）</h2>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
#define N  3
#define M  N+2
#define PLUS(a,b)  a+(b)
Int main(){
    Int x=3, y=3;
    printf(&quot;%d, %d\n&quot;, M, N);
    printf(&quot;%d\n&quot;, M*N);
    printf(&quot;%d\n&quot;, M+N);
    printf(&quot;%d\n&quot;, PLUS(M, N));
    y *=PLUS(x, y+1);
    printf(&quot;%d\n&quot;, y~~
}</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>Int</code> 及末行 <code>printf("%d\n", y~~</code> 均按原卷照录）</span></p>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
int main() {
    int i, j, n;
    for(i=0; i&lt;=2; i++) {
        for(j=0; j&lt;=2; j++) {
            n=i+j;
            If(n&lt;=1) break;
            printf(&quot;i+j=%d\n&quot;, n);
            if (n! =3) continue;
            printf(&quot;%d: %d, %d\n, n, 1, j);
        }
    }
}</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>If</code>、<code>n! =3</code> 及末行 <code>printf</code> 格式串缺右引号均按原卷照录）</span></p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
void main() {
char s[10]=&quot;abcde&quot;, i;
    for(i=0:; i&lt;5; i++) {
        switch( i ) {
        case 2: printf(&quot;B, &quot;);
        case 3: printf(&quot;%c&quot;, s[i]);  break;
        default:  printf(&quot;%d: %c\n&quot;, i, s[i]);
        case 4: printf(&quot;%c&quot;, s[i]); break;
        }
    }
}</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>for(i=0:; ...)</code> 按原卷照录）</span></p>
</dd>
<dt><span>第 4 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
void recurse{int *a, int k) {
    if(a[k] ==) return;
    recurse(a, k*2);
    printf(&quot;%d\n&quot;, a[k]);
}
main() {
    Int b[15]={0, 1, 2,3,4,5};
    recurse(b, 1);
}</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>recurse{int *a, int k)</code>、<code>if(a[k] ==)</code>、<code>Int</code> 均按原卷照录）</span></p>
</dd>
<dt><span>第 5 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
void swap1(int *a, int *b) {
    int *t;
    t=a; a=b; b=t;
}
void swap2(int *a, int *b) {
    int t;
    t=*a; a=*b; *b=t;
}
main() {
    int a=3, b=4, *pa=&amp;a, *pb=&amp;b;
    swap1{&amp;a,&amp;b};
    printf(&quot;%d, %d\n&quot;, a, b);
    swap2(pa, pb);
    printf(&quot;%d, %d\n&quot;, a, b);
    swap3(pa, &amp;pb);
    printf(&quot;%d, %d, %d, %d\n&quot;, a, b, *pa, *pb);
}</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>swap1{&amp;a,&amp;b};</code>、<code>swap2</code> 中的 <code>a=*b;</code> 均按原卷照录；原卷未给出 <code>swap3</code> 定义）</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="四据上下文补编程应用题共-35-分空间不够可写在答题纸背面并注明">四<span style="color: red">[据上下文补]</span>、编程应用题（共 35 分，空间不够可写在答题纸背面并注明）</h2>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<p>（7 分）定义函数 <code>num</code>，通过形参传入双精度浮点数数组 <code>a</code>（数组中所有元素值不重复且已单调增排序），返回最接近且小于等于所有元素平均值的元素值。</p>
<p>如：<code>a[5]={0.1,0.2,0.3,0.4,0.5}</code> 返回 0.3</p>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<p>（8 分）规定一串密码由 8–15 个字符组成，其中至少有一个大写字母，至少一个小写字母，至少一个 0–9 的数字字符，定义一个函数，判断形参 <code>s</code> 的长度和字符是否符合上述要求，长度不符输出 <span class="tex-math">-1</span>，字符不符输出 0，全部符合输出 1.</p>
<p>函数原型说明：<code>int isPassword(char *s);</code> 其中长度计算不允许调用库函数。</p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<p>（20 分）编程实现从键盘循环输入学生成绩信息（如：<code>pb16001091 林子涵 87</code>）并按学号顺序插入链表和写入文件中，部分程序见题后，补充完整的程序，要求：</p>
<dl class="exam-list">
<dt><span>1</span></dt>
<dd>
<p>在 <code>main</code> 函数中每输入一个学生成绩信息创建一个新结点并调用 <code>SortInsert</code> 函数将该结点插入链表中，结束循环（输入学号为 <code>" 0 "</code>）后将链表的每个结点作为一行（学号，姓名，成绩之间以空格分隔）写入文件 <code>"d:\temp\grade.dat"</code> 中；</p>
</dd>
<dt><span>2</span></dt>
<dd>
<p>自定义字符串比较函数 <code>ustrcmp</code>，按 ASCII 码顺序比较字符串的大小；</p>
</dd>
<dt><span>3</span></dt>
<dd>
<p>定义 <code>SortInsert</code> 函数，该函数调用字符串比较函数 <code>ustrcmp</code>，将新结点按学号递增的顺序插入链表并返回链表头指针。</p>
</dd>
</dl>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
struct student {
    char num [11];
    char name [20];
    Int score;
    struct student *next;
};
Int ustrcmp(char *a, char *b);
struct student *SortInsert(struct student *head, struct student *ps);
main( ) {//无需抄写 main( )以上的=语句
    struct student s, *ps=NULL, *head  =NULL;
    FILE *fp
    Scanf(&quot;%s&quot;, s.num);    }</code></pre>
<p><span class="exam-errata">（勘误：代码中 <code>Int</code>、<code>Scanf</code>、<code>FILE *fp</code> 后缺分号及注释中的“=”均按原卷照录）</span></p>
</dd>
</dl>
</div>
