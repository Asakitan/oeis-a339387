# 两组最小非负余数之差：等值强制平方自由

**署名：** Chain.Ren · 独立研究  
**版本：** [proof-v1.0.0](https://github.com/Asakitan/oeis-a339387/releases/tag/proof-v1.0.0) · 2026-11-27（Australia/Sydney）  
OpenAI Codex 实质参与了推导、写作和复核。

定义 $R(n,k)=\operatorname{lcm}(n,k)/\gcd(n,k)$，以 $[x]_m$ 表示 $x$ 除以正整数 $m$ 的最小非负余数。Sebastian Karlsson 的 [A339387](https://oeis.org/A339387) 与 [A339384](https://oeis.org/A339384) 分别计数
$$A(n)=\sum_{k=1}^n[R(n,k)]_k,\qquad B(n)=\sum_{k=1}^n[R(n,k)]_n.$$
原猜想是若 $A(n)=B(n)$ 则 $n$ 平方自由，即没有素数的平方整除 $n$。

**定理。** 对所有 $n\ge1$ 有如下非负分解：
$$
2(B(n)-A(n))=
n\sum_{\substack{dt=n\\t>1}}
\#\{1\le u<t:\gcd(u,t)=1,\ [u]_d>[t]_d\}.
$$
特别地，
$$B(n)-A(n)\ \ge\ \tfrac n2\sum_{p^2\mid n,\ p\ {\rm prime}}\varphi(n/p).$$
对于非平方自由数，右端严格为正；原猜想遂成立。

**证明。** 将求和指标按 $d=\gcd(n,k)$ 分组，写 $n=dt,\ k=du$。末项 $k=n$ 在两种模数下相同，不影响差值。对其余各项，$t>1$，$1\le u<t$ 且 $\gcd(u,t)=1$；反过来，每个满足这三条的 $u$ 都给出本组的一个指标。因为 $R=tu$，对 $B-A$ 的贡献是
$$E_d(u)=t[u]_d-u[t]_d.$$
这一项本身可能为负。关键是 $u\mapsto t-u$ 保持既约剩余系。令 $s=[u]_d,\ r=[t]_d$，则 $[t-u]_d=r-s$ 若 $s\le r$，否则为 $r-s+d$。因此
$$E_d(u)+E_d(t-u)=td\,\mathbf1_{\{s>r\}}.$$
对组中每个 $u$ 求和相当于把整组差值计算两次，包括 $u=t-u$ 的情形也无需例外处理。最后代入 $td=n$ 并合计各组，即为所述恒等式。

若 $p^2\mid n$，则 $d=p,t=n/p$ 给出一组，且 $p\mid t$，故 $[t]_p=0$。组中的每个 $u$ 均与 $t$ 互素，从而 $[u]_p>0$，整组贡献 $n\varphi(n/p)/2$。不同的 $p$ 对应不同的组，其他组都非负，这证明了定量下界。∎

**等值不等同于平方自由。** 例如当 $n=pq$ 是两个不同素数的乘积，$p<q$，只有 $d=p,t=q$ 一组可能贡献正数：$d=1$ 的余数总为零，而 $d=q,t=p$ 时 $[u]_d=u<t=[t]_d$。当 $t=q$ 时所有 $1,\dots,q-1$ 都互素于 $q$，而其中包括 $p-1$。因此该组为零当且仅当 $[q]_p=p-1$，即 $p\mid q+1$。这恢复了原条目已经记载的半素数判定；例如 $35$ 平方自由却不是等值例，而 $15$ 是等值例。
