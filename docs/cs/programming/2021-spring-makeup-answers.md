---
title: "2021 年春季学期计算机程序设计补考试卷参考解答"
---

# 2021 年春季学期计算机程序设计补考试卷参考解答

<div class="exam-links">

[试题](/cs/programming/2021-spring-makeup) / **答案** / [试题+答案](/cs/programming/2021-spring-makeup-with-answers) · [下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-spring-makeup-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-spring-makeup/2021-spring-makeup.tex)

</div>

## 一、选择题（每题 1 分，共 22 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>D</p>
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
<p>C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 二、填空（每空 1 分，共 8 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><code>b</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>2；4；4；2</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>文件指针；文件读写位置指针</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><code>'\0'</code></p>
</dd>
</dl>
</div>

## 三、程序填空（每空 1 分，共 10 分）

<div class="exam-body" v-pre>
<p>在程序有编号处填上适当的语句，使程序实现题目要求的功能。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>① <code>s&lt;t</code> ② <code>*t=k</code> ③ <code>++s</code> ④ <code>--t</code> ⑤ <code>a,n-1</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>⑥ <code>(fp=fopen("prime.txt","w"))</code> ⑦ <code>j&lt;=k+1</code> ⑧ <code>i  ⑨ \lstinline</code>fp," ⑩ <code>fprintf(fp,"\n")</code></p>
</dd>
</dl>
</div>

## 四、写出程序运行结果（每小题 4 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<pre><code>s=11,x=3,y=4</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<pre><code>11
9
101</code></pre>
</dd>
<dt><span>3.</span></dt>
<dd>
<pre><code>7 7 7 7 6 5 4 3 2 1</code></pre>
</dd>
<dt><span>4.</span></dt>
<dd>
<pre><code>in:a1=3,b2=7
a1=3,b2=7</code></pre>
</dd>
<dt><span>5.</span></dt>
<dd>
<pre><code>1,1</code></pre>
</dd>
</dl>
</div>

## 五、编程应用题（共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>原解答此题仅批注“进制转换不考” EXAMNOTEE</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<pre><code>int main(){
    struct student *head,*p,*q;  q=(struct student *)malloc(sizeof(struct student));
    while(1){
        struct student *now=(struct student *)malloc(sizeof(struct student));
        scanf(&quot;%s&quot;,now-&gt;name);
        if((now-&gt;name)[0]==&#39;#&#39;) break;
        scanf(&quot;%s&quot;,now-&gt;no);
        scanf(&quot;%f&quot;,now-&gt;score);
        if(head==NULL) head=p=now;
        else p-&gt;next=now;
    }
    scanf(&quot;%s&quot;,q-&gt;no);
    while(strcmp(head-&gt;no,q-&gt;no)) head=head-&gt;next;
    printf(&quot;%s\n%s\n%f\n&quot;,head-&gt;name,head-&gt;no,head-&gt;score);
}</code></pre>
<p><span class="exam-errata">（勘误：原解答中 <code>scanf("%f",now-&gt;score)</code> 漏写 <code>&amp;</code>；<code>head</code> 未初始化为 <code>NULL</code>；<code>else</code> 分支后未执行 <code>p=now</code>，且未置 <code>next</code> 为 <code>NULL</code>）</span></p>
</dd>
</dl>
</div>
