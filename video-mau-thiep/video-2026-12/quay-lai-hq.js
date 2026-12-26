/** quay-lai-hq.js — Quay lại video mẫu CHẤT LƯỢNG CAO chạy dần (từ 26/12/2026).
 *  node quay-lai-hq.js <id> [<id>...]     vd: node quay-lai-hq.js 370 191 190
 *  Chuẩn cứng: --hd 2, 30fps. Mỗi mẫu: quay → ffprobe → kiểm khung khác nhau
 *  (chống đứng hình) → cắt rút gọn 12s → thay file video-2026-12/ + rut-gon/
 *  → up Drive (xoá bản Drive cũ cùng tên vào thùng rác) → cập nhật sổ tiến độ
 *  quay-lai-chat-luong-cao.md + danh-sach-video.md. Lỗi: ghi sổ, đi tiếp.
 *  KHÔNG tự đăng kênh nào. Resume: mẫu đã "xong HQ" trong sổ thì bỏ qua
 *  (thêm --force để quay lại cả mẫu đã xong).
 */
const fs = require('fs'); const path = require('path');
const { execFileSync, spawnSync } = require('child_process');
const HERE = __dirname, VM = path.join(HERE, '..'), OPS = path.join(VM, '..');
const MAIN_WT = '/home/hatch/workspace/templexa-main-wt';
const SO = path.join(HERE, 'danh-sach-video.md');
const TIEN_DO = path.join(HERE, 'quay-lai-chat-luong-cao.md');
const DRIVE_FOLDER = '13ixQDXA97xFHNW4vJP4VN2ZJJcfbmqAG';
const FORCE = process.argv.includes('--force');
const HD = process.env.HD || '2';
const DOAN = process.env.DOAN || '20';
const SKIP_DRIVE = process.env.SKIP_DRIVE === '1';
const IDS = process.argv.slice(2).filter(a => /^\d+$/.test(a)).map(Number);
const log = m => { const l = `[${new Date().toISOString().replace('T',' ').slice(0,19)}] ${m}`;
  console.log(l); fs.appendFileSync(path.join(HERE,'quay-lai-hq.log'), l+'\n'); };
const SLUG_TAY = {241:'gen-241-vintage-khung-phim',198:'gen-198-sage-green',217:'gen-217-garden-gate',
  187:'gen-187-chibi-do',229:'gen-229-ty-ni-white-gold',365:'gen-365-chai-thu-dai-duong'};
function docSo(){ const rows=[];
  for(const line of fs.readFileSync(SO,'utf8').split('\n')){
    const m=line.match(/^\| (\d+) \| (\d+) \| ([^|]+) \| `([^`]+)` \| ([^|]*) \| ([^|]*) \| ([^|]*) \|/);
    if(m) rows.push({num:+m[1],id:+m[2],name:m[3].trim(),path:m[4],video:m[5].trim(),drive:m[6].trim(),status:m[7].trim()});}
  return rows; }
const slugOf = r => SLUG_TAY[r.id] || ('gen-'+r.path.split('/').slice(-2,-1)[0].replace(/^gen_/,'').replace(/_/g,'-'));
function capNhatTienDo(row, trangThai, thongSo, ghiChu){
  const lines = fs.readFileSync(TIEN_DO,'utf8').split('\n');
  const i = lines.findIndex(l=>l.startsWith(`| ${row.num} | ${row.id} |`));
  const ngay = trangThai==='xong HQ' ? new Date().toISOString().slice(0,10) : '';
  const dong = `| ${row.num} | ${row.id} | ${row.name} | ${trangThai} | ${thongSo||''} | ${ngay} | ${ghiChu||''} |`;
  if(i>=0) lines[i]=dong; else lines.push(dong);
  fs.writeFileSync(TIEN_DO, lines.join('\n')); }
function daXongHQ(row){ return fs.readFileSync(TIEN_DO,'utf8').split('\n')
  .some(l=>l.startsWith(`| ${row.num} | ${row.id} |`) && l.includes('| xong HQ |')); }
function ghiSo(row, video, drive, status){
  const lines = fs.readFileSync(SO,'utf8').split('\n');
  const i = lines.findIndex(l=>l.startsWith(`| ${row.num} |`));
  if(i<0) throw new Error('Không thấy dòng '+row.num);
  lines[i]=`| ${row.num} | ${row.id} | ${row.name} | \`${row.path}\` | ${video} | ${drive} | ${status} |`;
  fs.writeFileSync(SO, lines.join('\n')); }
function probeVideo(mp4){
  const j = JSON.parse(execFileSync('ffprobe',['-v','error','-select_streams','v:0',
    '-show_entries','stream=width,height,avg_frame_rate,bit_rate','-show_entries','format=duration,size',
    '-of','json',mp4],{encoding:'utf8'}));
  const s=j.streams[0], [a,b]=s.avg_frame_rate.split('/').map(Number);
  return {w:s.width,h:s.height,fps:Math.round(a/b),mbps:(s.bit_rate/1e6).toFixed(1),
    dur:+j.format.duration, mb:(j.format.size/1048576).toFixed(0)}; }
function khungKhacNhau(mp4, dur, slug){
  // Trích 4 khung rải đều, so hash thô (downscale 32x57 gray) — đứng hình thì gần như trùng
  const dir=path.join(HERE,'frames-check'); fs.mkdirSync(dir,{recursive:true});
  const hashes=[0.25,0.45,0.65,0.85].map(t=>{
    const f=path.join(dir,`${slug}-chk.jpg`);
    execFileSync('ffmpeg',['-y','-v','error','-ss',String(dur*t),'-i',mp4,'-frames:v','1',
      '-vf','crop=iw*0.62:ih*0.8:iw*0.19:ih*0.1,scale=32:57,format=gray',f]);
    return fs.readFileSync(f); });
  let khac=0;
  for(let i=1;i<hashes.length;i++){ let d=0; const n=Math.min(hashes[i].length,hashes[i-1].length);
    for(let k=0;k<n;k++) d+=Math.abs(hashes[i][k]-hashes[i-1][k]);
    if(d/n>2) khac++; }
  return khac; } // >=2/3 cặp khác rõ = có cuộn thật
function trichKhung(slug, mp4, dur){
  const dir=path.join(HERE,'frames-check'); fs.mkdirSync(dir,{recursive:true});
  const times=[0.5,2,6,dur*0.35,dur*0.55,dur*0.75,dur*0.9,dur-1.5]
    .map(t=>Math.max(0.1,Math.min(dur-0.2,t)).toFixed(1));
  const frames=times.map((t,i)=>{ const f=path.join(dir,`${slug}-f${i}.jpg`);
    execFileSync('ffmpeg',['-y','-v','error','-ss',t,'-i',mp4,'-frames:v','1','-vf','scale=270:480',f]); return f; });
  execFileSync('ffmpeg',['-y','-v','error',...frames.flatMap(f=>['-i',f]),
    '-filter_complex','[0][1][2][3]hstack=inputs=4[top];[4][5][6][7]hstack=inputs=4[bot];[top][bot]vstack',
    path.join(dir,slug+'.jpg')]);
  frames.forEach(f=>fs.rmSync(f,{force:true})); }
function upDrive(file){
  const r=spawnSync('/opt/hatch/bin/hatch_gws_cli',['drive','+upload',file,'--parent',DRIVE_FOLDER],
    {encoding:'utf8',timeout:900000});
  const out=(r.stdout||'')+(r.stderr||'');
  const m=out.match(/\{[\s\S]*\}/);
  if(r.status!==0||!m) throw new Error('Up Drive lỗi: '+out.slice(0,200));
  const j=JSON.parse(m[0]);
  if(j.webViewLink) return j.webViewLink;
  const g=spawnSync('/opt/hatch/bin/hatch_gws_cli',['drive','files','get','--params',
    JSON.stringify({fileId:j.id,fields:'id,name,webViewLink'})],{encoding:'utf8',timeout:120000});
  return JSON.parse(g.stdout).webViewLink; }
function xoaDriveCu(tenFile){
  const r=spawnSync('/opt/hatch/bin/hatch_gws_cli',['drive','files','list','--params',
    JSON.stringify({q:`'${DRIVE_FOLDER}' in parents and name='${tenFile}' and trashed=false`,
      pageSize:20,fields:'files(id,name)'})],{encoding:'utf8',timeout:120000});
  try{ for(const f of (r.stdout?JSON.parse(r.stdout).files:[])||[])
    spawnSync('/opt/hatch/bin/hatch_gws_cli',['drive','files','update','--params',
      JSON.stringify({fileId:f.id}),'--json','{"trashed":true}'],{encoding:'utf8',timeout:60000});
  }catch(e){ log('Xoá Drive cũ '+tenFile+' lỗi: '+e.message); } }

(async()=>{
  if(!IDS.length){ console.error('Dùng: node quay-lai-hq.js <id> [<id>...] [--force]'); process.exit(1); }
  const rows=docSo();
  for(const id of IDS){
    const row=rows.find(r=>r.id===id);
    if(!row){ log('Không thấy id '+id+' trong sổ'); continue; }
    if(daXongHQ(row)&&!FORCE){ log(`#${row.num} id ${id} đã xong HQ, bỏ qua`); continue; }
    const slug=slugOf(row), t0=Date.now();
    capNhatTienDo(row,'đang quay','','');
    try{
      const mp4Dich0=path.join(HERE,slug+'.mp4');
      let mp4Nguon=path.join(VM,'video',slug+'.mp4');
      const coSan=fs.existsSync(mp4Dich0)&&(()=>{try{const q=probeVideo(mp4Dich0);
        return q.w===1080&&q.h===1920&&q.fps===30;}catch(e){return false;}})();
      if(coSan){ log(`#${row.num} id ${id} file HQ da co san, bo qua quay, chi kiem + up Drive`); mp4Nguon=mp4Dich0; }
      else{
      const r=spawnSync('node',[path.join(VM,'quay.js'),slug,'--hd',HD,'--fps','30','--doan',DOAN],
        {cwd:OPS,encoding:'utf8',timeout:3600000,env:{...process.env,TEMPLEXA_DIR:MAIN_WT}});
      const out=(r.stdout||'')+(r.stderr||'');
      fs.appendFileSync(path.join(HERE,'quay-lai-hq.log'),out);
      if(r.status!==0) throw new Error(out.trim().split('\n').slice(-3).join(' | ').slice(0,300));
      }
      const coverNguon=path.join(VM,'video',slug+'-cover.jpg');
      if(!fs.existsSync(mp4Nguon)) throw new Error('Quay xong không thấy '+mp4Nguon);
      const p=probeVideo(mp4Nguon);
      if(p.w!==1080||p.h!==1920||p.fps!==30) throw new Error(`Sai chuẩn ${p.w}x${p.h} ${p.fps}fps`);
      const khac=khungKhacNhau(mp4Nguon,p.dur,slug);
      trichKhung(slug,mp4Nguon,p.dur);
      if(khac<2) throw new Error(`Nghi đứng hình (khung khác ${khac}/3) — xem frames-check/${slug}.jpg`);
      const mp4Dich=path.join(HERE,slug+'.mp4'), coverDich=path.join(HERE,slug+'-cover.jpg');
      if(mp4Nguon!==mp4Dich) fs.renameSync(mp4Nguon,mp4Dich);
      if(fs.existsSync(coverNguon)) fs.renameSync(coverNguon,coverDich);
      // bản rút gọn 12s
      fs.mkdirSync(path.join(HERE,'rut-gon'),{recursive:true});
      execFileSync('ffmpeg',['-y','-v','error','-i',mp4Dich,'-t','12','-c:v','libx264','-crf','27',
        '-preset','medium','-c:a','aac','-b:a','96k','-movflags','+faststart',
        path.join(HERE,'rut-gon',slug+'-rut-gon.mp4')]);
      let linkVideo='', linkCover='';
      if(!SKIP_DRIVE){ xoaDriveCu(slug+'.mp4'); if(fs.existsSync(coverDich)) xoaDriveCu(slug+'-cover.jpg');
        linkVideo=upDrive(mp4Dich);
        linkCover=fs.existsSync(coverDich)?upDrive(coverDich):''; }
      ghiSo(row,slug+'.mp4',linkVideo?`[video](${linkVideo})`+(linkCover?` · [cover](${linkCover})`:''):row.drive,
        SKIP_DRIVE?'🎬 HQ local, chờ up Drive':'☁️ đã up Drive HQ 30fps'+(linkCover?'':' (không cover)'));
      capNhatTienDo(row,'xong HQ',`${p.w}×${p.h} ${p.fps}fps ${p.mbps}Mbps ${p.dur.toFixed(0)}s ${p.mb}MB`,
        `khung khác ${khac}/3, `+(SKIP_DRIVE?'Drive chờ up':'Drive mới'));
      log(`#${row.num} id ${id} ${slug} XONG HQ ${p.dur.toFixed(0)}s ${p.mb}MB (${Math.round((Date.now()-t0)/60000)} phút)`);
    }catch(e){
      capNhatTienDo(row,'lỗi','',e.message.slice(0,160));
      log(`#${row.num} id ${id} ${slug} LỖI: ${e.message}`);
    }
  }
})();
