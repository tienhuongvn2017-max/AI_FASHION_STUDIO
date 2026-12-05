
import os,sys,json,hashlib,subprocess,re,tempfile,math,time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
import cv2,numpy as np
from scipy import signal
ROOT=Path(sys.argv[1]); ROOT.joinpath('series').mkdir(exist_ok=True)
cv2.setNumThreads(1)
face=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_alt2.xml')
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def compact(a,dec=5):return np.round(a,dec).tolist()
def aud(p):
 b=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',str(p),'-vn','-ac','1','-ar','16000','-f','f32le','pipe:1'],capture_output=True,timeout=60)
 y=np.frombuffer(b.stdout,dtype=np.float32)
 if len(y)<512:return {'status':'UNAVAILABLE','n_samples':len(y)}
 f,t,z=signal.stft(y,fs=16000,nperseg=512,noverlap=352,boundary=None,padded=False)
 m=np.log1p(100*np.abs(z)); onset=np.maximum(0,np.diff(m,axis=1)).mean(axis=0)
 o=onset.astype(float); o-=o.mean()
 ac=signal.correlate(o,o,mode='full',method='fft')[len(o)-1:]
 ac/=max(1e-12,ac[0])
 peaks=signal.find_peaks(ac)[0]; peaks=[i for i in peaks if 30<=i<=110]
 peaks=sorted(peaks,key=lambda i:ac[i],reverse=True)[:5]
 op=signal.find_peaks(onset,distance=8,prominence=max(1e-8,float(np.std(onset))*.6))[0]
 rms=[]
 for i in range(0,len(y),1600):
  q=y[i:i+1600];rms.append(float(np.sqrt(np.mean(q*q))))
 return {'status':'MEASURED_SIGNAL_NOT_BEAT_VERIFIED','sample_rate':16000,'n_samples':len(y),'mono_rms':float(np.sqrt(np.mean(y*y))),'peak_abs':float(np.max(np.abs(y))),
 'rms_100ms':compact(rms),'onset_hop_s':.01,'onset_first_center_s':float(t[1]),'spectral_flux':compact(onset,6),
 'onset_peak_times_s':compact(t[1:][op],3),'tempo_candidates':[{'bpm':round(6000/i,3),'lag_s':i/100,'normalized_autocorrelation':round(float(ac[i]),5)} for i in peaks],'beat_map':None,'downbeat':None,'av_alignment':None}
def job(r):
 vid=r['video_id'];target=ROOT/'series'/(vid+'.json');p=Path('/mnt/data')/r['filename']
 if target.exists():return vid,'existing',0
 try:
  h=sha(p)
  if h!=r['sha256']:raise ValueError('SHA256 mismatch')
  sw,sh=r['video_stream']['width'],r['video_stream']['height']
  scale=224/max(sw,sh);w=max(32,round(sw*scale/2)*2);ht=max(32,round(sh*scale/2)*2)
  # PTS preserved, no synthetic frames, roughly 8 Hz (depends on source FPS)
  filt=f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,0.115)',scale={w}:{ht}:flags=area,showinfo"
  q=subprocess.run(['ffmpeg','-hide_banner','-nostats','-loglevel','info','-threads','1','-filter_threads','1','-i',str(p),'-an','-vf',filt,'-fps_mode','passthrough','-pix_fmt','bgr24','-f','rawvideo','pipe:1'],capture_output=True,timeout=120)
  if q.returncode:raise RuntimeError(q.stderr[-1000:].decode(errors='replace'))
  pts=[float(s) for s in re.findall(rb'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:\s*([-+0-9.eE]+)',q.stderr)]
  fs=np.frombuffer(q.stdout,dtype=np.uint8).reshape(-1,ht,w,3)
  if len(pts)!=len(fs) or not pts:raise RuntimeError(f'PTS mismatch {len(pts)} {len(fs)}')
  # x/y normalized to frame dimensions, not physical length.
  yy,xx=np.mgrid[:ht,:w];edge=((xx<.17*w)|(xx>.83*w)|(yy<.12*ht)).astype(np.uint8)*255
  samples=[];prev=None;prev_hist=None;lastface=-100
  for i,(t,im) in enumerate(zip(pts,fs)):
   g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
   hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
   hist=cv2.calcHist([hsv],[0,1],None,[12,8],[0,180,0,256]);cv2.normalize(hist,hist,alpha=1,norm_type=cv2.NORM_L1)
   rec={'t':t,'luma_mean':round(float(g.mean()),3),'luma_p10_p90':compact(np.percentile(g,[10,90]),2),'rgb_mean':compact(im[:,:,::-1].mean((0,1)),2),'luma_grid_3x3':[round(float(a.mean()),2) for row in np.array_split(g,3,axis=0) for a in np.array_split(row,3,axis=1)]}
   if t-lastface>=.48:
    lastface=t
    # detector results (not identity/landmark/gaze)
    bb=face.detectMultiScale(cv2.equalizeHist(g),scaleFactor=1.12,minNeighbors=5,minSize=(20,20))
    rec['face_box_detector_2d_xywh']= [compact(np.array([x/w,y/ht,bw/w,bh/ht]),5) for x,y,bw,bh in sorted(bb,key=lambda b:b[2]*b[3],reverse=True)]
   if prev is not None:
    dt=t-pts[i-1]
    if dt>0:
     hd=float(cv2.compareHist(prev_hist,hist,cv2.HISTCMP_BHATTACHARYYA))
     rec['hist_distance']=round(hd,5);rec['luma_absdiff_mean']=round(float(cv2.absdiff(prev,g).mean()),3)
     rec['cut_candidate']=hd>.50
     if not rec['cut_candidate']:
      flow=cv2.calcOpticalFlowFarneback(prev,g,None,.5,2,11,2,5,1.1,0)
      raw=flow/np.array([w*dt,ht*dt],dtype=np.float32)
      mag=np.linalg.norm(raw,axis=2)
      rec['flow_speed_norm_p50_p90']=compact(np.percentile(mag,[50,90]))
      rec['flow_grid_3x3']=[compact([np.median(a[:,:,0]),np.median(a[:,:,1]),np.percentile(np.linalg.norm(a,axis=2),90)]) for row in np.array_split(raw,3,axis=0) for a in np.array_split(row,3,axis=1)]
      # peripheral KLT + affine estimate. Proxy only, moving peripheral objects may confound.
      corners=cv2.goodFeaturesToTrack(prev,maxCorners=100,qualityLevel=.025,minDistance=5,mask=edge,blockSize=5)
      if corners is not None and len(corners)>=8:
       nxt,st,err=cv2.calcOpticalFlowPyrLK(prev,g,corners,None,winSize=(15,15),maxLevel=2)
       if nxt is not None:
        back,st2,_=cv2.calcOpticalFlowPyrLK(g,prev,nxt,None,winSize=(15,15),maxLevel=2)
        if back is not None:
         good=(st[:,0]>0)&(st2[:,0]>0)&(np.linalg.norm(back[:,0]-corners[:,0],axis=1)<1.0)
         a=corners[good,0]; b=nxt[good,0]
         if len(a)>=8:
          M,inl=cv2.estimateAffinePartial2D(a,b,method=cv2.RANSAC,ransacReprojThreshold=1.2,maxIters=500)
          if M is not None:
           sel=inl.ravel()>0; ai=a[sel];bi=b[sel]
           span=(np.ptp(ai,axis=0)/[w,ht]) if len(ai) else [0,0]
           if len(ai)>=8 and sel.mean()>=.65 and span[0]>=.35 and span[1]>=.25:
            pred=ai@M[:,:2].T+M[:,2]; residual=np.linalg.norm(pred-bi,axis=1)
            rec['peripheral_affine_proxy']={'matrix_pixel':compact(M,6),'inliers':int(sel.sum()),'tracked':len(a),'inlier_ratio':round(float(sel.mean()),4),'span_xy':compact(span,4),'residual_px_median':round(float(np.median(residual)),4),'rotation_deg':round(math.degrees(math.atan2(M[1,0],M[0,0])),4),'scale_ratio':round(float(np.hypot(M[0,0],M[1,0])),6)}
            dx=(M[0,0]-1)*xx+M[0,1]*yy+M[0,2];dy=M[1,0]*xx+(M[1,1]-1)*yy+M[1,2]
            res=raw-np.stack([dx/(w*dt),dy/(ht*dt)],axis=-1)
            rec['affine_residual_flow_grid_3x3']=[compact([np.median(c[:,:,0]),np.median(c[:,:,1]),np.percentile(np.linalg.norm(c,axis=2),90)]) for row in np.array_split(res,3,axis=0) for c in np.array_split(row,3,axis=1)]
   samples.append(rec);prev=g;prev_hist=hist
  out={'video_id':vid,'filename':r['filename'],'sha256':h,'source_resolution':[sw,sh],'analysis_resolution':[w,ht],'source_duration_s':r['duration'],'pts_method':'ffmpeg select source PTS; threshold 0.115s; no interpolation','samples':samples,'audio':aud(p),'status':'MEASURED_IMAGE_SIGNAL_PARTIAL_ANATOMY'}
  tmp=target.with_suffix('.tmp');tmp.write_text(json.dumps(out,separators=(',',':')));tmp.replace(target)
  return vid,'ok',len(samples)
 except Exception as e:
  return vid,'ERROR '+repr(e),0
if __name__=='__main__':
 reg=json.loads((ROOT/'source_registry.json').read_text())
 with ProcessPoolExecutor(max_workers=4) as ex:
  futures=[ex.submit(job,r) for r in reg]
  for f in as_completed(futures):
   print(*f.result(),flush=True)
