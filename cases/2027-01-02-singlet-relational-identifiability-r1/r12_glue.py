import itertools as it,json,collections,time,random
P=list(it.permutations(range(3))); I=P.index((0,1,2)); Q=len(P)
prod=[[P.index(tuple(p[q[i]] for i in range(3))) for q in P] for p in P]
inv=[next(j for j in range(Q) if prod[i][j]==I) for i in range(Q)]
cls=[sum(p[i]==i for i in range(3)) for p in P]
cfg=json.load(open('CONTRACT_R12.json'))
def residual(E,a):
    T={0:I}
    for (u,v),k in zip(E[:4],a[:4]):
        assert u in T and v not in T
        T[v]=prod[k][T[u]]
    # relative map = frame[v] frame[u]^-1
    return tuple(prod[inv[T[v]]][prod[k][T[u]]] for (u,v),k in zip(E[4:],a[4:]))
def from_frames(E,F):
    return tuple(prod[F[v]][inv[F[u]]] for u,v in E)
def gauge(E,a,H):
    return tuple(prod[H[v]][prod[k][inv[H[u]]]] for (u,v),k in zip(E,a))
def test():
    out={}; start=time.monotonic(); rng=random.Random(cfg['seed'])
    for name,edges in cfg['domain']['graphs'].items():
        m=len(edges)
        oracle={from_frames(edges,(I,)+F) for F in it.product(range(Q),repeat=4)}
        c=collections.Counter(); cf=[[0]*Q for _ in edges]; cb=[[0]*Q for _ in edges]
        partial=collections.defaultdict(set)
        nflat=0; errors=0; gauge_errors=0
        H=tuple(rng.randrange(Q) for _ in range(5))
        witness=None
        for a in it.product(range(Q),repeat=m):
            r=residual(edges,a); flat=all(k==I for k in r)
            c[tuple(cls[k] for k in r)]+=1
            errors+=flat!=(a in oracle)
            b=gauge(edges,a,H)
            rr=residual(edges,b)
            expected=tuple(cls[k] for k in r)
            gauge_errors+=tuple(cls[k] for k in rr)!=expected
            if flat:
                nflat+=1
                for j,k in enumerate(a):cf[j][k]+=1
            else:
                for j,k in enumerate(a):cb[j][k]+=1
                if witness is None:witness={'relative_permutations':[P[k] for k in a],'fundamental_residuals':[P[k] for k in r]}
            partial[a[:4]].add(flat)
        assert not errors and not gauge_errors
        assert nflat==Q**4==len(oracle)
        if m>4:
            assert all(v=={False,True} for v in partial.values())
            assert all(len(set(row))==1 for row in cf+cb)
        out[name]={'edges':edges,'assignments':Q**m,'exact_flat':nflat,'exact_curved':Q**m-nflat,'flat_fraction':nflat/Q**m,'oracle_mismatch':errors,'gauge_conjugacy_mismatch':gauge_errors,'all_root_frames_per_flat_world':Q,'tree_prefix_distinct':len(partial),'ambiguous_prefixes':sum(v=={False,True} for v in partial.values()),'each_edge_marginal_flat':cf,'each_edge_marginal_curved':cb,'cycle_conjugacy_histogram':{str(k):v for k,v in c.items()},'first_inconsistent_witness':witness}
        print(name,{k:v for k,v in out[name].items() if k not in ['edges','each_edge_marginal_flat','each_edge_marginal_curved','cycle_conjugacy_histogram','first_inconsistent_witness']},flush=True)
    out['elapsed_s']=time.monotonic()-start
    json.dump(out,open('R12_glue_result.json','w'),indent=2)
if __name__=='__main__':test()
