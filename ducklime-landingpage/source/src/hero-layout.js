// 첫 화면 배치. x·y는 첫 화면 안의 위치(%), s는 크기(첫 화면 폭의 %. 글자는 글자 크기, 그림은 폭), r은 기울기(도).
// 아래쪽에 있는 것이 더 앞에 보입니다. 줄을 지우면 화면에서 사라집니다.
export const PHONE_MAX=860;
export const HERO_LAYOUT={
  pc:[
    {id:'star',x:60,y:5.5,s:4.4,r:0},
    {id:'start',x:0.3,y:76,s:1.4,r:0},
    {id:'more',x:17.5,y:76,s:1.4,r:0},
    {id:'card1',art:'card',x:49.2,y:9.4,s:5.8,r:-13},
    {id:'cd1',art:'cd',x:97.8,y:8.7,s:6.3,r:0},
    {id:'headphones1',art:'headphones',x:57.6,y:75.3,s:6.73,r:9},
    {id:'lightstick1',art:'lightstick',x:90.3,y:25.2,s:5.1,r:0},
    {id:'tagline',x:0,y:24.5,s:5.4,r:0},
    {id:'ko',x:0.3,y:43.88,s:25.63,r:0},
    {id:'desc',x:0.3,y:63.18,s:1.5,r:0},
    {id:'scroll',x:49.03,y:101,s:1,r:0},
    {id:'duck1',art:'duck',x:34.42,y:42.78,s:11.72,r:0},
    {id:'expand1',art:'expand',x:91.57,y:72.06,s:5.51,r:0},
  ],
  phone:[
    {id:'star',x:30,y:49,s:11,r:0},
    {id:'tagline',x:50,y:9.5,s:10,r:0},
    {id:'ko',x:50,y:16.8,s:30,r:0},
    {id:'desc',x:50,y:31,s:4.6,r:0},
    {id:'start',x:27.5,y:41.5,s:4.2,r:0},
    {id:'more',x:75,y:41.5,s:4.2,r:0},
    {id:'scroll',x:50,y:97,s:3.2,r:0},
    {id:'card1',art:'card',x:4.3,y:51.2,s:14.2,r:-13},
    {id:'cd1',art:'cd',x:95.7,y:50.9,s:15.4,r:0},
    {id:'headphones1',art:'headphones',x:20.1,y:80.9,s:11.5,r:9},
    {id:'lightstick1',art:'lightstick',x:81.5,y:58.3,s:12.3,r:0},
    {id:'duck1',art:'duck',x:85.3,y:79.4,s:24,r:0},
  ],
};
