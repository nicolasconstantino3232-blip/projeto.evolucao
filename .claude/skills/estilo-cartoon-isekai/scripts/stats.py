import csv,sys,numpy as np
D=sys.argv[1]
for v in sys.argv[2:]:
    R=list(csv.DictReader(open(f"{D}/{v}.csv"))); g=lambda k:np.array([float(r[k]) for r in R]); n=len(R); T=g('t')[-1]
    dh,d=g('dif_hist'),g('dif'); 
    cuts=[i for i in range(2,n) if d[i]>22 and dh[i]>.38 and d[i]>2.5*np.median(d[max(0,i-6):i+7])]
    c2=[]; 
    for c in cuts:
        if not c2 or c-c2[-1]>4: c2.append(c)
    dx,dy,z=g('cam_dx'),g('cam_dy'),g('cam_zoom')-1; sp=np.hypot(dx,dy)
    L=np.diff([0]+c2+[n])/n*T
    print(f"{v} n={n} T={T:.1f} luma={g('luma').mean():.0f} p1={np.median(g('p1')):.0f} p99={np.median(g('p99')):.0f} contr={g('contraste').mean():.0f} sat={g('sat').mean():.0f} cortes={len(c2)} plano_med={np.median(L):.2f} media={L.mean():.2f} max={L.max():.2f}")
    print("  paradas(dif<.25)%%=%.1f  cam parada(sp<.05,|z|<.0005)%%=%.1f  sp med=%.2f p90=%.2f  chicote(sp>4)%%=%.1f  zoom+%%=%.0f zoom-%%=%.0f |rot|p95=%.2f fora=%.2f"%(100*(d[1:]<.25).mean(),100*((sp<.05)&(abs(z)<.0005)).mean(),np.median(sp),np.percentile(sp,90),100*(sp>4).mean(),100*(z>.001).mean(),100*(z<-.001).mean(),np.percentile(abs(g('cam_rot')),95),g('fora_camera').mean()))
    f=g('faiscas'); print("  faiscas med=%.0f p90=%.0f  quadros>40=%.0f%%"%(np.median(f),np.percentile(f,90),100*(f>40).mean()),"cortes:",c2)
