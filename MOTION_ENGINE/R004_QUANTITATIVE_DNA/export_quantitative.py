
import sys,json,math,hashlib,collections,zipfile,os,shutil
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
root=Path(sys.argv[1]); base=Path('/mnt/data')
def load(p):return json.loads(Path(p).read_text())
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False))
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def q(a, qs=(10,50,90)):
 a=np.array(a,dtype=float)
 return np.round(np.percentile(a,qs,axis=0),5).tolist() if len(a) else None
def f(x):return round(float(x),5)
reg=load(root/'source_registry.json'); registry={x['video_id']:x for x in reg}
parent=load(base/'MANIFEST.json')
kinds=['MOTION_DNA','EXPRESSION_DNA','CAMERA_DNA','AUDIO_DNA','MOTION_COMBINATIONS']
old={k:load(base/(k+'.json')) for k in kinds}
checks={k:sha(base/(k+'.json'))==next(i['sha256'] for i in parent['files'] if i['path']==k+'.json') for k in kinds}
assert all(checks.values()),checks
def stat_window(s, span):
 a,b=span; S=s['samples']; ts=np.array([x['t'] for x in S])
 i=int(np.argmin(abs(ts-a)));j=int(np.argmin(abs(ts-b)));i,j=min(i,j),max(i,j)
 # nearest boundaries explicitly recorded; speed intervals only within selected sample window
 rows=S[i:j+1]; flow=[x for x in rows[1:] if 'flow_speed_norm_p50_p90' in x]; aff=[x for x in flow if 'peripheral_affine_proxy' in x];faces=[x for x in rows if 'face_box_detector_2d_xywh' in x]
 singles=[x for x in faces if len(x['face_box_detector_2d_xywh'])==1]
 cuts=[x['t'] for x in rows[1:] if x.get('cut_candidate')]
 duration=rows[-1]['t']-rows[0]['t']
 def facevals(x):
  a,b,w,h=x['face_box_detector_2d_xywh'][0];return [a+w/2,b+h/2,w,h,a,b]
 # cannot identify same person even if each detection count=1
 face_arr=[facevals(x) for x in singles]
 cam=[]
 w,h=s['analysis_resolution']
 for x in aff:
  M=np.array(x['peripheral_affine_proxy']['matrix_pixel'])
  delta=M@np.array([w/2,h/2,1])-np.array([w/2,h/2])
  cam.append([delta[0]/w,delta[1]/h,x['peripheral_affine_proxy']['rotation_deg'],x['peripheral_affine_proxy']['scale_ratio']])
 timeline=[]
 # 12 evenly-spaced key points plus peaks, cut-adjacent and nearest old cue points handled separately
 inds=set(np.linspace(0,len(rows)-1,min(12,len(rows)),dtype=int).tolist())
 if flow:
  top=sorted(range(1,len(rows)),key=lambda z:rows[z].get('flow_speed_norm_p50_p90',[-1,-1])[1],reverse=True)[:3];inds.update(top)
 for idx in sorted(inds):
  x=rows[idx];timeline.append({'source_t':x['t'],'relative_t':f(x['t']-a),'motion_p50_p90':x.get('flow_speed_norm_p50_p90') if idx else None,'grid_motion':x.get('flow_grid_3x3') if idx else None,'residual_grid_motion':x.get('affine_residual_flow_grid_3x3') if idx else None,'face_boxes':x.get('face_box_detector_2d_xywh'),'luma':x['luma_mean'],'cut_candidate':x.get('cut_candidate') if idx else None})
 audio=s['audio'];ao=float(registry[s['video_id']].get('audio_stream',{}).get('start_time') or 0)-float(registry[s['video_id']].get('video_stream',{}).get('start_time') or 0)
 onsets=[f(t+ao) for t in audio.get('onset_peak_times_s',[]) if a<=t+ao<=b]
 return {'status':'MEASURED_IMAGE_SIGNAL_PARTIAL_ANATOMY','requested_span_s':span,'actual_sample_span_s':[rows[0]['t'],rows[-1]['t']],'boundary_nearest_error_s':[f(rows[0]['t']-a),f(rows[-1]['t']-b)],'samples':len(rows),'actual_sample_interval_s_quantiles':q(np.diff([x['t'] for x in rows])),'valid_flow_intervals':len(flow),'cut_candidate_times_s':cuts,'flow_norm_per_s_p50_p90_quantiles_over_time':q([x['flow_speed_norm_p50_p90'] for x in flow]),'grid_raw_flow_quantiles_over_time':q([x['flow_grid_3x3'] for x in flow]),'grid_affine_residual_quantiles_over_time':q([x['affine_residual_flow_grid_3x3'] for x in aff]),'peripheral_affine_proxy_count':len(aff),'peripheral_affine_center_dx_dy_rotation_scale_quantiles':q(cam),'face_detector_samples':len(faces),'face_detected_samples':sum(bool(x['face_box_detector_2d_xywh']) for x in faces),'multi_face_detector_samples':sum(len(x['face_box_detector_2d_xywh'])>1 for x in faces),'single_face_box_center_xy_width_height_top_left_quantiles':q(face_arr),'face_box_observations':[{'t':x['t'],'boxes':x['face_box_detector_2d_xywh']} for x in faces],'luma_quantiles_over_time':q([x['luma_mean'] for x in rows]),'rgb_mean_quantiles_over_time':q([x['rgb_mean'] for x in rows]),'luma_grid_quantiles_over_time':q([x['luma_grid_3x3'] for x in rows]),'onset_candidates_source_t_s':onsets,'audio_time_offset_stream_metadata_s':ao,'audio_tempo_candidates_full_video':audio.get('tempo_candidates',[]),'timeline':timeline,'raw_ref':f'SOURCE_SERIES.zip::series/{s["video_id"]}.json'}
# read each series once, only available success. do not silently claim absent.
series={p.stem:load(p) for p in sorted((root/'series').glob('V*.json'))}
motion=old['MOTION_DNA']['entries']; out=[]; mindex={}
pilot_path=base/'R003_QUANTITATIVE_DNA_PILOT/V321_QUANTITATIVE_PILOT.json'
pilot=load(pilot_path)
for x in motion:
 vid=x['SOURCE_VIDEO_ID'];id=x['DNA_ID'];span=x['SOURCE_TIMESTAMP']['observed_span_s']
 r={'QDNA_ID':'Q-'+id,'PARENT_DNA_ID':id,'SOURCE_VIDEO_ID':vid,'SOURCE_VIDEO_FILENAME':x['SOURCE_VIDEO_FILENAME'],'SOURCE_TIMESTAMP_ORIGINAL':x['SOURCE_TIMESTAMP'],'SOURCE_RECORD_KIND':x['RECORD_KIND'],'FASHION_CATEGORY':x['FASHION_CATEGORY'],'ADVERTISING_PURPOSE':x.get('ADVERTISING_PURPOSE',[]),'FRAMING_REQUIREMENTS':x['FRAMING_REQUIREMENTS'],'SOURCE_OBSERVED_TIMELINE':x['MOTION_TIMELINE'],'SOURCE_EVIDENCE_REFS':x['EVIDENCE_REFS'],'SOURCE_SHA256':registry[vid]['sha256'],'render_status':'NOT_RUN','performance_status':'NOT_RUN','anatomy_fields_unmeasured':{'pose_landmarks_2d':None,'pose_3d':None,'hand_landmarks':None,'face_landmarks':None,'gaze_direction':None,'foot_contact':None,'hair_cloth_segmentation':None,'physical_units':None,'verified_beat_map':None,'motion_beat_error':None}}
 if vid in series:r['MEASUREMENTS']=stat_window(series[vid],span)
 else:r['MEASUREMENTS']={'status':'PENDING_SOURCE_SCAN','requested_span_s':span}
 if id==pilot['parent_dna_id']:
  r['manual_pilot_ref']='V321_QUANTITATIVE_PILOT.json';r['manual_pilot_status']='ESTIMATED_MANUAL_WRIST_2D_NOT_CONTINUOUS'
 out.append(r);mindex[id]=r
dump(root/'QUANTITATIVE_MOTION_DNA.json',{'version':'R004.1','parent':'V1.6.0_B014','count':len(out),'entries':out,'source_file_sha256':sha(base/'MOTION_DNA.json'),'notes':'Additive; use original observed timeline and actual measurements together; grid cells not anatomy; quantities normalized image plane only.'})
for k,ident in [('EXPRESSION_DNA','EXPRESSION_ID'),('CAMERA_DNA','CAMERA_ID')]:
 arr=[]
 for x in old[k]['entries']:
  d=mindex.get(x['DNA_ID']);me=d['MEASUREMENTS'] if d else {}
  fields=['face_detector_samples','face_detected_samples','multi_face_detector_samples','single_face_box_center_xy_width_height_top_left_quantiles','face_box_observations'] if k=='EXPRESSION_DNA' else ['peripheral_affine_proxy_count','peripheral_affine_center_dx_dy_rotation_scale_quantiles','cut_candidate_times_s','luma_quantiles_over_time','rgb_mean_quantiles_over_time','luma_grid_quantiles_over_time']
  arr.append({'QUANT_ID':'Q-'+x[ident],'PARENT_ID':x[ident],'PARENT_DNA_ID':x['DNA_ID'],'source_video_id':x['source_video_id'],'timestamp':x['timestamp'],'status':me.get('status','UNLINKED'),'quantitative_motion_ref':'Q-'+x['DNA_ID'],'measurements':{f:me.get(f) for f in fields},'raw_ref':me.get('raw_ref'),'limitations':'Face rectangles are not expression/gaze/identity landmarks.' if k=='EXPRESSION_DNA' else 'Peripheral affine image motion proxy, not calibrated camera pose; foreground motion can contaminate.'})
 dump(root/('QUANTITATIVE_'+k+'.json'),{'version':'R004.1','count':len(arr),'entries':arr,'parent_sha256':sha(base/(k+'.json'))})
arr=[]
for x in old['AUDIO_DNA']['entries']:
 vid=x['source_video_id'];a=series.get(vid,{}).get('audio',{})
 arr.append({'QUANT_ID':'Q-'+x['AUDIO_ID'],'PARENT_ID':x['AUDIO_ID'],'source_video_id':vid,'status':a.get('status','PENDING_SOURCE_SCAN'),'measurements':{k:v for k,v in a.items() if k not in ['spectral_flux','rms_100ms']},'raw_ref':f'SOURCE_SERIES.zip::series/{vid}.json' if vid in series else None})
dump(root/'QUANTITATIVE_AUDIO_DNA.json',{'version':'R004.1','count':len(arr),'entries':arr,'parent_sha256':sha(base/'AUDIO_DNA.json')})
arr=[]
for x in old['MOTION_COMBINATIONS']['entries']:
 vids=x.get('source_video_ids') or []
 refs=x.get('related_dna_ids') or []
 if not refs and isinstance(x.get('DNA_ID'),str):refs=[x['DNA_ID']]
 if not refs and vids:refs=[d['DNA_ID'] for d in motion if d['SOURCE_VIDEO_ID'] in vids]
 arr.append({'QUANT_ID':'Q-'+x['COMBINATION_ID'],'PARENT_ID':x['COMBINATION_ID'],'source_video_ids':vids,'quantitative_DNA_refs':['Q-'+v for v in refs if v in mindex],'unmatched_parent_refs':[v for v in refs if v not in mindex],'status':'LINKED_SOURCE_MEASUREMENTS_NOT_NEW_INDEPENDENT_EVIDENCE' if refs else 'NO_PARENT_LINK','note':'Do not average unrelated segments or convert design sequence to observed motion; use individual linked records.'})
dump(root/'QUANTITATIVE_MOTION_COMBINATIONS.json',{'version':'R004.1','count':len(arr),'entries':arr,'parent_sha256':sha(base/'MOTION_COMBINATIONS.json')})
index=[]
for x in out:
 m=x['MEASUREMENTS'];index.append({'QDNA_ID':x['QDNA_ID'],'parent':x['PARENT_DNA_ID'],'video_id':x['SOURCE_VIDEO_ID'],'span_s':m.get('requested_span_s'),'fashion_category':x['FASHION_CATEGORY'],'purpose':x['ADVERTISING_PURPOSE'],'framing':x['FRAMING_REQUIREMENTS'],'record_kind':x['SOURCE_RECORD_KIND'],'status':m['status'],'samples':m.get('samples',0),'raw_ref':m.get('raw_ref')})
dump(root/'QUANTITATIVE_REGISTRY.json',{'version':'R004.1','source_registry':'source_registry.json','base':'V1.6.0_B014','index':index,'raw_series_file':'SOURCE_SERIES.zip','source_status':{x['video_id']:('MEASURED' if x['video_id'] in series else 'PENDING') for x in reg},'load_priority':'Use old semantic records and R004 measured records together, not substitute for one another'})
# source summary, no duplicate motion records count
summary={'version':'R004.1','parent_checks':checks,'source_count':len(series),'total_registry_sources':len(reg),'source_duration_s':sum(s['source_duration_s'] for s in series.values()),'sample_count':sum(len(s['samples']) for s in series.values()),'valid_flow_intervals':sum(sum('flow_speed_norm_p50_p90' in x for x in s['samples']) for s in series.values()),'affine_intervals':sum(sum('peripheral_affine_proxy' in x for x in s['samples']) for s in series.values()),'face_detector_runs':sum(sum('face_box_detector_2d_xywh' in x for x in s['samples']) for s in series.values()),'face_positive_samples':sum(sum(bool(x.get('face_box_detector_2d_xywh')) for x in s['samples']) for s in series.values()),'audio_sources':sum(s['audio']['status'].startswith('MEASURED') for s in series.values()),'cut_candidates':sum(sum(x.get('cut_candidate',False) for x in s['samples']) for s in series.values()),'dna_total':len(out),'dna_measured':sum(x['MEASUREMENTS']['status'].startswith('MEASURED') for x in out),'dna_zero_flow':sum(x['MEASUREMENTS'].get('valid_flow_intervals',0)==0 for x in out),'missing_sources':[x['video_id'] for x in reg if x['video_id'] not in series],'expression_count':len(old['EXPRESSION_DNA']['entries']),'camera_count':len(old['CAMERA_DNA']['entries']),'audio_count':len(old['AUDIO_DNA']['entries']),'combination_count':len(old['MOTION_COMBINATIONS']['entries']),'render_validated':0,'landmark_validated':0}
dump(root/'CHECKPOINT.json',summary)
shutil.copy2(pilot_path,root/'V321_QUANTITATIVE_PILOT.json')
with zipfile.ZipFile(root/'SOURCE_SERIES.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 for p in sorted((root/'series').glob('V*.json')):z.write(p,'series/'+p.name)
print(json.dumps(summary,ensure_ascii=False),flush=True)
