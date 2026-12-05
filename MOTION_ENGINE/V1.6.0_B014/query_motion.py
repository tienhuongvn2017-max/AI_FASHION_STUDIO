"""Read-only retrieval helper, Python stdlib. No network/render."""
import argparse,json,pathlib,hashlib,zipfile
P=pathlib.Path(__file__).resolve().parent
def read(n):return json.loads((P/n).read_text(encoding='utf-8'))
def audit():
 reg=read('REGISTRY.json');dna=read('MOTION_DNA.json')['entries'];ids={x['DNA_ID'] for x in dna}; vids={x['video_id'] for x in reg['entries']};audio={x['AUDIO_ID'] for x in read('AUDIO_DNA.json')['entries']};assert len(ids)==len(dna); assert all(x['SOURCE_VIDEO_ID'] in vids and x['AUDIO_SYNC']['audio_ref'] in audio for x in dna)
 assert all(set(x.get('dna_ids',[]))<=ids for x in reg['entries']);assert all(set(v)<=ids for index in reg['index'].values() for v in index.values())
 for x in dna:assert set(x.get('OVERLAPS_DNA_IDS',[]))<=ids and (not x.get('PARENT_DNA_ID') or x['PARENT_DNA_ID'] in ids)
 for x in read('MOTION_COMBINATIONS.json')['entries']:assert set(x.get('related_dna_ids',[])+x.get('ordered_dna_ids',[]))<=ids and (not x.get('full_sequence_dna_id') or x['full_sequence_dna_id'] in ids)
 for n in ['EXPRESSION_DNA.json','CAMERA_DNA.json']:assert all(x['DNA_ID'] in ids for x in read(n)['entries'])
 for n in ['SOURCE_SNAPSHOT_B008.zip','SOURCE_SNAPSHOT_B009.zip','SOURCE_SNAPSHOT_B010.zip','SOURCE_SNAPSHOT_B011.zip','SOURCE_SNAPSHOT_B012.zip','SOURCE_SNAPSHOT_B013.zip','SOURCE_SNAPSHOT_B014.zip','SUPPORTING_EVIDENCE.zip']:
  with zipfile.ZipFile(P/n) as z:assert z.testzip() is None
 for x in read('MANIFEST.json')['files']:assert hashlib.sha256((P/x['path']).read_bytes()).hexdigest()==x['sha256'],x['path']
 print(json.dumps({'audit':'PASS','dna_count':len(ids),'video_count':len(vids),'audio_count':len(audio),'manifest_files':len(read('MANIFEST.json')['files'])},indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--dna-id');ap.add_argument('--category');ap.add_argument('--purpose');ap.add_argument('--framing');ap.add_argument('--energy');ap.add_argument('--kind');ap.add_argument('--video');ap.add_argument('--initial-pose');ap.add_argument('--limit',type=int,default=10);ap.add_argument('--audit',action='store_true');a=ap.parse_args()
 if a.audit:audit();raise SystemExit
 reg=read('REGISTRY.json'); dna=read('MOTION_DNA.json')['entries']; ids={x['DNA_ID'] for x in dna}; index=reg['index']
 for arg,key in [(a.category,'fashion_category'),(a.purpose,'purpose'),(a.kind,'record_kind'),(a.video,'source_video_id'),(a.framing,'framing'),(a.energy,'energy'),(a.initial_pose,'initial_pose')]:
  if arg:ids &= {v for k,values in index[key].items() if arg.casefold() in k.casefold() for v in values}
 if a.dna_id:print(json.dumps(next((x for x in dna if x['DNA_ID']==a.dna_id),None),ensure_ascii=False,indent=2));raise SystemExit
 records=[x for x in dna if x['DNA_ID'] in ids];records.sort(key=lambda x:({'SOURCE_SEQUENCE_REFINED':0,'SOURCE_MOTIF_REFINED':1,'SOURCE_EVENT_COARSE':2}[x['RECORD_KIND']],x['DNA_ID']))
 print(json.dumps([{'id':x['DNA_ID'],'name':x['DNA_NAME'],'video':x['SOURCE_VIDEO_ID'],'kind':x['RECORD_KIND'],'timestamp':x['SOURCE_TIMESTAMP'],'evidence':x['EVIDENCE_STATUS'],'render':x['VEO_COMPATIBILITY']['render_status']} for x in records[:max(0,a.limit)]],ensure_ascii=False,indent=2))
