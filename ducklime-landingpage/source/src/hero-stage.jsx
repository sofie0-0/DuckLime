import React, {useState, useEffect} from 'react';
import {HERO_LAYOUT, PHONE_MAX} from './hero-layout.js';

const Logo=({name,alt,ratio})=><img src={import.meta.env.BASE_URL+'art/'+name+'.png'} alt={alt} className="hs-logo" style={{aspectRatio:ratio}} draggable="false"/>;
// 첫 화면의 글자·로고·버튼. 문구는 여기서, 위치와 크기는 hero-layout.js에서 고칩니다.
// anchor: 'l'은 x가 왼쪽 끝, 'c'는 x가 가운데라는 뜻입니다.
export const TEXTS={
  tagline:{name:'덕질을 플레이하다',pc:'l',body:()=><p className="hs-tagline">덕질을 플레이하다</p>},
  ko:{name:'한국어 로고',pc:'l',image:true,body:()=><h1><Logo name="logo-ko" alt="덕라임" ratio="920/380"/></h1>},
  en:{name:'영어 로고',pc:'l',image:true,body:()=><Logo name="logo-en" alt="DUCKLIME" ratio="1840/280"/>},
  desc:{name:'소개 문구',pc:'l',body:mode=><p className="hs-desc">최애로 가득 채우는 나만의 공간.<br/>아이템을 모으고, 꾸미고,{mode==='phone'?<br/>:' '}나만의 덕질 세계를 만들어 보세요.</p>},
  start:{name:'체험하기 버튼',pc:'l',body:(mode,{StartButton})=><StartButton/>},
  more:{name:'알아보기 버튼',pc:'l',body:()=><a className="button button-secondary" href="#intro">덕라임 알아보기</a>},
  tag:{name:'콘셉트 미리보기',pc:'c',body:()=><span className="hs-tag">콘셉트 미리보기</span>},
  caption:{name:'방 그림 설명',pc:'c',body:()=><span className="hs-caption">픽셀 속 나의 최애 공간</span>},
  star:{name:'별 장식',pc:'c',body:()=><span className="hs-star" aria-hidden="true">✧</span>},
  scroll:{name:'아래로 스크롤',pc:'c',body:()=><a href="#intro" className="hs-scroll" aria-label="서비스 소개로 이동"><span>아래로 스크롤</span><b>⌄</b></a>},
};
export const anchorOf=(el,mode)=>mode==='pc'&&TEXTS[el.id]?.pc==='l'?'l':'c';
export const elementProps=(el,index,mode)=>({
  className:'hs-el '+(el.art?'hs-art':TEXTS[el.id].image?'hs-image':'hs-text')+' anchor-'+anchorOf(el,mode),
  style:{'--s':el.s,'--r':el.r+'deg',left:el.x+'%',top:el.y+'%',...(el.art?{animationDelay:(index%6)*.4+'s'}:{})},
});
export const elementBody=(el,mode,parts)=>el.art?<parts.Art name={el.art}/>:TEXTS[el.id].body(mode,parts);

const query='(max-width:'+PHONE_MAX+'px)';
export function useHeroMode(){
  const [phone,setPhone]=useState(()=>matchMedia(query).matches);
  useEffect(()=>{const m=matchMedia(query),f=()=>setPhone(m.matches);m.addEventListener('change',f);return()=>m.removeEventListener('change',f)},[]);
  return phone?'phone':'pc';
}
export function HeroStage({room,parts}){
  const mode=useHeroMode();
  return <div className={'hero-stage '+mode}><div className="hs-room">{room}</div>
    {HERO_LAYOUT[mode].map((el,i)=><div key={el.id} {...elementProps(el,i,mode)}>{elementBody(el,mode,parts)}</div>)}</div>;
}
