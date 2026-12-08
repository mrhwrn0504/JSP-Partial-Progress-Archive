#include <bits/stdc++.h>
using namespace std;
struct Item { string top; array<array<int,4>,4> H; };
long long node_cap=20000000;
long long floor_div(long long a,long long b){ long long q=a/b,r=a%b; if(r<0)--q; return q; }
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: k6_cycle_search input.txt node_cap\n";return 2;}
 node_cap=stoll(argv[2]); ifstream in(argv[1]); if(!in){cerr<<"input open failed\n";return 2;}
 string top; int nitems=0;
 while(in>>top){ Item it;it.top=top;for(int i=0;i<4;i++)for(int j=0;j<4;j++)in>>it.H[i][j];
  array<int,4>d; long long size=1;for(int i=0;i<4;i++){d[i]=it.H[i][i];size*=d[i];} if(size!=729){cerr<<"bad index "<<top<<" "<<size<<"\n";return 2;}
  const int N=6*729; vector<array<int,3>> adj(N);
  const int off[3]={0,1,2}; const int chord[9]={-1,-1,-1,-1,0,1,-1,2,3};
  for(int qid=0;qid<6;qid++){
   int k=qid/2; int e=(qid%2==0)?1:-1;
   for(int rid=0;rid<729;rid++){
    int z=rid; long long v[4];for(int i=0;i<4;i++){v[i]=z%d[i];z/=d[i];}
    int sid=qid*729+rid;
    for(int j=0;j<3;j++){
     int edge=3*((e==1)?k:((k-off[j]+3)%3))+j;
     long long w[4]={v[0],v[1],v[2],v[3]};
     if(chord[edge]>=0)w[chord[edge]]+=e;
     for(int i=3;i>=0;i--){long long q=floor_div(w[i],it.H[i][i]);if(q)for(int r=0;r<=i;r++)w[r]-=q*it.H[r][i];}
     long long rid2=w[0]+(long long)d[0]*(w[1]+(long long)d[1]*(w[2]+(long long)d[2]*w[3]));
     int k2=(k+e*off[j]+30)%3; int e2=-e; int qid2=k2*2+(e2==1?0:1);
     adj[sid][j]=qid2*729+(int)rid2;
    }
   }
  }
  int root=0;vector<unsigned char>vis(N,0);string path;long long nodes=0;string found="";bool timeout=false;vector<pair<int,long long>> perlen;int foundlen=0;
  for(int L: {4,8,16,32,64}){
   long long nodesL=0;
   fill(vis.begin(),vis.end(),0);vis[root]=1;path.clear();
   function<bool(int,int,int,int)> dfs=[&](int state,int prev,int first,int depth)->bool{
    ++nodes;++nodesL;if(nodes>node_cap){timeout=true;return false;}
    for(int j=0;j<3;j++){
     if(j==prev)continue;
     int ns=adj[state][j];
     if(depth+1==L){
      if(ns==root && j!=first){path.push_back("abc"[j]);return true;}
     } else if(!vis[ns]){
      vis[ns]=1;path.push_back("abc"[j]);
      if(dfs(ns,j,(depth==0?j:first),depth+1))return true;
      path.pop_back();vis[ns]=0;
      if(timeout)return false;
     }
    }
    return false;
   };
   if(dfs(root,-1,-1,0)){found=path;foundlen=L;perlen.push_back({L,nodesL});break;}
   perlen.push_back({L,nodesL});
   if(timeout)break;
  }
  string detail;for(auto [L,c]:perlen){if(!detail.empty())detail+=",";detail+=to_string(L)+":"+to_string(c);}
  cout<<top<<"\t"<<(found.empty()?(timeout?"timeout":"not-found-through-64"):"found")<<"\t"<<nodes<<"\t"<<found<<"\t"<<foundlen<<"\t"<<detail<<"\n"<<flush;
  nitems++;
 }
 cerr<<"processed="<<nitems<<"\n";
}
