#include <bits/stdc++.h>
#define ll long long
#define all(a) a.begin(), a.end()
#define pb push_back
#define vi vector<long long>
#define vip vector<pair<long long, long long>>
#define fi first
#define se second
#define civ(n, a) for (int i=0; i<n; i++)cin>>a[i]
#define cip(n, a) for (int i=0; i<n; i++)cin>>a[i].first >> a[i].second
#define coup(n, a) for (int i=0; i<n; i++)cout << a[i].first << " " << a[i].second << endl
using namespace std;
const ll mod=1000000;
ll binpow(ll a, ll n)
{
    ll ans=1;
    a%=mod;
    while (n>0){
        if (n%2!=0){
            ans=(ans*a)%mod;
        }
        a=(a*a)%mod;
        n/=2;
    }
    return ans;
}
ll a[mod], t[mod*4], n;
void build (ll v, ll tl, ll tr){
    if (tl==tr){
        t[v]=a[tl];
        return;
    }
    ll tm=(tl+tr)/2;
    build(v*2, tl, tm);
    build(v*2+1, tm+1, tr);
    t[v]=t[v*2]+t[v*2+1];
}
ll sum(ll v, ll tl, ll tr, ll l, ll r){
    if (l>r){
        return 0;
    }
    if (l==tl && r==tr){
        return t[v];
    }
    ll tm=(tl+tr)/2;
    return sum(v*2, tl, tm, l, min(r, tm))+sum(v*2+1, tm+1, tr, max(tm+1, l), r);
}
void update(ll v, ll tl, ll tr, ll ind, ll nw){
    if (tl==tr){
        a[ind]=nw;
        t[v]=nw;
        return;
    }
    ll tm=(tl+tr)/2;
    if (ind<=tm){
        update(v*2, tl, tm, ind, nw);
    }
    else{
        update(v*2+1, tm+1, tl, ind, nw);
    }
    t[v]=t[v*2]+t[v*2+1];
}
vi adj[mod];
int main()
{
  ll col=0, pol=0, sm=0, cnt=0, pum=0, mx=0, mn=1e18, j=0;
  ios_base::sync_with_stdio(false);
  cin.tie(NULL);
  int t;
  cin >> t;
  while (t--){
    int n;
    cin >> n;
    vi a(n);
    civ(n, a);
    vi foo(n);
    map<ll, ll> mp;
    multiset<ll> st;
    for (int i=0; i<n; i++){
        mp[a[i]]++;
        st.insert(a[i]);
    }
    for (int i=2; i<n; i++){
        if (mp[i]>=1){
            foo[i]++;
            mp[i]--;
        }
        else{
            auto it=st.lower_bound(i*2+1);
            if (it!=st.end() && mp[*it]>=1){
                foo[i]++;
                mp[*it]--;
                st.erase(it);
            }
        }
    }
    if (foo[0]==0){
        if (mp[0]==0){
            foo[0]++;
            mp[0]--;
        }
        else{
            for (auto &it:mp){
                if ((it.fi!=1 && it.se>=1) || (it.fi==1 && it.se>=2)){
                    foo[0]++;
                    it.se--;
                    break;
                }
            }
        }
    }
    if (foo[1]==0){
        if (mp[1]==0){
            foo[1]++;
            mp[1]--;
        }
        else{
            for (auto &it:mp){
                if (it.se>=1){
                    foo[1]++;
                    it.se--;
                    break;
                }
            }
        }
    }
    j=n;
    for (int i=0; i<n; i++){
        if (foo[i]==0){
            j=i;
            break;
        }
    }
    if (foo[0]==0){
        cout << j-1 << endl;
    }
    else{
        cout << j << endl;
    }
  }
}
