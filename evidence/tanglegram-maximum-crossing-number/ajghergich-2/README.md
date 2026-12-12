# The 19-leaf tanglegram maximum

**Exact result for review, γ(19) = 67.** The full computer-assisted proof includes a longer C++20 computation. This file contains the argument, the full source and a separate replay command. It requires human review.

**Hosted computation, 67 ≤ γ(19) ≤ 68.** The Python program independently improves the earlier upper bound of 71 to 68. Its interval in `claim.json` is [67,68]. The ten-minute sandbox runs this Python program only. Please evaluate the stronger exact result using the separate proof and replay below.

## Question and answer

**The maximum at 19 leaves is 67.** Draw two rooted binary trees facing each other. Each fork has two children. Join the 19 tips on one side to the 19 on the other, using each tip once. Count a crossing for each pair of joins whose endpoints are in opposite orders. You can swap the children at any fork of either tree. The joins stay attached to the same tips.

A [matching published by t-choudhury](https://github.com/lefttosolve-bio/left-to-solve-biology/blob/815c82f19ce6b6754524d95f2db80fed55488109/notes/tanglegram-maximum-crossing-number/t-choudhury-3.md#L546) forces 67 crossings even after the best swaps. **For every pair of trees and every matching, some layout has at most 67 crossings.** This closes the [previous interval of 67 to 71](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/130). It answers the [exact-value question](https://lefttosolve.com/biology/p/tanglegram-maximum-crossing-number) for this size only.

The hard part is the word *every*. There are 127,912 tree shapes. Even one pair of shapes admits 19! ways to join its labeled tips. For each matching we average the scores obtained by choosing some branch orders at random and optimizing the rest. The best layout scores at least that average. We can minimize the average over many matchings at once. Only 12,100 pairs of shapes get through this test. For those pairs, we assign the tips in groups and look for a layout that already does too well for the matching to force 68.

## Turn crossings into a score

Give each tree a reference order. Count +1 for a pair of joins in the same order and −1 for a crossing. There are 171 pairs. Let $G$ be the largest score over all layouts of a fixed matching. Then

$$G=171-2\,\mathrm{crt},$$

where $\mathrm{crt}$ is the fewest crossings over all layouts. Forcing at least 68 is equivalent to $G\le35$. Thus we must exclude agreement **at most** 35, including equality. Each individual layout has an odd score.

Identify matched tips by a common label. Each pair of labels has one lowest common ancestor on each side. This is the fork that puts the two labels in different child branches. Swapping that fork reverses the pair, and no other swap on that side affects its relative order. Put a sign $x_i$ on each left fork and $y_j$ on each right fork. A sign of +1 keeps the reference order and −1 swaps it. If their two child sets are $P,Q$ and $A,B$ in the reference orders, define

$$M_{ij}=|P\cap A||Q\cap B|-|P\cap B||Q\cap A|.$$

The products count agreements and disagreements that belong to those two forks. All signs are independent choices, so

$$G=\max_{x,y}\sum_{i,j}M_{ij}x_i y_j.$$

A *cherry* is a fork whose two children are tips. Its row has one nonzero entry, of magnitude one. After choosing all right signs we can set each left cherry sign to earn one. For the remaining left signs $x$, the best score in column $j$ is

$$C_j(x)=z_j+\left|\sum_{i\ \mathrm{outside\ left\ cherries}} M_{ij}x_i\right|,$$

where $z_j$ counts the left cherries separated at fork $j$. The right sign chooses the sign of the sum. A right cherry always contributes one, even if its two labels also form a left cherry.

## Check the example

The witness file gives 19, the proposed minimum 67, and the two parenthesized trees. Join tips with identical labels. Check that each label from 0 to 18 occurs once in each tree. For each left layout, count the pairs out of order at each right fork in its reference orientation. If that count is $d$ and the two right branches have $a,b$ tips, the swapped count is $ab-d$. The right forks affect disjoint comparisons, so their independent minima add.

Reversing both tip orders preserves crossings. Fix the left root and check all $2^{17}=131{,}072$ remaining left orders. In Gray-code order one fork changes per step. Toggle exactly the comparisons separated by that fork. The smallest sum over the 131,072 orders is 67.

## First bound from an average

Give the remaining left signs independent fair values. The mean of $\sum_j C_j(x)$ cannot exceed $G$. We can add the column means even when the columns share signs. A column with nonzero magnitudes $d_1,\ldots,d_m$ outside the cherry rows has mean

$$v=z+2^{-m}\sum_{\epsilon\in\{-1,1\}^m}\left|\sum_i d_i\epsilon_i\right|.$$

For a right subtree, restrict the left tree to the labels matched into that subtree. Delete empty branches and suppress forks with only one nonempty child. Such forks separate no surviving pair. Mark a cherry only if it was a cherry in the original left tree. A fork that becomes a cherry by deletion still has a sign shared with other columns.

Suppose the right subtree $U$ has children $A,B$. Color the projected left tips red for $A$ and blue for $B$. At a projected left fork with $s$ tips and $p$ in its first child, write $k$ for the red count and $r$ for the red count in that child. Its coefficient in this column is

$$r(s-p-k+r)-(p-r)(k-r)=sr-pk.$$

Let $T_R,T_B$ be the two color projections of the current left tree $T$. The least possible mean over all matchings satisfies

$$D(T,U)=\min_{\mathrm{colorings}}\bigl(v+D(T_R,A)+D(T_B,B)\bigr).$$

The values for a right tip and a right cherry are 0 and 1. Every matching gives a coloring with exactly $|A|$ red tips. Conversely, any two child matchings on the disjoint projections combine. This proves the recursion by induction. We may forget the names and orders of the projected left forks for this calculation because reversing or permuting independent fair signs preserves their distribution. Given identical projections, the lowest column price suffices.

Each matching with $G\le35$ must pass $D(T,U)\le35$ **and** $D(U,T)\le35$. The two minimizing matchings can differ. We do not infer that a matching exists from these tests.

### Avoid most pairs before evaluating the full recursion

Write $F(U,c)$ for a lower bound that remembers only the right shape and $c$ marked cherries on the left. At a split, let $i,j$ be the numbers of cherries entirely red and entirely blue. Then $z=c-i-j$ are split. Contract each original marked cherry. There are five types of objects left to arrange in a binary tree.

| Object | Count |
| --- | ---: |
| Red tip | $\lvert A\rvert-2i-z$ |
| Blue tip | $\lvert B\rvert-2j-z$ |
| Red pair | $i$ |
| Blue pair | $j$ |
| Mixed pair | $z$ |

Try every nonnegative choice and every binary tree on these objects, using their original color counts. Add $z$ once for the mixed pairs. Minimize the resulting column mean plus $F(A,i)+F(B,j)$. The base costs are again 0 and 1. Every actual coloring occurs among these arrangements. Allowing the hidden shape to change farther down can only decrease the minimum.

To evaluate this relaxation, split each multiset in all ways into two nonempty multisets. A one-object or monochromatic multiset contributes no further coefficient. For each other split combine the two coefficient lists and append the nonzero magnitude from the determinant above. To compare two partial signed sums $Z$, use the entire curve $h_Z(t)=\mathbb E|Z+t|$. If one curve is no larger at every nonnegative integer, it stays no larger after adding any independent integer-valued sum. Condition on the added sum and use symmetry for negative shifts. For $t$ beyond the sum of magnitudes the curve equals $t$. A discarded profile therefore cannot lower any subsequent minimum. The C++ table stores $h_Z(t)-t$.

At the full root use the actual opposite shape for the column price. For each $i,j$ keep the lowest price. Any higher or tied price for those same counts can be dropped in this preliminary test because the two child bounds are the same. In contrast, the full recursion compares prices with the projected shapes fixed.

Let $p$ be the number of tips in the first left branch, $k=|A|$ the number of red tips and $r$ the number of red tips in that left branch. The coefficient of the two roots is $19r-pk$. Averaging over the sign of a coefficient of magnitude $d$ gives a mean absolute value of at least $d$. Thus a whole group of colorings with fixed $r,i,j$ fails if

$$z+|19r-pk|+F(A,i)+F(B,j)>35.$$

A smaller lower bound can also eliminate the group if it still exceeds 35. In particular, the program can use the cheapest child bounds among all eligible target shapes. Either partial mean can bound the full mean from below, since averaging an independent zero-mean addition cannot decrease the expectation of the absolute value. The cutoff tests retain equality. Proper subtrees in the full recursion use unrestricted minima.

### Counts in the exact computation

Generate every shape by increasing leaf count and by splitting it into two smaller shapes. For equal sizes take all unordered child pairs with repetition. Reversing children is a layout change. Interchanging whole trees preserves the question, so keep one orientation by cherry count and then shape index. The average tests run in both directions.

| Test at agreement 35 | Unordered pairs left |
| --- | ---: |
| All shapes, including equal pairs | 8,180,803,828 |
| Free lower bound in both directions | 934,333,906 |
| Actual root in both directions | 21,718,464 |
| Consistent projections in the first direction | 250,181 |
| Consistent projections in both directions | 12,100 |
| Full matching search | 0 |

## The final matching search

The second program reads the surviving shape pairs. The replay chooses the direction with the larger minimum mean first. The program computes that minimum again by choosing literal subsets of left labels. Its means must agree with the first program, after changing the common denominator. The numerical prices in the input do not decide exclusions.

Start with all 19 left labels assigned to the right root. For each pending right fork assign a subset of the required size to its first child and all remaining labels to its second. Resolve first the fork separating the most pairs. This changes only the order of search. Every complete matching makes a sequence of these choices.

We use two reasons to stop exploring a partial assignment.

1. Add the actual means of all placed columns and the least possible means of all remaining tasks. The latter use the recursion for $D$ on the labels available to each task. If this sum is above 35, every completion has $G>35$.
2. Optimize the already placed columns together. Enumerate signs of the placed right columns outside cherries, fixing the first sign because negating all of them preserves the sum of absolute row totals. For each choice, choose each remaining left sign to make its row total nonnegative. Add one for each completed right cherry. Also add one for each left cherry separated at a placed right fork that is not a cherry. A cherry shared by both sides therefore counts just once. A first trial may orient each new column to give a large starting score. Changing this reference sign only permutes its two choices. The subsequent one-bit-at-a-time enumeration covers all remaining sign choices unless one has already proved an exclusion.

For the second test, keep the optimizing left noncherry signs fixed. The left cherry signs remain free to earn their individual points. In each unresolved right task every wholly contained left cherry can still earn one. Also each future column separating child sets of odd product must contribute at least one, since an odd number of signed units cannot sum to zero. The best remaining signs achieve both bounds, so take their **maximum** for each task to avoid double counting. Add these bounds across the disjoint tasks. If the total with the placed score exceeds 35, stop. At a complete assignment the placed score is the exact maximum.

### Symmetries during the search

For the mean calculation we may transform a membership mask by any automorphism of the left shape. Recursively order the masks of identical child shapes. For a fixed mask, take one order of the selected subsets at identical children only when their membership masks also agree. This covers every split up to a symmetry preserving the given task. Apply these representatives to the actual search at the root, before any earlier choice can be disturbed.

Below the root the final search keeps the actual labels. When both tips of a left cherry are still in the same task, either can go first if they separate. Their exchange fixes the earlier assignments. At a right cherry we use the smaller label first because its children can exchange. These operations keep a representative for every possible score. Independent minimizations on other masks are used only as lower bounds.

## Arithmetic and conclusion

Both C++ programs use integers for all score decisions. Each of the 18 left forks controls disjoint leaf comparisons. Each column has at most $9\cdot10=90$ such comparisons in total. A determinant magnitude and the sum of its column magnitudes are at most 90. In the screen the denominator is $2^{19}$. The histogram of a symmetric sum comes from the differences of its shifted means. For independent sums $X,Y$ and $|X|=h$, the conditional contribution at shift $d$ is the average of $h_Y(d+h)$ and $h_Y(|d-h|)$. The products in this average use 64-bit arithmetic and the division is exact. All scaled score totals are bounded by $171\cdot2^{19}$, within a signed 32-bit integer. The matching search counts subsets by their sum of magnitudes with denominator $2^{18}$. It uses no floating-point decisions. The clock, memory guards and printed runtimes supply no mathematical bound.

All 12,100 shape pairs fail at agreement 35. Consequently $G\ge37$ for every matching and its minimum crossing count is at most $(171-37)/2=67$. The given example attains that value. The result leaves other sizes and the general question outside the scope of this calculation.

## Sources and credit

The example in [t-choudhury’s #130](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/130) extends [chambersmason’s #95](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/95). We keep the two labeled trees unchanged and match equal labels. The signed-score perspective is related to [Czabarka, Liu and Székely](https://arxiv.org/abs/2307.04309). Our argument builds on the cherry and column bounds of [t-choudhury, #128](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/128), [#129](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/129) and [TheBeems, #233](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/233), and on [our 18-leaf proof, #305](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/305).

We use woud420’s two-child projections from [#313, desk candidate #2614](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/313) and the partial-matching and parity ideas from [#310, desk candidate #2627](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/310). Our 19-leaf computation combines a grouped search over all shapes with a second program that assigns literal label sets, recomputes the means and tests joint signs. We developed it with OpenAI Codex, GPT-6.3 Astra. This adaptation is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## What the short Python check proves

The standalone Python check uses agreement cutoff 33. With that cutoff it proves $G\ge35$ for every matching, so $\gamma(19)\le68$. It also checks the 67 example and excludes a better matching on those **two specific shapes** at cutoff 35. The global interval printed by the Python program is therefore **[67,68]**. The separate computation at cutoff 35 on **all shapes** establishes the exact value 67.

The Python program computes the same lower bounds, using the following shortcuts.

- At the roots let the two first children have $p,k$ tips. The coefficient is $19r-pk$. Its magnitude is at least the distance of $pk$ to a multiple of 19. For each possible count of opposite cherries, take the largest remaining budget over the feasible free splits after paying for both children and the mixed cherries. A match needs this budget in both directions. The program groups shapes by this necessary condition.
- For a fixed root split and retained counts $i,j$, index target shapes by their two child costs. A prefix of that list gives exactly the targets affordable at a given root price. A bit represents a target. Union over price options and intersect the two directional tests, using the same target order throughout. There are 315,574 root survivors and 147 pairs after the two projection tests. Order among pairs with the same cherry count can differ between implementations.
- A partial assignment can spend at most the agreement cutoff minus the least mean of the initial pair. A split spends its column mean plus the child minima minus the parent minimum. This is nonnegative by the recursion. These charges telescope to the assigned means plus the outstanding minima minus the initial minimum. The search uses actual leaf masks. It orders selected subsets of equal left children only when the entire left parent is still available in the task. Such an exchange fixes all earlier assignments.
- The joint layout check stores the score for each possible set of left noncherry signs in a separate byte. It fixes one sign by global reversal. A signed column sum lies between −90 and 90, so adding 128 puts it inside its byte. The program takes absolute values and adds the separated cherries. This column score is at most 90. The previous scores were at most 37, so adding this column cannot carry into the next byte. A future right subtree of size $s$ has exactly $\lfloor s/2\rfloor$ odd-product columns. This follows by adding the two child counts and one if both children have odd size. Each such column contributes at least one. Add this remaining budget requirement to the partial score, then add 127 minus the cutoff. The result fits in a byte, and its high bit is set exactly when that layout rules out the branch. At the end the remaining cherries each score exactly one.
- The program tests a balanced four-tip pair on both sides of its best agreement threshold. All probability calculations use exact dyadic numbers scaled by $2^{19}$. Python integers have arbitrary precision. No rounded estimates enter the result.

## Full offline replay for the exact result

Use a fresh empty directory containing a copy of this README. Inspect the source blocks below. Run these commands on a POSIX system with Python 3 and a C++20 compiler. The Python helper extracts only the five named blocks from this document. The second command compiles and runs the C++ programs without a time cutoff. This is a separate check outside the hosted Python replay.

```sh
python3 -I - <<'PY'
from pathlib import Path
s = Path('README.md').read_text()
for name in ('witness-19.txt','laws.h','screen35.cpp','check.cpp','replay.py'):
    body = s.split('### ' + name + chr(10) * 2, 1)[1]
    code = body.split(chr(10), 1)[1].split(chr(10) + chr(96) * 3, 1)[0]
    with Path(name).open('x') as out:
        out.write(code + chr(10))
PY
python3 -I replay.py
```

Use the default compiler `c++` or set `CXX` to its path. Keep assertions on. The matching search takes longer than the shape screen. If a program stops early, reports a mismatched mean, or fails its count or digest checks, the replay does not establish the result. The successful final line is

```text
Excluded all 12100 pairs at signed agreement 35. Maximum at 19 leaves = 67.
```

### witness-19.txt

```text
19 67 (((6,(12,11)),((16,9),10)),(((14,(17,3)),(0,(1,2))),((15,(13,(4,18))),((5,7),8)))) (((((6,13),2),(3,(10,8))),((7,((11,18),14)),((0,9),15))),((4,(16,17)),((5,12),1)))
```

### laws.h

```cpp
// Exact expectations via the distribution of the absolute partial sum.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;
constexpr int one=1<<19, inf=1000*one; int cap=31*one;
struct Law {
    string weights;
    int sum;
    int excess[101]={}; // E(max(|Z|-t,0)) times 2^19.
    explicit Law(const string& w) : weights(w), sum(0) {
        assert(w.size()<=19);
        int mass[101]={one}, next[101];
        for(int v:w){
            assert(v>0 && sum+v<=100);
            fill(next,next+sum+v+1,0);
            for(int a=0;a<=sum;++a) if(mass[a]){
                int m=mass[a]/2;
                assert(2*m==mass[a]);
                next[a+v]+=m;
                next[abs(a-v)]+=m;
            }
            sum+=v;
            copy(next,next+sum+1,mass);
        }
        int above=0;
        excess[sum]=0;
        for(int i=sum;i>0;--i){
            above+=mass[i];
            excess[i-1]=excess[i]+above;
        }
        assert(above+mass[0]==one);
    }
    bool no_larger(const Law& other) const {
        if(sum>other.sum) return false;
        for(int t=0;t<sum;++t) if(excess[t]>other.excess[t]) return false;
        return true;
    }
};
using L=const Law*;
unordered_map<string,Law> laws;
L obtain(const string& w){
    auto it=laws.find(w);
    if(it!=laws.end()) return &it->second;
    assert(laws.size()<1150000);
    return &laws.emplace(w, Law(w)).first->second;
}
L zero=obtain("");
L append(L a,L b,int v){
    string w=a->weights+b->weights;
    if(v) w.push_back((char)v);
    sort(w.begin(),w.end());
    return obtain(w);
}
using Set=vector<L>;
void add(Set& s,L v){
    for(L u:s) if(u==v || u->no_larger(*v)) return;
    s.erase(remove_if(s.begin(),s.end(),[v](L u){return v->no_larger(*u);}),s.end());
    s.push_back(v);
}
int smallest(const Set& s){
    int v=inf;
    for(L a:s) v=min(v,a->excess[0]);
    assert(v<inf);
    return v;
}
void controls(){
    for(auto w:{string{1},string{2,3,3},string{2,2,5,7,8},string{1,1,2,4,4,4,6,8,11}}){
        L a=obtain(w);
        for(int t=0;t<=a->sum;++t){
            int total=0;
            for(int m=0;m<(1<<(int)w.size());++m){
                int z=t;
                for(int i=0;i<(int)w.size();++i) z+=(m>>i&1)?w[i]:-w[i];
                total+=abs(z);
            }
            assert(total*(one>>w.size())==a->excess[t]+t*one);
        }
    }
    L a=obtain(string{2,2}), b=obtain(string{3});
    assert(a->excess[0]<b->excess[0] && !a->no_larger(*b) && !b->no_larger(*a));
    Set test;
    add(test,a); add(test,b); assert(test.size()==2);
    add(test,zero); assert(test.size()==1 && test.front()==zero);
}
```

### screen35.cpp

```cpp
#include "laws.h"
#include <chrono>
#include <cstdint>
#include <limits>
#include <unistd.h>
#include <sys/resource.h>
using U=uint64_t;
// Batch the leaf types as (red cherry, blue cherry, mixed, red single, blue single).
using Colors=array<int,5>;
map<Colors,Set> catalog;
int red(Colors k){return 2*k[0]+k[2]+k[3];}
int blue(Colors k){return 2*k[1]+k[2]+k[4];}
const Set& alltrees(Colors k){
    auto result=catalog.try_emplace(k);
    Set& curves=result.first->second;
    if(!result.second) return curves;
    int atoms=0;
    for(auto n:k) atoms+=n;
    assert(atoms>0);
    if(atoms==1 || red(k)==0 || blue(k)==0){
        curves.push_back(zero);
        return curves;
    }
    // Walk proper subvectors as a mixed-radix counter. Keep one orientation.
    Colors u={},v={};
    for(;;){
        int i=4;
        while(i>=0 && u[i]==k[i]){u[i]=0; --i;}
        if(i<0) break;
        ++u[i];
        for(int j=0;j<5;++j) v[j]=k[j]-u[j];
        if(v<u) break;
        int d=abs(red(u)*blue(v)-red(v)*blue(u));
        for(L a:alltrees(u)) for(L b:alltrees(v)) add(curves,append(a,b,d));
    }
    assert(!curves.empty());
    return curves;
}
struct Entry { int a,b,k,charge; };
vector<Entry> option[21][21];
struct Tree {int left=0,right=0,n=1,c=0,fee[11]={};};
vector<Tree> trees(1);
vector<int> level[21];
void combine(int x,int y){
    const Tree &a=trees[x], &b=trees[y];
    Tree t;
    t.left=x; t.right=y;
    t.n=a.n+b.n; t.c=(t.n==2)?1:a.c+b.c;
    fill(t.fee,t.fee+11,inf);
    for(const Entry& e:option[a.n][b.n]){
        int v=e.charge+a.fee[e.a]+b.fee[e.b];
        t.fee[e.k]=min(t.fee[e.k],v);
    }
    for(int i=0;2*i<=t.n;++i) assert(t.fee[i]<inf);
    level[t.n].push_back((int)trees.size());
    trees.push_back(t);
}
void build(){
    for(int a=1;a<=10;++a) for(int b=a;a+b<=19;++b){
        for(int i=0;i<=a/2;++i) for(int j=0;j<=b/2;++j)
        for(int z=0;2*i+z<=a && 2*j+z<=b;++z){
            int v=z*one+smallest(alltrees({i,j,z,a-2*i-z,b-2*j-z}));
            option[a][b].push_back({i,j,i+j+z,v});
        }
    }
    trees.reserve(600000);
    level[1].push_back(0);
    for(int s=2;s<=19;++s) for(int a=1;2*a<=s;++a)
        for(int i:level[a]) for(int j:level[s-a]) if(i<=j) combine(i,j);
}
using Conditional=map<int,Set>;
unordered_map<int,Conditional> fixedtrees;
const Conditional& fixed(int id,int r){
    auto found=fixedtrees.try_emplace(21*id+r);
    auto& options=found.first->second;
    if(!found.second) return options;
    const auto& t=trees[id];
    if(t.n<=2){
        int code=t.n==1 ? 0 : (r==2 ? 11 : (r==0 ? 1 : 0));
        options[code].push_back(zero);
        return options;
    }
    int p=trees[t.left].n, q=t.n-p;
    for(int a=0;a<=p;++a) if(r>=a && r<=a+q){
        int b=r-a;
        int d=abs(a*(q-b)-b*(p-a));
        for(const auto& [x,I]:fixed(t.left,a)) for(const auto& [y,J]:fixed(t.right,b)){
            Set& dest=options[x+y];
            for(L c:I) for(L e:J) add(dest,append(c,e,d));
        }
    }
    return options;
}
string shape(int i){
    if(!i) return "x";
    return "("+shape(trees[i].left)+shape(trees[i].right)+")";
}
long usemb(){rusage u;getrusage(RUSAGE_SELF,&u);return u.ru_maxrss/1000000;}

// Compute E|X+Y+d| directly. The second difference of a hinge curve is
// the absolute-magnitude histogram. The sign of each nonzero magnitude
// is equiprobable, so the two shifts use the same symmetric law.
int at_shift(L a,int shift) {
    return shift*one+(shift<a->sum?a->excess[shift]:0);
}
int root_mean(L a,L b,int shift){
    if(shift>=a->sum+b->sum)return shift*one;
    if(a->sum>b->sum)swap(a,b);
    if(a->sum==0)return at_shift(b,shift);
    int previous=one;
    U total=0;
    for(int h=0;h<=a->sum;++h){
        int above=h==a->sum?0:a->excess[h]-a->excess[h+1];
        int count=previous-above;
        if(count)total+=U(count)*(at_shift(b,shift+h)+at_shift(b,abs(shift-h)));
        previous=above;
    }
    assert(total%(2*one)==0);
    return (int)(total/(2*one));
}

constexpr int root_full=19, marks=11, root_codes=marks*marks;
using Fees=array<int,root_codes>;
Fees low_fee[10][10];
int min_fee[10][10];
struct Price { int code, cost; };
struct PriceRange { uint32_t offset=UINT32_MAX; uint32_t length=0; };
vector<Price> root_costs;
vector<array<PriceRange,10>> root_ranges;
int first_full;
U root_tables=0, root_merges=0;

PriceRange build_root(int x,int k) {
    auto &slot=root_ranges[x-first_full][k];
    if(slot.offset!=UINT32_MAX)return slot;
    ++root_tables;
    const auto& t=trees[x];
    const int p=trees[t.left].n;
    auto& lower=low_fee[k][t.c];
    Fees best;
    best.fill(inf);
    for(int r=max(0,p+k-root_full);r<=min(p,k);++r){
        int d=abs(root_full*r-p*k);
        if(d*one+min_fee[k][t.c]>cap)continue;
        for(const auto& [a,as]:fixed(t.left,r))
        for(const auto& [b,bs]:fixed(t.right,k-r)){
            int code=a+b;
            int cut=(t.c-code/marks-code%marks)*one;
            int limit=min(best[code]-1,cap-lower[code]);
            if(d*one+cut>limit)continue;
            for(L la:as) for(L lb:bs){
                if(max(la->excess[0],lb->excess[0])+cut>limit)continue;
                ++root_merges;
                int value=cut+root_mean(la,lb,d);
                if(value<=limit){
                    best[code]=value;
                    limit=value-1;
                }
            }
        }
    }
    assert(root_costs.size()<UINT32_MAX-root_codes);
    slot.offset=(uint32_t)root_costs.size();
    for(int code=0;code<root_codes;++code){
        if(best[code]<inf)root_costs.push_back({code,best[code]});
    }
    slot.length=(uint32_t)root_costs.size()-slot.offset;
    return slot;
}
bool fits_root(PriceRange range,int y){
    const auto &a=trees[trees[y].left],&b=trees[trees[y].right];
    for(uint32_t u=range.offset;u<range.offset+range.length;++u){
        const auto [c,v]=root_costs[u];
        if(v+a.fee[c/marks]+b.fee[c%marks]<=cap)return true;
    }
    return false;
}
// Name marked projections by the IDs of the children with no orientation.
#include <cstdint>
#include <cstring>
#include <tuple>
struct Node{int a,b,n,m;};
vector<Node> P={{0,0,0,0},{0,0,1,0},{1,1,2,1}};
unordered_map<U,int> parents;
int combine_p(int a,int b){
    if(!a || !b)return a+b;
    if(b<a)swap(a,b);
    auto h=parents.try_emplace((U(a)<<32)+b,(int)P.size());
    if(h.second)P.push_back({a,b,P[a].n+P[b].n,P[a].m+P[b].m});
    return h.first->second;
}
vector<int> set_id;
void init_proj(){
    for(const Tree&t:trees)set_id.push_back(t.n<=2?t.n:combine_p(set_id[t.left],set_id[t.right]));
}
struct Split {int i,j; L law;};
using Opts=vector<Split>;
unordered_map<U,Opts> pieces;
size_t structure_size=0;
const Opts& splits(int t,int k){
    Node v=P[t];
    assert(k>=0 && k<=v.n);
    auto h=pieces.try_emplace(U(t)*20+k);
    auto &out=h.first->second;
    if(!h.second)return out;
    if(t<=2 || k==0 || k==v.n) {
        out.push_back({k==v.n?t:k,k==0?t:v.n-k,zero});
        return out;
    }
    int p=P[v.a].n;
    for(int r=max(0,p+k-v.n);r<=min(p,k);++r){
        if(v.a==v.b && r>k-r)continue;
        int z=abs(r*v.n-p*k);
        const auto& A=splits(v.a,r);
        const auto& B=splits(v.b,k-r);
        for(size_t i=0;i<A.size();++i) for(size_t j=(&A==&B?i:0);j<B.size();++j){
            auto x=A[i],y=B[j];
            out.push_back({combine_p(x.i,y.i),combine_p(x.j,y.j),append(x.law,y.law,z)});
        }
    }
    structure_size+=out.size();
    return out;
}
struct Part {int c,x,y;};
struct Block {int i,j; vector<Part> parts;};
using Blocks=vector<Block>;
unordered_map<U,Blocks> groups;
long long part_counts[21]={},part_calls[21]={},entry_counts[21]={};
size_t group_parts=0;
Blocks make_blocks(int t,int k){
    const Node v=P[t]; const int p=P[v.a].n;
    map<int,vector<Part>> all;
    ++part_calls[v.n];
    for(int r=max(0,p+k-v.n);r<=min(p,k);++r){
        if(v.a==v.b && r>k-r)continue;
        int z=abs(r*v.n-p*k);
        bool at_root=v.n==root_full;
        if(at_root && z*one+min_fee[k][v.m]>cap)continue;
        const auto& A=splits(v.a,r);
        const auto& B=splits(v.b,k-r);
        for(size_t i=0;i<A.size();++i) for(size_t j=(&A==&B?i:0);j<B.size();++j){
            auto x=A[i],y=B[j]; ++part_counts[v.n];
            int lm=P[x.i].m+P[y.i].m,rm=P[x.j].m+P[y.j].m;
            int ch=(v.m-lm-rm)*one;
            int code=lm*marks+rm;
            int fee=at_root?low_fee[k][v.m][code]:0;
            if(at_root && (z*one+ch+fee>cap))continue;
            int mean;
            if(at_root)mean=root_mean(x.law,y.law,z);
            else mean=z>=x.law->sum+y.law->sum?z*one:append(x.law,y.law,z)->excess[0];
            int price=mean+ch;
            if(at_root && price+fee>cap)continue;
            all[code].push_back({price,combine_p(x.i,y.i),combine_p(x.j,y.j)});
        }
    }
    Blocks output;
    for(auto& [n,parts]:all){
        sort(parts.begin(),parts.end(),[](Part a,Part b){return tie(a.c,a.x,a.y)<tie(b.c,b.x,b.y);});
        parts.erase(unique(parts.begin(),parts.end(),[](Part a,Part b){return tie(a.c,a.x,a.y)==tie(b.c,b.x,b.y);}),parts.end());
        output.push_back({n/11,n%11,std::move(parts)});
    }
    return output;
}
const Blocks& blocks(int t,int k){
    U key=U(t)*20+k;
    auto it=groups.find(key);
    if(it!=groups.end())return it->second;
    auto result=groups.emplace(key,make_blocks(t,k)).first;
    for(const Block& block:result->second)group_parts+=block.parts.capacity();
    return result->second;
}
// For each lower state cache its exact least expected score.
unordered_map<U,int> answer;
int score(int x,int y);
int calculate(int y,const Blocks& prices,int cutoff,bool any){
    auto a=trees[y].left,b=trees[y].right;
    const auto& A=trees[a]; const auto& B=trees[b];
    int best=cutoff+1;
    for(auto& block:prices){
        int firsta=A.fee[block.i],firstb=B.fee[block.j],sum=firsta+firstb;
        for(auto [cost,i,j]:block.parts){
            if(cost+sum>=best)break;
            ++entry_counts[trees[y].n];
            int left=score(i,a);
            if(left+cost+firstb>=best)continue;
            int value=cost+left+score(j,b);
            if(value<best){best=value;if(any)return best;}
        }
    }
    return best;
}
int score(int x,int y){
    const Tree& t=trees[y];assert(t.n==P[x].n);
    if(t.n<=2)return (t.n-1)*one;
    U key=(U(x)<<32)+y;
    auto it=answer.find(key);
    if(it!=answer.end())return it->second;
    int b=calculate(y,blocks(x,trees[t.left].n),inf-1,false);
    assert(b>=t.fee[P[x].m] && b<inf);
    answer.emplace(key,b);
    return b;
}
struct Survivor{int x,y,forward;};
vector<int> baskets[10][10][10];
int root_left(int x){return trees[trees[x].left].n;}

void make_baskets() {
    for(auto &a:low_fee)for(auto &b:a)b.fill(inf);
    for(int y:level[root_full]){
        const auto &t=trees[y], &a=trees[t.left], &b=trees[t.right];
        const int k=a.n;
        for(int c=1;c<=9;++c){
            if(t.fee[c]>cap)continue;
            baskets[t.c][c][k].push_back(y);
            auto& row=low_fee[k][c];
            for(int i=0;2*i<=a.n;++i)for(int j=0;2*j<=b.n && i+j<=c;++j){
                int charge=a.fee[i]+b.fee[j];
                int &best=row[i*marks+j];
                best=min(best,charge);
            }
        }
    }
    for(int k=1;k<=9;++k)for(int c=1;c<=9;++c)
        min_fee[k][c]=*min_element(low_fee[k][c].begin(),low_fee[k][c].end());
}

void reclaim(){
    if(laws.size()>250000 || fixedtrees.size()>100000){
        pieces.clear();structure_size=0;
        fixedtrees.clear();catalog.clear();
        laws.clear();zero=obtain("");
    }
    if(structure_size>650000){pieces.clear();structure_size=0;}
    if(group_parts>4000000 || groups.size()>25000){groups.clear();group_parts=0;}
    if(answer.size()>3200000)answer.clear();
    if(parents.size()>2800000){
        groups.clear();group_parts=0;
        pieces.clear();structure_size=0;answer.clear();
        parents.clear();P.resize(3);set_id.clear();init_proj();
    }
    if(usemb()>1450){fprintf(stderr,"Peak RSS memory stop\n");exit(2);}
}
int main(int argc,char**argv){
    if(argc!=4 && argc!=5){
        fprintf(stderr,"Usage: %s CAP OUTPUT SECONDS [19-LEAF OUTER PREFIX]\n",argv[0]);return 2;
    }
    setvbuf(stdout,nullptr,_IOLBF,0);
    alarm(atoi(argv[3]));
    cap=atoi(argv[1])*one;
    assert(cap==31*one || cap==33*one || cap==35*one);
    controls();
    for(auto w:{string{1},string{2,3,3},string{2,2,5,7,8},string{1,1,2,4,4,4,6,8,11}})
        for(auto v:{string{},string{3},string{3,4,5},string{1,2,4,8}}){
            auto a=obtain(w),b=obtain(v);
            for(int d=0;d<=40;++d)assert(root_mean(a,b,d)==append(a,b,d)->excess[0]);
        }
    build();init_proj();make_baskets();
    assert(level[19].size()==127912);
    first_full=level[19].front();root_ranges.resize(level[19].size());
    catalog.clear();
    vector<Survivor> forward;
    U first=0,root=0,kept=0;
    size_t visited=0;
    size_t prefix=argc==5?strtoull(argv[4],nullptr,10):level[19].size();
    assert(prefix>0 && prefix<=level[19].size());
    const auto begin=chrono::steady_clock::now();
    for(int x:level[19]){
        if(visited==prefix)break;
        const int c=trees[x].c, p=root_left(x);
        for(int k=1;k<=9;++k){
            PriceRange tab;
            Blocks choices;
            bool made_choices=false;
            for(int b=c;b<=9;++b){
                if(trees[x].fee[b]>cap)continue;
                auto& targets=baskets[b][c][k];
                auto start=b==c?lower_bound(targets.begin(),targets.end(),x):targets.begin();
                first+=targets.end()-start;
                if(start==targets.end())continue;
                if(tab.offset==UINT32_MAX)tab=build_root(x,k);
                if(tab.length==0)continue;
                for(auto it=start;it!=targets.end();++it){
                    int y=*it;
                    if(!fits_root(tab,y))continue;
                    if(!fits_root(build_root(y,p),x))continue;
                    ++root;
                    if(!made_choices){choices=make_blocks(set_id[x],k);made_choices=true;}
                    int d=calculate(y,choices,cap,false);
                    if(d<=cap){
                        forward.push_back({x,y,d});
                        if(forward.size()>8000000){fprintf(stderr,"Forward memory stop\n");return 2;}
                    }
                }
            }
            reclaim();
        }
        ++visited;
        if(visited%4096==0 || visited==prefix){
            double seconds=chrono::duration<double>(chrono::steady_clock::now()-begin).count();
            printf("Forward %zu/%zu Fee %llu Root %llu D %zu tables %llu prices %zu merges %llu laws %zu projected %zu answers %zu MB %ld s %.2f\n",
                visited,prefix,(unsigned long long)first,(unsigned long long)root,forward.size(),
                (unsigned long long)root_tables,root_costs.size(),(unsigned long long)root_merges,laws.size(),P.size(),answer.size(),usemb(),seconds);
        }
    }
    fixedtrees.clear();catalog.clear();
    root_costs.clear();root_costs.shrink_to_fit();
    sort(forward.begin(),forward.end(),[](const auto& u,const auto& v){
        return make_tuple(u.y,root_left(u.x),u.x)<make_tuple(v.y,root_left(v.x),v.x);
    });
    FILE* out=fopen(argv[2],"w");
    if(!out){perror(argv[2]);return 2;}
    // IDs follow the deterministic enumeration. Text mode prints both shapes.
    bool as_ids=string(argv[2]).ends_with(".tsv");
    int source=-1,k=-1;
    Blocks choices;
    for(auto [x,y,d]:forward){
        int p=root_left(x);
        if(source!=y || k!=p){
            reclaim();
            choices=make_blocks(set_id[y],p);source=y;k=p;
        }
        int e=calculate(x,choices,cap,false);
        if(e<=cap){
            if(as_ids)fprintf(out,"%d\t%d\t%d\t%d\n",x,y,d,e);
            else fprintf(out,"%s %s %d %d\n",shape(x).c_str(),shape(y).c_str(),d,e);
            ++kept;
            if(kept%4096==0){
                if(fflush(out)!=0){perror(argv[2]);return 2;}
                if(ftell(out)>110000000){fprintf(stderr,"Output size stop\n");return 2;}
                printf("Reverse survivors %llu MB %ld\n",(unsigned long long)kept,usemb());
            }
        }
    }
    if(fclose(out)!=0){perror(argv[2]);return 2;}
    printf("Counts (%zu/%zu source trees): %llu -> %llu -> %zu -> %llu MB %ld\n",
        visited,level[19].size(),(unsigned long long)first,(unsigned long long)root,forward.size(),(unsigned long long)kept,usemb());
    for(int i=3;i<=19;++i)printf("n=%d blocks %lld parts %lld tests %lld\n",i,part_calls[i],part_counts[i],entry_counts[i]);
}
```

### check.cpp

```cpp
#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
#include <sys/resource.h>
#include <unistd.h>

namespace {
using Mask = std::uint32_t;
constexpr int max_leaves = 19;
constexpr int max_vertices = max_leaves - 1;
constexpr int scale = 1 << max_vertices;
constexpr int no_cost = -1;
std::int64_t memory_limit = 0;

void require(bool condition, const std::string& error) {
    if (!condition) throw std::runtime_error(error);
}

int integer(const std::string& text) {
    int value = 0;
    const auto result = std::from_chars(text.data(), text.data() + text.size(), value);
    require(result.ec == std::errc() && result.ptr == text.data() + text.size(),
            "invalid integer " + text);
    return value;
}

void guard_memory() {
    if (memory_limit == 0) return;
    rusage usage{};
    require(getrusage(RUSAGE_SELF, &usage) == 0, "cannot read peak resident memory");
    std::int64_t bytes = usage.ru_maxrss;
#ifndef __APPLE__
    bytes *= 1024;
#endif
    require(bytes < memory_limit, "peak resident memory limit reached");
}

Mask low_bits(int count) { return (Mask{1} << count) - 1; }

struct Shape {
    int first, second, size, odd_columns;
};

struct Shapes {
    std::vector<Shape> data{{-1, -1, 1, 0}};
    std::map<std::pair<int, int>, int> names;

    int read_node(const std::string& text, std::size_t& position) {
        const char token = text.at(position++);
        if (token == 'x') return 0;
        require(token == '(', "expected x or ( in shape");
        int a = read_node(text, position);
        int b = read_node(text, position);
        require(text.at(position++) == ')', "expected ) in shape");
        if (std::pair(data[b].size, b) < std::pair(data[a].size, a)) std::swap(a, b);
        const auto [entry, inserted] = names.try_emplace(std::pair(a, b), data.size());
        if (inserted) {
            const int size = data[a].size + data[b].size;
            const int odd = data[a].odd_columns + data[b].odd_columns
                            + ((data[a].size * data[b].size) % 2);
            require(size <= max_leaves, "shape exceeds 19 leaves");
            data.push_back({a, b, size, odd});
        }
        return entry->second;
    }

    int read(const std::string& text) {
        require(text.size() <= 3 * max_leaves - 2, "shape text is too long");
        std::size_t position = 0;
        const int shape = read_node(text, position);
        require(position == text.size(), "trailing shape text");
        return shape;
    }

    std::string render(int id, const std::array<int, max_leaves>& labels, int& next) const {
        if (id == 0) return std::to_string(labels[next++]);
        const Shape vertex = data[id];
        const auto first = render(vertex.first, labels, next);
        const auto second = render(vertex.second, labels, next);
        return "(" + first + "," + second + ")";
    }
};

struct Split {
    Mask first, second;
};

struct Column {
    std::array<std::int8_t, max_vertices> coefficient{};
    int left_cherries = 0;
};

// Slot recursion and cherry elimination build on n13/census/check/slot-cpp/census.cpp.
// The mask representatives, subset-sum mean and partial maximum are separate.
class Exclusion {
public:
    Exclusion(const Shapes& shapes, int left, int right, int cap)
        : shapes(shapes), left(left), right(right), n(shapes.data[left].size),
          all(low_bits(n)), cap(cap), canonical(shapes.data.size()),
          choices(shapes.data.size()), minima(shapes.data.size()) {
        int label = 0;
        build_rows(left, label);
        build_canonical(left);
    }

    bool run(int line) {
        const int floor = minimum(right, all);
        pending[0] = {right, all, 0};
        std::cout << "pair " << line << " n=" << n << " cap=" << cap
                  << " mean_min=" << floor << "/" << scale << std::endl;
        const bool found = floor <= cap * scale && search(1, 0, 0, floor);
        std::cout << (found ? "SURVIVOR" : "EXCLUDED") << " pair=" << line
                  << " dp_states=" << dp_states << " dp_splits=" << dp_splits
                  << " means=" << mean_cache.size() << " branches=" << branches
                  << " partial_prunes=" << partial_prunes << " complete=" << complete
                  << " sign_vectors=" << sign_vectors << std::endl;
        return found;
    }

private:
    const Shapes& shapes;
    const int left, right, n;
    const Mask all;
    const int cap;
    std::vector<Split> rows;
    Mask cherry_first = 0;
    std::vector<std::vector<Mask>> canonical;
    std::vector<std::unordered_map<Mask, std::vector<Mask>>> choices;
    std::vector<std::vector<int>> minima;
    std::unordered_map<std::string, int> mean_cache;
    std::uint64_t dp_states = 0, dp_splits = 0, branches = 0;
    std::uint64_t partial_prunes = 0, complete = 0, sign_vectors = 0;
    struct Task { int shape; Mask leaves; int start; };
    std::array<Task, max_leaves> pending{};
    std::array<Column, max_vertices> fixed{};
    std::array<std::array<int, max_vertices>, max_leaves> starting_net{};
    std::array<int, max_leaves> labels{};

    Mask build_rows(int id, int& next) {
        if (id == 0) return Mask{1} << next++;
        const Shape vertex = shapes.data[id];
        const Mask a = build_rows(vertex.first, next);
        const Mask b = build_rows(vertex.second, next);
        if (vertex.size == 2) cherry_first |= a;
        else rows.push_back({a, b});
        return a | b;
    }

    void build_canonical(int id) {
        auto& table = canonical[id];
        if (!table.empty()) return;
        if (id == 0) {
            table = {0, 1};
            return;
        }
        const Shape node = shapes.data[id];
        build_canonical(node.first);
        build_canonical(node.second);
        const int width = shapes.data[node.first].size;
        const Mask low = low_bits(width);
        table.resize(Mask{1} << node.size);
        for (Mask value = 0; value < table.size(); ++value) {
            Mask a = canonical[node.first][value & low];
            Mask b = canonical[node.second][value >> width];
            if (node.first == node.second && a > b) std::swap(a, b);
            table[value] = a | (b << width);
        }
    }

    template<class Visitor>
    void for_representative_split(int id, Mask inside, int count, Visitor&& visit) {
        // The mask is canonical. Equal child masks allow a swap in its stabilizer.
        if (count == 0 || count == std::popcount(inside)) {
            visit(count == 0 ? 0u : inside);
            return;
        }
        const Shape node = shapes.data[id];
        const int width = shapes.data[node.first].size;
        const Mask first = inside & low_bits(width);
        const Mask second = inside >> width;
        const bool symmetric = node.first == node.second && first == second;
        const int lower = std::max(0, count - std::popcount(second));
        const int upper = std::min(count, std::popcount(first));
        for (int p = lower; p <= upper; ++p) {
            const int q = count - p;
            if (symmetric && p > q) continue;
            const auto& left_options = representatives(node.first, first, p);
            const auto& right_options = representatives(node.second, second, q);
            for (Mask a : left_options) {
                for (Mask b : right_options) {
                    if (!symmetric || p < q || a <= b) visit(a | (b << width));
                }
            }
        }
    }

    const std::vector<Mask>& representatives(int id, Mask inside, int count) {
        const Mask key = (inside << 5) | static_cast<Mask>(count);
        const auto [entry, inserted] = choices[id].try_emplace(key);
        auto& answer = entry->second;
        if (inserted) {
            for_representative_split(id, inside, count, [&](Mask value) { answer.push_back(value); });
        }
        return answer;
    }

    Column coefficients(Mask a, Mask b) const {
        Column col;
        col.left_cherries = std::popcount(cherry_first & ((a & (b >> 1)) | (b & (a >> 1))));
        for (int i = 0; i < std::ssize(rows); ++i) {
            const Split row = rows[i];
            col.coefficient[i] =
                std::popcount(row.first & a) * std::popcount(row.second & b)
                - std::popcount(row.first & b) * std::popcount(row.second & a);
        }
        return col;
    }

    int scaled_mean(const Column& col) {
        std::string sizes;
        for (int i = 0; i < std::ssize(rows); ++i) {
            const int weight = std::abs(col.coefficient[i]);
            if (weight) sizes.push_back(static_cast<char>(weight));
        }
        std::sort(sizes.begin(), sizes.end());
        const auto [entry, inserted] = mean_cache.try_emplace(sizes, 0);
        if (inserted) {
            std::array<int, max_leaves * max_leaves / 4 + 1> mass{};
            mass[0] = 1;
            int sum = 0;
            for (unsigned char weight : sizes) {
                for (int i = sum; i >= 0; --i) mass[i + weight] += mass[i];
                sum += weight;
            }
            int total = 0;
            for (int i = 0; i <= sum; ++i) total += std::abs(2 * i - sum) * mass[i];
            entry->second = total * (scale >> sizes.size());
        }
        return col.left_cherries * scale + entry->second;
    }

    int minimum(int id, Mask inside) {
        const Shape node = shapes.data[id];
        if (node.size <= 2) return (node.size - 1) * scale;
        inside = canonical[left][inside];
        auto& table = minima[id];
        if (table.empty()) table.resize(all + 1, no_cost);
        int& result = table[inside];
        if (result != no_cost) return result;
        ++dp_states;
        result = std::numeric_limits<int>::max();
        const int count = shapes.data[node.first].size;
        for_representative_split(left, inside, count, [&](Mask a) {
            ++dp_splits;
            if ((dp_splits & 65535) == 0) guard_memory();
            const Mask b = inside ^ a;
            const int cost = scaled_mean(coefficients(a, b))
                             + minimum(node.first, a) + minimum(node.second, b);
            result = std::min(result, cost);
        });
        return result;
    }

    // For the already placed columns, optimize all left signs for each right
    // sign vector. A passive right cherry has already contributed one.
    int maximum(int active, int stop_above) {
        if (active == 0) return 0;
        int largest = 0;
        Mask gray = 0;
        auto net = starting_net[active];
        const Mask count = Mask{1} << (active - 1);
        for (Mask step = 0; step < count; ++step) {
            if (step != 0) {
                const int bit = std::countr_zero(step);
                gray ^= Mask{1} << bit;
                const int change = (gray & (Mask{1} << bit)) ? -2 : 2;
                for (int i = 0; i < std::ssize(rows); ++i) {
                    net[i] += change * fixed[bit + 1].coefficient[i];
                }
            }
            int score = 0;
            for (int i = 0; i < std::ssize(rows); ++i) score += std::abs(net[i]);
            ++sign_vectors;
            largest = std::max(largest, score);
            if (largest > stop_above) break;
        }
        return largest;
    }

    int unavoidable(int tasks) const {
        int lower = 0;
        for (int i = 0; i < tasks; ++i) {
            const Task task = pending[i];
            const int inside_cherries = std::popcount(cherry_first & task.leaves & (task.leaves >> 1));
            lower += std::max(inside_cherries, shapes.data[task.shape].odd_columns);
        }
        return lower;
    }

    void witness(int agreement) const {
        std::array<int, max_leaves> left_labels{};
        for (int i = 0; i < n; ++i) left_labels[i] = i;
        int a = 0, b = 0;
        const auto first = shapes.render(left, left_labels, a);
        const auto second = shapes.render(right, labels, b);
        const int crossings = (n * (n - 1) / 2 - agreement) / 2;
        std::cout << "witness agreement=" << agreement << " crossings=" << crossings << std::endl;
        std::cout << n << " " << crossings << " " << first << " " << second << std::endl;
    }

    bool search(int tasks, int active, int constants, int spare_cost) {
        if (tasks == 0) {
            ++complete;
            const int agreement = constants + maximum(active, cap - constants);
            if (agreement > cap) return false;
            witness(agreement);
            return true;
        }
        int selected = tasks - 1;
        auto width = [&](int index) {
            const Shape node = shapes.data[pending[index].shape];
            if (node.size == 1) return 0;
            return shapes.data[node.first].size * shapes.data[node.second].size;
        };
        for (int i = 0; i + 1 < tasks; ++i) {
            if (width(i) > width(selected)) selected = i;
        }
        std::swap(pending[selected], pending[tasks - 1]);
        const bool found = resolve_task(tasks, active, constants, spare_cost);
        std::swap(pending[selected], pending[tasks - 1]);
        return found;
    }

    bool resolve_task(int tasks, int active, int constants, int spare_cost) {
        const Task task = pending[tasks - 1];
        const Shape node = shapes.data[task.shape];
        const Mask inside = task.leaves;
        if (node.size <= 2) {
            labels[task.start] = std::countr_zero(inside);
            if (node.size == 2) labels[task.start + 1] = std::bit_width(inside) - 1;
            const int cost = (node.size - 1) * scale;
            used_mean += cost;
            const bool found = search(tasks - 1, active, constants + node.size - 1,
                                      spare_cost - cost);
            used_mean -= cost;
            pending[tasks - 1] = task;
            return found;
        }
        const int count = shapes.data[node.first].size;
        const int other = spare_cost - minimum(task.shape, inside);
        bool found = false;
        auto visit = [&](Mask a) {
            if (found) return;
            const Mask b = inside ^ a;
            ++branches;
            if ((branches & 65535) == 0) guard_memory();
            Column column = coefficients(a, b);
            const int cost = scaled_mean(column);
            const int remaining = other + minimum(node.first, a) + minimum(node.second, b);
            if (cost + remaining + used_mean > cap * scale) return;
            pending[tasks - 1] = {node.second, b, task.start + count};
            pending[tasks] = {node.first, a, task.start};
            int plus = 0, minus = 0;
            for (int i = 0; i < std::ssize(rows); ++i) {
                plus += std::abs(starting_net[active][i] + column.coefficient[i]);
                minus += std::abs(starting_net[active][i] - column.coefficient[i]);
            }
            for (int i = 0; i < std::ssize(rows); ++i) {
                if (minus > plus) column.coefficient[i] = -column.coefficient[i];
                starting_net[active + 1][i] = starting_net[active][i] + column.coefficient[i];
            }
            fixed[active] = column;
            const int next_constants = constants + column.left_cherries;
            const int threshold = cap - next_constants - unavoidable(tasks + 1);
            if (threshold < 0 || maximum(active + 1, threshold) > threshold) {
                ++partial_prunes;
                return;
            }
            used_mean += cost;
            found = search(tasks + 1, active + 1, next_constants, remaining);
            used_mean -= cost;
        };
        if (inside == all) {
            for_representative_split(left, all, count, visit);
        } else {
            for (Mask a = (inside - 1) & inside; a != 0 && !found; a = (a - 1) & inside) {
                if (std::popcount(a) != count) continue;
                const Mask b = inside ^ a;
                // A source cherry wholly inside this task may be exchanged.
                if (cherry_first & b & (a >> 1)) continue;
                visit(a);
            }
        }
        pending[tasks - 1] = task;
        return found;
    }

    int used_mean = 0;
};

// Labels and leaf-order bits provide a direct check of a supplied matching.
using Bits = std::array<std::uint64_t, 3>;
struct Order {
    std::vector<int> leaves;
    std::vector<Split> splits;
    Mask used = 0;
};

Mask parse_order_node(const std::string& text, std::size_t& position, int n, Order& order) {
    if (text.at(position) == '(') {
        ++position;
        const Mask a = parse_order_node(text, position, n, order);
        require(text.at(position++) == ',', "expected , in matching tree");
        const Mask b = parse_order_node(text, position, n, order);
        require(text.at(position++) == ')', "expected ) in matching tree");
        order.splits.push_back({a, b});
        return a | b;
    }
    const auto first = position;
    while (position < text.size() && text[position] >= '0' && text[position] <= '9') ++position;
    const int label = integer(text.substr(first, position - first));
    require(0 <= label && label < n, "leaf label outside matching range");
    const Mask bit = Mask{1} << label;
    require((order.used & bit) == 0, "repeated leaf label " + std::to_string(label));
    order.used |= bit;
    order.leaves.push_back(label);
    return bit;
}

Order parse_order(const std::string& text, int n) {
    Order order;
    std::size_t position = 0;
    const Mask labels = parse_order_node(text, position, n, order);
    require(position == text.size() && labels == low_bits(n), "wrong matching tree labels");
    return order;
}

using Index = std::array<int, max_leaves>;

Index ranks(const Order& tree) {
    Index rank{};
    for (int index = 0; index < std::ssize(tree.leaves); ++index) rank[tree.leaves[index]] = index;
    return rank;
}

void set_bit(Bits& bits, int index) { bits[index / 64] |= std::uint64_t{1} << (index % 64); }

std::vector<Bits> flip_masks(const Order& tree, int n) {
    std::vector<Bits> masks;
    for (const Split split : tree.splits) {
        Bits bits{};
        int index = 0;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j, ++index) {
                const Mask first = Mask{1} << i;
                const Mask second = Mask{1} << j;
                if (((first & split.first) && (second & split.second))
                    || ((first & split.second) && (second & split.first))) set_bit(bits, index);
            }
        }
        masks.push_back(bits);
    }
    return masks;
}

int bit_count(const Bits& bits) {
    return std::popcount(bits[0]) + std::popcount(bits[1]) + std::popcount(bits[2]);
}

int crossing_minimum(const Order& left, const Order& right, int n) {
    if (n < 2) return 0;
    const auto l = ranks(left), r = ranks(right);
    Bits crossed{};
    int index = 0;
    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j, ++index) {
            if ((l[i] < l[j]) != (r[i] < r[j])) set_bit(crossed, index);
        }
    }
    const auto lmask = flip_masks(left, n), rmask = flip_masks(right, n);
    std::vector<int> size;
    for (const auto& bits : rmask) size.push_back(bit_count(bits));
    int best = n * (n - 1) / 2;
    // Fix the last left split, since global order reversal on both sides is an equivalence.
    const Mask layouts = Mask{1} << (n - 2);
    for (Mask step = 0; step < layouts; ++step) {
        if (step) {
            const Bits& change = lmask[std::countr_zero(step)];
            for (int word = 0; word < 3; ++word) crossed[word] ^= change[word];
        }
        int cost = 0;
        for (int j = 0; j < std::ssize(rmask); ++j) {
            Bits both{};
            for (int word = 0; word < 3; ++word) both[word] = crossed[word] & rmask[j][word];
            const int crossed_here = bit_count(both);
            cost += std::min(crossed_here, size[j] - crossed_here);
        }
        best = std::min(best, cost);
    }
    return best;
}

int check_witness(const std::string& filename) {
    std::ifstream input(filename);
    require(static_cast<bool>(input), "cannot read matching file");
    int n, expected;
    std::string l, r, extra;
    require((input >> n >> expected >> l >> r) && !(input >> extra), "bad matching file");
    require(1 <= n && n <= max_leaves, "matching file has an invalid leaf count");
    const Order left = parse_order(l, n), right = parse_order(r, n);
    const int value = crossing_minimum(left, right, n);
    std::cout << "matching n=" << n << " crossings=" << value
              << " agreement=" << n * (n - 1) / 2 - 2 * value << std::endl;
    require(value == expected, "matching has a different crossing minimum");
    return 0;
}

int check_pairs(const std::string& filename, int cap, int begin, int end) {
    require(-1 <= cap && cap <= max_leaves * (max_leaves - 1) / 2, "invalid cap");
    require(1 <= begin && begin <= end, "invalid row range");
    std::ifstream input(filename);
    require(static_cast<bool>(input), "cannot read pair file");
    int rows = 0, survivors = 0;
    std::string line;
    for (int line_number = 1; std::getline(input, line); ++line_number) {
        if (line_number < begin) continue;
        if (line_number > end) break;
        const auto start = std::chrono::steady_clock::now();
        std::istringstream fields(line);
        std::string l, r, ignored, also_ignored, extra;
        require((fields >> l >> r >> ignored >> also_ignored) && !(fields >> extra),
                "invalid pair row " + std::to_string(line_number));
        integer(ignored);
        integer(also_ignored);
        Shapes shapes;
        const int left = shapes.read(l), right = shapes.read(r);
        require(shapes.data[left].size == shapes.data[right].size,
                "unequal leaf counts on row " + std::to_string(line_number));
        Exclusion check(shapes, left, right, cap);
        ++rows;
        const bool survived = check.run(line_number);
        guard_memory();
        const auto seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - start);
        std::cout << "elapsed pair=" << line_number << " seconds=" << seconds.count() << std::endl;
        if (survived) {
            ++survivors;
            break;
        }
    }
    require(rows != 0, "no selected pairs");
    std::cout << "checked_pairs=" << rows << " survivors=" << survivors << std::endl;
    return survivors == 0 ? 0 : 2;
}
}  // namespace

int main(int argc, char** argv) {
    try {
        if (const char* limit = std::getenv("CHECK_MEMORY_MB")) {
            memory_limit = 1000000ll * integer(limit);
            require(memory_limit > 0, "invalid CHECK_MEMORY_MB");
        }
        if (const char* limit = std::getenv("CHECK_SECONDS")) {
            const int seconds = integer(limit);
            require(seconds > 0, "invalid CHECK_SECONDS");
            alarm(static_cast<unsigned>(seconds));
        }
        if (argc == 3 && std::string(argv[1]) == "--witness") return check_witness(argv[2]);
        require(argc >= 3 && argc <= 5,
                "usage: check PAIRS CAP [FIRST [LAST]] or check --witness MATCHING");
        const int begin = argc > 3 ? integer(argv[3]) : 1;
        const int end = argc > 4 ? integer(argv[4]) : std::numeric_limits<int>::max();
        return check_pairs(argv[1], integer(argv[2]), begin, end);
    } catch (const std::exception& error) {
        std::cerr << error.what() << std::endl;
        return 1;
    }
}
```

### replay.py

```python
"""Reproduce the separate exhaustive 19-leaf calculation on a POSIX host."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

HERE = Path(__file__).resolve().parent
DIGEST = '1093074f0213bd5b003d5a7facf929e16ecb760aebd59338076a337690f74202'
COUNT = 12100


def require(ok, why):
    if not ok:
        raise RuntimeError(why)


def orient(source, dest):
    data = source.read_bytes()
    require(sha256(data).hexdigest() == DIGEST, 'different screen output')
    seen = set()
    values = []
    with dest.open('w', encoding='ascii') as output:
        for row in data.decode('ascii').splitlines():
            a, b, p, q = row.split()
            d, e = int(p), int(q)
            key = tuple(sorted((a, b)))
            require(key not in seen and a.count('x') == b.count('x') == 19, 'shape pair')
            seen.add(key)
            require(0 <= min(d,e) <= max(d,e) <= 35*2**19, 'mean')
            if d < e:
                a, b, d, e = b, a, e, d
            print(a, b, d, e, file=output)
            values.append(d)
    require(len(seen) == COUNT, 'pair count')
    return values


def audit(lines, values):
    require(len(lines) == 3*COUNT+1, 'incomplete check')
    for i, d in enumerate(values, 1):
        report, status, duration = lines[3*i-3:3*i]
        require(d%2 == 0 and report == f'pair {i} n=19 cap=35 mean_min={d//2}/262144', 'mean mismatch')
        require(status.startswith(f'EXCLUDED pair={i} '), 'an unexcluded pair')
        require(duration.startswith(f'elapsed pair={i} seconds='), 'row mismatch')
    require(lines[-1] == f'checked_pairs={COUNT} survivors=0', 'final check failed')


def main():
    with TemporaryDirectory() as folder:
        work = Path(folder)
        compiler = os.environ.get('CXX', 'c++')
        for name in ('screen35', 'check'):
            run([compiler, '-std=c++20', '-O3', HERE/(name+'.cpp'), '-o', work/name], check=True)
        witness = run([work/'check','--witness',HERE/'witness-19.txt'], text=True, capture_output=True, check=True)
        print(witness.stdout, end='', flush=True)
        require(witness.stdout.startswith('matching n=19 crossings=67 '), 'lower example')
        run([work/'screen35','35',work/'pairs.txt','0'], check=True)
        values = orient(work/'pairs.txt', work/'ordered.txt')
        print(f'Checking {COUNT} pairs. This is the longest step.', flush=True)
        result = run([work/'check',work/'ordered.txt','35'], text=True, stdout=-1, check=True)
        audit(result.stdout.splitlines(), values)
        print(f'Excluded all {COUNT} pairs at signed agreement 35. Maximum at 19 leaves = 67.')


if __name__ == '__main__':
    main()
```
