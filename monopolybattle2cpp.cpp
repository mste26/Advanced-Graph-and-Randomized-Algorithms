#include <iostream>
#include <vector>
#include <algorithm>
#include <tuple>
#include <stack>
#include <limits.h>

using namespace std;

class UnionFind {
public:
    UnionFind(int n) {
        parent.resize(n);
        rank.resize(n, 0);
        for (int i = 0; i < n; ++i) {
            parent[i] = i;
        }
    }

    int find(int x) {
        if (parent[x] != x) {
            parent[x] = find(parent[x]);
        }
        return parent[x];
    }

    bool unionSets(int x, int y) {
        int rootX = find(x);
        int rootY = find(y);
        
        if (rootX != rootY) {
            if (rank[rootX] > rank[rootY]) {
                parent[rootY] = rootX;
            } else if (rank[rootX] < rank[rootY]) {
                parent[rootX] = rootY;
            } else {
                parent[rootY] = rootX;
                rank[rootX]++;
            }
            return true;
        }
        return false;
    }

private:
    vector<int> parent;
    vector<int> rank;
};

vector<tuple<int, int, int>> kruskals(const vector<vector<pair<int, int>>>& A, int N) {
    vector<tuple<int, int, int>> edges;
    
    for (int u = 0; u < N; ++u) {
        for (const auto& [v, weight] : A[u]) {
            edges.emplace_back(weight, u, v);
        }
    }

    sort(edges.begin(), edges.end());

    UnionFind uf(N);
    vector<tuple<int, int, int>> mst;

    for (const auto& [weight, u, v] : edges) {
        if (uf.unionSets(u, v)) {
            mst.emplace_back(u, v, weight);
        }
    }

    return mst;
}

int trav(int start, int end, const vector<tuple<int, int, int>>& mst) {
    stack<pair<int, int>> s;
    vector<bool> vis(mst.size(), false);
    s.push({start, 0});

    while (!s.empty()) {
        auto [curr, maxw] = s.top();
        s.pop();

        if (curr == end) {
            return maxw + 1;
        }

        for (size_t i = 0; i < mst.size(); ++i) {
            if (!vis[i]) {
                auto [u, v, w] = mst[i];
                if (u == curr) {
                    vis[i] = true;
                    s.push({v, max(maxw, w)});
                } else if (v == curr) {
                    vis[i] = true;
                    s.push({u, max(maxw, w)});
                }
            }
        }
    }
    
    return -1;
}

int main() {
    int N, T, Q;
    cin >> N >> T >> Q;

    vector<vector<pair<int, int>>> A(N);

    for (int i = 0; i < T; ++i) {
        int u, v;
        cin >> u >> v;
        u--; // to convert to 0-based index
        v--; // to convert to 0-based index
        A[u].emplace_back(v, i);
        A[v].emplace_back(u, i);
    }

    auto mst = kruskals(A, N);

    for (int i = 0; i < Q; ++i) {
        int a, b;
        cin >> a >> b;
        a--; // to convert to 0-based index
        b--; // to convert to 0-based index
        cout << trav(a, b, mst) << endl;
    }

    return 0;
}
