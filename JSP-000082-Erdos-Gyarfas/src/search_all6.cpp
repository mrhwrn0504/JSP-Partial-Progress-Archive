#include <bits/stdc++.h>
using namespace std;
struct Key { int rem,k,e,first,last; array<int,4> c; bool operator==(Key const&o)const{return rem==o.rem&&k==o.k&&e==o.e&&first==o.first&&last==o.last&&c==o.c;} };
struct Hash { size_t operator()(Key const&x)const { uint64_t h=1469598103934665603ULL; auto mix=[&](uint64_t z){h^=z;h*=1099511628211ULL;}; mix(x.rem);mix(x.k);mix(x.e+1);mix(x.first+1);mix(x.last+1);for(int i=0;i<4;i++)mix((uint64_t)(x.c[i]+64));return h;} };
unordered_map<Key,long long,Hash> memo;
long long cnt(int rem,int k,int e,int first,int last,array<int,4> c){
 if(rem==0) return (k==0&&e==1&&first!=last&&c==array<int,4>{0,0,0,0})?1:0;
 Key key{rem,k,e,first,last,c}; auto it=memo.find(key); if(it!=memo.end())return it->second;
 long long ans=0;
 for(int j=0;j<3;j++) if(j!=last){int edge=3*((e==1)?k:((k-j+3)%3))+j;auto d=c;if(edge==4)d[0]+=e;else if(edge==5)d[1]+=e;else if(edge==7)d[2]+=e;else if(edge==8)d[3]+=e;ans+=cnt(rem-1,(k+e*j+30)%3,-e,first==-1?j:first,j,d);}
 return memo.emplace(key,ans).first->second;
}
struct Top {string name; vector<array<int,4>> rows;};
vector<Top> tops={
{"L21",{{1,0,1,0},{0,1,0,1}}},
{"L22",{{1,0,2,1},{0,1,2,0}}},
{"L31",{{1,0,0,0},{0,1,0,2},{0,0,1,2}}},
{"L32",{{1,0,0,1},{0,1,0,0},{0,0,1,0}}},
{"L33",{{1,0,0,2},{0,1,0,1},{0,0,1,1}}},
{"L34",{{1,0,2,0},{0,1,2,0},{0,0,0,1}}}
};
array<int,4> rem(array<int,4> c, Top const&t){for(auto row:t.rows){int p=0;while(p<4&&row[p]%3==0)p++;int a=c[p]%3;if(a<0)a+=3;for(int i=0;i<4;i++){c[i]=(c[i]-a*row[i])%3;if(c[i]<0)c[i]+=3;}}return c;}
bool simple_on(string const&w,Top const&t){
 set<tuple<int,int,int,int,int,int>> seen;int k=0,e=1;array<int,4> c{0,0,0,0};
 auto key=[&](){auto z=rem(c,t);return tuple<int,int,int,int,int,int>{k,e,z[0],z[1],z[2]*3+z[3],0};};
 seen.insert(key());
 for(int i=0;i<(int)w.size();i++){int j=w[i]-'a';int edge=3*((e==1)?k:((k-j+3)%3))+j;if(edge==4)c[0]+=e;else if(edge==5)c[1]+=e;else if(edge==7)c[2]+=e;else if(edge==8)c[3]+=e;k=(k+e*j+30)%3;e=-e;auto z=key();if(i+1<(int)w.size()){if(seen.count(z))return false;seen.insert(z);}else if(z!=tuple<int,int,int,int,int,int>{0,1,0,0,0,0})return false;}
 return true;
}
array<long long,6> counts{};array<string,6> firstw{};long long total=0;long long tested=0;
void walk(int remn,int k,int e,int first,int last,array<int,4> c,string &w){
 if(remn==0){if(k||e!=1||first==last||c!=array<int,4>{0,0,0,0})return;total++;for(int z=0;z<6;z++)if(simple_on(w,tops[z])){counts[z]++;if(firstw[z].empty())firstw[z]=w;}return;}
 for(int j=0;j<3;j++)if(j!=last){int edge=3*((e==1)?k:((k-j+3)%3))+j;auto d=c;if(edge==4)d[0]+=e;else if(edge==5)d[1]+=e;else if(edge==7)d[2]+=e;else if(edge==8)d[3]+=e;int f=first==-1?j:first,k2=(k+e*j+30)%3,e2=-e;if(!cnt(remn-1,k2,e2,f,j,d))continue;w.push_back('a'+j);walk(remn-1,k2,e2,f,j,d,w);w.pop_back();}
}
int main(){string w;array<int,4> c{0,0,0,0};long long n=cnt(32,0,1,-1,-1,c);cerr<<"memo_states="<<memo.size()<<" dp_total="<<n<<"\n";walk(32,0,1,-1,-1,c,w);cout<<"enumerated_total="<<total<<"\n";for(int i=0;i<6;i++)cout<<tops[i].name<<" count="<<counts[i]<<" witness="<<(firstw[i].empty()?"NONE":firstw[i])<<"\n";}
