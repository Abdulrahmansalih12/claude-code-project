// Language-free list of what gets a label, where and when. The words live in lang/*.json under "labels".
export const PL={bagh:[44.4,33.33],alep:[37.16,36.2],dam:[36.3,33.51],cairo:[31.26,30.05],ayn:[35.36,32.55]};
const m=(a,b,k=.5)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k];
export const LABELS=[
 {id:'bagh',at:PL.bagh,t:[5.6,9.2],pin:'B',h:.45},{id:'alep',at:PL.alep,t:[15.0,16.1],pin:'B',flag:1},{id:'dam',at:PL.dam,t:[16.6,20.4],pin:'B',h:.45},
 {id:'dam',at:PL.dam,t:[21.5,24.2],pin:'B'},{id:'cairo',at:PL.cairo,t:[21.8,24.4],pin:'A'},{id:'dist',at:m(PL.dam,PL.cairo),t:[22.4,24.1],chip:1},
 {id:'cairo',at:PL.cairo,t:[25.2,27.8],pin:'A',h:.45},{id:'ayn',at:PL.ayn,t:[29.6,32],pin:'A',flag:1},
 {id:'ayn',at:PL.ayn,t:[50.2,54.8],pin:'A',s:.8},{id:'dam',at:PL.dam,t:[51.4,54.8],pin:'A',s:.9},{id:'cairo',at:PL.cairo,t:[50.4,54.8],pin:'A',s:.8}];
export const KM=[-2,-1],BARS=[-2,-1];
