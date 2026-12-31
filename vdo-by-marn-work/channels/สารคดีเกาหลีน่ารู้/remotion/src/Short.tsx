import React from 'react';
import {
  AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import '@fontsource/kanit/thai-600.css';
import '@fontsource/kanit/thai-800.css';
import '@fontsource/kanit/latin-600.css';
import '@fontsource/kanit/latin-800.css';
import '@fontsource/noto-sans-kr/700.css';

// สีประจำช่อง (ดู AGENTS.md)
const C = {navy: '#0F1B2D', red: '#C8102E', gold: '#D4A84B', ivory: '#F5F1E8'};
const FONT = "'Kanit', 'Noto Sans KR', sans-serif";

export type Shot = {
  id: number; start: number; end: number; image: string | null; lines: string[];
  label?: string | null; big?: string | null; hook?: string | null; card?: string | null; tint?: string | null;
};
export type ShortProps = {title: string; channel: string; audio: string; total: number; shots: Shot[]};

// ภาพนิ่งขยับช้า ๆ (Ken Burns) + พื้นหลังเบลอสำหรับภาพที่ไม่ใช่ 9:16
const KenBurns: React.FC<{src: string; dur: number; dir: number; tint?: string | null}> = ({src, dur, dir, tint}) => {
  const f = useCurrentFrame();
  const p = Math.min(1, f / Math.max(1, dur));
  const z = dir % 2 === 0 ? 1.0 + 0.07 * p : 1.07 - 0.07 * p;
  const x = (dir % 3 - 1) * 18 * p;
  const fade = interpolate(f, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  if (src.endsWith('.mp4')) {  // ฟุตเทจ Pixabay / AI Video: เต็มจอ ปิดเสียงคลิป
    return (
      <AbsoluteFill style={{opacity: fade}}>
        <OffthreadVideo src={staticFile(src)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{opacity: fade}}>
      <Img src={staticFile(src)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover',
        filter: 'blur(40px) brightness(0.45)', transform: 'scale(1.2)'}} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <Img src={staticFile(src)} style={{width: '100%', maxHeight: '78%', objectFit: 'contain',
          transform: `scale(${z}) translateX(${x}px)`, filter: tint === 'dark' ? 'brightness(0.55) sepia(0.4)' : undefined}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Subtitle: React.FC<{lines: string[]; dur: number}> = ({lines, dur}) => {
  const f = useCurrentFrame();
  // แบ่งเวลาตามความยาวข้อความของแต่ละท่อน แสดงทีละ 2 ท่อน
  const total = lines.reduce((a, l) => a + l.length, 0);
  const pages: string[][] = [];
  for (let i = 0; i < lines.length; i += 2) pages.push(lines.slice(i, i + 2));
  let acc = 0; let idx = 0;
  for (let i = 0; i < pages.length; i++) {
    const w = pages[i].reduce((a, l) => a + l.length, 0) / total;
    if (f < (acc + w) * dur) { idx = i; break; }
    acc += w; idx = i;
  }
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 430}}>
      <div style={{textAlign: 'center', padding: '0 60px'}}>
        {pages[idx]?.map((l, i) => (
          <div key={i} style={{fontFamily: FONT, fontWeight: 600, lineHeight: 1.45, color: C.ivory, whiteSpace: 'nowrap',
            fontSize: Math.min(62, Math.floor(62 * 28 / Math.max(28, l.length))),
            WebkitTextStroke: '10px #000', paintOrder: 'stroke fill', textShadow: '0 4px 12px rgba(0,0,0,.6)'}}>{l}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const Label: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 18}});
  return (
    <div style={{position: 'absolute', top: 170, left: 60, transform: `translateX(${(1 - s) * -80}px)`, opacity: s,
      background: 'rgba(15,27,45,.85)', borderLeft: `10px solid ${C.gold}`, padding: '14px 30px',
      fontFamily: FONT, fontWeight: 600, fontSize: 50, color: C.gold}}>{text}</div>
  );
};

const BigText: React.FC<{text: string; top?: number}> = ({text, top = 300}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 14}});
  return (
    <div style={{position: 'absolute', top, width: '100%', textAlign: 'center', transform: `scale(${0.8 + 0.2 * s})`, opacity: s}}>
      <span style={{fontFamily: FONT, fontWeight: 800, fontSize: Math.min(84, Math.floor(84 * 17 / Math.max(17, text.length))), color: C.ivory, background: C.red,
        padding: '10px 34px', borderRadius: 12, boxShadow: '0 10px 30px rgba(0,0,0,.5)'}}>{text}</span>
    </div>
  );
};

const CONS = 'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ'.split('');
const VOW = 'ㅏㅑㅓㅕㅗㅛㅜㅠㅡㅣ'.split('');
const LettersCard: React.FC = () => {
  const f = useCurrentFrame();
  const cell = (ch: string, i: number, color: string) => (
    <div key={ch} style={{width: 128, height: 128, margin: 9, borderRadius: 18, display: 'flex', alignItems: 'center',
      justifyContent: 'center', background: 'rgba(245,241,232,.08)', border: `3px solid ${color}`,
      fontFamily: "'Noto Sans KR'", fontWeight: 700, fontSize: 80, color: C.ivory,
      opacity: interpolate(f, [i * 2, i * 2 + 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{ch}</div>
  );
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 35%, #1d3355, ${C.navy})`, alignItems: 'center', paddingTop: 360}}>
      <div style={{fontFamily: FONT, fontWeight: 600, fontSize: 46, color: C.gold, marginBottom: 6}}>พยัญชนะ 14</div>
      <div style={{display: 'flex', flexWrap: 'wrap', width: 900, justifyContent: 'center'}}>{CONS.map((c, i) => cell(c, i, C.gold))}</div>
      <div style={{fontFamily: FONT, fontWeight: 600, fontSize: 46, color: C.red, margin: '16px 0 6px'}}>สระ 10</div>
      <div style={{display: 'flex', flexWrap: 'wrap', width: 900, justifyContent: 'center'}}>{VOW.map((c, i) => cell(c, i + 14, C.red))}</div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{channel: string}> = ({channel}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 16}});
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 40%, #1d3355, ${C.navy})`, justifyContent: 'center', alignItems: 'center'}}>
      <div style={{fontFamily: "'Noto Sans KR'", fontWeight: 700, fontSize: 170, color: C.gold, opacity: 0.9}}>한글</div>
      <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 92, color: C.ivory, marginTop: 10, transform: `scale(${0.85 + 0.15 * s})`}}>{channel}</div>
      <div style={{marginTop: 50, fontFamily: FONT, fontWeight: 600, fontSize: 56, color: C.ivory, background: C.red,
        padding: '16px 56px', borderRadius: 60, opacity: s}}>กดติดตาม</div>
    </AbsoluteFill>
  );
};


// การ์ดกราฟิกสำหรับช็อตที่ไม่มีภาพจริง (ไม่ใช่ภาพถ่าย จึงไม่ทำให้เข้าใจผิดว่าเป็นของจริง)
const BellCard: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const t = f / fps; const sw = Math.sin(t * 2.2) * 7;
  const rings = [0, 1, 2].map((k) => ((t + k * 0.9) % 2.7) / 2.7);
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 45%, #2a2140, #0b0f1d)`, alignItems: 'center', justifyContent: 'center'}}>
      {rings.map((r, k) => (
        <div key={k} style={{position: 'absolute', top: 780 - 200 - 600 * r, left: 540 - 200 - 600 * r, width: 400 + 1200 * r, height: 400 + 1200 * r,
          borderRadius: '50%', border: `6px solid ${C.gold}`, opacity: 0.55 * (1 - r)}} />
      ))}
      <svg width="400" height="477" viewBox="0 0 260 310" style={{transform: `rotate(${sw}deg)`, transformOrigin: '50% 5%', marginTop: -330}}>
        <rect x="118" y="0" width="24" height="34" rx="6" fill="#8a6a2a" />
        <path d="M130 30 C70 30 52 90 50 170 C48 230 40 255 22 272 L238 272 C220 255 212 230 210 170 C208 90 190 30 130 30 Z" fill="#b8892f" stroke="#5c4316" strokeWidth="5" />
        <path d="M70 120 L190 120 M62 200 L198 200" stroke="#e9c46a" strokeWidth="6" />
        <circle cx="130" cy="160" r="22" fill="none" stroke="#e9c46a" strokeWidth="5" />
        <rect x="18" y="268" width="224" height="16" rx="6" fill="#8a6a2a" />
      </svg>
      <div style={{position: 'absolute', top: 1010, fontFamily: FONT, fontWeight: 800, fontSize: 130, color: C.gold, textShadow: '0 6px 20px rgba(0,0,0,.6)'}}>33</div>
    </AbsoluteFill>
  );
};

const SunCard: React.FC = () => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const p = Math.min(1, f / (fps * 6));
  const sunY = 1180 - 330 * p;
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, #1b2448 0%, ${p > 0.3 ? '#c8644a' : '#5b3b6a'} 55%, #f2b35b 72%, #1d3557 72.2%, #0f1b2d 100%)`}}>
      <div style={{position: 'absolute', left: 540 - 170, top: sunY - 170, width: 340, height: 340, borderRadius: '50%',
        background: 'radial-gradient(circle, #fff6d8 0%, #ffd166 45%, rgba(255,140,60,0) 72%)', filter: 'blur(1px)'}} />
      <div style={{position: 'absolute', top: 1384, left: 0, width: '100%', height: 600, background: 'linear-gradient(180deg, #24406e, #0f1b2d)'}} />
      {[0, 1, 2, 3, 4].map((k) => (
        <div key={k} style={{position: 'absolute', top: 1410 + k * 46, left: 540 - (180 - k * 25), width: 2 * (180 - k * 25), height: 10, borderRadius: 6,
          background: '#ffd166', opacity: 0.55 - k * 0.09}} />
      ))}
    </AbsoluteFill>
  );
};

const AgeCard: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - 10, fps, config: {damping: 15}});
  const box = (title: string, sub: string, col: string) => (
    <div style={{width: 400, padding: '40px 20px', borderRadius: 28, background: 'rgba(245,241,232,.08)', border: `4px solid ${col}`, textAlign: 'center'}}>
      <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 64, color: col}}>{title}</div>
      <div style={{fontFamily: FONT, fontWeight: 600, fontSize: 40, color: C.ivory, marginTop: 14}}>{sub}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 40%, #1d3355, ${C.navy})`, alignItems: 'center', justifyContent: 'center', gap: 40, flexDirection: 'row', paddingBottom: 200}}>
      <div style={{opacity: 0.85}}>{box('แบบเกาหลี', 'เพิ่ม 1 ปี ทุกปีใหม่', C.red)}</div>
      <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 90, color: C.gold, opacity: s}}>→</div>
      <div style={{transform: `scale(${0.8 + 0.2 * s})`, opacity: s}}>{box('แบบสากล', 'เพิ่มตามวันเกิด', C.gold)}</div>
    </AbsoluteFill>
  );
};

const NewYearCard: React.FC<{channel: string}> = ({channel}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const t = f / fps; const s = spring({frame: f, fps, config: {damping: 14}});
  const bursts = [[260, 430, 0], [820, 560, 0.7], [540, 300, 1.4], [330, 760, 2.1], [800, 860, 2.8]];
  const cols = [C.gold, C.red, '#9fd3ff', '#ffffff', '#ff9ad5'];
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 40%, #1d3355, #070d1a)`, alignItems: 'center'}}>
      {bursts.map(([x, y, t0], b) => {
        const a = ((t - t0) % 3.5) / 1.6;
        if (t < t0 || a > 1) return null;
        return [...Array(28)].map((_, k) => {
          const ang = (k / 28) * Math.PI * 2; const R = 200 * (1 - Math.pow(1 - a, 3));
          return <div key={`${b}-${k}`} style={{position: 'absolute', left: x + R * Math.cos(ang) - 7, top: y + R * Math.sin(ang) + 90 * a * a - 7,
            width: 14, height: 14, borderRadius: 7, background: cols[b % cols.length], opacity: 1 - a, boxShadow: `0 0 18px ${cols[b % cols.length]}`}} />;
        });
      })}
      <div style={{marginTop: 520, fontFamily: FONT, fontWeight: 800, fontSize: 210, color: C.gold, transform: `scale(${0.7 + 0.3 * s})`, textShadow: '0 8px 30px rgba(0,0,0,.6)'}}>2027</div>
      <div style={{fontFamily: "'Noto Sans KR'", fontWeight: 700, fontSize: 70, color: C.ivory, opacity: s}}>새해 복 많이 받으세요</div>
      <div style={{marginTop: 26, fontFamily: FONT, fontWeight: 600, fontSize: 48, color: C.ivory, opacity: s}}>{channel}</div>
    </AbsoluteFill>
  );
};

export const Short: React.FC<ShortProps> = ({channel, audio, total, shots}) => {
  const {fps} = useVideoConfig();
  const fr = (t: number) => Math.round(t * fps);
  return (
    <AbsoluteFill style={{background: C.navy}}>
      {shots.map((s, i) => {
        const from = i === 0 ? 0 : fr(s.start - 0.15);
        const to = i === shots.length - 1 ? fr(total) : fr(shots[i + 1].start - 0.15);
        const dur = Math.max(1, to - from);
        const subFrom = fr(s.start) - from;
        return (
          <Sequence key={s.id} from={from} durationInFrames={dur}>
            {s.image && <KenBurns src={s.image} dur={dur} dir={i} tint={s.tint} />}
            {s.card === 'letters' && <LettersCard />}
            {s.card === 'end' && <EndCard channel={channel} />}
            {s.card === 'bell' && <BellCard />}
            {s.card === 'sun' && <SunCard />}
            {s.card === 'age' && <AgeCard />}
            {s.card === 'newyear' && <NewYearCard channel={channel} />}
            {s.hook && <BigText text={s.hook} top={260} />}
            {s.big && s.card !== 'letters' && <BigText text={s.big} top={300} />}
            {s.big && s.card === 'letters' && <BigText text={s.big} top={170} />}
            {s.label && <Label text={s.label} />}
            {s.card !== 'end' && (
              <Sequence from={subFrom} durationInFrames={Math.max(1, fr(s.end) - fr(s.start) + 6)}>
                <Subtitle lines={s.lines} dur={fr(s.end) - fr(s.start)} />
              </Sequence>
            )}
          </Sequence>
        );
      })}
      {audio && <Audio src={staticFile(audio)} />}
    </AbsoluteFill>
  );
};
