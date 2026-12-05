import json,subprocess,cv2,numpy as np,concurrent.futures,pathlib,sys
P=pathlib.Path(__file__).parent;cv2.setNumThreads(1);W,H=96,160
rows=[r for r in json.loads((P/'source_inventory.json').read_text()) if r['domain']=='FASHION' and r['path']];windows=[(0,.25),(.25,.5),(.5,1),(1,2),(2,3),(3,1e9)]
def scan(r):
 try:
  id=r['video_id'];path=r['path'];raw=subprocess.run(['ffmpeg','-v','error','-threads','1','-t','3.125','-i',path,'-an','-filter_threads','1','-vf',f'fps=8,scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2','-f','rawvideo','-pix_fmt','bgr24','-threads','1','pipe:1'],capture_output=True,timeout=90,check=True).stdout
  f=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3);n=len(f);idx=[i for i in range(n) if i<=24 or i%4==0];prev=None;tp=None;vals=[]
  for i in idx:
   im=cv2.cvtColor(f[i],cv2.COLOR_BGR2GRAY);t=i/8
   if prev is not None:
    flow=cv2.calcOpticalFlowFarneback(prev,im,None,.5,2,11,2,5,1.1,0);dt=t-tp;g=np.median(flow.reshape(-1,2),axis=0);mag=np.linalg.norm(flow,axis=2)/dt;res=np.linalg.norm(flow-g,axis=2)/dt; strips=[res[a:b,24:72] for a,b in [(0,53),(53,107),(107,160)]]
    h1=cv2.calcHist([prev],[0],None,[32],[0,256]);h2=cv2.calcHist([im],[0],None,[32],[0,256]);hd=cv2.compareHist(cv2.normalize(h1,h1,alpha=1,norm_type=cv2.NORM_L1),cv2.normalize(h2,h2,alpha=1,norm_type=cv2.NORM_L1),cv2.HISTCMP_BHATTACHARYYA)
    vals.append([round(t,3),round(float(np.median(mag)),4),round(float(np.percentile(mag,90)),4),round(float(np.linalg.norm(g)/dt),4),*[round(float(np.percentile(s,90)),4) for s in strips],round(float(hd),4)])
   prev=im;tp=t
  ar=np.array(vals);summary=[]
  for a,b in windows:
   sub=ar[(ar[:,0]>a)&(ar[:,0]<=b)] if len(ar) else ar;valid=sub[sub[:,-1]<=.5] if len(sub) else sub
   summary.append({'window_s':[a,None if b==1e9 else b],'n_intervals':len(sub),'n_non_cut_candidate':len(valid),'median_proxies':np.round(np.median(valid[:,1:7],axis=0),4).tolist() if len(valid) else None})
  picks=[min(n-1,i) for i in [0,2,4,8,12,16,20,24]];tiles=[]
  for i in picks:
   im=f[i].copy();cv2.rectangle(im,(0,H-17),(W,H),(0,0,0),-1);cv2.putText(im,f'{i/8:.2f}',(3,H-5),cv2.FONT_HERSHEY_SIMPLEX,.35,(255,255,255),1,cv2.LINE_AA);tiles.append(im)
  cv2.imwrite(str(P/'evidence'/f'{id}.jpg'),np.hstack(tiles),[cv2.IMWRITE_JPEG_QUALITY,87]);
  au=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',path,'-vn','-t','3','-ac','1','-ar','16000','-f','f32le','pipe:1'],capture_output=True,timeout=30).stdout;y=np.frombuffer(au,np.float32);audio=[]
  for a,b in windows[:5]:
   q=y[round(a*16000):round(b*16000)];audio.append({'window_s':[a,b],'samples':len(q),'rms_dbfs':round(float(20*np.log10(max(1e-9,np.sqrt(np.mean(q*q))))),2) if len(q) else None})
  return {'video_id':id,'status':'MEASURED','scan_scope':'OPENING_ONLY','formats':r['formats'],'source_hash':r['sha256'],'grid_frame_count':n,'metric_sample_count':len(idx),'opening_sample_count':sum(i<=24 for i in idx),'columns':['end_grid_s','raw_median_px_per_s','raw_p90_px_per_s','global_median_flow_px_per_s','upper_center_residual_p90','middle_center_residual_p90','lower_center_residual_p90','histogram_distance'],'samples':vals,'window_summary':summary,'audio_opening':audio,'evidence_sheet':f'evidence/{id}.jpg','sheet_grid_s':[i/8 for i in picks]}
 except Exception as e:return {'video_id':r['video_id'],'status':'FAILED','error':str(e)}
if __name__=='__main__':
 f=P/'measurements.jsonl';done={json.loads(l)['video_id'] for l in f.read_text().splitlines()} if f.exists() else set();todo=[r for r in rows if r['video_id'] not in done][:int(sys.argv[1]) if len(sys.argv)>1 else len(rows)]
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex,f.open('a') as o:
  for i,r in enumerate(ex.map(scan,todo),1):
   o.write(json.dumps(r,ensure_ascii=False)+'\n');o.flush()
   if i%20==0 or i==len(todo):print(i,'/',len(todo),flush=True)
