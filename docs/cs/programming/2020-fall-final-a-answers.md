---
title: "2020 年秋季学期计算机程序设计期末试卷（A 卷）参考解答"
---

# 2020 年秋季学期计算机程序设计期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/cs/programming/2020-fall-final-a) / **答案** / [试题+答案](/cs/programming/2020-fall-final-a-with-answers) · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2020-fall-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2020-fall-final-a/2020-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>答题要求：单选题、多选题在答题卡上填涂答案，其它题在试卷上作答。</p>
</div>

## 一、单选题（共 25 分，每题 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：本卷答案均为学生手写答案，仅供参考）</span></p>
<p>C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>A（手写批注：<code>!a+a/b-1</code> 即 <span class="tex-math">0+0-1</span>）</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>B（手写先写 A，后划掉改为 B）</p>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>B（另一字母已被划掉）</p>
</dd>
</dl>
</div>

## 二、多选题（共 9 分，每题 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>AD</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>BCD</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>ABDE手写答案末一字母与印刷题号重叠，辨认为 D EXAMNOTEE</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>ABCE</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>ACDE</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>CDE</p>
</dd>
</dl>
</div>

## 三、填空（共 15 分，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>① <code>n/10  \item[{2.}]   ② \lstinline</code>s[j]=s[i]@③ <code>++j</code></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>④ abclo⑤ abc</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>⑥ <code>a[i]==x</code>⑦ <code>i</code>⑧ <code>-1</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>⑨ <code>t*1.0/(2*i+1)</code>⑩ <code>s*4</code></p>
</dd>
</dl>
</div>

## 四、阅读程序，写出程序运行结果（共 20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<p>10</p>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<p>13</p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<p>bbbccc</p>
</dd>
<dt><span>第 4 题</span></dt>
<dd>
<p>acekills</p>
</dd>
<dt><span>第 5 题</span></dt>
<dd>
<p><code>k=14</code></p>
</dd>
</dl>
</div>

## 五、编程应用题（共 31 分，写在试卷其它地方时请务必注明）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<pre><code>int fact(int n) {
    int a=1;
    for(int i=1; i&lt;=n; ++i) a*=i;
    return a;
}
int * coef(int n) {
    if(n&lt;0) return NULL;
    int *p=(int *)malloc(sizeof(int)*(n+1));
    int *q=p;
    for(int i=0; i&lt;=n; ++i){
        *q=fact(n)/fact(i)/fact(n-i);
        ++q;
    }
    return p;
}</code></pre>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<pre><code>int readdata(char *fname,int d[]) {
    FILE *fp;  int cnt=0;
    if(!(fp=fopen(*fname,&quot;r&quot;))) return 0;
    while(fscanf(fp,&quot;%d&quot;,d)!=EOF) ++d, ++cnt;   fclose(fp);
    return cnt;
}
int median(int d[],int n) {
    for(int i=0; i&lt;n-1; ++i)
        for(int j=0; j&lt;n-1-i; ++j)
            if(d[j]&gt;d[j+1]){
                int t=d[j];
                d[j]=d[j+1];
                d[j+1]=t;
            }
    if(n%2==1) return d[n/2];
    else return (d[n/2-1]+d[n/2])/2;
}</code></pre>
<p><span class="exam-errata">（勘误：手写答案 <code>fopen(*fname,"r")</code> 中的 <code>*fname</code> 应为 <code>fname</code>）</span></p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<p>main 函数循环体中补全：</p>
<pre><code>pstr=(char *)malloc(sizeof(char)*(slen+1));
struct dict *pd=(struct dict *)malloc(sizeof(struct dict));
pd-&gt;entry=pstr;
for(int i=0; i&lt;slen; ++i){
    *pstr=str[i];
    ++pstr;
}
*pstr=&#39;\0&#39;;  head=sortdict(head,pd);</code></pre>
<p>sortdict 与 printdict 函数，以及辅助函数 check：</p>
<pre><code>struct dict *sortdict(struct dict *head, struct dict *ps) {
    if(!head){
        head=ps;
        return head;
    }
    int check(char *a, char* b);
    if(check(head-&gt;entry, ps-&gt;entry)){
        ps-&gt;next=head;
        return ps;
    }
    for(struct dict *p=head; p-&gt;next &amp;&amp; check(ps-&gt;entry, p-&gt;entry); p=p-&gt;next);
    ps-&gt;next=p-&gt;next;
    p-&gt;next=ps;
    return head;
}
void printdict(struct dict *head) {
    struct dict *p=head;
    while(p){
        printf(&quot;%s \n&quot;, p-&gt;entry);
        p=p-&gt;next;
    }
}
int check(char *a, char *b){
    while(*p &amp;&amp; *b &amp;&amp; *a==*b){
        ++a;
        ++b;
    }
    if(!*b) return 1;
    if(*b&lt;=*a) return 1;
    return 0;
}</code></pre>
<p><span class="exam-note">（注：答题者在 check 函数后自注：好像可以直接用 <code>strcmp(a,b)</code>）</span></p>
<p><span class="exam-errata">（勘误：check 函数 while 条件中的 <code>*p</code> 原文如此，疑为 <code>*a</code>；sortdict 中 for 循环内定义的 <code>p</code> 在循环外使用，且新结点的 <code>next</code> 未初始化为 <code>NULL</code>）</span></p>
</dd>
</dl>
</div>
